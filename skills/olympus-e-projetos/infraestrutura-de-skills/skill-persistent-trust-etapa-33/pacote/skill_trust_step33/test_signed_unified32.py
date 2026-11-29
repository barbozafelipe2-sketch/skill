import unittest,tempfile,pathlib,json,uuid
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from signed_package import create
from signed_unified import SignedUnifiedStore,SignedUnifiedWorker
from durable_store import canonical_hash

class SignedPipelineTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.path=str(pathlib.Path(self.tmp.name)/'db.sqlite')
  self.key=Ed25519PrivateKey.generate();self.trust={'publisher':self.key.public_key()}
  self.manifest=json.loads(pathlib.Path('skill_contract_v01/manifest.example.json').read_text())
  self.sid=self.manifest['skill_id'];self.ver=self.manifest['version']
  self.blob=create({'manifest.json':json.dumps(self.manifest).encode()},self.sid,self.ver,'publisher',self.key)
  self.s=SignedUnifiedStore(self.path,self.trust)
  self.s.install_signed(self.blob)
  self.s.activate('commercial','tenant1',self.sid,self.ver)
  self.s.configure_budget('tenant1','commercial',self.sid,0)
 def tearDown(self):self.s.close();self.tmp.cleanup()
 def plan(self):
  return {'operation_id':str(uuid.uuid4()),'tenant_id':'tenant1','realm':'commercial','skill_id':self.sid,'version':self.ver,'manifest_sha256':canonical_hash(self.manifest),'estimated_cost_usd':'0','idempotency_key':str(uuid.uuid4())}
 def test_signed_install(self):self.assertTrue(self.s.trusted(self.sid,self.ver))
 def test_immutable_reinstall(self):self.assertEqual(self.s.install_signed(self.blob)[1],'unchanged')
 def test_unsigned_install_rejected(self):
  with self.assertRaises(PermissionError):self.s.install(self.sid,self.ver,canonical_hash(self.manifest))
 def test_enqueue(self):self.assertTrue(self.s.enqueue(self.plan(),{'revenue':100,'variable_cost':30})[1])
 def test_revoked_enqueue(self):
  self.s.trusted_keys.clear()
  with self.assertRaises(PermissionError):self.s.enqueue(self.plan(),{'revenue':100,'variable_cost':30})
 def test_revoked_activation(self):
  self.s.trusted_keys.clear()
  with self.assertRaises(PermissionError):self.s.activate('commercial','tenant1',self.sid,self.ver)
 def test_revoked_worker(self):
  op,_=self.s.enqueue(self.plan(),{'revenue':100,'variable_cost':30})
  self.s.trusted_keys.clear()
  w=SignedUnifiedWorker(self.s,{(self.sid,self.ver):(self.manifest,'skill_unit_economics')})
  self.assertIsNone(w.work_once('w',now=100))
  self.assertNotEqual(self.s.get(op)['status'],'SUCCEEDED')
 def test_reopen_with_trust(self):
  self.s.close();self.s=SignedUnifiedStore(self.path,self.trust)
  self.assertTrue(self.s.trusted(self.sid,self.ver))
 def test_reopen_revoked(self):
  self.s.close();self.s=SignedUnifiedStore(self.path,{})
  with self.assertRaises(PermissionError):self.s.enqueue(self.plan(),{'revenue':100,'variable_cost':30})
 def test_unknown_publisher(self):
  other=SignedUnifiedStore(str(pathlib.Path(self.tmp.name)/'other.db'),{})
  try:
   with self.assertRaises(ValueError):other.install_signed(self.blob)
  finally:other.close()
 def test_other_tenant_no_activation(self):
  p=self.plan();p['tenant_id']='other'
  self.s.configure_budget('other','commercial',self.sid,0)
  with self.assertRaises(Exception):self.s.enqueue(p,{'revenue':100,'variable_cost':30})
if __name__=='__main__':unittest.main()
