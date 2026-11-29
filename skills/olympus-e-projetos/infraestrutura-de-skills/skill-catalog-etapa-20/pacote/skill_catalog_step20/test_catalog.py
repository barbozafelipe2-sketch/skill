import hashlib, tempfile, unittest
from pathlib import Path
from catalog import Catalog,pack,unpack
import json

BASE=json.loads((Path(__file__).parent/'skill_contract_v01/manifest.example.json').read_text())
def sample(sid='olympus.unit-economics',version='0.1.0',deps=None):
    m=dict(BASE);m.update(skill_id=sid,version=version,dependencies=deps or []);return m
def bundle(m):
    b=pack(m);return b,hashlib.sha256(b).hexdigest()
class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.path=Path(self.temp.name)/'catalog.db';self.c=Catalog(self.path)
    def install(self,m):
        b,h=bundle(m);return self.c.install(b,h)
    def test_install(self):self.assertEqual(self.install(sample()),'installed')
    def test_reinstall(self):self.install(sample());self.assertEqual(self.install(sample()),'unchanged')
    def test_tamper(self):
        b,h=bundle(sample());self.assertRaises(ValueError,self.c.install,b+b'X',h)
    def test_invalid_manifest(self):
        m=sample();m['skill_id']='invalid space';self.assertRaises(ValueError,pack,m)
    def test_version_conflict(self):
        self.install(sample());m=sample();m['title']='Different';self.assertRaises(ValueError,self.install,m)
    def test_activation(self):
        self.install(sample());self.c.activate('commercial','t1',BASE['skill_id'],'0.1.0');self.assertEqual(self.c.active_manifest('commercial','t1',BASE['skill_id'])['version'],'0.1.0')
    def test_tenant_isolation(self):
        self.install(sample());self.c.activate('commercial','t1',BASE['skill_id'],'0.1.0');self.assertIsNone(self.c.active_manifest('commercial','t2',BASE['skill_id']))
    def test_realm_isolation(self):
        self.install(sample());self.c.activate('commercial','t1',BASE['skill_id'],'0.1.0');self.assertIsNone(self.c.active_manifest('personal','t1',BASE['skill_id']))
    def test_uninstalled(self):self.assertRaises(ValueError,self.c.activate,'commercial','t1',BASE['skill_id'],'0.1.0')
    def test_bad_scope(self):self.assertRaises(ValueError,self.c.activate,'unknown','t1',BASE['skill_id'],'0.1.0')
    def test_dependency(self):
        a=sample('olympus.a');b=sample('olympus.b',deps=['olympus.a']);self.install(a);self.install(b)
        self.assertRaises(ValueError,self.c.activate,'commercial','t1','olympus.b','0.1.0')
        self.c.activate('commercial','t1','olympus.a','0.1.0');self.c.activate('commercial','t1','olympus.b','0.1.0')
        self.assertRaises(ValueError,self.c.deactivate,'commercial','t1','olympus.a')
    def test_deactivate(self):
        self.install(sample());self.c.activate('commercial','t1',BASE['skill_id'],'0.1.0');self.assertTrue(self.c.deactivate('commercial','t1',BASE['skill_id']));self.assertIsNone(self.c.active_manifest('commercial','t1',BASE['skill_id']))
    def test_reopen(self):
        self.install(sample());self.c.activate('commercial','t1',BASE['skill_id'],'0.1.0');self.assertIsNotNone(Catalog(self.path).active_manifest('commercial','t1',BASE['skill_id']))
    def test_upgrade(self):
        self.install(sample());self.install(sample(version='0.2.0'));self.c.activate('commercial','t1',BASE['skill_id'],'0.1.0');self.c.activate('commercial','t1',BASE['skill_id'],'0.2.0');self.assertEqual(self.c.active_manifest('commercial','t1',BASE['skill_id'])['version'],'0.2.0')
    def test_extra_entries(self):
        import io,zipfile
        buf=io.BytesIO()
        with zipfile.ZipFile(buf,'w') as z:z.writestr('manifest.json','{}');z.writestr('../evil','x')
        b=buf.getvalue();self.assertRaises(ValueError,unpack,b,hashlib.sha256(b).hexdigest())
if __name__=='__main__':unittest.main()
