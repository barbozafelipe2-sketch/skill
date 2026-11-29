import unittest,tempfile,pathlib,uuid
from unified_store import UnifiedStore,ActivationMismatch
from unified_worker import UnifiedWorker
from durable_store import canonical_hash,Conflict,NotClaimed

class WorkerTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.path=str(pathlib.Path(self.tmp.name)/'db.sqlite')
  self.s=UnifiedStore(self.path)
  self.manifest={'skill_id':'olympus.unit-economics','version':'1.0.0','execution':{'side_effects':False,'mode':'local'},'input_schema':{'type':'object'},'output_schema':{'type':'object'}}
  self.sha=canonical_hash(self.manifest)
  self.s.install('olympus.unit-economics','1.0.0',self.sha)
  self.s.activate('commercial','t1','olympus.unit-economics','1.0.0')
  self.s.configure_budget('t1','commercial','olympus.unit-economics',0)
  self.w=UnifiedWorker(self.s,{('olympus.unit-economics','1.0.0'):(self.manifest,'skill_unit_economics')})
 def tearDown(self):self.s.close();self.tmp.cleanup()
 def enqueue(self,idem='k',payload=None):
  plan={'operation_id':str(uuid.uuid4()),'tenant_id':'t1','realm':'commercial','skill_id':'olympus.unit-economics','version':'1.0.0','manifest_sha256':self.sha,'estimated_cost_usd':'0','idempotency_key':idem}
  return self.s.enqueue(plan,payload or {'revenue':100,'variable_cost':30})[0]
 def test_happy(self):
  op=self.enqueue();self.assertEqual(self.w.work_once('w',now=100)[1]['contribution'],'70');self.assertEqual(self.s.get(op)['status'],'SUCCEEDED')
 def test_activation_blocked_while_running(self):
  self.enqueue();self.w.claim('w',now=100)
  with self.assertRaises(ActivationMismatch):self.s.activate('commercial','t1','olympus.unit-economics','1.0.0')
 def test_duplicate(self):
  self.assertEqual(self.enqueue(),self.enqueue())
 def test_stale_epoch(self):
  op=self.enqueue();_,epoch=self.w.claim('a',ttl=2,now=100);_,new=self.w.claim('b',ttl=2,now=103)
  self.assertGreater(new,epoch)
  with self.assertRaises(NotClaimed):self.s.finalize(op,'a',epoch,{},now=103)
 def test_missing_reservation_fails_closed(self):
  op=self.enqueue();self.s.db.execute('DELETE FROM budget_reservations WHERE operation_id=?',(op,))
  self.assertIsNone(self.w.claim('w',now=100));self.assertEqual(self.s.get(op)['status'],'FAILED')
 def test_changed_activation_fails_closed(self):
  op=self.enqueue();self.s.install('olympus.unit-economics','2.0.0','a'*64);self.s.activate('commercial','t1','olympus.unit-economics','2.0.0')
  self.assertIsNone(self.w.claim('w',now=100));self.assertEqual(self.s.get(op)['status'],'FAILED')
 def test_reopen(self):
  op=self.enqueue();self.s.close();self.s=UnifiedStore(self.path);self.w=UnifiedWorker(self.s,{('olympus.unit-economics','1.0.0'):(self.manifest,'skill_unit_economics')});self.assertEqual(self.w.work_once('w',now=100)[0],op)
 def test_other_tenant(self):
  self.s.configure_budget('t2','commercial','olympus.unit-economics',0)
  plan={'operation_id':'o','tenant_id':'t2','realm':'commercial','skill_id':'olympus.unit-economics','version':'1.0.0','manifest_sha256':self.sha,'estimated_cost_usd':'0','idempotency_key':'x'}
  with self.assertRaises(ActivationMismatch):self.s.enqueue(plan,{'revenue':10,'variable_cost':1})
if __name__=='__main__':unittest.main()
