import unittest, tempfile, os, json
from copy import deepcopy
from durable_store import Store, Conflict
from pipeline import Pipeline
from policy import Principal, Request
from isolated_runner import Limits
from admission_gateway import AdmissionRejected

HERE=os.path.dirname(__file__)
BASE=json.load(open(os.path.join(HERE,'skill_contract_v01','manifest.example.json')))
BASE['output_schema']={'type':'object','properties':{'contribution':{'type':'string'}},'required':['contribution'],'additionalProperties':False}
class Tests(unittest.TestCase):
 def setUp(self):
  self.temp=tempfile.TemporaryDirectory();self.path=os.path.join(self.temp.name,'db.sqlite');self.store=Store(self.path)
  self.p=Principal('u',True,'commercial','t1',frozenset());self.other=Principal('u2',True,'commercial','t2',frozenset())
  self.catalog={BASE['skill_id']:(deepcopy(BASE),'skill_unit_economics')}
  self.pipe=Pipeline(self.store,self.catalog,trusted_identity=lambda s:self.p if s=='good' else None)
 def tearDown(self):self.store.close();self.temp.cleanup()
 def req(self,op='op1',payload=None,retries=0):return Request('commercial','t1',payload or {'revenue':100,'variable_cost':30},op,0,1000,retries)
 def submit(self,op='op1',key='key',payload=None):return self.pipe.submit('good',BASE['skill_id'],self.req(op,payload),idempotency_key=key,now=100)
 def test_end_to_end(self):
  out=self.submit();self.assertTrue(out.created);self.assertEqual(self.pipe.work_once('w',now=101),'op1');self.assertEqual(self.pipe.result('op1',principal=self.p)['result'],{'contribution':'70'})
 def test_duplicate_replay(self):
  self.submit();self.pipe.work_once('w',now=101);out=self.submit('op2');self.assertFalse(out.created);self.assertEqual(out.operation_id,'op1');self.assertIsNone(self.pipe.work_once('w',now=102))
 def test_conflict(self):
  self.submit()
  with self.assertRaises(Conflict):self.submit('op2',payload={'revenue':200,'variable_cost':30})
 def test_unauthenticated(self):
  with self.assertRaises(AdmissionRejected):self.pipe.submit('bad',BASE['skill_id'],self.req(),idempotency_key='k')
 def test_tenant_result_isolation(self):
  self.submit();self.pipe.work_once('w',now=101);self.assertIsNone(self.pipe.result('op1',principal=self.other));self.assertIsNone(self.pipe.result('op1',principal=Principal('u',False,'commercial','t1',frozenset())))
 def test_restart_before_worker(self):
  self.submit();self.store.close();self.store=Store(self.path);self.pipe=Pipeline(self.store,self.catalog,trusted_identity=lambda s:self.p)
  self.pipe.work_once('w',now=101);self.assertEqual(self.pipe.result('op1',principal=self.p)['status'],'SUCCEEDED')
 def test_restart_after_claim_expiry(self):
  self.submit();self.store.claim('dead',ttl=5,now=101);self.store.close();self.store=Store(self.path);self.pipe=Pipeline(self.store,self.catalog,trusted_identity=lambda s:self.p)
  self.pipe.work_once('new',now=107);self.assertEqual(self.pipe.result('op1',principal=self.p)['status'],'FAILED') # retry budget zero
 def test_expiry_retry_with_budget(self):
  self.pipe.submit('good',BASE['skill_id'],self.req(retries=0),idempotency_key='key',now=100)
  self.store.claim('dead',ttl=5,now=101);self.assertIsNone(self.pipe.work_once('new',now=107));self.assertEqual(self.store.get('op1')['status'],'FAILED')
 def test_subprocess_failure(self):
  self.catalog[BASE['skill_id']]=(deepcopy(BASE),'skill_crash');self.pipe=Pipeline(self.store,self.catalog,trusted_identity=lambda s:self.p)
  self.submit();self.pipe.work_once('w',now=101);self.assertEqual(self.store.get('op1')['status'],'FAILED')
 def test_subprocess_timeout(self):
  self.catalog[BASE['skill_id']]=(deepcopy(BASE),'skill_slow');self.pipe=Pipeline(self.store,self.catalog,trusted_identity=lambda s:self.p,limits=Limits(wall_seconds=.1))
  self.submit();self.pipe.work_once('w',now=101);self.assertEqual(self.store.get('op1')['status'],'FAILED')
 def test_bad_output(self):
  self.catalog[BASE['skill_id']]=(deepcopy(BASE),'skill_crash');self.pipe=Pipeline(self.store,self.catalog,trusted_identity=lambda s:self.p)
  self.submit();self.pipe.work_once('w',now=101);self.assertIsNone(self.pipe.result('op1',principal=self.p)['result'])
 def test_missing_payload(self):
  self.submit();self.store.db.execute('UPDATE operations SET payload_json=NULL');self.pipe.work_once('w',now=101);self.assertEqual(self.store.get('op1')['status'],'FAILED')
 def test_no_pending(self):self.assertIsNone(self.pipe.work_once('w',now=101))
 def test_cross_realm(self):
  self.submit();self.pipe.work_once('w',now=101)
  self.assertIsNone(self.pipe.result('op1',principal=Principal('u',True,'personal','t1',frozenset())))
if __name__=='__main__':unittest.main()
