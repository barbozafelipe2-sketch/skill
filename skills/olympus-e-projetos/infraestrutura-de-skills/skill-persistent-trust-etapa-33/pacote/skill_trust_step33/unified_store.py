"""Step 24: single SQLite transaction for catalog activation, budget reservation, and queue admission.
Trusted local prototype. Existing catalog/worker are NOT automatically migrated.
"""
import json, time
from decimal import Decimal, InvalidOperation
from budget import BudgetStore, BudgetExceeded, InvalidAmount
from durable_store import Conflict, canonical_hash

DDL = '''
CREATE TABLE IF NOT EXISTS unified_packages (
 skill_id TEXT NOT NULL, version TEXT NOT NULL, manifest_sha256 TEXT NOT NULL,
 PRIMARY KEY(skill_id,version));
CREATE TABLE IF NOT EXISTS unified_activations (
 realm TEXT NOT NULL, tenant TEXT NOT NULL, skill_id TEXT NOT NULL,
 version TEXT NOT NULL, generation INTEGER NOT NULL DEFAULT 1,
 PRIMARY KEY(realm,tenant,skill_id),
 FOREIGN KEY(skill_id,version) REFERENCES unified_packages(skill_id,version));
'''

class ActivationMismatch(Exception): pass

class UnifiedStore(BudgetStore):
 def __init__(self,path):
  super().__init__(path)
  self.db.execute('PRAGMA foreign_keys=ON')
  self.db.executescript(DDL)
 def install(self,skill_id,version,manifest_sha256):
  if not all(isinstance(x,str) and x for x in (skill_id,version,manifest_sha256)) or len(manifest_sha256)!=64 or any(c not in '0123456789abcdef' for c in manifest_sha256):raise ValueError('invalid package')
  self.db.execute('BEGIN IMMEDIATE')
  try:
   old=self.db.execute('SELECT manifest_sha256 FROM unified_packages WHERE skill_id=? AND version=?',(skill_id,version)).fetchone()
   if old and old[0]!=manifest_sha256:raise ValueError('immutable package conflict')
   if not old:self.db.execute('INSERT INTO unified_packages VALUES(?,?,?)',(skill_id,version,manifest_sha256))
   self.db.execute('COMMIT')
  except BaseException:self.db.execute('ROLLBACK');raise
 def activate(self,realm,tenant,skill_id,version):
  if realm not in ('personal','commercial') or not tenant:raise ValueError('invalid scope')
  self.db.execute('BEGIN IMMEDIATE')
  try:
   if not self.db.execute('SELECT 1 FROM unified_packages WHERE skill_id=? AND version=?',(skill_id,version)).fetchone():raise ActivationMismatch('not installed')
   self.db.execute('''INSERT INTO unified_activations(realm,tenant,skill_id,version) VALUES(?,?,?,?)
   ON CONFLICT(realm,tenant,skill_id) DO UPDATE SET version=excluded.version,generation=unified_activations.generation+1''',(realm,tenant,skill_id,version))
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

# Step 25: forbid activation changes while an operation for that skill is RUNNING.
# This is a local SQLite lock on the activation row's logical scope, not an OS sandbox.
_original_activate = UnifiedStore.activate
def _activate_guarded(self,realm,tenant,skill_id,version):
 # Recheck atomically inside the activation transaction (avoid a gap).
 self.db.execute('BEGIN IMMEDIATE')
 try:
  active=self.db.execute("SELECT 1 FROM operations WHERE tenant=? AND realm=? AND status='RUNNING' AND json_extract(plan_json,'$.skill_id')=? LIMIT 1",(tenant,realm,skill_id)).fetchone()
  if active:raise ActivationMismatch('running operation holds activation')
  if not self.db.execute('SELECT 1 FROM unified_packages WHERE skill_id=? AND version=?',(skill_id,version)).fetchone():raise ActivationMismatch('not installed')
  self.db.execute('''INSERT INTO unified_activations(realm,tenant,skill_id,version) VALUES(?,?,?,?) ON CONFLICT(realm,tenant,skill_id) DO UPDATE SET version=excluded.version,generation=unified_activations.generation+1''',(realm,tenant,skill_id,version))
  self.db.execute('COMMIT')
 except BaseException:self.db.execute('ROLLBACK');raise
UnifiedStore.activate=_activate_guarded
