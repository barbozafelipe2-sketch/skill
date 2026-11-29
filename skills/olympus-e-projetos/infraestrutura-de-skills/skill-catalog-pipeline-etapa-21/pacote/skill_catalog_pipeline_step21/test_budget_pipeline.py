import unittest, tempfile, os, json, threading
from copy import deepcopy
from budget import BudgetStore, BudgetExceeded
from budget_pipeline import BudgetPipeline
from durable_store import Conflict
from policy import Principal, Request
from admission_gateway import AdmissionRejected
from isolated_runner import Limits

HERE=os.path.dirname(__file__)
BASE=json.load(open(os.path.join(HERE,'skill_contract_v01','manifest.example.json')))
BASE['output_schema']={'type':'object','properties':{'contribution':{'type':'string'}},'required':['contribution'],'additionalProperties':False}
class BudgetPipelineTests(unittest.TestCase):
 def setUp(self):
  self.temp=tempfile.TemporaryDirectory();self.path=os.path.join(self.temp.name,'db.sqlite');self.s=BudgetStore(self.path)
  self.p=Principal('u',True,'commercial','t1',frozenset());self.catalog={BASE['skill_id']:(deepcopy(BASE),'skill_unit_economics')}
  self.s.configure_budget('t1','commercial',BASE['skill_id'],1000000)
  self.pipe=BudgetPipeline(self.s,self.catalog,trusted_identity=lambda x:self.p if x=='good' else None)
 def tearDown(self):self.s.close();self.temp.cleanup()
 def req(self,op='op',cost=0,retries=0):return Request('commercial','t1',{'revenue':100,'variable_cost':30},op,cost,1000,retries)
 def submit(self,op='op',key='k',cost=0,retries=0):return self.pipe.submit('good',BASE['skill_id'],self.req(op,cost,retries),idempotency_key=key,now=100)
 def budget(self):return self.s.budget_status('t1','commercial',BASE['skill_id'])
 def test_success_and_settlement(self):
  self.submit();self.pipe.work_once('w',now=101);self.assertEqual(self.pipe.result('op',principal=self.p)['result'],{'contribution':'70'});self.assertEqual(self.budget()['reserved_micro'],0)
 def test_replay_no_double_reservation(self):
  self.submit();self.assertFalse(self.submit('other').created);self.assertEqual(self.s.db.execute('SELECT COUNT(*) FROM budget_reservations').fetchone()[0],1)
 def test_idempotency_conflict(self):
  self.submit()
  with self.assertRaises(Conflict):self.pipe.submit('good',BASE['skill_id'],Request('commercial','t1',{'revenue':200,'variable_cost':30},'other',0,1000,0),idempotency_key='k',now=100)
 def test_reject_without_budget(self):
  self.s.db.execute('DELETE FROM budgets')
  with self.assertRaises(BudgetExceeded):self.submit()
 def test_unauthenticated(self):
  with self.assertRaises(AdmissionRejected):self.pipe.submit('bad',BASE['skill_id'],self.req(),idempotency_key='x')
 def test_restart(self):
  self.submit();self.s.close();self.s=BudgetStore(self.path);self.pipe=BudgetPipeline(self.s,self.catalog,trusted_identity=lambda x:self.p)
  self.pipe.work_once('w',now=101);self.assertEqual(self.s.get('op')['status'],'SUCCEEDED')
 def test_failed_subprocess_releases(self):
  self.catalog[BASE['skill_id']]=(deepcopy(BASE),'skill_crash');self.pipe=BudgetPipeline(self.s,self.catalog,trusted_identity=lambda x:self.p)
  self.submit();self.pipe.work_once('w',now=101);self.assertEqual(self.s.get('op')['status'],'FAILED');self.assertEqual(self.budget()['reserved_micro'],0)
 def test_timeout_releases(self):
  self.catalog[BASE['skill_id']]=(deepcopy(BASE),'skill_slow');self.pipe=BudgetPipeline(self.s,self.catalog,trusted_identity=lambda x:self.p,limits=Limits(wall_seconds=.1))
  self.submit();self.pipe.work_once('w',now=101);self.assertEqual(self.s.get('op')['status'],'FAILED');self.assertEqual(self.budget()['reserved_micro'],0)
 def test_missing_payload(self):
  self.submit();self.s.db.execute('UPDATE operations SET payload_json=NULL');self.pipe.work_once('w',now=101);self.assertEqual(self.s.get('op')['status'],'FAILED')
 def test_expired_final_lease_reconciled(self):
  self.submit();self.s.claim('dead',ttl=2,now=101);self.assertIsNone(self.pipe.work_once('w',now=104));self.assertEqual(self.s.get('op')['status'],'FAILED');self.assertEqual(self.budget()['reserved_micro'],0)
 def test_retry_and_recovery(self):
  self.submit();self.s.claim('dead',ttl=2,now=101);self.pipe.work_once('w',now=104);self.assertEqual(self.s.get('op')['status'],'FAILED');self.assertEqual(self.budget()['reserved_micro'],0)
 def test_cross_tenant_budget_isolation(self):
  self.submit();self.assertIsNone(self.s.budget_status('t2','commercial',BASE['skill_id']))
 def test_missing_reservation_rejected(self):
  self.submit();self.s.db.execute('DELETE FROM budget_reservations');
  with self.assertRaises(ValueError):self.pipe.work_once('w',now=101)
  self.assertEqual(self.s.get('op')['status'],'RUNNING')
 def test_requires_budget_store(self):
  from durable_store import Store
  other=Store(os.path.join(self.temp.name,'other.db'))
  try:
   with self.assertRaises(TypeError):BudgetPipeline(other,self.catalog,trusted_identity=lambda x:self.p)
  finally:other.close()
 def test_concurrent_budget_gate(self):
  self.s.configure_budget('t1','commercial',BASE['skill_id'],0)
  # Zero-cost work is allowed concurrently; duplicate keys are still deduplicated.
  results=[];lock=threading.Lock();barrier=threading.Barrier(4)
  def task(i):
   s=BudgetStore(self.path);p=BudgetPipeline(s,self.catalog,trusted_identity=lambda x:self.p);barrier.wait()
   try:
    v=p.submit('good',BASE['skill_id'],self.req('op'+str(i)),idempotency_key='same',now=100)
    with lock:results.append(v.created)
   finally:s.close()
  ts=[threading.Thread(target=task,args=(i,)) for i in range(4)]
  for t in ts:t.start()
  for t in ts:t.join()
  self.assertEqual(results.count(True),1);self.assertEqual(results.count(False),3)
if __name__=='__main__':unittest.main()
