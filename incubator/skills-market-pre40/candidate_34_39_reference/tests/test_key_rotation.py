"""Stage 38: key lifecycle, live signed recipient, durable replay protection."""
from __future__ import annotations

import hashlib
import hmac
import sqlite3
import subprocess
import sys
import tempfile
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from key_rotation import KeyPolicyError, KeyPolicyStore, ReplayDetected
from signed_evidence_adapter import SCHEMA, REQ_DOMAIN, canonical_json, EvidenceAuthenticationError
from remote_reconciliation import RemoteLookup
from rotating_evidence_client import PolicyBoundSignedEvidenceAdapter
from verified_recipient import RecipientRequestError, VerifiedRecipient

NOW = 1_700_000_000
REQ1 = b'R' * 32
REQ2 = b'S' * 32
RESP1 = b'E' * 32
RESP2 = b'F' * 32


def permit(operation, actor, provider, audience, purpose, key_id):
    return actor == 'verified-owner-session' and operation in {'provision', 'rotate', 'revoke', 'purge_nonces'}


class RotationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = str(Path(self.tmp.name) / 'keys.sqlite3')
        self.s = KeyPolicyStore(self.path, authorizer=permit)

    def provision(self, purpose='REQUEST_VERIFY', key_id='k1', secret=REQ1, **kw):
        self.s.provision(provider='provider', audience='audience', purpose=purpose, key_id=key_id,
                         secret=secret, actor='verified-owner-session', **kw)

    def rotate(self, purpose='REQUEST_VERIFY', key_id='k1', **kw):
        self.s.rotate(provider='provider', audience='audience', purpose=purpose, key_id=key_id,
                      actor='verified-owner-session', now=kw.pop('now',NOW), **kw)

    def test_provision_pending_denies_use(self):
        self.provision()
        self.assertFalse(self.s.check(provider='provider', audience='audience',purpose='REQUEST_VERIFY', key_id='k1',secret=REQ1,now=NOW,verification=True))

    def test_rotation_activates_one_signing_key(self):
        self.provision('REQUEST_SIGN')
        self.rotate('REQUEST_SIGN')
        self.assertEqual(self.s.active_id(provider='provider',audience='audience',purpose='REQUEST_SIGN',now=NOW),'k1')
        self.provision('REQUEST_SIGN', 'k2', REQ2)
        self.rotate('REQUEST_SIGN', 'k2')
        self.assertEqual(self.s.active_id(provider='provider',audience='audience',purpose='REQUEST_SIGN',now=NOW),'k2')
        self.assertFalse(self.s.check(provider='provider',audience='audience',purpose='REQUEST_SIGN',key_id='k1',secret=REQ1,now=NOW))
        self.assertTrue(self.s.check(provider='provider',audience='audience',purpose='REQUEST_SIGN',key_id='k1',secret=REQ1,now=NOW+30,verification=True))
        self.assertFalse(self.s.check(provider='provider',audience='audience',purpose='REQUEST_SIGN',key_id='k1',secret=REQ1,now=NOW+61,verification=True))

    def test_zero_grace_revokes_immediately(self):
        self.provision(); self.rotate()
        self.provision(key_id='k2',secret=REQ2)
        self.rotate(key_id='k2',grace_seconds=0)
        self.assertFalse(self.s.check(provider='provider',audience='audience',purpose='REQUEST_VERIFY',key_id='k1',secret=REQ1,now=NOW,verification=True))

    def test_key_cannot_be_reused_or_replaced(self):
        self.provision()
        with self.assertRaises(KeyPolicyError):
            self.provision(secret=REQ2)
        with self.assertRaises(KeyPolicyError):
            self.provision(key_id='k2',secret=REQ1)

    def test_rejects_unauthorized_mutation(self):
        with self.assertRaises(PermissionError):
            self.s.provision(provider='provider',audience='audience',purpose='REQUEST_VERIFY',key_id='k1',secret=REQ1,actor='forged')
        self.provision(); self.rotate()
        with self.assertRaises(PermissionError):
            self.s.revoke(provider='provider',audience='audience',purpose='REQUEST_VERIFY',key_id='k1',actor='forged')

    def test_key_revoked_across_process_reopen(self):
        self.provision(); self.rotate()
        self.s.revoke(provider='provider',audience='audience',purpose='REQUEST_VERIFY',key_id='k1',actor='verified-owner-session')
        opened = KeyPolicyStore(self.path,authorizer=permit)
        self.assertFalse(opened.check(provider='provider',audience='audience',purpose='REQUEST_VERIFY',key_id='k1',secret=REQ1,now=NOW,verification=True))
        self.assertEqual(opened.audit()[-1]['event'],'REVOKED')

    def test_rejects_invalid_clock_limits_and_short_secret(self):
        with self.assertRaises(KeyPolicyError): self.provision(secret=b'weak')
        with self.assertRaises(KeyPolicyError): self.provision(starts_at=500,expires_at=100)
        self.provision()
        with self.assertRaises(KeyPolicyError): self.rotate(grace_seconds=301)
        with self.assertRaises(KeyPolicyError): self.rotate(now=float('nan'))

    def _signed_request(self, *, nonce='a'*32, key='delivery-key', issued=NOW, secret=REQ1):
        request = dict(schema=SCHEMA,provider='provider',audience='audience',idempotency_key=key,
                       nonce=nonce, issued_at=issued, method='GET', path='/v1/delivery-status')
        signature = hmac.new(secret,REQ_DOMAIN+canonical_json(request),hashlib.sha256).hexdigest()
        return request,signature

    def test_bad_signature_does_not_reserve_nonce(self):
        self.provision(); self.rotate()
        req,signature=self._signed_request()
        args=dict(provider='provider',audience='audience',key_id='k1',secret=REQ1,request=req,now=NOW)
        with self.assertRaises(KeyPolicyError): self.s.verify_and_consume(**args,signature='0'*64)
        self.s.verify_and_consume(**args,signature=signature)
        with self.assertRaises(ReplayDetected): self.s.verify_and_consume(**args,signature=signature)

    def test_nonce_atomic_across_threads(self):
        self.provision(); self.rotate()
        req,sig=self._signed_request()
        start=threading.Barrier(8)
        def worker(_):
            start.wait()
            try:
                KeyPolicyStore(self.path,authorizer=permit).verify_and_consume(
                    provider='provider',audience='audience',key_id='k1',secret=REQ1,
                    signature=sig,request=req,now=NOW)
                return 'accepted'
            except ReplayDetected:
                return 'replayed'
        with ThreadPoolExecutor(max_workers=8) as pool:
            result=list(pool.map(worker,range(8)))
        self.assertEqual(result.count('accepted'),1)
        self.assertEqual(result.count('replayed'),7)

    def test_nonce_atomic_across_separate_python_processes(self):
        self.provision(); self.rotate()
        script = r"""
import hashlib,hmac,sys
from key_rotation import KeyPolicyStore,ReplayDetected
from signed_evidence_adapter import SCHEMA,REQ_DOMAIN,canonical_json
store=KeyPolicyStore.__new__(KeyPolicyStore)
store.path=sys.argv[1]
store._authorize=lambda *_:False
req={'schema':SCHEMA,'provider':'provider','audience':'audience',
     'idempotency_key':'delivery-key','nonce':'a'*32,'issued_at':1700000000,
     'method':'GET','path':'/v1/delivery-status'}
sig=hmac.new(b'R'*32,REQ_DOMAIN+canonical_json(req),hashlib.sha256).hexdigest()
try:
    store.verify_and_consume(provider='provider',audience='audience',key_id='k1',
         secret=b'R'*32,signature=sig,request=req,now=1700000000)
    print('accepted')
except ReplayDetected:
    print('duplicate')
"""
        def execute(_):
            p=subprocess.run([sys.executable,'-c',script,self.path],cwd=str(Path(__file__).parents[1]),
                             capture_output=True,text=True,timeout=10)
            self.assertEqual(p.returncode,0,p.stderr)
            return p.stdout.strip()
        with ThreadPoolExecutor(max_workers=6) as pool:
            results=list(pool.map(execute,range(6)))
        self.assertEqual(results.count('accepted'),1)
        self.assertEqual(results.count('duplicate'),5)

    def test_nonce_is_unique_across_key_versions(self):
        self.provision();self.rotate()
        req,sig=self._signed_request()
        self.s.verify_and_consume(provider='provider',audience='audience',key_id='k1',secret=REQ1,signature=sig,request=req,now=NOW)
        self.provision(key_id='k2',secret=REQ2);self.rotate(key_id='k2')
        req2,sig2=self._signed_request(secret=REQ2)
        with self.assertRaises(ReplayDetected):
            self.s.verify_and_consume(provider='provider',audience='audience',key_id='k2',secret=REQ2,signature=sig2,request=req2,now=NOW)

    def test_purge_retains_recent_nonces(self):
        self.provision();self.rotate()
        req,sig=self._signed_request()
        self.s.verify_and_consume(provider='provider',audience='audience',key_id='k1',secret=REQ1,signature=sig,request=req,now=NOW)
        self.assertEqual(self.s.purge_old_nonces(actor='verified-owner-session',provider='provider',audience='audience',now=NOW+1000,min_age_seconds=1000),0)
        self.assertEqual(self.s.purge_old_nonces(actor='verified-owner-session',provider='provider',audience='audience',now=NOW+1001,min_age_seconds=1000),1)


class EndToEndRotationTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.client_store=KeyPolicyStore(Path(self.tmp.name)/'client.sqlite3',authorizer=permit)
        self.server_store=KeyPolicyStore(Path(self.tmp.name)/'server.sqlite3',authorizer=permit)
        self.current=NOW
        self.csecrets={('REQUEST_SIGN','rq1'):REQ1,('RESPONSE_VERIFY','rs1'):RESP1,
                       ('REQUEST_SIGN','rq2'):REQ2,('RESPONSE_VERIFY','rs2'):RESP2}
        self.ssecrets={('REQUEST_VERIFY','rq1'):REQ1,('RESPONSE_SIGN','rs1'):RESP1,
                       ('REQUEST_VERIFY','rq2'):REQ2,('RESPONSE_SIGN','rs2'):RESP2}
        for store,purpose,kid,secret in [
            (self.client_store,'REQUEST_SIGN','rq1',REQ1),
            (self.client_store,'RESPONSE_VERIFY','rs1',RESP1),
            (self.server_store,'REQUEST_VERIFY','rq1',REQ1),
            (self.server_store,'RESPONSE_SIGN','rs1',RESP1),
        ]:
            store.provision(provider='provider',audience='audience',purpose=purpose,key_id=kid,
                            secret=secret,actor='verified-owner-session')
            store.rotate(provider='provider',audience='audience',purpose=purpose,key_id=kid,
                         now=NOW,actor='verified-owner-session')
        self.lookups=0
        self.nonce_counter=0
        self.server=self._server()

    def _server(self):
        return VerifiedRecipient(policies=self.server_store,provider='provider',audience='audience',
             secret_resolver=lambda purpose,kid:self.ssecrets[purpose,kid],
             status_lookup=self._lookup,clock=lambda:self.current)

    def _lookup(self,key):
        self.lookups+=1
        return RemoteLookup('DELIVERED',key,'a'*64,'receipt-confirmed')

    def _nonce(self):
        self.nonce_counter+=1
        return format(self.nonce_counter,'032x')

    def _client(self,transport=None,nonce_factory=None):
        return PolicyBoundSignedEvidenceAdapter(
             key_store=self.client_store,secret_resolver=lambda purpose,kid:self.csecrets[purpose,kid],
             endpoint='https://example.org/v1/delivery-status',allowed_host='example.org',
             provider='provider',audience='audience',clock=lambda:self.current,
             transport=transport or (lambda url,headers,timeout,max_bytes:self.server.handle(method='GET',url=url,headers=headers)),
             nonce_factory=nonce_factory or self._nonce)

    def test_signed_lookup_full_round_trip(self):
        out=self._client().lookup(idempotency_key='ref123')
        self.assertEqual((out.status,out.receipt),('DELIVERED','receipt-confirmed'))
        self.assertEqual(self.lookups,1)

    def test_replay_denies_second_lookup(self):
        client=self._client(nonce_factory=lambda:'1'*32)
        self.assertEqual(client.lookup(idempotency_key='ref').status,'DELIVERED')
        with self.assertRaises(RecipientRequestError):client.lookup(idempotency_key='ref')
        self.assertEqual(self.lookups,1)

    def test_invalid_request_signature_denies_lookup(self):
        def tamper(url,headers,timeout,max_bytes):
            headers=dict(headers);headers['X-Skill-Request-Signature']='0'*64
            return self.server.handle(method='GET',url=url,headers=headers)
        with self.assertRaises(RecipientRequestError):self._client(transport=tamper).lookup(idempotency_key='ref')
        self.assertEqual(self.lookups,0)

    def test_response_key_rotation_is_accepted_when_pinned(self):
        self._rotate_response()
        self.assertEqual(self._client().lookup(idempotency_key='ref').status,'DELIVERED')

    def _rotate_response(self):
        for store,purpose in ((self.client_store,'RESPONSE_VERIFY'),(self.server_store,'RESPONSE_SIGN')):
            store.provision(provider='provider',audience='audience',purpose=purpose,key_id='rs2',secret=RESP2,actor='verified-owner-session')
            store.rotate(provider='provider',audience='audience',purpose=purpose,key_id='rs2',now=NOW,actor='verified-owner-session')

    def test_response_revoked_during_remote_lookup_rejected(self):
        def revoke_before_return(url,headers,timeout,max_bytes):
            response=self.server.handle(method='GET',url=url,headers=headers)
            self.client_store.revoke(provider='provider',audience='audience',purpose='RESPONSE_VERIFY',key_id='rs1',actor='verified-owner-session')
            return response
        with self.assertRaises(EvidenceAuthenticationError):
            self._client(transport=revoke_before_return).lookup(idempotency_key='ref')
        self.assertEqual(self.lookups,1)

    def test_request_revoked_mid_lookup_rejected(self):
        def revoke_before_return(url,headers,timeout,max_bytes):
            response=self.server.handle(method='GET',url=url,headers=headers)
            self.client_store.revoke(provider='provider',audience='audience',purpose='REQUEST_SIGN',key_id='rq1',actor='verified-owner-session')
            return response
        with self.assertRaises(EvidenceAuthenticationError):
            self._client(transport=revoke_before_return).lookup(idempotency_key='ref')

    def test_request_key_rotation_signed_roundtrip(self):
        for store,purpose in ((self.client_store,'REQUEST_SIGN'),(self.server_store,'REQUEST_VERIFY')):
            store.provision(provider='provider',audience='audience',purpose=purpose,key_id='rq2',secret=REQ2,actor='verified-owner-session')
            store.rotate(provider='provider',audience='audience',purpose=purpose,key_id='rq2',now=NOW,actor='verified-owner-session')
        self.assertEqual(self._client().lookup(idempotency_key='ref').status,'DELIVERED')

    def test_verified_recipient_rejects_wrong_method(self):
        with self.assertRaises(RecipientRequestError):
            self.server.handle(method='POST',url='/v1/delivery-status?key=test',headers={})

    def test_stale_request_denied_before_authoritative_lookup(self):
        def delay_before_receive(url,headers,timeout,max_bytes):
            self.current=NOW+1000
            return self.server.handle(method='GET',url=url,headers=headers)
        with self.assertRaises(RecipientRequestError):
            self._client(transport=delay_before_receive).lookup(idempotency_key='stale')
        self.assertEqual(self.lookups,0)

if __name__ == '__main__':
    unittest.main()
