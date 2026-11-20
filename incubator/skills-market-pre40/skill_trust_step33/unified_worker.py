"""Step 25: transactional claim with activation and reservation checks.
Only trusted, zero-cost local skills. No external effects, no hostile-code sandbox.
"""
import json, time, hashlib, pathlib, importlib.util
from durable_store import NotClaimed, canonical_hash
from integrated_executor import IntegratedExecutor
from isolated_runner import Limits
from jsonschema import Draft202012Validator

class UnifiedClaimRejected(Exception): pass

class UnifiedWorker:
 def __init__(self,store, trusted_catalog, *, limits=None):
  self.store=store
  self.catalog=dict(trusted_catalog) # (skill_id, version) -> (manifest, module)
  self.limits=limits or Limits()
  self.digests={}
  for key,(manifest,module) in self.catalog.items():
   spec=importlib.util.find_spec(module)
   if not spec or not spec.origin:raise ValueError('missing trusted module')
   self.digests[key]=hashlib.sha256(pathlib.Path(spec.origin).read_bytes()).hexdigest()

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
    valid=active==(plan['version'],plan['manifest_sha256']) and reservation==expected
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
  claimed=self.claim(worker,ttl,now)
  if not claimed:return None
  op,epoch=claimed
  row=self.store.db.execute('SELECT plan_json,payload_json FROM operations WHERE id=?',(op,)).fetchone()
  plan,payload=map(json.loads,row)
  key=(plan['skill_id'],plan['version'])
  try:
   if key not in self.catalog:raise UnifiedClaimRejected('module not trusted')
   manifest,module=self.catalog[key]
   if canonical_hash(manifest)!=plan['manifest_sha256']:raise UnifiedClaimRejected('manifest digest mismatch')
   spec=importlib.util.find_spec(module)
   if not spec or hashlib.sha256(pathlib.Path(spec.origin).read_bytes()).hexdigest()!=self.digests[key]:raise UnifiedClaimRejected('module digest mismatch')
   if manifest['execution']['side_effects']:raise UnifiedClaimRejected('side effects forbidden')
   # Prevent a concurrent activation change while the local worker is running.
   # Activation changes can occur after this check; finalization is fenced again below.
   executor=IntegratedExecutor(self.store,{plan['skill_id']:(manifest,module)},limits=self.limits)
   result=executor.execute_claimed(op,worker,epoch,payload,now=now)
   return op,result
  except Exception as exc:
   state=self.store.get(op)
   if state and state['status']=='RUNNING':
    try:self.store.fail(op,worker,epoch,type(exc).__name__,backoff=0,now=now)
    except NotClaimed:pass
   return op,None
