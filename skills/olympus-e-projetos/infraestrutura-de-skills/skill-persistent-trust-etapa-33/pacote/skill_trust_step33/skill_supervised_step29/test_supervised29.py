import unittest,tempfile,pathlib,uuid,threading,time
from lease_control import LeaseStore
from supervised_worker import SupervisedWorker
from durable_store import canonical_hash
from isolated_runner import Limits

class SupervisedTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.path=str(pathlib.Path(self.tmp.name)/'db.sqlite');self.s=LeaseStore(self.path)
  self.manifest={'skill_id':'olympus.unit-economics','version':'1.0.0','execution':{'side_effects':False,'mode':'local'},'input_schema':{'type':'object'},'output_schema':{'type':'object'}}
  self.sha=canonical_hash(self.manifest)
  self.s.install('olympus.unit-economics','1.0.0',self.sha);self.s.activate('commercial','t1','olympus.unit-economics','1.0.0');self.s.configure_budget('t1','commercial','olympus.unit-economics',0)
 def tearDown(self):self.s.close();self.tmp.cleanup()
 def enqueue(self):
  plan={'operation_id':str(uuid.uuid4()),'tenant_id':'t1','realm':'commercial','skill_id':'olympus.unit-economics','version':'1.0.0','manifest_sha256':self.sha,'estimated_cost_usd':'0','idempotency_key':str(uuid.uuid4())}
  return self.s.enqueue(plan,{'revenue':100,'variable_cost':30})[0]
 def worker(self,module='skill_unit_economics',wall=3):
  return SupervisedWorker(self.s,{('olympus.unit-economics','1.0.0'):(self.manifest,module)},limits=Limits(wall_seconds=wall),heartbeat_interval=.1,lease_ttl=2)
 def test_success(self):
  op=self.enqueue();r=self.worker().work_once('w');self.assertEqual(r[0],op);self.assertEqual(self.s.get(op)['status'],'SUCCEEDED')
 def test_cancel_queued(self):
  op=self.enqueue();self.assertEqual(self.s.request_cancel(op,'commercial','t1'),'CANCELLED');self.assertIsNone(self.worker().work_once('w'))
 def test_timeout(self):
  op=self.enqueue();self.worker('skill_slow',wall=.2).work_once('w');self.assertNotEqual(self.s.get(op)['status'],'SUCCEEDED')
 def test_cancel_running(self):
  op=self.enqueue();w=self.worker('skill_slow',wall=3)
  def run():
   other=LeaseStore(self.path)
   try:SupervisedWorker(other,{('olympus.unit-economics','1.0.0'):(self.manifest,'skill_slow')},limits=Limits(wall_seconds=3),heartbeat_interval=.1,lease_ttl=2).work_once('w')
   finally:other.close()
  t=threading.Thread(target=run);t.start()
  deadline=time.monotonic()+2
  while self.s.get(op)['status']!='RUNNING' and time.monotonic()<deadline:time.sleep(.01)
  self.assertEqual(self.s.request_cancel(op,'commercial','t1'),'REQUESTED');t.join(4)
  self.assertFalse(t.is_alive());self.assertEqual(self.s.get(op)['status'],'CANCELLED')
if __name__=='__main__':unittest.main()
