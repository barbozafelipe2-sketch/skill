import json
import pathlib
import tempfile
import time
import unittest
import uuid
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from signed_package import create
from durable_store import canonical_hash
from isolated_runner import Limits
from signed_runtime_bridge import SignedLeaseStore
from hardened_supervised_worker import HardenedSignedWorker

ROOT = pathlib.Path(__file__).parent
MANIFEST = json.loads((ROOT/'skill_contract_v01'/'manifest.example.json').read_text())
MANIFEST['output_schema']['properties']['contribution']['type'] = 'string'

class HardenedWorkerTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.path=str(pathlib.Path(self.tmp.name)/'s.db')
        self.key=Ed25519PrivateKey.generate()
        self.s=SignedLeaseStore(self.path, {'pub':self.key.public_key()})
        blob=create({'manifest.json':json.dumps(MANIFEST).encode()},MANIFEST['skill_id'],MANIFEST['version'],'pub',self.key)
        self.s.install_signed(blob)
        self.s.activate('commercial','tenantA',MANIFEST['skill_id'],MANIFEST['version'])
        self.s.configure_budget('tenantA','commercial',MANIFEST['skill_id'],0)
    def tearDown(self):
        self.s.close();self.tmp.cleanup()
    def put(self):
        plan=dict(operation_id=str(uuid.uuid4()),tenant_id='tenantA',realm='commercial',skill_id=MANIFEST['skill_id'],
                  version=MANIFEST['version'],manifest_sha256=canonical_hash(MANIFEST),estimated_cost_usd='0',idempotency_key=str(uuid.uuid4()))
        return self.s.enqueue(plan,{'revenue':100,'variable_cost':30})[0]
    def test_success_real_source(self):
        op=self.put(); w=HardenedSignedWorker(self.s,{(MANIFEST['skill_id'],MANIFEST['version']):(MANIFEST,'skill_unit_economics')},
                    limits=Limits(wall_seconds=5),heartbeat_interval=.1,lease_ttl=2)
        result=w.work_once('w')
        self.assertEqual(result[0],op);self.assertIsInstance(result[1],dict)
        self.assertEqual(self.s.get_delivery(op,'tenantA','commercial')['status'],'READY')
    def test_flood_does_not_deadlock_or_commit(self):
        op=self.put()
        w=HardenedSignedWorker(self.s,{(MANIFEST['skill_id'],MANIFEST['version']):(MANIFEST,'skill_output_flood_pre40')},
                   limits=Limits(wall_seconds=3,output_bytes=2048),heartbeat_interval=.1,lease_ttl=2)
        start=time.monotonic();r=w.work_once('w')
        self.assertEqual(r,(op,None))
        self.assertLess(time.monotonic()-start,3)
        self.assertNotEqual(self.s.get(op)['status'],'SUCCEEDED')
        self.assertIsNone(self.s.get_delivery(op,'tenantA','commercial'))
    def test_invalid_output_limit_fail_closed(self):
        op=self.put()
        w=HardenedSignedWorker(self.s,{(MANIFEST['skill_id'],MANIFEST['version']):(MANIFEST,'skill_unit_economics')},
                   limits=Limits(wall_seconds=3,output_bytes=0),heartbeat_interval=.1,lease_ttl=2)
        self.assertEqual(w.work_once('w'),(op,None))
        self.assertIsNone(self.s.get_delivery(op,'tenantA','commercial'))

if __name__ == '__main__': unittest.main()
