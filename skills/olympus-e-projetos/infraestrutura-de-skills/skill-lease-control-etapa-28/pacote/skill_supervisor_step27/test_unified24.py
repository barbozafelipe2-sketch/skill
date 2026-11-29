import tempfile, unittest, uuid, threading
from pathlib import Path
from unified_store import UnifiedStore,ActivationMismatch
from budget import BudgetExceeded
from durable_store import Conflict
SHA='a'*64
class UnifiedTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.path=str(Path(self.tmp.name)/'data.db');self.s=UnifiedStore(self.path)
  self.s.install('skill','1',SHA);self.s.activate('commercial','t','skill','1');self.s.configure_budget('t','commercial','skill',2000000)
 def tearDown(self):self.s.close();self.tmp.cleanup()
 def plan(self,key='k',cost='1',version='1',tenant='t'):
  return dict(operation_id=str(uuid.uuid4()),tenant_id=tenant,realm='commercial',idempotency_key=key,skill_id='skill',version=version,manifest_sha256=SHA,estimated_cost_usd=cost)
 def test_atomic_admission(self):
  op,new=self.s.enqueue(self.plan(),{'x':1});self.assertTrue(new)
  self.assertEqual(self.s.get(op)['status'],'QUEUED')
  self.assertEqual(self.s.db.execute('SELECT reserved_micro FROM budgets').fetchone()[0],1000000)
 def test_idempotent_replay(self):
  a=self.s.enqueue(self.plan(),{'x':1});b=self.s.enqueue(self.plan(),{'x':1});self.assertEqual(a[0],b[0]);self.assertFalse(b[1])
 def test_idempotent_conflict(self):
  self.s.enqueue(self.plan(),{'x':1})
  with self.assertRaises(Conflict):self.s.enqueue(self.plan(),{'x':2})
 def test_activation_rejected_without_reservation(self):
  with self.assertRaises(ActivationMismatch):self.s.enqueue(self.plan(version='2'),{})
  self.assertEqual(self.s.db.execute('SELECT count(*) FROM budget_reservations').fetchone()[0],0)
 def test_budget_rejected_without_queue(self):
  with self.assertRaises(BudgetExceeded):self.s.enqueue(self.plan(cost='3'),{})
  self.assertEqual(self.s.db.execute('SELECT count(*) FROM operations').fetchone()[0],0)
 def test_tenant_isolation(self):
  with self.assertRaises(ActivationMismatch):self.s.enqueue(self.plan(tenant='other'),{})
 def test_version_switch(self):
  self.s.install('skill','2',SHA);self.s.activate('commercial','t','skill','2')
  with self.assertRaises(ActivationMismatch):self.s.enqueue(self.plan(),{})
 def test_persistence(self):
  op,_=self.s.enqueue(self.plan(),{});self.s.close();self.s=UnifiedStore(self.path);self.assertIsNotNone(self.s.get(op))
 def test_concurrent_budget(self):
  results=[];lock=threading.Lock()
  def run(i):
   s=UnifiedStore(self.path)
   try:r=s.enqueue(self.plan(key=str(i),cost='1.5'),{});out='ok'
   except BudgetExceeded:out='budget'
   finally:s.close()
   with lock:results.append(out)
  ts=[threading.Thread(target=run,args=(i,)) for i in range(4)]
  for t in ts:t.start()
  for t in ts:t.join()
  self.assertEqual(results.count('ok'),1);self.assertEqual(results.count('budget'),3)
 def test_bad_digest_immutable(self):
  with self.assertRaises(ValueError):self.s.install('skill','1','b'*64)
 def test_rollback_no_partial_reservation(self):
  plan=self.plan();self.s.enqueue(plan,{})
  with self.assertRaises(Conflict):self.s.enqueue(plan,{'other':1})
  self.assertEqual(self.s.db.execute('SELECT reserved_micro FROM budgets').fetchone()[0],1000000)
if __name__=='__main__':unittest.main()
