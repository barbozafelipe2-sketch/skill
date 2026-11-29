import copy
import json
import unittest
from pathlib import Path
from validate_manifest import validate
BASE=json.loads((Path(__file__).parent/'skill_contract_v01'/'manifest.example.json').read_text())
class ManifestTests(unittest.TestCase):
    def test_valid(self):self.assertEqual(validate(BASE),[])
    def test_missing_required(self):
        m=copy.deepcopy(BASE);del m['skill_id'];self.assertTrue(validate(m))
    def test_bad_scope_shape(self):
        m=copy.deepcopy(BASE);m['permissions']['scopes']='admin';self.assertTrue(validate(m))
    def test_unauthorized_side_effect(self):
        m=copy.deepcopy(BASE);m['execution'].update(side_effects=True,mode='async',idempotency='required');self.assertTrue(any('approval' in x for x in validate(m)))
    def test_missing_scope(self):
        m=copy.deepcopy(BASE);m['execution'].update(side_effects=True,mode='async',idempotency='required');m['permissions']['approval_required']=True;self.assertTrue(any('scope' in x for x in validate(m)))
    def test_no_idempotency(self):
        m=copy.deepcopy(BASE);m['execution'].update(side_effects=True,mode='async');m['permissions'].update(approval_required=True,scopes=['write']);self.assertTrue(any('idempotency' in x for x in validate(m)))
    def test_missing_dependency(self):
        m=copy.deepcopy(BASE);m['dependencies']=['olympus.missing'];self.assertTrue(any('missing' in x for x in validate(m,{})))
    def test_self_dependency(self):
        m=copy.deepcopy(BASE);m['dependencies']=[m['skill_id']];self.assertTrue(any('itself' in x for x in validate(m)))
    def test_cycle(self):
        m=copy.deepcopy(BASE);m['dependencies']=['olympus.a'];a={'skill_id':'olympus.a','dependencies':[m['skill_id']]};self.assertTrue(any('cycle' in x for x in validate(m,{'olympus.a':a})))
    def test_compatible_dependency(self):
        m=copy.deepcopy(BASE);m['dependencies']=['olympus.a'];a={'skill_id':'olympus.a','dependencies':[]};self.assertEqual(validate(m,{'olympus.a':a}),[])
    def test_knowledge_effects(self):
        m=copy.deepcopy(BASE);m['kind']='knowledge';m['execution']['mode']='sync';self.assertTrue(any('knowledge' in x for x in validate(m)))
    def test_bad_cost(self):
        m=copy.deepcopy(BASE);m['limits']['max_cost_usd']=-1;self.assertTrue(validate(m))
if __name__=='__main__':unittest.main()
