"""Signed data-only manifest provenance enforced at unified enqueue and claim.
Host provisions trusted public keys; local modules remain separately allowlisted.
"""
import hashlib, json, time
from decimal import Decimal, InvalidOperation
from budget import BudgetExceeded, InvalidAmount
from durable_store import Conflict
from unified_store import UnifiedStore, ActivationMismatch
from unified_worker import UnifiedWorker
from signed_package import verify, PackageError
from cryptography.hazmat.primitives import serialization
from validate_manifest import validate
from durable_store import canonical_hash

class SignedUnifiedStore(UnifiedStore):
    def __init__(self,path,trusted_keys):
        super().__init__(path)
        self.trusted_keys=dict(trusted_keys)
        self.db.execute('''CREATE TABLE IF NOT EXISTS publisher_trust (
            key_id TEXT PRIMARY KEY, public_sha256 TEXT NOT NULL, revoked INTEGER NOT NULL DEFAULT 0 CHECK(revoked IN (0,1)))''')
        for kid,key in self.trusted_keys.items():
            digest=hashlib.sha256(key.public_bytes(encoding=serialization.Encoding.Raw,format=serialization.PublicFormat.Raw)).hexdigest()
            old=self.db.execute('SELECT public_sha256 FROM publisher_trust WHERE key_id=?',(kid,)).fetchone()
            if old and old[0]!=digest:raise ValueError('publisher key changed')
            if not old:self.db.execute('INSERT INTO publisher_trust VALUES(?,?,0)',(kid,digest))
        self.db.execute('''CREATE TABLE IF NOT EXISTS unified_signed_provenance (
            skill_id TEXT NOT NULL, version TEXT NOT NULL, key_id TEXT NOT NULL,
            archive_sha TEXT NOT NULL, PRIMARY KEY(skill_id,version),
            FOREIGN KEY(skill_id,version) REFERENCES unified_packages(skill_id,version))''')

    def install(self,*args,**kwargs):
        raise PermissionError('unsigned installation forbidden')

    def revoke(self,key_id):
        self.db.execute('BEGIN IMMEDIATE')
        try:
            if self.db.execute('UPDATE publisher_trust SET revoked=1 WHERE key_id=?',(key_id,)).rowcount!=1:raise ValueError('unknown publisher')
            self.db.execute('COMMIT')
        except BaseException:self.db.execute('ROLLBACK');raise

    def _trusted_tx(self,skill_id,version):
        row=self.db.execute('''SELECT t.revoked,t.public_sha256,p.key_id FROM unified_signed_provenance p
          JOIN publisher_trust t ON t.key_id=p.key_id WHERE p.skill_id=? AND p.version=?''',(skill_id,version)).fetchone()
        if not row or row[0] or row[2] not in self.trusted_keys:return False
        key=self.trusted_keys[row[2]]
        digest=hashlib.sha256(key.public_bytes(encoding=serialization.Encoding.Raw,format=serialization.PublicFormat.Raw)).hexdigest()
        return digest==row[1]

    def install_signed(self,blob):
        metadata,files=verify(blob,self.trusted_keys)
        if set(files)!={'manifest.json'}: raise PackageError('only signed manifest data permitted')
        manifest=json.loads(files['manifest.json'])
        if manifest.get('skill_id')!=metadata['skill_id'] or manifest.get('version')!=metadata['version']:
            raise PackageError('identity mismatch')
        errors=validate(manifest)
        if errors: raise PackageError('; '.join(errors))
        import io,zipfile
        with zipfile.ZipFile(io.BytesIO(blob)) as z:
            key_id=json.loads(z.read('signature.json'))['key_id']
        sid,version=metadata['skill_id'],metadata['version']
        digest=canonical_hash(manifest)
        archive_sha=hashlib.sha256(blob).hexdigest()
        db=self.db
        db.execute('BEGIN IMMEDIATE')
        try:
            if not self._key_allowed_tx(key_id):raise PermissionError('publisher revoked')
            old=db.execute('SELECT manifest_sha256 FROM unified_packages WHERE skill_id=? AND version=?',(sid,version)).fetchone()
            provenance=db.execute('SELECT key_id,archive_sha FROM unified_signed_provenance WHERE skill_id=? AND version=?',(sid,version)).fetchone()
            if old:
                if old[0]!=digest or provenance!=(key_id,archive_sha):raise PackageError('immutable signed version conflict')
                result='unchanged'
            else:
                db.execute('INSERT INTO unified_packages VALUES(?,?,?)',(sid,version,digest))
                db.execute('INSERT INTO unified_signed_provenance VALUES(?,?,?,?)',(sid,version,key_id,archive_sha))
                result='installed'
            db.execute('COMMIT')
            return manifest,result
        except BaseException:
            db.execute('ROLLBACK');raise

    def _key_allowed_tx(self,key_id):
        row=self.db.execute('SELECT revoked,public_sha256 FROM publisher_trust WHERE key_id=?',(key_id,)).fetchone()
        if not row or row[0] or key_id not in self.trusted_keys:return False
        key=self.trusted_keys[key_id]
        return row[1]==hashlib.sha256(key.public_bytes(encoding=serialization.Encoding.Raw,format=serialization.PublicFormat.Raw)).hexdigest()

    def trusted(self,skill_id,version):
        return self._trusted_tx(skill_id,version)


    def activate(self,realm,tenant,skill_id,version):
       # Recheck atomically inside the activation transaction (avoid a gap).
       self.db.execute('BEGIN IMMEDIATE')
       try:
        if not self._trusted_tx(skill_id,version):raise PermissionError('publisher revoked')
        active=self.db.execute("SELECT 1 FROM operations WHERE tenant=? AND realm=? AND status='RUNNING' AND json_extract(plan_json,'$.skill_id')=? LIMIT 1",(tenant,realm,skill_id)).fetchone()
        if active:raise ActivationMismatch('running operation holds activation')
        if not self.db.execute('SELECT 1 FROM unified_packages WHERE skill_id=? AND version=?',(skill_id,version)).fetchone():raise ActivationMismatch('not installed')
        self.db.execute('''INSERT INTO unified_activations(realm,tenant,skill_id,version) VALUES(?,?,?,?) ON CONFLICT(realm,tenant,skill_id) DO UPDATE SET version=excluded.version,generation=unified_activations.generation+1''',(realm,tenant,skill_id,version))
        self.db.execute('COMMIT')
       except BaseException:self.db.execute('ROLLBACK');raise
    def enqueue(self,plan,request_payload,max_attempts=3,now=None):
     required=('operation_id','tenant_id','realm','idempotency_key','skill_id','version','manifest_sha256')
     if not isinstance(plan,dict) or not all(isinstance(plan.get(k),str) and plan[k] for k in required):raise ValueError('invalid plan')
     if not isinstance(max_attempts,int) or isinstance(max_attempts,bool) or not 1<=max_attempts<=20:raise ValueError('max_attempts')
     try:
      amount=Decimal(str(plan['estimated_cost_usd']))*1000000
      if not amount.is_finite() or amount<0 or amount!=amount.to_integral_value():raise InvalidAmount('invalid cost')
      micro=int(amount)
     except (KeyError,InvalidOperation,ValueError,TypeError) as exc:raise InvalidAmount('invalid cost') from exc
     tenant,realm,skill=plan['tenant_id'],plan['realm'],plan['skill_id']
     h=canonical_hash({'plan':{k:v for k,v in plan.items() if k!='operation_id'},'payload':request_payload})
     now=int(time.time()) if now is None else now
     self.db.execute('BEGIN IMMEDIATE')
     try:
      if not self._trusted_tx(plan['skill_id'],plan['version']):raise PermissionError('publisher revoked')
      existing=self.db.execute('SELECT id,request_hash FROM operations WHERE tenant=? AND realm=? AND idem_key=?',(tenant,realm,plan['idempotency_key'])).fetchone()
      if existing:
       if existing[1]!=h:raise Conflict('idempotency key conflict')
       self.db.execute('COMMIT');return existing[0],False
      active=self.db.execute('''SELECT a.version,p.manifest_sha256 FROM unified_activations a JOIN unified_packages p ON p.skill_id=a.skill_id AND p.version=a.version WHERE a.realm=? AND a.tenant=? AND a.skill_id=?''',(realm,tenant,skill)).fetchone()
      if active!=(plan['version'],plan['manifest_sha256']):raise ActivationMismatch('inactive or changed package')
      updated=self.db.execute('UPDATE budgets SET reserved_micro=reserved_micro+? WHERE tenant=? AND realm=? AND skill_id=? AND reserved_micro+spent_micro+?<=limit_micro',(micro,tenant,realm,skill,micro))
      if updated.rowcount!=1:raise BudgetExceeded('budget unavailable')
      self.db.execute('INSERT INTO operations(id,tenant,realm,idem_key,request_hash,plan_json,payload_json,status,max_attempts,created_at) VALUES(?,?,?,?,?,?,?,?,?,?)',(plan['operation_id'],tenant,realm,plan['idempotency_key'],h,json.dumps(plan,sort_keys=True),json.dumps(request_payload,sort_keys=True),'QUEUED',max_attempts,now))
      self.db.execute('INSERT INTO budget_reservations(operation_id,tenant,realm,skill_id,reserved_micro,state) VALUES(?,?,?,?,?,?)',(plan['operation_id'],tenant,realm,skill,micro,'RESERVED'))
      self.db.execute('COMMIT');return plan['operation_id'],True
     except BaseException:self.db.execute('ROLLBACK');raise

class SignedUnifiedWorker(UnifiedWorker):
    def claim(self,worker,ttl=30,now=None):
     if not isinstance(worker,str) or not worker or not isinstance(ttl,int) or ttl<1:raise ValueError('invalid claim')
     now=int(time.time()) if now is None else now
     db=self.store.db
     db.execute('BEGIN IMMEDIATE')
     try:
      # Reconcile final expired attempts before claiming new work.
      db.execute("UPDATE operations SET status='FAILED',worker=NULL,lease_until=NULL,error='lease expired after max attempts' WHERE status='RUNNING' AND lease_until<=? AND attempts>=max_attempts",(now,))
      rows=db.execute("SELECT id,plan_json FROM operations WHERE ((status='QUEUED' AND available_at<=?) OR (status='RUNNING' AND lease_until<=?)) AND attempts<max_attempts ORDER BY created_at,id",(now,now)).fetchall()
      for op,plan_json in rows:
       plan=json.loads(plan_json)
       active=db.execute('''SELECT a.version,p.manifest_sha256 FROM unified_activations a JOIN unified_packages p ON p.skill_id=a.skill_id AND p.version=a.version WHERE a.realm=? AND a.tenant=? AND a.skill_id=?''',(plan['realm'],plan['tenant_id'],plan['skill_id'])).fetchone()
       reservation=db.execute('SELECT tenant,realm,skill_id,reserved_micro,state FROM budget_reservations WHERE operation_id=?',(op,)).fetchone()
       expected=(plan['tenant_id'],plan['realm'],plan['skill_id'],0,'RESERVED')
       valid=self.store._trusted_tx(plan['skill_id'],plan['version']) and active==(plan['version'],plan['manifest_sha256']) and reservation==expected
       if not valid:
        db.execute("UPDATE operations SET status='FAILED',worker=NULL,lease_until=NULL,error='activation or reservation invalid' WHERE id=?",(op,))
        if reservation and reservation[4]=='RESERVED':self.store._settle_in_transaction(op,None)
        continue
       epoch=db.execute('SELECT epoch FROM operations WHERE id=?',(op,)).fetchone()[0]+1
       db.execute("UPDATE operations SET status='RUNNING',epoch=?,worker=?,lease_until=?,attempts=attempts+1 WHERE id=?",(epoch,worker,now+ttl,op))
       db.execute('COMMIT')
       return op,epoch
      db.execute('COMMIT');return None
     except BaseException:
      db.execute('ROLLBACK');raise

    def work_once(self,worker,ttl=30,now=None):
        return super().work_once(worker,ttl=ttl,now=now)
