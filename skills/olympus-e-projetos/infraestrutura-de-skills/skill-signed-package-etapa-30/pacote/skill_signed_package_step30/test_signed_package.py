import io,unittest,zipfile,json
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from signed_package import create,verify,PackageError
class SignedPackageTests(unittest.TestCase):
 def setUp(self):
  self.k=Ed25519PrivateKey.generate();self.keys={'publisher-a':self.k.public_key()}
  self.files={'manifest.json':b'{"skill_id":"demo"}','docs/README.md':b'hello'}
  self.blob=create(self.files,'demo','1.0.0','publisher-a',self.k)
 def test_roundtrip(self):
  m,f=verify(self.blob,self.keys,'demo','1.0.0');self.assertEqual(f,self.files)
 def test_untrusted_key(self):
  with self.assertRaises(PackageError):verify(self.blob,{})
 def test_wrong_public_key(self):
  with self.assertRaises(PackageError):verify(self.blob,{'publisher-a':Ed25519PrivateKey.generate().public_key()})
 def test_wrong_skill(self):
  with self.assertRaises(PackageError):verify(self.blob,self.keys,'other')
 def test_wrong_version(self):
  with self.assertRaises(PackageError):verify(self.blob,self.keys,expected_version='2')
 def test_tamper_file(self):
  with zipfile.ZipFile(io.BytesIO(self.blob)) as z: content={n:z.read(n) for n in z.namelist()}
  content['docs/README.md']=b'evil'
  out=io.BytesIO()
  with zipfile.ZipFile(out,'w') as z:
   for n,b in content.items():z.writestr(n,b)
  with self.assertRaises(PackageError):verify(out.getvalue(),self.keys)
 def test_tamper_metadata(self):
  with zipfile.ZipFile(io.BytesIO(self.blob)) as z: content={n:z.read(n) for n in z.namelist()}
  m=json.loads(content['package.json']);m['version']='2';content['package.json']=json.dumps(m,sort_keys=True,separators=(',',':')).encode()
  out=io.BytesIO()
  with zipfile.ZipFile(out,'w') as z:
   for n,b in content.items():z.writestr(n,b)
  with self.assertRaises(PackageError):verify(out.getvalue(),self.keys)
 def test_path_traversal(self):
  with self.assertRaises(PackageError):create({'../escape':b'x'},'demo','1','publisher-a',self.k)
 def test_backslash(self):
  with self.assertRaises(PackageError):create({'a\\b':b'x'},'demo','1','publisher-a',self.k)
 def test_reserved(self):
  with self.assertRaises(PackageError):create({'package.json':b'x'},'demo','1','publisher-a',self.k)
 def test_oversized(self):
  with self.assertRaises(PackageError):create({'a':b'x'*(2*1024*1024+1)},'demo','1','publisher-a',self.k)
 def test_duplicate_entries(self):
  out=io.BytesIO()
  with zipfile.ZipFile(out,'w') as z:
   z.writestr('package.json',b'{}');z.writestr('package.json',b'{}');z.writestr('signature.json',b'{}')
  with self.assertRaises(PackageError):verify(out.getvalue(),self.keys)
 def test_missing(self):
  with self.assertRaises(PackageError):verify(b'not zip',self.keys)
 def test_deterministic_manifest(self):
  b=create(dict(reversed(list(self.files.items()))),'demo','1.0.0','publisher-a',self.k)
  with zipfile.ZipFile(io.BytesIO(b)) as z1,zipfile.ZipFile(io.BytesIO(self.blob)) as z2:self.assertEqual(z1.read('package.json'),z2.read('package.json'))
if __name__=='__main__':unittest.main()
