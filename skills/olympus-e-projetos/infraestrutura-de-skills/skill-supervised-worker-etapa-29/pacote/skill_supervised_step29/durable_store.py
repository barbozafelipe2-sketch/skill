"""SQLite durable local job store, step 11. No external side effects or distributed guarantees."""
import sqlite3, json, time, hashlib
from dataclasses import dataclass

class Conflict(Exception): pass
class NotClaimed(Exception): pass

SCHEMA = '''
CREATE TABLE IF NOT EXISTS operations (
 id TEXT PRIMARY KEY, tenant TEXT NOT NULL, realm TEXT NOT NULL,
 idem_key TEXT NOT NULL, request_hash TEXT NOT NULL,
 plan_json TEXT NOT NULL, payload_json TEXT, status TEXT NOT NULL CHECK(status IN ('QUEUED','RUNNING','SUCCEEDED','FAILED','CANCELLED')),
 epoch INTEGER NOT NULL DEFAULT 0, worker TEXT, lease_until INTEGER,
 attempts INTEGER NOT NULL DEFAULT 0, max_attempts INTEGER NOT NULL,
 available_at INTEGER NOT NULL DEFAULT 0, result_json TEXT, error TEXT,
 created_at INTEGER NOT NULL,
 UNIQUE(tenant,realm,idem_key)
);
CREATE INDEX IF NOT EXISTS ix_ready ON operations(status,available_at,lease_until);
'''

def canonical_hash(payload):
 return hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()

class Store:
 def __init__(self, path):
  self.db=sqlite3.connect(path,timeout=5,isolation_level=None)
  self.db.execute('PRAGMA busy_timeout=5000')
  self.db.execute('PRAGMA journal_mode=WAL')
  self.db.executescript(SCHEMA)
  if "payload_json" not in [r[1] for r in self.db.execute("PRAGMA table_info(operations)")]:
   self.db.execute("ALTER TABLE operations ADD COLUMN payload_json TEXT")
 def close(self): self.db.close()
 def enqueue(self, plan, request_payload, max_attempts=3, now=None):
  if not isinstance(plan,dict) or not all(plan.get(k) for k in ('operation_id','tenant_id','realm','idempotency_key','skill_id','version')): raise ValueError('invalid plan')
  if not isinstance(max_attempts,int) or not 1<=max_attempts<=20: raise ValueError('max_attempts')
  now=int(time.time()) if now is None else now
  h=canonical_hash({'plan':{k:v for k,v in plan.items() if k!='operation_id'},'payload':request_payload})
  self.db.execute('BEGIN IMMEDIATE')
  try:
   existing=self.db.execute('SELECT id,request_hash FROM operations WHERE tenant=? AND realm=? AND idem_key=?',(plan['tenant_id'],plan['realm'],plan['idempotency_key'])).fetchone()
   if existing:
    if existing[1]!=h: raise Conflict('idempotency key reused with different request')
    self.db.execute('COMMIT');return existing[0],False
   self.db.execute('INSERT INTO operations(id,tenant,realm,idem_key,request_hash,plan_json,payload_json,status,max_attempts,created_at) VALUES(?,?,?,?,?,?,?,?,?,?)',(plan['operation_id'],plan['tenant_id'],plan['realm'],plan['idempotency_key'],h,json.dumps(plan,sort_keys=True),json.dumps(request_payload,sort_keys=True),'QUEUED',max_attempts,now))
   self.db.execute('COMMIT');return plan['operation_id'],True
  except Exception:
   self.db.execute('ROLLBACK');raise
 def claim(self,worker,ttl=30,now=None):
  if not worker or ttl<1:raise ValueError('invalid worker/ttl')
  now=int(time.time()) if now is None else now
  self.db.execute('BEGIN IMMEDIATE')
  try:
   self.db.execute("UPDATE operations SET status='FAILED',worker=NULL,lease_until=NULL,error='lease expired after max attempts' WHERE status='RUNNING' AND lease_until<=? AND attempts>=max_attempts",(now,))
   row=self.db.execute("SELECT id,epoch FROM operations WHERE (status='QUEUED' AND available_at<=? OR status='RUNNING' AND lease_until<=?) AND attempts<max_attempts ORDER BY created_at,id LIMIT 1",(now,now)).fetchone()
   if not row:self.db.execute('COMMIT');return None
   op,epoch=row; epoch+=1
   self.db.execute("UPDATE operations SET status='RUNNING',epoch=?,worker=?,lease_until=?,attempts=attempts+1 WHERE id=?",(epoch,worker,now+ttl,op))
   self.db.execute('COMMIT');return op,epoch
  except Exception:self.db.execute('ROLLBACK');raise
 def heartbeat(self,op,worker,epoch,ttl=30,now=None):
  now=int(time.time()) if now is None else now
  if ttl<1:raise ValueError('ttl')
  c=self.db.execute("UPDATE operations SET lease_until=? WHERE id=? AND status='RUNNING' AND worker=? AND epoch=? AND lease_until>?",(now+ttl,op,worker,epoch,now))
  return c.rowcount==1
 def finalize(self,op,worker,epoch,result,now=None):
  now=int(time.time()) if now is None else now
  c=self.db.execute("UPDATE operations SET status='SUCCEEDED',result_json=?,worker=NULL,lease_until=NULL WHERE id=? AND status='RUNNING' AND worker=? AND epoch=? AND lease_until>?",(json.dumps(result,sort_keys=True),op,worker,epoch,now))
  if c.rowcount!=1:raise NotClaimed('stale or expired lease')
 def fail(self,op,worker,epoch,error,backoff=5,now=None):
  now=int(time.time()) if now is None else now
  if backoff<0:raise ValueError('backoff')
  c=self.db.execute("UPDATE operations SET status=CASE WHEN attempts>=max_attempts THEN 'FAILED' ELSE 'QUEUED' END, available_at=?,error=?,worker=NULL,lease_until=NULL WHERE id=? AND status='RUNNING' AND worker=? AND epoch=? AND lease_until>?",(now+backoff,str(error),op,worker,epoch,now))
  if c.rowcount!=1:raise NotClaimed('stale or expired lease')
 def get(self,op):
  row=self.db.execute('SELECT id,status,epoch,attempts,worker,result_json,error FROM operations WHERE id=?',(op,)).fetchone()
  return dict(zip(('id','status','epoch','attempts','worker','result_json','error'),row)) if row else None
