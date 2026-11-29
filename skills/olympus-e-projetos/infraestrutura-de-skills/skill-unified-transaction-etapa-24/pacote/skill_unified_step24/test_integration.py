import unittest, tempfile, pathlib, json, sys
from durable_store import Store, NotClaimed, Conflict
from integrated_executor import IntegratedExecutor, Rejected
from isolated_runner import Limits, ExecutionTimeout, ExecutionFailure

ROOT=pathlib.Path(__file__).parent
M=json.loads((ROOT/'skill_contract_v01'/'manifest.example.json').read_text())
# Real module returns Decimal-serialized strings; test schema follows this trusted adapter.
M['output_schema']={'type':'object','properties':{'contribution':{'type':'string'}},'required':['contribution'],'additionalProperties':False}

def plan(op='op1', idem='key1'):
 return {'operation_id':op,'tenant_id':'tenantA','realm':'commercial','idempotency_key':idem,'skill_id':M['skill_id'],'version':M['version']}

class Tests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.path=str(pathlib.Path(self.tmp.name)/'ops.sqlite'); self.db=Store(self.path)
  self.payload={'revenue':100,'variable_cost':30}
  self.runner=IntegratedExecutor(self.db,{M['skill_id']:(M,'skill_unit_economics')})
 def tearDown(self):self.db.close();self.tmp.cleanup()
 def enqueue_claim(self,p=None, payload=None, now=100):
  p=p or plan(); payload=payload or self.payload
  self.db.enqueue(p,payload,now=now); return self.db.claim('workerA',ttl=30,now=now)
 def test_success(self):
  op,epoch=self.enqueue_claim(); self.assertEqual(self.runner.execute_claimed(op,'workerA',epoch,self.payload,now=101),{'contribution':'70'});self.assertEqual(self.db.get(op)['status'],'SUCCEEDED')
 def test_idempotent_enqueue(self):
  self.db.enqueue(plan(),self.payload,now=100); self.assertEqual(self.db.enqueue(plan('op2'),self.payload,now=100),('op1',False))
 def test_conflicting_payload(self):
  self.db.enqueue(plan(),self.payload,now=100)
  with self.assertRaises(Conflict):self.db.enqueue(plan(),{'revenue':2},now=100)
 def test_payload_tamper(self):
  op,epoch=self.enqueue_claim()
  with self.assertRaises(Rejected):self.runner.execute_claimed(op,'workerA',epoch,{'revenue':99,'variable_cost':30},now=101)
 def test_unregistered(self):
  op,epoch=self.enqueue_claim(); self.runner.catalog={}
  with self.assertRaises(Rejected):self.runner.execute_claimed(op,'workerA',epoch,self.payload,now=101)
 def test_stale_worker_after_reclaim(self):
  op,epoch=self.enqueue_claim(); op2,epoch2=self.db.claim('workerB',ttl=30,now=131)
  self.assertEqual(op,op2);self.assertGreater(epoch2,epoch)
  with self.assertRaises(NotClaimed):self.runner.execute_claimed(op,'workerA',epoch,self.payload,now=132)
  self.assertEqual(self.runner.execute_claimed(op,'workerB',epoch2,self.payload,now=132)['contribution'],'70')
 def test_restart_persistence(self):
  self.db.enqueue(plan(),self.payload,now=100);self.db.close();self.db=Store(self.path);self.runner.store=self.db
  op,epoch=self.db.claim('workerA',now=100)
  self.assertEqual(self.runner.execute_claimed(op,'workerA',epoch,self.payload,now=101)['contribution'],'70')
 def test_timeout_requeue(self):
  op,epoch=self.enqueue_claim();self.runner.catalog[M['skill_id']]=(M,'skill_slow')
  self.runner.limits=Limits(wall_seconds=.15)
  with self.assertRaises(ExecutionTimeout):self.runner.execute_claimed(op,'workerA',epoch,self.payload,now=101)
  self.assertEqual(self.db.get(op)['status'],'QUEUED')
 def test_crash_requeue(self):
  op,epoch=self.enqueue_claim();self.runner.catalog[M['skill_id']]=(M,'skill_crash')
  with self.assertRaises(ExecutionFailure):self.runner.execute_claimed(op,'workerA',epoch,self.payload,now=101)
  self.assertEqual(self.db.get(op)['status'],'QUEUED')
 def test_max_attempts(self):
  self.db.enqueue(plan(),self.payload,max_attempts=1,now=100)
  op,epoch=self.db.claim('workerA',now=100);self.runner.catalog[M['skill_id']]=(M,'skill_crash')
  with self.assertRaises(ExecutionFailure):self.runner.execute_claimed(op,'workerA',epoch,self.payload,now=101)
  self.assertEqual(self.db.get(op)['status'],'FAILED')
 def test_reject_side_effects(self):
  op,epoch=self.enqueue_claim(); bad=json.loads(json.dumps(M));bad['execution']['side_effects']=['network']
  self.runner.catalog[M['skill_id']]=(bad,'skill_unit_economics')
  with self.assertRaises(Rejected):self.runner.execute_claimed(op,'workerA',epoch,self.payload,now=101)
 def test_reject_version(self):
  op,epoch=self.enqueue_claim(); bad=json.loads(json.dumps(M));bad['version']='999.0.0'
  self.runner.catalog[M['skill_id']]=(bad,'skill_unit_economics')
  with self.assertRaises(Rejected):self.runner.execute_claimed(op,'workerA',epoch,self.payload,now=101)
 def test_wrong_worker(self):
  op,epoch=self.enqueue_claim()
  with self.assertRaises(NotClaimed):self.runner.execute_claimed(op,'workerB',epoch,self.payload,now=101)

if __name__=='__main__':unittest.main()
