"""Stage 33 real-source integration of revocation, supervised execution and durable outbox.

Opt-in classes: the original stage33 implementation is never modified. This module
works against stage33's own operations/budgets/publisher_trust/unified_signed_provenance.
This is a single-host trusted-module SQLite adapter, not a hostile-code sandbox,
not a cross-host coordinator and not an external delivery transport.
"""
from __future__ import annotations

import hashlib
import json
import time
import uuid

from durable_store import NotClaimed
from lease_control import LeaseStore
from signed_unified import SignedUnifiedStore, SignedUnifiedWorker
from supervised_worker import SupervisedWorker


class SignedLeaseStore(SignedUnifiedStore, LeaseStore):
    """Bridge MRO: SignedUnifiedStore -> LeaseStore -> UnifiedStore.

    Publisher trust, cancellation, job fencing, budget settlement and outbox
    share one database and the same BEGIN IMMEDIATE write transaction.
    """

    def __init__(self, path: str, trusted_keys: dict):
        super().__init__(path, trusted_keys)
        self.db.execute('''CREATE TABLE IF NOT EXISTS stage33_outbox (
            operation_id TEXT PRIMARY KEY NOT NULL REFERENCES operations(id),
            tenant TEXT NOT NULL, realm TEXT NOT NULL,
            key_id TEXT NOT NULL REFERENCES publisher_trust(key_id),
            payload_sha256 TEXT NOT NULL,
            delivery_key TEXT NOT NULL UNIQUE,
            status TEXT NOT NULL DEFAULT 'READY' CHECK(status IN
                ('READY','CLAIMED','UNCERTAIN','QUARANTINED','CANCELLED','DELIVERED')),
            token TEXT, lease_until REAL,
            receipt TEXT,
            created_at INTEGER NOT NULL,
            updated_at INTEGER NOT NULL
        )''')
        self.db.execute('CREATE INDEX IF NOT EXISTS ix_stage33_outbox_status ON stage33_outbox(status,lease_until)')

    @staticmethod
    def _plan_from_db(db, op):
        row=db.execute('SELECT plan_json FROM operations WHERE id=?',(op,)).fetchone()
        return json.loads(row[0]) if row else None

    @staticmethod
    def _outbox_key(op: str, tenant: str, realm: str) -> str:
        material=('stage33-delivery-v1\x00'+tenant+'\x00'+realm+'\x00'+op).encode()
        return 'stage33-delivery-v1:'+hashlib.sha256(material).hexdigest()

    def _trusted_operation_tx(self, plan: dict) -> tuple[bool,str|None]:
        skill_id,version=plan.get('skill_id'),plan.get('version')
        p=self.db.execute('SELECT key_id FROM unified_signed_provenance WHERE skill_id=? AND version=?',
                          (skill_id,version)).fetchone()
        if not p or not self._trusted_tx(skill_id,version):
            return False,None
        return True,p[0]

    def revoke(self, key_id: str):
        """Revoke and cancel all matching queued/running jobs atomically.

        Original revocation is sticky. Running processes detect cancel_requested via
        the original supervised worker's polling loop and terminate their process group.
        """
        db=self.db
        db.execute('BEGIN IMMEDIATE')
        try:
            c=db.execute('UPDATE publisher_trust SET revoked=1 WHERE key_id=?',(key_id,))
            if c.rowcount != 1:
                raise ValueError('unknown publisher')
            jobs=db.execute('''SELECT o.id,o.status FROM operations o
                JOIN unified_signed_provenance p
                ON p.skill_id=json_extract(o.plan_json,'$.skill_id')
                   AND p.version=json_extract(o.plan_json,'$.version')
                WHERE p.key_id=? AND o.status IN ('QUEUED','RUNNING')''',(key_id,)).fetchall()
            for op,status in jobs:
                if status=='QUEUED':
                    db.execute("UPDATE operations SET status='CANCELLED',cancel_requested=1,error='publisher revoked' WHERE id=?",(op,))
                    self._settle_in_transaction(op,None)
                else:
                    db.execute('UPDATE operations SET cancel_requested=1 WHERE id=?',(op,))
            db.execute("UPDATE stage33_outbox SET status='CANCELLED',updated_at=? WHERE key_id=? AND status='READY'",
                       (int(time.time()),key_id))
            db.execute("UPDATE stage33_outbox SET status='QUARANTINED',updated_at=? WHERE key_id=? AND status='CLAIMED'",
                       (int(time.time()),key_id))
            db.execute('COMMIT')
        except BaseException:
            db.execute('ROLLBACK')
            raise

    def renew(self,op,worker,epoch,ttl=30,now=None):
        """Fence heartbeats when publisher is no longer trusted."""
        now=int(time.time()) if now is None else now
        if not isinstance(ttl,int) or isinstance(ttl,bool) or ttl<1:
            raise ValueError('invalid heartbeat ttl')
        db=self.db
        db.execute('BEGIN IMMEDIATE')
        try:
            plan=self._plan_from_db(db,op)
            allowed=bool(plan and self._trusted_operation_tx(plan)[0])
            if not allowed:
                db.execute('UPDATE operations SET cancel_requested=1 WHERE id=? AND status=?',(op,'RUNNING'))
                db.execute('COMMIT');return False
            row=db.execute('''UPDATE operations SET lease_until=? WHERE id=? AND status='RUNNING'
               AND worker=? AND epoch=? AND lease_until>? AND cancel_requested=0''',
               (now+ttl,op,worker,epoch,now))
            db.execute('COMMIT')
            return row.rowcount==1
        except BaseException:
            db.execute('ROLLBACK');raise

    def finalize(self, op: str, worker: str, epoch: int, result: dict, now=None):
        """Atomically recheck revocation, write result and stage outbox."""
        now=int(time.time()) if now is None else now
        payload=json.dumps(result,sort_keys=True,separators=(',',':'),allow_nan=False)
        digest=hashlib.sha256(payload.encode()).hexdigest()
        db=self.db
        db.execute('BEGIN IMMEDIATE')
        try:
            plan=self._plan_from_db(db,op)
            if not plan:
                raise NotClaimed('unknown operation')
            trusted,key_id=self._trusted_operation_tx(plan)
            if not trusted:
                raise NotClaimed('publisher revoked or unsigned')
            c=db.execute('''UPDATE operations SET status='SUCCEEDED',result_json=?,worker=NULL,lease_until=NULL
                WHERE id=? AND status='RUNNING' AND worker=? AND epoch=?
                AND lease_until>? AND cancel_requested=0''',
                (payload,op,worker,epoch,now))
            if c.rowcount!=1:
                raise NotClaimed('stale, cancelled or expired lease')
            self._settle_in_transaction(op,0)
            db.execute('''INSERT INTO stage33_outbox
                (operation_id,tenant,realm,key_id,payload_sha256,delivery_key,created_at,updated_at)
                VALUES(?,?,?,?,?,?,?,?)''',
                (op,plan['tenant_id'],plan['realm'],key_id,digest,
                 self._outbox_key(op,plan['tenant_id'],plan['realm']),now,now))
            db.execute('COMMIT')
        except BaseException:
            db.execute('ROLLBACK');raise

    def get(self,op,tenant: str|None=None,realm: str|None=None):
        """Redact completed results after revocation, optionally scope by tenant/realm.

        Caller authentication remains the host application's obligation.
        """
        row=self.db.execute('''SELECT id,status,epoch,attempts,worker,result_json,error,tenant,realm,plan_json
          FROM operations WHERE id=?''',(op,)).fetchone()
        if not row:
            return None
        oid,status,epoch,attempts,worker,result_json,error,owner_tenant,owner_realm,plan_json=row
        if (tenant is not None and tenant!=owner_tenant) or (realm is not None and realm!=owner_realm):
            return None
        try:
            plan=json.loads(plan_json)
            allowed=self._trusted_operation_tx(plan)[0]
        except (ValueError,KeyError,TypeError):
            allowed=False
        return {'id':oid,'status':status,'epoch':epoch,'attempts':attempts,'worker':worker,
                'result_json':result_json if allowed else None,'error':error}

    def get_delivery(self,op,tenant,realm):
        """Scoped status only; does not expose result bytes or credentials."""
        row=self.db.execute('''SELECT d.operation_id,d.status,d.delivery_key,d.payload_sha256
            FROM stage33_outbox d JOIN publisher_trust t ON t.key_id=d.key_id
            WHERE d.operation_id=? AND d.tenant=? AND d.realm=? AND t.revoked=0''',(op,tenant,realm)).fetchone()
        return dict(zip(('operation_id','status','delivery_key','payload_sha256'),row)) if row else None

    def claim_delivery(self,op,tenant,realm,ttl=30,now=None):
        """Claim a durable delivery; does not publish to external systems."""
        if not isinstance(ttl,(int,float)) or isinstance(ttl,bool) or ttl<=0:
            raise ValueError('invalid ttl')
        now=time.time() if now is None else now
        db=self.db
        db.execute('BEGIN IMMEDIATE')
        try:
            row=db.execute('''SELECT d.payload_sha256,d.delivery_key,o.result_json,o.plan_json,d.key_id
                FROM stage33_outbox d JOIN operations o ON o.id=d.operation_id
                WHERE d.operation_id=? AND d.tenant=? AND d.realm=? AND d.status='READY'
                AND o.status='SUCCEEDED' ''',(op,tenant,realm)).fetchone()
            if row is None:
                db.execute('COMMIT');return None
            sha,delivery_key,payload,plan_json,key_id=row
            trusted,expected_key=self._trusted_operation_tx(json.loads(plan_json))
            if not trusted or key_id!=expected_key or payload is None or hashlib.sha256(payload.encode()).hexdigest()!=sha:
                db.execute("UPDATE stage33_outbox SET status='CANCELLED',updated_at=? WHERE operation_id=?",(now,op))
                db.execute('COMMIT');return None
            token=uuid.uuid4().hex
            db.execute("UPDATE stage33_outbox SET status='CLAIMED',token=?,lease_until=?,updated_at=? WHERE operation_id=?",
                       (token,now+ttl,now,op))
            db.execute('COMMIT')
            return {'operation_id':op,'token':token,'delivery_key':delivery_key,'lease_until':now+ttl}
        except BaseException:
            db.execute('ROLLBACK');raise

    def preflight_delivery(self,claim:dict,tenant:str,realm:str,now=None):
        """Last local trust check before a network side effect; a race still exists."""
        now=time.time() if now is None else now
        db=self.db
        db.execute('BEGIN IMMEDIATE')
        try:
            row=db.execute('''SELECT d.key_id,d.payload_sha256,o.result_json,o.plan_json
                FROM stage33_outbox d JOIN operations o ON o.id=d.operation_id
                WHERE d.operation_id=? AND d.tenant=? AND d.realm=? AND d.status='CLAIMED'
                AND d.token=? AND d.lease_until>? AND o.status='SUCCEEDED' ''',
                (claim['operation_id'],tenant,realm,claim['token'],now)).fetchone()
            if row is None:
                db.execute('COMMIT');return None
            key_id,sha,payload,plan_json=row
            trusted,expected_key=self._trusted_operation_tx(json.loads(plan_json))
            if not trusted or expected_key!=key_id or payload is None or hashlib.sha256(payload.encode()).hexdigest()!=sha:
                db.execute("UPDATE stage33_outbox SET status='QUARANTINED',updated_at=? WHERE operation_id=?",
                           (now,claim['operation_id']))
                db.execute('COMMIT');return None
            db.execute('COMMIT')
            return {'payload':payload,'delivery_key':claim['delivery_key']}
        except BaseException:
            db.execute('ROLLBACK');raise

    def mark_ambiguous(self,claim:dict,tenant:str,realm:str):
        """Record uncertain outcome; never mark delivered without external signed evidence."""
        db=self.db
        db.execute('BEGIN IMMEDIATE')
        try:
            c=db.execute('''UPDATE stage33_outbox SET status='UNCERTAIN',updated_at=?
                WHERE operation_id=? AND tenant=? AND realm=? AND status='CLAIMED' AND token=?''',
                (time.time(),claim['operation_id'],tenant,realm,claim['token']))
            db.execute('COMMIT')
            return c.rowcount==1
        except BaseException:
            db.execute('ROLLBACK');raise


class SignedSupervisedWorker(SupervisedWorker,SignedUnifiedWorker):
    """Reuse stage29's process group cancellation and stage33's signed-only claim."""
    def __init__(self,store:SignedLeaseStore,trusted_catalog:dict,*,limits=None,
                 heartbeat_interval:float=0.2,lease_ttl:int=3):
        if not isinstance(store,SignedLeaseStore):
            raise TypeError('SignedLeaseStore required')
        super().__init__(store,trusted_catalog,limits=limits,
                         heartbeat_interval=heartbeat_interval,lease_ttl=lease_ttl)

    def claim(self,worker,ttl=30,now=None):
        # Explicit signed claim; do not rely only on MRO.
        now_value=int(time.time()) if now is None else now
        self.store.reconcile_cancellations(now=now_value)
        claim=SignedUnifiedWorker.claim(self,worker,ttl=ttl,now=now)
        if claim:
            op,epoch=claim
            row=self.store.db.execute('SELECT cancel_requested FROM operations WHERE id=?',(op,)).fetchone()
            if not row or row[0]:
                self.store.settle_cancelled(op,worker,epoch)
                return None
        return claim
