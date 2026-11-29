import unittest,tempfile,json,hashlib
from pathlib import Path
from catalog import Catalog,pack
from catalog_pipeline import CatalogPipeline
from budget import BudgetStore
from policy import Principal,Request
from admission_gateway import AdmissionRejected

BASE=json.loads((Path(__file__).parent/'skill_contract_v01/manifest.example.json').read_text())
BASE['output_schema']={'type':'object','properties':{'contribution':{'type':'string'}},'required':['contribution'],'additionalProperties':False}
SID=BASE['skill_id']; VER=BASE['version']
class CatalogPipelineTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
  root=Path(self.tmp.name);self.catalog=Catalog(root/'catalog.sqlite');self.store=BudgetStore(root/'ops.sqlite')
  self.p=Principal('user',True,'commercial','t1',frozenset())
  self.store.configure_budget('t1','commercial',SID,1000000)
  self.pipe=CatalogPipeline(self.store,self.catalog,{(SID,VER):'skill_unit_economics'},trusted_identity=lambda s:self.p if s=='ok' else None)
  self.addCleanup(self.store.close)
 def install(self,m=BASE):
  blob=pack(m);self.catalog.install(blob,hashlib.sha256(blob).hexdigest())
 def activate(self):self.install();self.catalog.activate('commercial','t1',SID,VER)
 def request(self,op='op',tenant='t1'):
  return Request('commercial',tenant,{'revenue':100,'variable_cost':30},op,0,1000,0)
 def submit(self,op='op',key='k'):return self.pipe.submit('ok',SID,self.request(op),idempotency_key=key,now=100)
 def test_reject_uninstalled(self):
  with self.assertRaises(AdmissionRejected):self.submit()
 def test_reject_installed_inactive(self):
  self.install()
  with self.assertRaises(AdmissionRejected):self.submit()
 def test_success(self):
  self.activate();self.submit();self.pipe.work_once('w',now=101)
  self.assertEqual(self.pipe.result('op',principal=self.p)['result'],{'contribution':'70'})
 def test_replay(self):
  self.activate();self.assertTrue(self.submit().created);self.assertFalse(self.submit('op2').created)
 def test_deactivated_before_work(self):
  self.activate();self.submit();self.catalog.deactivate('commercial','t1',SID);self.pipe.work_once('w',now=101)
  self.assertNotEqual(self.store.get('op')['status'],'SUCCEEDED')
 def test_reject_wrong_tenant(self):
  self.activate()
  with self.assertRaises(AdmissionRejected):self.pipe.submit('ok',SID,self.request('x','t2'),idempotency_key='k')
 def test_reject_no_module(self):
  self.activate();p=CatalogPipeline(self.store,self.catalog,{},trusted_identity=lambda s:self.p)
  with self.assertRaises(AdmissionRejected):p.submit('ok',SID,self.request(),idempotency_key='k')
 def test_reject_wrong_realm(self):
  self.activate();self.assertIsNone(self.catalog.active_manifest('personal','t1',SID))
 def test_restart(self):
  self.activate();self.submit();p=CatalogPipeline(self.store,Catalog(self.catalog.path),{(SID,VER):'skill_unit_economics'},trusted_identity=lambda s:self.p)
  p.work_once('w',now=101);self.assertEqual(self.store.get('op')['status'],'SUCCEEDED')
 def test_reject_bad_session(self):
  self.activate()
  with self.assertRaises(AdmissionRejected):self.pipe.submit('bad',SID,self.request(),idempotency_key='k')
 def test_version_upgrade_blocks_old_queue(self):
  self.activate();self.submit();m=dict(BASE,version='0.2.0');self.install(m);self.catalog.activate('commercial','t1',SID,'0.2.0')
  self.pipe.work_once('w',now=101);self.assertNotEqual(self.store.get('op')['status'],'SUCCEEDED')
 def test_zero_cost_settlement(self):
  self.activate();self.submit();self.pipe.work_once('w',now=101)
  self.assertEqual(self.store.budget_status('t1','commercial',SID)['reserved_micro'],0)
if __name__=='__main__':unittest.main()
