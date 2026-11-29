import unittest, tempfile, hashlib, json
from pathlib import Path
from catalog import Catalog,pack

BASE=json.loads((Path(__file__).parent/'skill_contract_v01/manifest.example.json').read_text())
SID=BASE['skill_id'];VER=BASE['version']
class PinningTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
  self.cat=Catalog(Path(self.tmp.name)/'cat.sqlite')
  b=pack(BASE);self.cat.install(b,hashlib.sha256(b).hexdigest());self.cat.activate('commercial','t1',SID,VER)
 def test_deactivate_blocked_during_execution(self):
  with self.cat.execution_lease('commercial','t1',SID,VER,'op1'):
   with self.assertRaisesRegex(ValueError,'active execution lease'):self.cat.deactivate('commercial','t1',SID)
  self.assertTrue(self.cat.deactivate('commercial','t1',SID))
 def test_upgrade_blocked_during_execution(self):
  m=dict(BASE,version='0.2.0');b=pack(m);self.cat.install(b,hashlib.sha256(b).hexdigest())
  with self.cat.execution_lease('commercial','t1',SID,VER,'op1'):
   with self.assertRaisesRegex(ValueError,'active execution lease'):self.cat.activate('commercial','t1',SID,'0.2.0')
  self.cat.activate('commercial','t1',SID,'0.2.0')
 def test_wrong_version_rejected(self):
  with self.assertRaisesRegex(ValueError,'activation changed'):
   with self.cat.execution_lease('commercial','t1',SID,'0.2.0','op1'):pass
 def test_lease_released_on_exception(self):
  with self.assertRaises(RuntimeError):
   with self.cat.execution_lease('commercial','t1',SID,VER,'op1'):raise RuntimeError()
  self.assertTrue(self.cat.deactivate('commercial','t1',SID))
 def test_other_tenant_not_blocked(self):
  self.cat.activate('commercial','t2',SID,VER)
  with self.cat.execution_lease('commercial','t1',SID,VER,'op1'):
   self.assertTrue(self.cat.deactivate('commercial','t2',SID))
if __name__=='__main__':unittest.main()
