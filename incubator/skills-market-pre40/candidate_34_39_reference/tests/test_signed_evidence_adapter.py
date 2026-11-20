import hashlib
import hmac
import json
import sqlite3
import tempfile
import threading
import time
import unittest
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from durable_outbox import dispatch_one
from remote_reconciliation import ReconciliationStore
from signed_evidence_adapter import (
    SCHEMA, REQ_DOMAIN, HTTPResponse, SignedEvidenceAdapter,
    EvidenceAuthenticationError, canonical_json, sign_response, reconcile_signed_one,
)

REQ_SECRET = b'R' * 32
RESP_SECRET = b'E' * 32
ROTATED_SECRET = b'2' * 32
T = 1700000000


class Ambiguous:
    supports_idempotency = True
    def publish(self, payload, *, idempotency_key):
        raise TimeoutError('remote effect unknown')


class Server:
    def __init__(self, *, payload_sha, mode='DELIVERED'):
        self.sha = payload_sha
        self.mode = mode
        self.calls = []
        self.modify_data = lambda value: value
        self.modify_response = lambda value: value
        self.modify_headers = lambda value: value
        self.signing_key = RESP_SECRET
        self.key_id = 'r1'
        self.http_status = 200
        self.issued_at = T
        self.receipt = 'receipt-verified-1'

    def __call__(self, url, headers, timeout, max_bytes):
        self.calls.append((url, headers, timeout, max_bytes))
        assert urlsplit(url).path == '/v1/delivery-status'
        assert len(parse_qs(urlsplit(url).query)['key']) == 1
        key = parse_qs(urlsplit(url).query)['key'][0]
        assert headers['X-Skill-Request-Key-Id'] == 'q1'
        assert headers['X-Skill-Audience'] == 'skills-market'
        assert headers['X-Skill-Provider'] == 'trusted-recipient'
        req = {
            'schema': SCHEMA, 'provider': 'trusted-recipient', 'audience': 'skills-market',
            'idempotency_key': key, 'nonce': headers['X-Skill-Request-Nonce'],
            'issued_at': int(headers['X-Skill-Request-Timestamp']),
            'method': 'GET', 'path': '/v1/delivery-status',
        }
        signature = hmac.new(REQ_SECRET, REQ_DOMAIN + canonical_json(req),
                             hashlib.sha256).hexdigest()
        assert hmac.compare_digest(headers['X-Skill-Request-Signature'], signature)
        data = {
            'schema': SCHEMA, 'provider': 'trusted-recipient',
            'audience': 'skills-market', 'nonce': req['nonce'],
            'idempotency_key': key, 'issued_at': self.issued_at,
            'status': self.mode,
            'payload_sha256': self.sha if self.mode == 'DELIVERED' else None,
            'receipt': self.receipt if self.mode == 'DELIVERED' else None,
            'provider_reference': 'remote-123',
        }
        data = self.modify_data(data)
        signature = sign_response(data, self.signing_key)
        body = canonical_json(data)
        body = self.modify_response(body)
        out_headers = {
            'Content-Type': 'application/json; charset=utf-8',
            'X-Skill-Response-Key-Id': self.key_id,
            'X-Skill-Response-Signature': signature,
        }
        return HTTPResponse(self.http_status, self.modify_headers(out_headers), body)


class Stage37Tests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.store = ReconciliationStore(str(Path(tmp.name) / 'db.sqlite'))
        self.store.register_publisher('p', 'pinned-key')
        self.store.submit('j', 'p')
        self.assertTrue(self.store.complete(self.store.claim('j'), 'safe-result'))
        self.delivery_id = self.store.enqueue('j')
        with self.store._conn() as db:
            row = db.execute('SELECT idempotency_key,payload_sha256 FROM delivery_outbox '
                             'WHERE delivery_id=?', (self.delivery_id,)).fetchone()
            self.key, self.sha = row['idempotency_key'], row['payload_sha256']
        self.server = Server(payload_sha=self.sha)
        self.nonce = 'a' * 32
        self.config = dict(endpoint='https://api.example.com/v1/delivery-status',
                           allowed_host='api.example.com', provider='trusted-recipient',
                           audience='skills-market', request_key_id='q1',
                           request_secret=REQ_SECRET,
                           response_keys={'r1': RESP_SECRET},
                           transport=self.server, clock=lambda:T,
                           nonce_factory=lambda:self.nonce)

    def adapter(self, **kwargs):
        return SignedEvidenceAdapter(**{**self.config, **kwargs})

    def ambiguous(self):
        self.assertEqual(dispatch_one(self.store, self.delivery_id, Ambiguous()).status, 'UNCERTAIN')

    def test_successful_signed_remote_evidence(self):
        self.ambiguous()
        out = reconcile_signed_one(self.store, self.delivery_id, self.adapter())
        self.assertEqual((out.status, out.reason), ('DELIVERED', 'REMOTE_DELIVERED'))
        self.assertEqual(self.store.trusted_receipt(self.delivery_id), 'receipt-verified-1')
        self.assertTrue(self.store.verify_audit_chain(self.delivery_id))
        self.assertEqual(len(self.server.calls), 1)
        self.assertEqual(reconcile_signed_one(self.store, self.delivery_id, self.adapter()).status, 'NOT_CLAIMED')
        self.assertEqual(len(self.server.calls), 1)

    def test_remote_not_found_is_never_automatically_resent(self):
        self.ambiguous()
        self.server.mode = 'NOT_FOUND'
        out = reconcile_signed_one(self.store, self.delivery_id, self.adapter())
        self.assertEqual((out.status, out.reason), ('QUARANTINED', 'REMOTE_NOT_FOUND_NO_RETRY'))
        self.assertEqual(dispatch_one(self.store, self.delivery_id, Ambiguous()).status, 'NOT_CLAIMED')

    def test_signed_unknown_is_quarantined(self):
        self.ambiguous()
        self.server.mode = 'UNKNOWN'
        self.assertEqual(reconcile_signed_one(self.store, self.delivery_id, self.adapter()).status, 'QUARANTINED')

    def test_rejected_signature(self):
        self.server.signing_key = b'x' * 32
        with self.assertRaises(EvidenceAuthenticationError):
            self.adapter().lookup(idempotency_key=self.key)

    def test_unpinned_key_id(self):
        self.server.key_id = 'attacker'
        with self.assertRaises(EvidenceAuthenticationError):
            self.adapter().lookup(idempotency_key=self.key)

    def test_key_rotation_needs_explicit_pinning(self):
        self.server.signing_key = ROTATED_SECRET
        self.server.key_id = 'r2'
        with self.assertRaises(EvidenceAuthenticationError):
            self.adapter().lookup(idempotency_key=self.key)
        out = self.adapter(response_keys={'r1':RESP_SECRET,'r2':ROTATED_SECRET}).lookup(idempotency_key=self.key)
        self.assertEqual(out.status, 'DELIVERED')

    def test_tampered_signed_payload(self):
        self.server.modify_response = lambda body: body.replace(b'DELIVERED', b'NOT_FOUND')
        with self.assertRaises(EvidenceAuthenticationError):
            self.adapter().lookup(idempotency_key=self.key)

    def test_wrong_provider_with_valid_signature(self):
        self.server.modify_data = lambda d: {**d, 'provider':'different'}
        with self.assertRaises(EvidenceAuthenticationError):
            self.adapter().lookup(idempotency_key=self.key)

    def test_wrong_audience_with_valid_signature(self):
        self.server.modify_data = lambda d: {**d, 'audience':'another-project'}
        with self.assertRaises(EvidenceAuthenticationError):
            self.adapter().lookup(idempotency_key=self.key)

    def test_wrong_key_with_valid_signature(self):
        self.server.modify_data = lambda d: {**d, 'idempotency_key':'different'}
        with self.assertRaises(EvidenceAuthenticationError):
            self.adapter().lookup(idempotency_key=self.key)

    def test_replay_from_different_nonce(self):
        previous = self.server(self.config['endpoint'] + '?key=' + self.key,
                   {'X-Skill-Request-Key-Id':'q1', 'X-Skill-Audience':'skills-market',
                    'X-Skill-Provider':'trusted-recipient', 'X-Skill-Request-Nonce':self.nonce,
                    'X-Skill-Request-Timestamp':str(T),
                    'X-Skill-Request-Signature':hmac.new(REQ_SECRET, REQ_DOMAIN + canonical_json({
                        'schema':SCHEMA, 'provider':'trusted-recipient','audience':'skills-market',
                        'nonce':self.nonce,'issued_at':T,'idempotency_key':self.key,
                        'method':'GET','path':'/v1/delivery-status'}), hashlib.sha256).hexdigest()}, 5, 16384)
        self.nonce = 'b' * 32
        with self.assertRaises(EvidenceAuthenticationError):
            self.adapter(transport=lambda *_:previous).lookup(idempotency_key=self.key)

    def test_expired_signed_evidence(self):
        self.server.issued_at = T - 200
        with self.assertRaises(EvidenceAuthenticationError):
            self.adapter().lookup(idempotency_key=self.key)

    def test_signed_future_evidence(self):
        self.server.issued_at = T + 200
        with self.assertRaises(EvidenceAuthenticationError):
            self.adapter().lookup(idempotency_key=self.key)

    def test_boolean_timestamp_is_not_an_int(self):
        self.server.modify_data = lambda d: {**d, 'issued_at':True}
        with self.assertRaises(EvidenceAuthenticationError):
            self.adapter().lookup(idempotency_key=self.key)

    def test_bad_status_signed(self):
        self.server.mode = 'IN_PROGRESS'
        with self.assertRaises(EvidenceAuthenticationError):
            self.adapter().lookup(idempotency_key=self.key)

    def test_signed_not_found_with_receipt_is_rejected(self):
        self.server.mode = 'NOT_FOUND'
        self.server.modify_data = lambda d: {**d, 'receipt':'nope'}
        with self.assertRaises(EvidenceAuthenticationError):
            self.adapter().lookup(idempotency_key=self.key)

    def test_extra_or_missing_fields_are_rejected_even_if_signed(self):
        for transform in (lambda d: {**d,'ignored':1},
                          lambda d: {k:v for k,v in d.items() if k!='receipt'}):
            with self.subTest(transform=transform):
                self.server.modify_data = transform
                with self.assertRaises(EvidenceAuthenticationError):
                    self.adapter().lookup(idempotency_key=self.key)

    def test_duplicate_json_fields_fail_closed(self):
        def duplicate(b):
            return b[:-1] + b',"status":"DELIVERED"}'
        self.server.modify_response = duplicate
        with self.assertRaises(EvidenceAuthenticationError):
            self.adapter().lookup(idempotency_key=self.key)

    def test_oversized_http_body(self):
        self.server.modify_response = lambda b: b + b' ' * 20000
        with self.assertRaises(EvidenceAuthenticationError):
            self.adapter().lookup(idempotency_key=self.key)

    def test_bad_content_type(self):
        self.server.modify_headers = lambda h: {**h, 'Content-Type':'text/html'}
        with self.assertRaises(EvidenceAuthenticationError):
            self.adapter().lookup(idempotency_key=self.key)

    def test_duplicate_signature_header(self):
        self.server.modify_headers = lambda h: tuple(h.items()) + (('x-Skill-Response-Signature', 'a'*64),)
        with self.assertRaises(EvidenceAuthenticationError):
            self.adapter().lookup(idempotency_key=self.key)

    def test_no_redirect_accepted(self):
        self.server.http_status = 302
        with self.assertRaises(EvidenceAuthenticationError):
            self.adapter().lookup(idempotency_key=self.key)

    def test_invalid_external_endpoint_rejected(self):
        bad = ['http://api.example.com/v1/delivery-status',
               'https://127.0.0.1/v1/delivery-status',
               'https://localhost/v1/delivery-status',
               'https://api.example.com:8443/v1/delivery-status',
               'https://api.example.com/elsewhere',
               'https://api.example.com/v1/delivery-status?redirect=1',
               'https://attacker@api.example.com/v1/delivery-status',
               'https://api.example.com/v1/delivery-status#x',
               'https://api.example.com.evil/v1/delivery-status']
        for url in bad:
            with self.subTest(url=url), self.assertRaises(ValueError):
                self.adapter(endpoint=url)

    def test_control_characters_in_credential_header_rejected(self):
        for name, value in [('provider','valid\nInjected: evil'), ('audience','a\rb'),
                            ('request_key_id','bad\nheader')]:
            with self.subTest(name=name), self.assertRaises(ValueError):
                self.adapter(**{name:value})

    def test_reject_weak_credentials(self):
        for key in (b'short', 'text', None):
            with self.subTest(key=key), self.assertRaises(ValueError):
                self.adapter(request_secret=key)
        with self.assertRaises(ValueError):
            self.adapter(response_keys={'r1':b'weak'})

    def test_request_timeout_must_be_shorter_than_lease(self):
        self.ambiguous()
        with self.assertRaises(ValueError):
            reconcile_signed_one(self.store, self.delivery_id, self.adapter(timeout_seconds=5), lease_seconds=6)
        self.assertEqual(len(self.server.calls),0)
        with self.assertRaises(PermissionError):
            reconcile_signed_one(self.store, self.delivery_id, object())

    def test_untrusted_remote_evidence_quarantined_with_no_receipt(self):
        self.ambiguous()
        self.server.signing_key = b'F' * 32
        outcome = reconcile_signed_one(self.store, self.delivery_id, self.adapter())
        self.assertEqual((outcome.status, outcome.reason), ('QUARANTINED', 'REMOTE_LOOKUP_ERROR'))
        self.assertIsNone(self.store.trusted_receipt(self.delivery_id))
        self.assertTrue(self.store.verify_audit_chain(self.delivery_id))

    def test_revocation_during_signed_remote_lookup_blocks_commit(self):
        self.ambiguous()
        entered, proceed = threading.Event(), threading.Event()
        def blocked(*args):
            entered.set()
            self.assertTrue(proceed.wait(2))
            return self.server(*args)
        result=[]
        t=threading.Thread(target=lambda:result.append(reconcile_signed_one(
            ReconciliationStore(self.store.path), self.delivery_id,
            self.adapter(transport=blocked))))
        t.start()
        self.assertTrue(entered.wait(2))
        self.store.revoke('p')
        proceed.set()
        t.join(3)
        self.assertFalse(t.is_alive())
        self.assertEqual(result[0].reason,'REMOTE_DELIVERED_BUT_UNTRUSTED')
        self.assertIsNone(self.store.trusted_receipt(self.delivery_id))

    def test_signed_wrong_hash_rejected_by_sql_trust_gate(self):
        self.ambiguous()
        self.server.sha = 'f' * 64
        result = reconcile_signed_one(self.store, self.delivery_id, self.adapter())
        self.assertEqual(result.reason,'INVALID_REMOTE_EVIDENCE')
        self.assertIsNone(self.store.trusted_receipt(self.delivery_id))

    def test_receipt_and_request_secret_absent_from_audit(self):
        self.ambiguous()
        reconcile_signed_one(self.store, self.delivery_id, self.adapter())
        content = repr(self.store.reconciliation_audit(self.delivery_id))
        self.assertNotIn('receipt-verified-1',content)
        self.assertNotIn(REQ_SECRET.decode(),content)
        self.assertNotIn(self.key,content)


if __name__ == '__main__':
    unittest.main()
