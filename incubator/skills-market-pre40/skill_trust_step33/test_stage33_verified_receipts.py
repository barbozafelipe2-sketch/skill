import hashlib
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
from signed_runtime_bridge import SignedSupervisedWorker
from stage33_verified_receipts import VerifiedReceiptStore,sign_receipt
M=json.loads((pathlib.Path(__file__).parent/'skill_contract_v01'/'manifest.example.json').read_text())
M['output_schema']['properties']['contribution']['type']='string'

class VerifiedTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.path=str(pathlib.Path(self.tmp.name)/'s.sqlite')
        self.pub=Ed25519PrivateKey.generate();self.trust={'publisher':self.pub.public_key()}
        self.secret=b'v'*32;self.next_secret=b'x'*32
        self.secrets={('api.example.test','key-v1'):self.secret,('api.example.test','key-v2'):self.next_secret}
        self.s=VerifiedReceiptStore(self.path,self.trust,self.secrets,'market-staging')
        blob=create({'manifest.json':json.dumps(M).encode()},M['skill_id'],M['version'],'publisher',self.pub)
        self.s.install_signed(blob);self.s.activate('commercial','tenantA',M['skill_id'],M['version'])
        self.s.configure_budget('tenantA','commercial',M['skill_id'],0)
        self.s.register_receipt_key('api.example.test','key-v1','ACTIVE')
        self.s.register_receipt_key('api.example.test','key-v2','PENDING')
        self.op=self._run()
        self.s.bind_destination(self.op,'tenantA','commercial','api.example.test')
    def tearDown(self):self.s.close();self.tmp.cleanup()
    def _run(self):
        p=dict(operation_id=str(uuid.uuid4()),tenant_id='tenantA',realm='commercial',
            skill_id=M['skill_id'],version=M['version'],manifest_sha256=canonical_hash(M),
            estimated_cost_usd='0',idempotency_key=str(uuid.uuid4()))
        op=self.s.enqueue(p,{'revenue':100,'variable_cost':30})[0]
        w=SignedSupervisedWorker(self.s,{(M['skill_id'],M['version']):(M,'skill_unit_economics')},
            limits=Limits(wall_seconds=3),heartbeat_interval=.1,lease_ttl=2)
        self.assertIsNotNone(w.work_once('w')[1]);return op
    def claim(self):return self.s.claim_delivery(self.op,'tenantA','commercial')
    def evidence(self,claim,key='key-v1',secret=None,**overrides):
        data=dict(audience='market-staging',delivery_key=claim['delivery_key'],
                  destination='api.example.test',issued_at=int(time.time()),key_id=key,
                  nonce=claim['token'],payload_sha256=self.s.get_delivery(self.op,'tenantA','commercial')['payload_sha256'],
                  receipt='remote-receipt-123',status='DELIVERED')
        data.update(overrides)
        return sign_receipt(data,secret or self.secrets[('api.example.test',key)])
    def test_success(self):
        c=self.claim();self.assertTrue(self.s.confirm_signed_receipt(c,'tenantA','commercial',self.evidence(c)))
        self.assertEqual(self.s.get_delivery(self.op,'tenantA','commercial')['status'],'DELIVERED')
    def test_replay_rejected(self):
        c=self.claim();e=self.evidence(c);self.s.confirm_signed_receipt(c,'tenantA','commercial',e)
        with self.assertRaises(PermissionError):self.s.confirm_signed_receipt(c,'tenantA','commercial',e)
        self.assertEqual(self.s.db.execute('SELECT COUNT(*) FROM stage33_receipt_nonces').fetchone()[0],1)
    def test_bad_signature_rejected(self):
        c=self.claim();e=self.evidence(c);e['hmac']='0'*64
        with self.assertRaises(PermissionError):self.s.confirm_signed_receipt(c,'tenantA','commercial',e)
    def test_revoked_publisher_rejected(self):
        c=self.claim();e=self.evidence(c);self.s.revoke('publisher')
        with self.assertRaises(PermissionError):self.s.confirm_signed_receipt(c,'tenantA','commercial',e)
    def test_revoked_remote_key_rejected(self):
        c=self.claim();e=self.evidence(c);self.s.revoke_receipt_key('api.example.test','key-v1')
        with self.assertRaises(PermissionError):self.s.confirm_signed_receipt(c,'tenantA','commercial',e)
    def test_key_rotation_verify_only(self):
        c=self.claim();e=self.evidence(c)
        self.s.activate_receipt_key('api.example.test','key-v2')
        self.assertTrue(self.s.confirm_signed_receipt(c,'tenantA','commercial',e))
    def test_second_key_active(self):
        self.s.activate_receipt_key('api.example.test','key-v2')
        c=self.claim();e=self.evidence(c,key='key-v2')
        self.assertTrue(self.s.confirm_signed_receipt(c,'tenantA','commercial',e))
    def test_key_substitution_denied(self):
        self.s.receipt_secrets[('api.example.test','key-v1')]=b'changed'*6
        with self.assertRaises(PermissionError):self.s.register_receipt_key('api.example.test','key-v1')
    def test_destination_pinned(self):
        with self.assertRaises(PermissionError):self.s.bind_destination(self.op,'tenantA','commercial','other.test')
    def test_foreign_tenant_denied(self):
        c=self.claim();e=self.evidence(c)
        with self.assertRaises(PermissionError):self.s.confirm_signed_receipt(c,'other','commercial',e)
    def test_stale_receipt(self):
        c=self.claim();e=self.evidence(c,issued_at=int(time.time())-500)
        with self.assertRaises(PermissionError):self.s.confirm_signed_receipt(c,'tenantA','commercial',e)
    def test_unknown_audience(self):
        c=self.claim();e=self.evidence(c,audience='other')
        with self.assertRaises(PermissionError):self.s.confirm_signed_receipt(c,'tenantA','commercial',e)
    def test_nonce_substitution(self):
        c=self.claim();e=self.evidence(c,nonce='different')
        with self.assertRaises(PermissionError):self.s.confirm_signed_receipt(c,'tenantA','commercial',e)
    def test_digest_tamper(self):
        c=self.claim();e=self.evidence(c,payload_sha256='b'*64)
        with self.assertRaises(PermissionError):self.s.confirm_signed_receipt(c,'tenantA','commercial',e)
    def test_no_unsigned_delivery_finalizer(self):
        self.assertFalse(hasattr(self.s,'mark_delivered'))
    def test_reconcile_uncertain_without_resend(self):
        c=self.claim();self.s.mark_ambiguous(c,'tenantA','commercial')
        cc=self.s.start_readonly_reconciliation(self.op,'tenantA','commercial','api.example.test')
        self.assertNotEqual(cc['token'],c['token'])
        self.assertTrue(self.s.confirm_signed_receipt(cc,'tenantA','commercial',self.evidence(cc)))
    def test_reopen_persists_nonce_replay_block(self):
        c=self.claim();e=self.evidence(c);self.s.confirm_signed_receipt(c,'tenantA','commercial',e)
        self.s.close();self.s=VerifiedReceiptStore(self.path,self.trust,self.secrets,'market-staging')
        with self.assertRaises(PermissionError):self.s.confirm_signed_receipt(c,'tenantA','commercial',e)
        self.assertEqual(self.s.db.execute('SELECT COUNT(*) FROM stage33_receipt_nonces').fetchone()[0],1)
    def test_fail_closed_db_write_error(self):
        c=self.claim();e=self.evidence(c)
        self.s.db.execute('DROP TABLE stage33_receipt_nonces')
        with self.assertRaises(Exception):self.s.confirm_signed_receipt(c,'tenantA','commercial',e)
        self.assertEqual(self.s.get_delivery(self.op,'tenantA','commercial')['status'],'CLAIMED')

if __name__=='__main__':unittest.main()
