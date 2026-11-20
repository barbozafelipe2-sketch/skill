import os,tempfile,unittest
from recovery import RecoveryManager
from unified_store import UnifiedStore,ActivationMismatch
from durable_store import NotClaimed

class RecoveryTests(unittest.TestCase):
 def setUp(self):
  f=tempfile.NamedTemporaryFile(delete=False);self.path=f.name;f.close()
  self.s=UnifiedStore(self.path);self.s.install('s','1','a'*64);self.s.install('s','2','b'*64)
  self.s.activate('commercial','t','s','1');self.s.configure_budget('t','commercial','s',100)
  self.r=RecoveryManager(self.s)
 def tearDown(self):self.s.close();os.unlink(self.path)
 def enqueue(self,idx,max_attempts=2):
  plan=dict(operation_id=f'op{idx}',tenant_id='t',realm='commercial',idempotency_key=f'key{idx}',skill_id='s',version='1',manifest_sha256='a'*64,estimated_cost_usd='0.000010')
  self.s.enqueue(plan,{'x':idx},max_attempts=max_attempts,now=1)
  return f'op{idx}'
 def test_expired_requeues_and_unlocks(self):
  op=self.enqueue(1);claim=self.s.claim('w',ttl=5,now=10)
  self.assertEqual(claim,(op,1));self.assertEqual(self.r.sweep(now=15)['expired_requeued'],1)
  self.s.activate('commercial','t','s','2')
  self.assertEqual(self.s.get(op)['status'],'QUEUED')
 def test_final_failure_releases_reservation(self):
  op=self.enqueue(1,max_attempts=1);self.s.claim('w',ttl=5,now=10)
  self.assertEqual(self.r.sweep(now=15)['expired_failed'],1)
  self.assertEqual(self.s.budget_status('t','commercial','s')['reserved_micro'],0)
  self.assertEqual(self.s.db.execute('SELECT state FROM budget_reservations WHERE operation_id=?',(op,)).fetchone()[0],'RELEASED')
 def test_stale_worker_rejected(self):
  op=self.enqueue(1);self.s.claim('old',ttl=5,now=10);self.r.sweep(now=15)
  self.s.claim('new',ttl=5,now=16)
  with self.assertRaises(NotClaimed):self.s.finalize(op,'old',1,{},now=17)
 def test_idempotent_sweep(self):
  self.enqueue(1,max_attempts=1);self.s.claim('w',ttl=5,now=10)
  self.r.sweep(now=15)
  self.assertEqual(self.r.sweep(now=16),{'expired_requeued':0,'expired_failed':0,'terminal_reservations_released':0})
 def test_live_lease_not_touched(self):
  self.enqueue(1);self.s.claim('w',ttl=10,now=10)
  self.assertEqual(self.r.sweep(now=19)['expired_requeued'],0)
  with self.assertRaises(ActivationMismatch):self.s.activate('commercial','t','s','2')
 def test_terminal_orphan_release(self):
  op=self.enqueue(1)
  self.s.db.execute("UPDATE operations SET status='FAILED' WHERE id=?",(op,))
  self.assertEqual(self.r.sweep(now=10)['terminal_reservations_released'],1)
  self.assertEqual(self.s.budget_status('t','commercial','s')['reserved_micro'],0)
 def test_reopen_persistence(self):
  self.enqueue(1,max_attempts=1);self.s.claim('w',ttl=5,now=10)
  self.s.close();self.s=UnifiedStore(self.path);self.r=RecoveryManager(self.s)
  self.assertEqual(self.r.sweep(now=15)['expired_failed'],1)
 def test_batch(self):
  for i in range(3):self.enqueue(i,max_attempts=1)
  for i in range(3):self.s.claim('w',ttl=5,now=10)
  self.assertEqual(self.r.sweep(now=15,batch_size=1)['expired_failed'],1)
  self.assertEqual(self.r.sweep(now=15,batch_size=10)['expired_failed'],2)
 def test_invalid_batch(self):
  with self.assertRaises(ValueError):self.r.sweep(batch_size=0)
 def test_failure_rolls_back(self):
  op=self.enqueue(1,max_attempts=1);self.s.claim('w',ttl=5,now=10)
  self.s.db.execute("DELETE FROM budget_reservations WHERE operation_id=?",(op,))
  with self.assertRaises(ValueError):self.r.sweep(now=15)
  self.assertEqual(self.s.get(op)['status'],'RUNNING')
if __name__=='__main__':unittest.main()
