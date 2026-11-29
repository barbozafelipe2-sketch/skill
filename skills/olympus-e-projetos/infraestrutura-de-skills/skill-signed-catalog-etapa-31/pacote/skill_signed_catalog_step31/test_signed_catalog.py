import copy,hashlib,json,tempfile,unittest
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from signed_package import create,PackageError
from signed_catalog import SignedCatalog

BASE=Path(__file__).parent
class Tests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
  self.path=str(Path(self.tmp.name)/'catalog.db')
  self.key=Ed25519PrivateKey.generate();self.other=Ed25519PrivateKey.generate()
  self.trust={'publisher-a':self.key.public_key()}
  self.cat=SignedCatalog(self.path,self.trust)
  self.manifest=json.loads((BASE/'skill_contract_v01/manifest.example.json').read_text())
 def blob(self,manifest=None,key=None,key_id='publisher-a',files=None):
  m=manifest or self.manifest
  return create(files or {'manifest.json':json.dumps(m).encode()},m['skill_id'],m['version'],key_id,key or self.key)
 def install(self): return self.cat.install_signed(self.blob())
 def test_install(self):self.assertEqual(self.install(),'installed')
 def test_idempotent(self):
  b=self.blob();self.cat.install_signed(b);self.assertEqual(self.cat.install_signed(b),'unchanged')
 def test_reject_legacy(self):
  with self.assertRaises(PermissionError):self.cat.install(b'x','hash')
 def test_unknown_key(self):
  with self.assertRaises(PackageError):self.cat.install_signed(self.blob(key_id='unknown'))
 def test_forged_signature(self):
  with self.assertRaises(PackageError):self.cat.install_signed(self.blob(key=self.other))
 def test_identity_mismatch(self):
  m=copy.deepcopy(self.manifest);m['version']='1.0.1'
  b=create({'manifest.json':json.dumps(m).encode()},m['skill_id'],'1.0.0','publisher-a',self.key)
  with self.assertRaises(PackageError):self.cat.install_signed(b)
 def test_extra_file_rejected(self):
  with self.assertRaises(PackageError):self.cat.install_signed(self.blob(files={'manifest.json':json.dumps(self.manifest).encode(),'code.py':b'print(1)'}))
 def test_invalid_manifest(self):
  m=copy.deepcopy(self.manifest);m['permissions']={}
  with self.assertRaises(PackageError):self.cat.install_signed(self.blob(m))
 def test_conflicting_same_version(self):
  self.install();m=copy.deepcopy(self.manifest);m['description']='changed'
  with self.assertRaises(PackageError):self.cat.install_signed(self.blob(m))
 def test_activate_and_read(self):
  self.install();self.cat.activate('commercial','tenant-1',self.manifest['skill_id'],self.manifest['version'])
  self.assertEqual(self.cat.active_manifest('commercial','tenant-1',self.manifest['skill_id'])['skill_id'],self.manifest['skill_id'])
 def test_revocation_blocks_read(self):
  self.install();self.cat.activate('commercial','tenant-1',self.manifest['skill_id'],self.manifest['version']);self.cat.trusted_keys.clear()
  self.assertIsNone(self.cat.active_manifest('commercial','tenant-1',self.manifest['skill_id']))
 def test_revocation_blocks_activate(self):
  self.install();self.cat.trusted_keys.clear()
  with self.assertRaises(PermissionError):self.cat.activate('commercial','tenant-1',self.manifest['skill_id'],self.manifest['version'])
 def test_reopen_persists_provenance(self):
  self.install();cat=SignedCatalog(self.path,self.trust)
  cat.activate('commercial','tenant-1',self.manifest['skill_id'],self.manifest['version'])
  self.assertIsNotNone(cat.active_manifest('commercial','tenant-1',self.manifest['skill_id']))
 def test_unsigned_legacy_row_blocked(self):
  from catalog import Catalog,pack
  legacy=Catalog(self.path);blob=pack(self.manifest);legacy.install(blob,hashlib.sha256(blob).hexdigest())
  with self.assertRaises(PermissionError):self.cat.activate('commercial','tenant-1',self.manifest['skill_id'],self.manifest['version'])
 def test_scope_isolation(self):
  self.install();self.cat.activate('commercial','tenant-1',self.manifest['skill_id'],self.manifest['version'])
  self.assertIsNone(self.cat.active_manifest('personal','tenant-1',self.manifest['skill_id']))
  self.assertIsNone(self.cat.active_manifest('commercial','tenant-2',self.manifest['skill_id']))
if __name__=='__main__':unittest.main()
