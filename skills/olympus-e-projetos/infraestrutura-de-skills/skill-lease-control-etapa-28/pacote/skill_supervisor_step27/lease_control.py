"""Step 28: transactional heartbeat and cooperative cancellation for trusted local skills."""
import sqlite3, time, threading
from unified_store import UnifiedStore
from durable_store import NotClaimed

class LeaseStore(UnifiedStore):
    def __init__(self,path):
        super().__init__(path)
        cols={r[1] for r in self.db.execute('PRAGMA table_info(operations)')}
        if 'cancel_requested' not in cols:
            self.db.execute('ALTER TABLE operations ADD COLUMN cancel_requested INTEGER NOT NULL DEFAULT 0')

    def renew(self,op,worker,epoch,ttl=30,now=None):
        if not isinstance(ttl,int) or isinstance(ttl,bool) or ttl<1:raise ValueError('ttl')
        now=int(time.time()) if now is None else now
        self.db.execute('BEGIN IMMEDIATE')
        try:
            c=self.db.execute('''UPDATE operations SET lease_until=? WHERE id=? AND status='RUNNING'
               AND worker=? AND epoch=? AND lease_until>? AND cancel_requested=0''',(now+ttl,op,worker,epoch,now))
            self.db.execute('COMMIT');return c.rowcount==1
        except BaseException:self.db.execute('ROLLBACK');raise

    def request_cancel(self,op,realm,tenant):
        self.db.execute('BEGIN IMMEDIATE')
        try:
            row=self.db.execute('SELECT status FROM operations WHERE id=? AND realm=? AND tenant=?',(op,realm,tenant)).fetchone()
            if not row: outcome='NOT_FOUND'
            elif row[0]=='QUEUED':
                self.db.execute("UPDATE operations SET status='CANCELLED',cancel_requested=1 WHERE id=?",(op,))
                self._settle_in_transaction(op,None)
                outcome='CANCELLED'
            elif row[0]=='RUNNING':
                self.db.execute('UPDATE operations SET cancel_requested=1 WHERE id=?',(op,))
                outcome='REQUESTED'
            else: outcome='ALREADY_TERMINAL'
            self.db.execute('COMMIT');return outcome
        except BaseException:self.db.execute('ROLLBACK');raise

    def finalize(self,op,worker,epoch,result,now=None):
        import json
        now=int(time.time()) if now is None else now
        self.db.execute('BEGIN IMMEDIATE')
        try:
            c=self.db.execute('''UPDATE operations SET status='SUCCEEDED',result_json=?,worker=NULL,lease_until=NULL
               WHERE id=? AND status='RUNNING' AND worker=? AND epoch=? AND lease_until>? AND cancel_requested=0''',
               (json.dumps(result,sort_keys=True),op,worker,epoch,now))
            if c.rowcount!=1:raise NotClaimed('stale, cancelled or expired lease')
            self._settle_in_transaction(op,0)
            self.db.execute('COMMIT')
        except BaseException:self.db.execute('ROLLBACK');raise

    def settle_cancelled(self,op,worker,epoch):
        self.db.execute('BEGIN IMMEDIATE')
        try:
            c=self.db.execute('''UPDATE operations SET status='CANCELLED',worker=NULL,lease_until=NULL
                WHERE id=? AND status='RUNNING' AND worker=? AND epoch=? AND cancel_requested=1''',(op,worker,epoch))
            if c.rowcount!=1:raise NotClaimed('not cancelable by this worker')
            self._settle_in_transaction(op,None)
            self.db.execute('COMMIT')
        except BaseException:self.db.execute('ROLLBACK');raise

    def reconcile_cancellations(self,now=None):
        now=int(time.time()) if now is None else now
        self.db.execute('BEGIN IMMEDIATE')
        try:
            rows=self.db.execute("SELECT id FROM operations WHERE status='RUNNING' AND cancel_requested=1 AND lease_until<=?",(now,)).fetchall()
            for (op,) in rows:
                self.db.execute("UPDATE operations SET status='CANCELLED',worker=NULL,lease_until=NULL WHERE id=?",(op,))
                self._settle_in_transaction(op,None)
            self.db.execute('COMMIT');return len(rows)
        except BaseException:self.db.execute('ROLLBACK');raise

class Heartbeat:
    """Separate SQLite connection: do not share worker connection across threads."""
    def __init__(self,db_path,op,worker,epoch,*,ttl=30,interval=5):
        if interval<=0 or ttl<=interval:raise ValueError('interval must be below ttl')
        self.path,self.op,self.worker,self.epoch=db_path,op,worker,epoch
        self.ttl,self.interval=ttl,interval
        self.stop_event=threading.Event();self.lost=False;self.thread=None
    def start(self):
        if self.thread is not None:raise RuntimeError('already started')
        self.thread=threading.Thread(target=self._run,daemon=True)
        self.thread.start();return self
    def _run(self):
        db=LeaseStore(self.path)
        try:
            while not self.stop_event.wait(self.interval):
                try:
                    if not db.renew(self.op,self.worker,self.epoch,self.ttl):
                        self.lost=True;break
                except sqlite3.Error:
                    self.lost=True;break
        finally:db.close()
    def stop(self):
        self.stop_event.set()
        if self.thread:self.thread.join(timeout=max(2,self.interval+1))
        return not self.lost
