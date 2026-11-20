"""Regression of the real stage33 code integration. All payloads are trusted/local."""
import json
import pathlib
import tempfile
import threading
import time
import unittest
import uuid

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from signed_package import create
from durable_store import canonical_hash, NotClaimed
from isolated_runner import Limits
from signed_runtime_bridge import SignedLeaseStore, SignedSupervisedWorker

M=json.loads((pathlib.Path(__file__).parent/'skill_contract_v01'/'manifest.example.json').read_text())
# Real module serializes Decimal as string; original example incorrectly declared number.
M['output_schema']['properties']['contribution']['type']='string'

class BridgeTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.path=str(pathlib.Path(self.tmp.name)/'core.sqlite')
        self.key=Ed25519PrivateKey.generate()
        self.trust={'publisher':self.key.public_key()}
        self.s=SignedLeaseStore(self.path,self.trust)
        blob=create({'manifest.json':json.dumps(M).encode()}, M['skill_id'],M['version'],'publisher',self.key)
        self.s.install_signed(blob)
        self.s.activate('commercial','t1',M['skill_id'],M['version'])
        self.s.configure_budget('t1','commercial',M['skill_id'],0)
    def tearDown(self):
        self.s.close();self.tmp.cleanup()
    def enqueue(self):
        plan=dict(operation_id=str(uuid.uuid4()), tenant_id='t1',realm='commercial',
                  skill_id=M['skill_id'],version=M['version'],manifest_sha256=canonical_hash(M),
                  estimated_cost_usd='0',idempotency_key=str(uuid.uuid4()))
        return self.s.enqueue(plan,{'revenue':100,'variable_cost':30})[0]
    def worker(self,module='skill_unit_economics',wall=2):
        return SignedSupervisedWorker(self.s,{(M['skill_id'],M['version']):(M,module)},
                    limits=Limits(wall_seconds=wall),heartbeat_interval=.1,lease_ttl=2)
    def test_original_signed_success_and_atomic_outbox(self):
        op=self.enqueue()
        _,result=self.worker().work_once('worker1')
        self.assertIsInstance(result,dict)
        self.assertEqual(self.s.get(op)['status'],'SUCCEEDED')
        self.assertEqual(self.s.get_delivery(op,'t1','commercial')['status'],'READY')
        self.assertEqual(self.s.budget_status('t1','commercial',M['skill_id'])['reserved_micro'],0)
    def test_claim_requires_verified_signature(self):
        op=self.enqueue();self.s.trusted_keys.clear()
        self.assertIsNone(self.worker().claim('worker1',ttl=2,now=100))
        self.assertEqual(self.s.get(op)['status'],'FAILED')
    def test_revoke_queued_releases_reservation(self):
        op=self.enqueue();self.s.revoke('publisher')
        self.assertEqual(self.s.get(op)['status'],'CANCELLED')
        self.assertIsNone(self.s.get(op)['result_json'])
        self.assertIsNone(self.worker().claim('worker1',now=100))
    def test_revoke_running_cancels_and_fences_commit(self):
        op=self.enqueue();claimed=self.worker().claim('worker1',ttl=2,now=int(time.time()))
        self.assertEqual(claimed[0],op)
        self.s.revoke('publisher')
        with self.assertRaises(NotClaimed):self.s.finalize(op,'worker1',claimed[1],{'x':1})
        self.assertEqual(self.s.get(op)['status'],'RUNNING')
        self.assertEqual(self.s.db.execute('SELECT cancel_requested FROM operations WHERE id=?',(op,)).fetchone()[0],1)
        self.s.settle_cancelled(op,'worker1',claimed[1])
        self.assertEqual(self.s.get(op)['status'],'CANCELLED')
    def test_running_real_child_interrupted(self):
        op=self.enqueue();done=[]
        def run():
            other=SignedLeaseStore(self.path,self.trust)
            try:
                w=SignedSupervisedWorker(other,{(M['skill_id'],M['version']):(M,'skill_slow')},
                    limits=Limits(wall_seconds=3),heartbeat_interval=.1,lease_ttl=2)
                done.append(w.work_once('slow1'))
            finally:other.close()
        t=threading.Thread(target=run);t.start()
        limit=time.monotonic()+3
        while time.monotonic()<limit:
            s=self.s.get(op)
            if s and s['status']=='RUNNING':break
            time.sleep(.02)
        self.s.revoke('publisher');t.join(5)
        self.assertFalse(t.is_alive())
        self.assertEqual(self.s.get(op)['status'],'CANCELLED')
        self.assertIsNone(self.s.get_delivery(op,'t1','commercial'))
    def test_completion_then_revoke_hides_result(self):
        op=self.enqueue();self.worker().work_once('worker1')
        self.assertTrue(self.s.get(op)['result_json'])
        self.s.revoke('publisher')
        self.assertIsNone(self.s.get(op)['result_json'])
        self.assertIsNone(self.s.get_delivery(op,'t1','commercial'))
    def test_heartbeat_fences_revocation(self):
        op=self.enqueue();claimed=self.worker().claim('worker1',ttl=3,now=int(time.time()))
        self.assertTrue(self.s.renew(op,'worker1',claimed[1],ttl=3))
        self.s.revoke('publisher')
        self.assertFalse(self.s.renew(op,'worker1',claimed[1],ttl=3))
    def test_delivery_claim_preflight_and_quarantine_on_revoke(self):
        op=self.enqueue();self.worker().work_once('worker1')
        claim=self.s.claim_delivery(op,'t1','commercial')
        self.assertIsNotNone(claim)
        self.assertTrue(self.s.preflight_delivery(claim,'t1','commercial')['payload'])
        self.s.revoke('publisher')
        self.assertIsNone(self.s.preflight_delivery(claim,'t1','commercial'))
        self.assertEqual(self.s.db.execute('SELECT status FROM stage33_outbox WHERE operation_id=?',(op,)).fetchone()[0],'QUARANTINED')
    def test_delivery_scoped(self):
        op=self.enqueue();self.worker().work_once('worker1')
        self.assertIsNone(self.s.get(op,tenant='other'))
        self.assertIsNone(self.s.get_delivery(op,'other','commercial'))
        self.assertIsNone(self.s.claim_delivery(op,'other','commercial'))
    def test_delivery_leases_and_uncertain(self):
        op=self.enqueue();self.worker().work_once('worker1')
        claim=self.s.claim_delivery(op,'t1','commercial',ttl=5)
        self.assertIsNone(self.s.claim_delivery(op,'t1','commercial'))
        self.assertTrue(self.s.mark_ambiguous(claim,'t1','commercial'))
        self.assertIsNone(self.s.claim_delivery(op,'t1','commercial'))
        self.assertEqual(self.s.get_delivery(op,'t1','commercial')['status'],'UNCERTAIN')
    def test_invalid_token_fenced(self):
        op=self.enqueue();self.worker().work_once('worker1')
        claim=self.s.claim_delivery(op,'t1','commercial')
        bad=dict(claim,token='bogus')
        self.assertIsNone(self.s.preflight_delivery(bad,'t1','commercial'))
        self.assertFalse(self.s.mark_ambiguous(bad,'t1','commercial'))
    def test_sticky_revoke_reopen(self):
        op=self.enqueue();self.s.revoke('publisher')
        self.s.close();self.s=SignedLeaseStore(self.path,self.trust)
        self.assertFalse(self.s.trusted(M['skill_id'],M['version']))
        self.assertEqual(self.s.get(op)['status'],'CANCELLED')
    def test_key_substitution_fails(self):
        self.s.close()
        with self.assertRaises(ValueError):
            SignedLeaseStore(self.path,{'publisher':Ed25519PrivateKey.generate().public_key()})
        self.s=SignedLeaseStore(self.path,self.trust)
    def test_success_not_possible_without_commit(self):
        op=self.enqueue();self.s.db.execute('DROP TABLE stage33_outbox')
        w=self.worker();r=w.work_once('worker1')
        self.assertEqual(r,(op,None))
        self.assertNotEqual(self.s.get(op)['status'],'SUCCEEDED')
    def test_revoke_queued_when_already_trusted_revoked(self):
        self.s.revoke('publisher');self.s.revoke('publisher')
        self.assertFalse(self.s._key_allowed_tx('publisher'))

if __name__=='__main__':unittest.main()
