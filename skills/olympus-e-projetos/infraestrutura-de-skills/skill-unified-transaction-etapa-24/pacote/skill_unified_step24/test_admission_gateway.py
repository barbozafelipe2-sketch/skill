import json, os, tempfile, unittest
from copy import deepcopy
from durable_store import Store, Conflict
from admission_gateway import AdmissionGateway, AdmissionRejected
from policy import Principal, Request, Approval, canonical_hash

HERE=os.path.dirname(__file__)
with open(os.path.join(HERE,'skill_contract_v01','manifest.example.json')) as f: BASE=json.load(f)

def req(op='op1', realm='commercial', tenant='t1', payload=None, cost=0, retries=0, timeout=1000):
    return Request(realm,tenant,{'revenue':100,'variable_cost':30} if payload is None else payload,op,cost,timeout,retries)

class GatewayTests(unittest.TestCase):
 def setUp(self):
    self.tmp=tempfile.TemporaryDirectory(); self.store=Store(os.path.join(self.tmp.name,'jobs.sqlite'))
    self.m=deepcopy(BASE)
    self.principal=Principal('user1',True,'commercial','t1',frozenset())
    self.g=AdmissionGateway(self.store, {'olympus.unit-economics':(self.m,'skill_unit_economics')},trusted_identity=lambda s:self.principal if s=='valid' else None)
 def tearDown(self): self.store.close(); self.tmp.cleanup()
 def test_happy(self):
    out=self.g.submit('valid',self.m['skill_id'],req(),idempotency_key='k')
    self.assertTrue(out.created);self.assertEqual(self.store.get('op1')['status'],'QUEUED')
 def test_idempotent_retry(self):
    self.g.submit('valid',self.m['skill_id'],req(),idempotency_key='k')
    out=self.g.submit('valid',self.m['skill_id'],req('op2'),idempotency_key='k')
    self.assertFalse(out.created);self.assertEqual(out.operation_id,'op1')
 def test_idempotency_conflict(self):
    self.g.submit('valid',self.m['skill_id'],req(),idempotency_key='k')
    with self.assertRaises(Conflict):self.g.submit('valid',self.m['skill_id'],req('op2',payload={'revenue':200,'variable_cost':30}),idempotency_key='k')
 def test_bad_session(self):
    with self.assertRaises(AdmissionRejected):self.g.submit('invalid',self.m['skill_id'],req(),idempotency_key='k')
    self.assertIsNone(self.store.get('op1'))
 def test_wrong_tenant(self):
    with self.assertRaises(AdmissionRejected):self.g.submit('valid',self.m['skill_id'],req(tenant='t2'),idempotency_key='k')
 def test_wrong_realm(self):
    with self.assertRaises(AdmissionRejected):self.g.submit('valid',self.m['skill_id'],req(realm='personal'),idempotency_key='k')
 def test_bad_payload(self):
    with self.assertRaises(AdmissionRejected):self.g.submit('valid',self.m['skill_id'],req(payload={'revenue':1}),idempotency_key='k')
 def test_missing_idem(self):
    with self.assertRaises(AdmissionRejected):self.g.submit('valid',self.m['skill_id'],req(),idempotency_key='')
 def test_budget(self):
    with self.assertRaises(AdmissionRejected):self.g.submit('valid',self.m['skill_id'],req(cost=1),idempotency_key='k')
 def test_timeout(self):
    with self.assertRaises(AdmissionRejected):self.g.submit('valid',self.m['skill_id'],req(timeout=30001),idempotency_key='k')
 def test_retries(self):
    with self.assertRaises(AdmissionRejected):self.g.submit('valid',self.m['skill_id'],req(retries=1),idempotency_key='k')
 def test_missing_scope(self):
    self.m['permissions']['scopes']=['data:read']
    with self.assertRaises(AdmissionRejected):self.g.submit('valid',self.m['skill_id'],req(),idempotency_key='k')
 def test_side_effects_blocked_even_with_approval(self):
    self.m['execution']['side_effects']=True;self.m['permissions']['approval_required']=True
    r=req();a=Approval('user1','commercial','t1',self.m['skill_id'],self.m['version'],'op1',canonical_hash(r.input_payload),True)
    with self.assertRaises(AdmissionRejected):self.g.submit('valid',self.m['skill_id'],r,idempotency_key='k',approval=a)
 def test_unknown_skill(self):
    with self.assertRaises(AdmissionRejected):self.g.submit('valid','missing',req(),idempotency_key='k')
 def test_reject_untrusted_identity(self):
    with self.assertRaises(AdmissionRejected):self.g.submit('bad',self.m['skill_id'],req(),idempotency_key='k')
 def test_persisted_restart(self):
    self.g.submit('valid',self.m['skill_id'],req(),idempotency_key='k');self.store.close()
    self.store=Store(os.path.join(self.tmp.name,'jobs.sqlite'))
    self.assertEqual(self.store.get('op1')['status'],'QUEUED')

if __name__=='__main__':unittest.main()
