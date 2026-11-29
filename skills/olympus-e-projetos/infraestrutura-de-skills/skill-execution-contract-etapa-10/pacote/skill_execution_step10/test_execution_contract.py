import json,copy,unittest
from pathlib import Path
from execution_contract import admit,valid_transition,error_envelope,ErrorCode
from policy import Principal,Request,Approval,canonical_hash

BASE=json.loads((Path(__file__).parent/'skill_contract_v01'/'manifest.example.json').read_text())
class Tests(unittest.TestCase):
 def setUp(self):
  self.m=copy.deepcopy(BASE)
  self.p=Principal('user',True,'commercial','tenant',frozenset(self.m['permissions']['scopes']))
  self.r=Request('commercial','tenant',{'revenue':100,'variable_cost':30},'op1',0,1000,0)
  self.lock={d:'1.0.0' for d in self.m['dependencies']}
 def run_admit(self,**kw):return admit(kw.get('m',self.m),kw.get('p',self.p),kw.get('r',self.r),kw.get('approval'),locked_versions=kw.get('locks',self.lock),idempotency_key=kw.get('key','k1'))
 def test_valid(self):self.assertTrue(self.run_admit().accepted)
 def test_bad_input(self):
  m=copy.deepcopy(self.m);m['input_schema']={'type':'object','required':['x'],'properties':{'x':{'type':'integer'}}}
  self.assertIn('INVALID_INPUT',self.run_admit(m=m).errors)
 def test_missing_dependency(self):
  m=copy.deepcopy(self.m);m['dependencies']=['another.skill']
  self.assertIn('DEPENDENCY_UNRESOLVED',self.run_admit(m=m,locks={}).errors)
 def test_wrong_tenant(self):
  p=Principal('user',True,'commercial','other',self.p.scopes)
  self.assertIn('UNAUTHORIZED',self.run_admit(p=p).errors)
 def test_unverified(self):
  p=Principal('user',False,'commercial','tenant',self.p.scopes)
  self.assertFalse(self.run_admit(p=p).accepted)
 def test_bad_manifest(self):
  m=copy.deepcopy(self.m);m.pop('version')
  self.assertIn('INVALID_MANIFEST',self.run_admit(m=m).errors)
 def test_budget(self):
  r=Request('commercial','tenant',{},'op1',999999,1000,0)
  self.assertIn('BUDGET_EXCEEDED',self.run_admit(r=r).errors)
 def test_timeout(self):
  r=Request('commercial','tenant',{},'op1',0,999999999,0)
  self.assertIn('TIMEOUT_LIMIT',self.run_admit(r=r).errors)
 def test_retry(self):
  r=Request('commercial','tenant',{},'op1',0,1000,999)
  self.assertIn('RETRY_LIMIT',self.run_admit(r=r).errors)
 def test_idempotency(self):
  m=copy.deepcopy(self.m);m['execution']['idempotency']='required'
  self.assertIn('IDEMPOTENCY_REQUIRED',self.run_admit(m=m,key=None).errors)
 def test_approval(self):
  m=copy.deepcopy(self.m);m['permissions']['approval_required']=True
  self.assertIn('UNAUTHORIZED',self.run_admit(m=m).errors)
  a=Approval('user','commercial','tenant',m['skill_id'],m['version'],'op1',canonical_hash(self.r.input_payload),True)
  self.assertTrue(self.run_admit(m=m,approval=a).accepted)
 def test_realm(self):
  p=Principal('user',True,'personal','tenant',self.p.scopes)
  self.assertFalse(self.run_admit(p=p).accepted)
 def test_plan(self):
  a=self.run_admit();self.assertEqual(a.state,'ADMITTED');self.assertEqual(a.execution_plan['operation_id'],'op1')
 def test_transitions(self):
  self.assertTrue(valid_transition('RUNNING','SUCCEEDED'))
  self.assertFalse(valid_transition('SUCCEEDED','RUNNING'))
 def test_error_envelope(self):
  self.assertEqual(error_envelope(ErrorCode.INVALID_INPUT,'x','bad')['error']['code'],'INVALID_INPUT')
if __name__=='__main__':unittest.main()
