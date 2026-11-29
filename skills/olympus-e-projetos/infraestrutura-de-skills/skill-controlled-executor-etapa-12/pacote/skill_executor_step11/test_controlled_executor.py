import unittest, tempfile, os, json, copy
from durable_store import Store, NotClaimed
from controlled_executor import ControlledExecutor, ExecutionRejected, unit_economics

BASE=os.path.dirname(__file__)
MANIFEST=json.load(open(os.path.join(BASE,'skill_contract_v01','manifest.example.json')))

def plan(key='key', version='0.1.0'):
 return {'operation_id':'op-'+key,'tenant_id':'tenant1','realm':'commercial','idempotency_key':key,'skill_id':'olympus.unit-economics','version':version}

class TestControlledExecutor(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.store=Store(os.path.join(self.tmp.name,'ops.db'))
  self.engine=ControlledExecutor(self.store,{'olympus.unit-economics':(MANIFEST,unit_economics)})
 def tearDown(self):self.store.close();self.tmp.cleanup()
 def queue_claim(self,payload=None,key='key'):
  payload=payload or {'revenue':100,'variable_cost':30}
  self.store.enqueue(plan(key),payload,now=100)
  op,epoch=self.store.claim('worker',ttl=30,now=100)
  return op,epoch,payload
 def test_success(self):
  op,e,p=self.queue_claim();self.assertEqual(self.engine.execute_claimed(op,'worker',e,p,now=101),{'contribution':70});self.assertEqual(self.store.get(op)['status'],'SUCCEEDED')
 def test_payload_tamper(self):
  op,e,p=self.queue_claim()
  with self.assertRaises(ExecutionRejected):self.engine.execute_claimed(op,'worker',e,{'revenue':999,'variable_cost':30},now=101)
 def test_stale_epoch(self):
  op,e,p=self.queue_claim()
  with self.assertRaises(NotClaimed):self.engine.execute_claimed(op,'worker',e+1,p,now=101)
 def test_expired(self):
  op,e,p=self.queue_claim()
  with self.assertRaises(NotClaimed):self.engine.execute_claimed(op,'worker',e,p,now=130)
 def test_wrong_version(self):
  op,e,p=self.queue_claim();self.engine.catalog['olympus.unit-economics']=(dict(MANIFEST,version='9.0.0'),unit_economics)
  with self.assertRaises(ExecutionRejected):self.engine.execute_claimed(op,'worker',e,p,now=101)
 def test_unknown_skill(self):
  op,e,p=self.queue_claim();self.engine.catalog.clear()
  with self.assertRaises(ExecutionRejected):self.engine.execute_claimed(op,'worker',e,p,now=101)
 def test_invalid_output(self):
  op,e,p=self.queue_claim();self.engine.catalog['olympus.unit-economics']=(MANIFEST,lambda p:{'bad':1})
  with self.assertRaises(ExecutionRejected):self.engine.execute_claimed(op,'worker',e,p,now=101)
  self.assertEqual(self.store.get(op)['status'],'QUEUED')
 def test_external_effects_rejected(self):
  op,e,p=self.queue_claim();m=copy.deepcopy(MANIFEST);m['execution']['side_effects']=True
  self.engine.catalog['olympus.unit-economics']=(m,unit_economics)
  with self.assertRaises(ExecutionRejected):self.engine.execute_claimed(op,'worker',e,p,now=101)
 def test_replay_no_duplicate(self):
  op,e,p=self.queue_claim();self.engine.execute_claimed(op,'worker',e,p,now=101)
  with self.assertRaises(NotClaimed):self.engine.execute_claimed(op,'worker',e,p,now=102)
 def test_invalid_input_schema(self):
  op,e,p=self.queue_claim({'revenue':'x','variable_cost':30})
  with self.assertRaises(ExecutionRejected):self.engine.execute_claimed(op,'worker',e,p,now=101)
if __name__=='__main__':unittest.main()
