"""Transactional per-tenant/skill budget reservations for trusted local SQLite pipeline.
Amounts are integer micro-USD. Does not measure provider charges automatically.
"""
import json
from durable_store import Store, Conflict, canonical_hash, NotClaimed

class BudgetExceeded(Exception): pass
class InvalidAmount(Exception): pass

DDL = """
CREATE TABLE IF NOT EXISTS budgets (
 tenant TEXT NOT NULL, realm TEXT NOT NULL, skill_id TEXT NOT NULL,
 limit_micro INTEGER NOT NULL CHECK(limit_micro>=0),
 reserved_micro INTEGER NOT NULL DEFAULT 0 CHECK(reserved_micro>=0),
 spent_micro INTEGER NOT NULL DEFAULT 0 CHECK(spent_micro>=0),
 PRIMARY KEY(tenant,realm,skill_id)
);
CREATE TABLE IF NOT EXISTS budget_reservations (
 operation_id TEXT PRIMARY KEY REFERENCES operations(id),
 tenant TEXT NOT NULL, realm TEXT NOT NULL, skill_id TEXT NOT NULL,
 reserved_micro INTEGER NOT NULL CHECK(reserved_micro>=0),
 charged_micro INTEGER, state TEXT NOT NULL CHECK(state IN ('RESERVED','SETTLED','RELEASED'))
);
"""

class BudgetStore(Store):
 def __init__(self,path):
  super().__init__(path)
  self.db.executescript(DDL)
 def configure_budget(self,tenant,realm,skill_id,limit_micro):
  if not isinstance(limit_micro,int) or isinstance(limit_micro,bool) or limit_micro<0:raise InvalidAmount('invalid budget')
  self.db.execute('BEGIN IMMEDIATE')
  try:
   row=self.db.execute('SELECT reserved_micro,spent_micro FROM budgets WHERE tenant=? AND realm=? AND skill_id=?',(tenant,realm,skill_id)).fetchone()
   if row and sum(row)>limit_micro:raise BudgetExceeded('limit below existing commitments')
   self.db.execute('INSERT INTO budgets(tenant,realm,skill_id,limit_micro) VALUES(?,?,?,?) ON CONFLICT(tenant,realm,skill_id) DO UPDATE SET limit_micro=excluded.limit_micro',(tenant,realm,skill_id,limit_micro))
   self.db.execute('COMMIT')
  except BaseException:self.db.execute('ROLLBACK');raise
 def enqueue(self,plan,request_payload,max_attempts=3,now=None):
  # The admission gateway supplies a server-trusted estimated_cost_usd in the execution plan.
  # Fail closed if no budget is configured or the amount is missing.
  import time
  if not isinstance(plan,dict) or not all(plan.get(k) for k in ('operation_id','tenant_id','realm','idempotency_key','skill_id','version')):raise ValueError('invalid plan')
  if not isinstance(max_attempts,int) or not 1<=max_attempts<=20:raise ValueError('max_attempts')
  estimate=plan.get('estimated_cost_usd')
  if estimate is None:raise InvalidAmount('missing estimated cost')
  from decimal import Decimal,InvalidOperation
  try:
   amount=Decimal(str(estimate))*1000000
   if not amount.is_finite() or amount<0 or amount!=amount.to_integral_value():raise InvalidAmount('invalid estimate precision')
   micro=int(amount)
  except (InvalidOperation,ValueError,TypeError) as e:raise InvalidAmount('invalid estimate') from e
  now=int(time.time()) if now is None else now
  tenant,realm,skill=plan['tenant_id'],plan['realm'],plan['skill_id']
  h=canonical_hash({'plan':{k:v for k,v in plan.items() if k!='operation_id'},'payload':request_payload})
  self.db.execute('BEGIN IMMEDIATE')
  try:
   old=self.db.execute('SELECT id,request_hash FROM operations WHERE tenant=? AND realm=? AND idem_key=?',(tenant,realm,plan['idempotency_key'])).fetchone()
   if old:
    if old[1]!=h:raise Conflict('idempotency key reused with different request')
    self.db.execute('COMMIT');return old[0],False
   updated=self.db.execute('UPDATE budgets SET reserved_micro=reserved_micro+? WHERE tenant=? AND realm=? AND skill_id=? AND reserved_micro+spent_micro+?<=limit_micro',(micro,tenant,realm,skill,micro))
   if updated.rowcount!=1:raise BudgetExceeded('budget unavailable or exhausted')
   self.db.execute('INSERT INTO operations(id,tenant,realm,idem_key,request_hash,plan_json,payload_json,status,max_attempts,created_at) VALUES(?,?,?,?,?,?,?,?,?,?)',(plan['operation_id'],tenant,realm,plan['idempotency_key'],h,json.dumps(plan,sort_keys=True),json.dumps(request_payload,sort_keys=True),'QUEUED',max_attempts,now))
   self.db.execute('INSERT INTO budget_reservations(operation_id,tenant,realm,skill_id,reserved_micro,state) VALUES(?,?,?,?,?,?)',(plan['operation_id'],tenant,realm,skill,micro,'RESERVED'))
   self.db.execute('COMMIT');return plan['operation_id'],True
  except BaseException:self.db.execute('ROLLBACK');raise
 def _settle_in_transaction(self,op,actual_micro):
  row=self.db.execute('SELECT tenant,realm,skill_id,reserved_micro,state,charged_micro FROM budget_reservations WHERE operation_id=?',(op,)).fetchone()
  if not row or row[4]!='RESERVED':raise ValueError('missing or already settled reservation')
  tenant,realm,skill,reserved,_,_=row
  if actual_micro is not None and (not isinstance(actual_micro,int) or isinstance(actual_micro,bool) or actual_micro<0 or actual_micro>reserved):raise InvalidAmount('actual exceeds reserved; manual reconciliation required')
  self.db.execute('UPDATE budgets SET reserved_micro=reserved_micro-?,spent_micro=spent_micro+? WHERE tenant=? AND realm=? AND skill_id=?',(reserved,actual_micro or 0,tenant,realm,skill))
  self.db.execute('UPDATE budget_reservations SET state=?,charged_micro=? WHERE operation_id=?',('RELEASED' if actual_micro is None else 'SETTLED',actual_micro,op))
 def finalize(self,op,worker,epoch,result,now=None,actual_micro=0):
  self.db.execute('BEGIN IMMEDIATE')
  try:
   super().finalize(op,worker,epoch,result,now=now)
   self._settle_in_transaction(op,actual_micro)
   self.db.execute('COMMIT')
  except BaseException:self.db.execute('ROLLBACK');raise
 def fail(self,op,worker,epoch,error,backoff=5,now=None):
  self.db.execute('BEGIN IMMEDIATE')
  try:
   super().fail(op,worker,epoch,error,backoff=backoff,now=now)
   status=self.db.execute('SELECT status FROM operations WHERE id=?',(op,)).fetchone()[0]
   if status=='FAILED':self._settle_in_transaction(op,None)
   self.db.execute('COMMIT')
  except BaseException:self.db.execute('ROLLBACK');raise
 def reconcile_terminal(self):
  """Release orphan reservations for terminal failures including expired final lease."""
  self.db.execute('BEGIN IMMEDIATE')
  try:
   rows=self.db.execute("SELECT r.operation_id FROM budget_reservations r JOIN operations o ON o.id=r.operation_id WHERE r.state='RESERVED' AND o.status IN ('FAILED','CANCELLED')").fetchall()
   for (op,) in rows:self._settle_in_transaction(op,None)
   self.db.execute('COMMIT');return len(rows)
  except BaseException:self.db.execute('ROLLBACK');raise
 def budget_status(self,tenant,realm,skill_id):
  row=self.db.execute('SELECT limit_micro,reserved_micro,spent_micro FROM budgets WHERE tenant=? AND realm=? AND skill_id=?',(tenant,realm,skill_id)).fetchone()
  return dict(zip(('limit_micro','reserved_micro','spent_micro'),row)) if row else None
