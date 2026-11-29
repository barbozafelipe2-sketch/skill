"""Transactional crash recovery for trusted, zero-side-effect SQLite skill operations."""
import time

class RecoveryError(Exception): pass

class RecoveryManager:
    def __init__(self, store): self.store=store

    def sweep(self, *, now=None, batch_size=100):
        if not isinstance(batch_size,int) or isinstance(batch_size,bool) or not 1<=batch_size<=10000:
            raise ValueError('invalid batch_size')
        now=int(time.time()) if now is None else now
        db=self.store.db
        db.execute('BEGIN IMMEDIATE')
        try:
            # Terminal failures may have been created by older worker versions.
            terminal=db.execute("""SELECT r.operation_id FROM budget_reservations r JOIN operations o ON o.id=r.operation_id
                WHERE r.state='RESERVED' AND o.status IN ('FAILED','CANCELLED') ORDER BY r.operation_id LIMIT ?""",(batch_size,)).fetchall()
            for (op,) in terminal: self.store._settle_in_transaction(op,None)
            expired=db.execute("""SELECT id,attempts,max_attempts FROM operations
                WHERE status='RUNNING' AND lease_until<=? ORDER BY lease_until,id LIMIT ?""",(now,batch_size)).fetchall()
            retried=failed=0
            for op,attempts,maximum in expired:
                if attempts>=maximum:
                    db.execute("""UPDATE operations SET status='FAILED',worker=NULL,lease_until=NULL,
                        error='lease expired after max attempts' WHERE id=? AND status='RUNNING' AND lease_until<=?""",(op,now))
                    self.store._settle_in_transaction(op,None)
                    failed+=1
                else:
                    db.execute("""UPDATE operations SET status='QUEUED',worker=NULL,lease_until=NULL,
                        available_at=?,error='lease expired; retry queued' WHERE id=? AND status='RUNNING' AND lease_until<=?""",(now,op,now))
                    retried+=1
            db.execute('COMMIT')
            return {'expired_requeued':retried,'expired_failed':failed,'terminal_reservations_released':len(terminal)}
        except BaseException:
            db.execute('ROLLBACK')
            raise
