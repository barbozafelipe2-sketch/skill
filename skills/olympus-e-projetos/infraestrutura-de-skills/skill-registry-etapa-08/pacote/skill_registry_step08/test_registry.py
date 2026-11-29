import copy
import json
import tempfile
import unittest
from pathlib import Path
from registry import register,read_registry,resolve,verify_lock,version_key

EXAMPLE=json.loads((Path(__file__).parent/'skill_contract_v01/manifest.example.json').read_text())
def mk(sid,version='1.0.0',deps=None):
    x=copy.deepcopy(EXAMPLE);x['skill_id']=sid;x['version']=version;x['dependencies']=deps or [];return x
class RegistryTests(unittest.TestCase):
    def setUp(self):self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)
    def tearDown(self):self.tmp.cleanup()
    def test_register(self):self.assertEqual(register(self.root,mk('demo.a')),'registered')
    def test_idempotent(self):
        register(self.root,mk('demo.a'));self.assertEqual(register(self.root,mk('demo.a')),'unchanged')
    def test_immutable(self):
        register(self.root,mk('demo.a'));x=mk('demo.a');x['description']='A changed description for version';self.assertRaisesRegex(ValueError,'immutable',register,self.root,x)
    def test_missing_dependency(self):self.assertRaisesRegex(ValueError,'missing dependency',register,self.root,mk('demo.a',deps=['demo.b']))
    def test_topological_order(self):
        register(self.root,mk('demo.b'));register(self.root,mk('demo.a',deps=['demo.b']));self.assertEqual([x['skill_id'] for x in resolve(read_registry(self.root),['demo.a'])['skills']],['demo.b','demo.a'])
    def test_stable_preferred(self):
        register(self.root,mk('demo.a','1.0.0'));register(self.root,mk('demo.a','2.0.0-beta.1'));self.assertEqual(resolve(read_registry(self.root),['demo.a'])['skills'][0]['version'],'1.0.0')
    def test_pin_prerelease(self):
        register(self.root,mk('demo.a','1.0.0'));register(self.root,mk('demo.a','2.0.0-beta.1'));self.assertEqual(resolve(read_registry(self.root),['demo.a'],{'demo.a':'2.0.0-beta.1'})['skills'][0]['version'],'2.0.0-beta.1')
    def test_unavailable_pin(self):
        register(self.root,mk('demo.a'));self.assertRaisesRegex(ValueError,'unavailable pinned',resolve,read_registry(self.root),['demo.a'],{'demo.a':'2.0.0'})
    def test_cycle(self):
        a=mk('demo.a',deps=['demo.b']);b=mk('demo.b',deps=['demo.a']);self.assertRaisesRegex(ValueError,'cycle',resolve,{('demo.a','1.0.0'):a,('demo.b','1.0.0'):b},['demo.a'])
    def test_lock_verifies(self):
        register(self.root,mk('demo.a'));r=read_registry(self.root);self.assertTrue(verify_lock(r,resolve(r,['demo.a'])))
    def test_lock_tampering(self):
        register(self.root,mk('demo.a'));r=read_registry(self.root);lock=resolve(r,['demo.a']);lock['skills'][0]['sha256']='0'*64;self.assertRaisesRegex(ValueError,'mismatch',verify_lock,r,lock)
    def test_bad_manifest(self):
        x=mk('demo.a');x['permissions']['scopes']=['write'];x['execution']['side_effects']=True;self.assertRaises(ValueError,register,self.root,x)
    def test_semver(self):self.assertLess(version_key('1.0.0-beta.2'),version_key('1.0.0'))
    def test_no_stable(self):
        register(self.root,mk('demo.a','1.0.0-beta.1'));self.assertRaisesRegex(ValueError,'no stable',resolve,read_registry(self.root),['demo.a'])
if __name__=='__main__':unittest.main()
