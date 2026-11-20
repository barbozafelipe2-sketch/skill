"""Pinned HMAC confirmation adapter for the REAL stage33 SQLite outbox.

The external receiver's signed, read-only lookup response is passed in by a
trusted transport. This module does not perform I/O or implement a full remote
network client. It can only mark DELIVERED upon a valid fresh signed receipt.
"""
from __future__ import annotations
import hashlib
import hmac
import json
import math
import time
import uuid
from signed_runtime_bridge import SignedLeaseStore

FIELDS=('audience','delivery_key','destination','issued_at','key_id','nonce','payload_sha256','receipt','status')

def canonical(data:dict)->bytes:
    return json.dumps(data,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode('utf-8')

def sign_receipt(data:dict,secret:bytes)->dict:
    """Server-side test-helper/protocol: real host must never expose signing secrets."""
    if set(data)!=set(FIELDS):raise ValueError('unexpected receipt fields')
    return {**data,'hmac':hmac.new(secret,canonical(data),hashlib.sha256).hexdigest()}

class VerifiedReceiptStore(SignedLeaseStore):
    def __init__(self,path,trusted_keys,receipt_secrets:dict,audience:str):
        if not isinstance(audience,str) or not audience.strip():raise ValueError('audience required')
        self.audience=audience
        self.receipt_secrets={}
        for k,v in receipt_secrets.items():
            if not isinstance(k,tuple) or len(k)!=2 or not all(isinstance(x,str) and x for x in k):
                raise ValueError('invalid receipt key scope')
            if not isinstance(v,bytes) or len(v)<32:raise ValueError('receipt secrets must be at least 32 bytes')
            self.receipt_secrets[k]=v
        super().__init__(path,trusted_keys)
        self.db.executescript('''
          CREATE TABLE IF NOT EXISTS stage33_receipt_keys (
            destination TEXT NOT NULL, key_id TEXT NOT NULL,
            secret_sha TEXT NOT NULL, state TEXT NOT NULL CHECK(state IN
              ('PENDING','ACTIVE','VERIFY_ONLY','REVOKED')),
            PRIMARY KEY(destination,key_id));
          CREATE TABLE IF NOT EXISTS stage33_delivery_destination (
            operation_id TEXT PRIMARY KEY REFERENCES stage33_outbox(operation_id),
            destination TEXT NOT NULL);
          CREATE TABLE IF NOT EXISTS stage33_receipt_nonces (
            destination TEXT NOT NULL, key_id TEXT NOT NULL,
            nonce TEXT NOT NULL, operation_id TEXT NOT NULL,
            PRIMARY KEY(destination,key_id,nonce));
          ''')
        # The caller must explicitly provision all trusted keys; no trust on first use.

    def register_receipt_key(self,destination:str,key_id:str,state:str='PENDING'):
        if not isinstance(destination,str) or not destination or not isinstance(key_id,str) or not key_id:
            raise ValueError('invalid scope')
        if state not in ('PENDING','ACTIVE'):raise ValueError('invalid initial state')
        secret=self.receipt_secrets.get((destination,key_id))
        if secret is None:raise PermissionError('secret must be provisioned by host')
        digest=hashlib.sha256(secret).hexdigest()
        db=self.db;db.execute('BEGIN IMMEDIATE')
        try:
            row=db.execute('SELECT secret_sha,state FROM stage33_receipt_keys WHERE destination=? AND key_id=?',
                           (destination,key_id)).fetchone()
            if row and row[0]!=digest:raise PermissionError('key substitution')
            if row and row[1]=='REVOKED':raise PermissionError('key revoked')
            if not row:
                if state=='ACTIVE' and db.execute('SELECT 1 FROM stage33_receipt_keys WHERE destination=? AND state=?',
                                                (destination,'ACTIVE')).fetchone():
                    raise PermissionError('active key already exists')
                db.execute('INSERT INTO stage33_receipt_keys VALUES (?,?,?,?)',
                           (destination,key_id,digest,state))
            db.execute('COMMIT')
        except BaseException:db.execute('ROLLBACK');raise

    def activate_receipt_key(self,destination,key_id):
        db=self.db;db.execute('BEGIN IMMEDIATE')
        try:
            row=db.execute('SELECT state FROM stage33_receipt_keys WHERE destination=? AND key_id=?',
                           (destination,key_id)).fetchone()
            if not row or row[0] not in ('PENDING','ACTIVE'):raise PermissionError('key not eligible')
            db.execute("UPDATE stage33_receipt_keys SET state='VERIFY_ONLY' WHERE destination=? AND state='ACTIVE' AND key_id<>?",
                       (destination,key_id))
            db.execute("UPDATE stage33_receipt_keys SET state='ACTIVE' WHERE destination=? AND key_id=?",(destination,key_id))
            db.execute('COMMIT')
        except BaseException:db.execute('ROLLBACK');raise

    def revoke_receipt_key(self,destination,key_id):
        db=self.db;db.execute('BEGIN IMMEDIATE')
        try:
            c=db.execute("UPDATE stage33_receipt_keys SET state='REVOKED' WHERE destination=? AND key_id=?",
                         (destination,key_id))
            if c.rowcount!=1:raise ValueError('unknown receipt key')
            db.execute('COMMIT')
        except BaseException:db.execute('ROLLBACK');raise

    def bind_destination(self,op,tenant,realm,destination):
        if not isinstance(destination,str) or not destination:raise ValueError('destination required')
        db=self.db;db.execute('BEGIN IMMEDIATE')
        try:
            row=db.execute('''SELECT d.operation_id,d.status FROM stage33_outbox d
              JOIN publisher_trust p ON p.key_id=d.key_id
              WHERE d.operation_id=? AND d.tenant=? AND d.realm=? AND p.revoked=0''',(op,tenant,realm)).fetchone()
            if not row or row[1]!='READY':raise PermissionError('outbox unavailable')
            existing=db.execute('SELECT destination FROM stage33_delivery_destination WHERE operation_id=?',(op,)).fetchone()
            if existing and existing[0]!=destination:raise PermissionError('delivery destination already pinned')
            if not existing:db.execute('INSERT INTO stage33_delivery_destination VALUES (?,?)',(op,destination))
            db.execute('COMMIT')
        except BaseException:db.execute('ROLLBACK');raise

    def claim_delivery(self,op,tenant,realm,ttl=30,now=None):
        bound=self.db.execute('SELECT destination FROM stage33_delivery_destination WHERE operation_id=?',(op,)).fetchone()
        if not bound:raise PermissionError('destination must be pinned')
        return super().claim_delivery(op,tenant,realm,ttl=ttl,now=now)

    def start_readonly_reconciliation(self,op,tenant,realm,destination,ttl=30,now=None):
        """Generate a fresh challenge for read-only remote lookup. Never resend data."""
        now=time.time() if now is None else now
        if isinstance(ttl,bool) or not isinstance(ttl,(int,float)) or not math.isfinite(ttl) or ttl<=0:
            raise ValueError('invalid lease')
        db=self.db;db.execute('BEGIN IMMEDIATE')
        try:
            row=db.execute('''SELECT d.status,d.key_id,d.payload_sha256,o.result_json,o.plan_json,dd.destination
             FROM stage33_outbox d JOIN operations o ON o.id=d.operation_id
             JOIN stage33_delivery_destination dd ON dd.operation_id=d.operation_id
             WHERE d.operation_id=? AND d.tenant=? AND d.realm=? AND o.status='SUCCEEDED' ''',(op,tenant,realm)).fetchone()
            if not row or row[0] not in ('UNCERTAIN','QUARANTINED') or row[5]!=destination:
                db.execute('COMMIT');return None
            status,key_id,sha,payload,plan_json,_=row
            trusted,expected_key=self._trusted_operation_tx(json.loads(plan_json))
            if not trusted or key_id!=expected_key or not payload or hashlib.sha256(payload.encode()).hexdigest()!=sha:
                db.execute('COMMIT');return None
            token=uuid.uuid4().hex
            db.execute("UPDATE stage33_outbox SET status='QUARANTINED',token=?,lease_until=?,updated_at=? WHERE operation_id=?",
                       (token,now+ttl,now,op))
            db.execute('COMMIT')
            return {'operation_id':op,'token':token,'delivery_key':self._outbox_key(op,tenant,realm)}
        except BaseException:db.execute('ROLLBACK');raise

    def confirm_signed_receipt(self,claim,tenant,realm,evidence,now=None,skew_seconds=120):
        """Verify signature + key policy + claim lease + publisher in ONE SQLite transaction.

        Both initial CLAIMED delivery and QUARANTINED read-only reconciliation
        can be resolved. Never auto-retry a network publish.
        """
        now=time.time() if now is None else now
        if not isinstance(evidence,dict) or set(evidence)!=set(FIELDS)|{'hmac'}:
            raise PermissionError('invalid remote evidence envelope')
        if not isinstance(evidence.get('issued_at'),int) or isinstance(evidence['issued_at'],bool):
            raise PermissionError('invalid issued_at')
        if abs(now-evidence['issued_at'])>skew_seconds:
            raise PermissionError('stale evidence')
        if evidence['status']!='DELIVERED' or evidence['audience']!=self.audience:
            raise PermissionError('remote evidence is not confirmed delivery')
        if not isinstance(evidence['receipt'],str) or not 0<len(evidence['receipt'])<=512:
            raise PermissionError('invalid receipt')
        if not isinstance(evidence['key_id'],str) or not isinstance(evidence['destination'],str) or not isinstance(evidence['nonce'],str):
            raise PermissionError('invalid signed fields')
        if evidence['nonce']!=claim['token'] or evidence['delivery_key']!=claim['delivery_key']:
            raise PermissionError('challenge/delivery mismatch')
        if not isinstance(evidence['payload_sha256'],str) or len(evidence['payload_sha256'])!=64:
            raise PermissionError('digest invalid')
        if not isinstance(evidence['hmac'],str) or len(evidence['hmac'])!=64:
            raise PermissionError('signature invalid')
        secret=self.receipt_secrets.get((evidence['destination'],evidence['key_id']))
        if not secret:
            raise PermissionError('destination key unavailable')
        data={k:evidence[k] for k in FIELDS}
        valid=hmac.compare_digest(hmac.new(secret,canonical(data),hashlib.sha256).hexdigest(),evidence['hmac'])
        if not valid:
            raise PermissionError('signature mismatch')
        db=self.db;db.execute('BEGIN IMMEDIATE')
        try:
            row=db.execute('''SELECT d.key_id,d.payload_sha256,d.status,d.token,d.lease_until,
               o.result_json,o.plan_json,dd.destination,k.state,k.secret_sha
               FROM stage33_outbox d JOIN operations o ON o.id=d.operation_id
               JOIN stage33_delivery_destination dd ON dd.operation_id=d.operation_id
               JOIN stage33_receipt_keys k ON k.destination=dd.destination AND k.key_id=?
               WHERE d.operation_id=? AND d.tenant=? AND d.realm=? AND o.status='SUCCEEDED'
               ''',(evidence['key_id'],claim['operation_id'],tenant,realm)).fetchone()
            if not row:raise PermissionError('delivery missing')
            key_id,sha,status,token,lease,payload,plan_json,destination,state,pinned_sha=row
            if (destination!=evidence['destination'] or status not in ('CLAIMED','QUARANTINED')
                or token!=claim['token'] or lease is None or lease<=now
                or state not in ('ACTIVE','VERIFY_ONLY')
                or pinned_sha!=hashlib.sha256(secret).hexdigest()
                or evidence['payload_sha256']!=sha or not payload
                or hashlib.sha256(payload.encode()).hexdigest()!=sha):
                raise PermissionError('trust, lease, identity or payload changed')
            trusted,expected_key=self._trusted_operation_tx(json.loads(plan_json))
            if not trusted or expected_key!=key_id:
                raise PermissionError('publisher revoked')
            try:
                db.execute('INSERT INTO stage33_receipt_nonces VALUES (?,?,?,?)',
                           (destination,evidence['key_id'],evidence['nonce'],claim['operation_id']))
            except Exception as exc:
                raise PermissionError('receipt replay') from exc
            db.execute("UPDATE stage33_outbox SET status='DELIVERED',receipt=?,updated_at=? WHERE operation_id=?",
                       (evidence['receipt'],now,claim['operation_id']))
            db.execute('COMMIT');return True
        except BaseException:
            db.execute('ROLLBACK');raise
