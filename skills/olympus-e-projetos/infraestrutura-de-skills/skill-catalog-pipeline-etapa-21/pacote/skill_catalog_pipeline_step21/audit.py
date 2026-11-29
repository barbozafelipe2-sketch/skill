"""SQLite transactional audit via triggers. Local diagnostics, not tamper-proof audit."""
import json, sqlite3, time

DDL = """
CREATE TABLE IF NOT EXISTS operation_events (
 seq INTEGER PRIMARY KEY AUTOINCREMENT,
 operation_id TEXT NOT NULL,
 event_type TEXT NOT NULL,
 from_status TEXT,
 to_status TEXT,
 epoch INTEGER NOT NULL,
 attempts INTEGER NOT NULL,
 worker TEXT,
 error_code TEXT,
 occurred_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS ix_event_operation ON operation_events(operation_id,seq);
CREATE TRIGGER IF NOT EXISTS audit_operation_insert AFTER INSERT ON operations
BEGIN
 INSERT INTO operation_events(operation_id,event_type,to_status,epoch,attempts,worker,error_code)
 VALUES(NEW.id,'CREATED',NEW.status,NEW.epoch,NEW.attempts,NEW.worker,NEW.error);
END;
CREATE TRIGGER IF NOT EXISTS audit_operation_update AFTER UPDATE ON operations
WHEN OLD.status IS NOT NEW.status OR OLD.epoch IS NOT NEW.epoch OR OLD.attempts IS NOT NEW.attempts OR OLD.error IS NOT NEW.error
BEGIN
 INSERT INTO operation_events(operation_id,event_type,from_status,to_status,epoch,attempts,worker,error_code)
 VALUES(NEW.id,CASE WHEN NEW.status='RUNNING' AND OLD.status!='RUNNING' THEN 'CLAIMED'
 WHEN NEW.status='SUCCEEDED' THEN 'SUCCEEDED' WHEN NEW.status='FAILED' THEN 'FAILED'
 WHEN NEW.status='QUEUED' AND OLD.status='RUNNING' THEN 'RETRY_QUEUED'
 ELSE 'STATE_CHANGED' END,OLD.status,NEW.status,NEW.epoch,NEW.attempts,NEW.worker,NEW.error);
END;
"""

class Audit:
 def __init__(self, store):
  self.store=store
  self.store.db.executescript(DDL)
 def events(self, operation_id, *, tenant, realm, limit=100):
  if not isinstance(limit,int) or not 1<=limit<=500: raise ValueError('limit must be 1..500')
  owned=self.store.db.execute('SELECT 1 FROM operations WHERE id=? AND tenant=? AND realm=?',(operation_id,tenant,realm)).fetchone()
  if not owned:return []
  rows=self.store.db.execute('SELECT seq,event_type,from_status,to_status,epoch,attempts,worker,error_code,occurred_at FROM operation_events WHERE operation_id=? ORDER BY seq LIMIT ?', (operation_id,limit)).fetchall()
  keys=('seq','event_type','from_status','to_status','epoch','attempts','worker','error_code','occurred_at')
  return [dict(zip(keys,r)) for r in rows]
 def metrics(self, *, tenant, realm):
  rows=self.store.db.execute('SELECT status,COUNT(*),SUM(attempts) FROM operations WHERE tenant=? AND realm=? GROUP BY status',(tenant,realm)).fetchall()
  return {'status_counts':{status:count for status,count,_ in rows},'total_attempts':sum(attempts or 0 for _,_,attempts in rows)}
 def check_consistency(self, *, tenant, realm):
  """Detect missing audit history (e.g. trigger installed after old operations)."""
  return [r[0] for r in self.store.db.execute('SELECT o.id FROM operations o LEFT JOIN operation_events e ON e.operation_id=o.id WHERE o.tenant=? AND o.realm=? GROUP BY o.id HAVING COUNT(e.seq)=0',(tenant,realm)).fetchall()]
