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
from stage33_verified_receipts import VerifiedReceiptStore
from host_authenticated_gateway import HostTokens, AuthenticatedSkillGateway

M=json.loads((pathlib.Path(__file__).parent/'skill_contract_v01'/'manifest.example.json').read_text())
M['output_schema']['properties']['contribution']['type']='string'

class AuthGatewayTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.path=str(pathlib.Path(self.tmp.name)/'db.sqlite')
        self.key=Ed25519PrivateKey.generate()
        self.store=VerifiedReceiptStore(self.path,{'pub':self.key.public_key()}, {('receiver.test','v1'):b's'*32},'market-test')
        blob=create({'manifest.json':json.dumps(M).encode()},M['skill_id'],M['version'],'pub',self.key)
        self.store.install_signed(blob)
        self.store.activate('commercial','tenantA',M['skill_id'],M['version'])
        self.store.configure_budget('tenantA','commercial',M['skill_id'],0)
        self.auth=HostTokens(b'host-internal-authorization-test-only!'*2,self.path)
        self.gw=AuthenticatedSkillGateway(self.store,self.auth)
        plan=dict(operation_id=str(uuid.uuid4()),tenant_id='tenantA',realm='commercial',skill_id=M['skill_id'],version=M['version'],manifest_sha256=canonical_hash(M),estimated_cost_usd='0',idempotency_key=str(uuid.uuid4()))
        self.op=self.store.enqueue(plan,{'revenue':100,'variable_cost':30})[0]
        self.tok=self.auth.mint('tenantA','commercial',['jobs:read','jobs:submit','delivery:operate'])
    def tearDown(self):self.store.close();self.tmp.cleanup()
    def test_own_scope_visible(self):
        self.assertEqual(self.gw.status(self.tok,self.op)['id'],self.op)
    def test_foreign_tenant_hidden(self):
        foreign=self.auth.mint('tenantB','commercial',['jobs:read','jobs:submit'])
        self.assertIsNone(self.gw.status(foreign,self.op))
        self.assertEqual(self.gw.cancel(foreign,self.op),'NOT_FOUND')
    def test_other_realm_hidden(self):
        foreign=self.auth.mint('tenantA','private',['jobs:read'])
        self.assertIsNone(self.gw.status(foreign,self.op))
    def test_scope_denied(self):
        viewer=self.auth.mint('tenantA','commercial',['jobs:read'])
        with self.assertRaises(PermissionError):self.gw.cancel(viewer,self.op)
    def test_invalid_signature(self):
        first,second=self.tok.split('.')
        tampered=first+'.'+('a' if second[0]!='a' else 'b')+second[1:]
        with self.assertRaises(PermissionError):self.gw.status(tampered,self.op)
    def test_expired(self):
        old=self.auth.mint('tenantA','commercial',['jobs:read'],ttl=20,now=int(time.time())-40)
        with self.assertRaises(PermissionError):self.gw.status(old,self.op)
    def test_wrong_audience(self):
        other=HostTokens(b'host-internal-authorization-test-only!'*2,self.path,audience='evil')
        with self.assertRaises(PermissionError):self.auth.verify(other.mint('tenantA','commercial',['jobs:read']),'jobs:read')
    def test_revoked_token_persists(self):
        self.auth.revoke(self.tok)
        with self.assertRaises(PermissionError):self.gw.status(self.tok,self.op)
        fresh=HostTokens(b'host-internal-authorization-test-only!'*2,self.path)
        with self.assertRaises(PermissionError):fresh.verify(self.tok,'jobs:read')
    def test_unprovisioned_env_fail_closed(self):
        import os
        from unittest.mock import patch
        with patch.dict(os.environ, {'SKILLS_MARKET_AUTH_SECRET_B64':''}):
            with self.assertRaises(RuntimeError):HostTokens.from_env(self.path)
    def test_client_cannot_claim_as_owner_without_scope(self):
        viewer=self.auth.mint('tenantA','commercial',['jobs:read'])
        with self.assertRaises(PermissionError):self.gw.claim_delivery(viewer,self.op)
    def test_user_provided_tenant_cannot_override(self):
        self.assertIsNone(self.gw.status(self.tok,'different-operation'))
        self.assertFalse(hasattr(self.gw, 'get'))

if __name__=='__main__':unittest.main()

# Extra adversarial check: a token with only delivery privilege must be revocable.
def _test_revoke_without_jobs_read(self):
    token=self.auth.mint('tenantA','commercial',['delivery:operate'])
    self.auth.revoke(token)
    with self.assertRaises(PermissionError):self.auth.verify(token,'delivery:operate')
AuthGatewayTests.test_revoke_only_delivery_token = _test_revoke_without_jobs_read
