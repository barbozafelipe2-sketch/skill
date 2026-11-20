"""Pre-40 secure commit tests. No external services or production writes."""
import hashlib
import sqlite3
import tempfile
import time
import unittest
from pathlib import Path
from contextlib import closing
from dataclasses import replace
import multiprocessing
from concurrent.futures import ThreadPoolExecutor

from durable_outbox import dispatch_one
from key_rotation import KeyPolicyStore
from remote_reconciliation import RemoteLookup, reconcile_one
from rotating_evidence_client import (PolicyBoundSignedEvidenceAdapter, VerifiedRemoteLookup)
from secure_reconciliation import SecuredReconciliationStore, secure_reconcile_one
from verified_recipient import VerifiedRecipient

REQ = b'Q'*32
RESP = b'Y'*32


def authorize(op, actor, *extra):
    return actor == 'authorized-operator' and op in ('provision','rotate','revoke')


class AmbiguousSink:
    supports_idempotency=True
    def publish(self, payload, *, idempotency_key):
        raise TimeoutError('remote outcome unknown')


def _finalize_from_process(path, claim, proof, result_queue):
    keys=KeyPolicyStore(path,authorizer=authorize)
    store=SecuredReconciliationStore(path,keys=keys,provider='vendor',audience='market',
                                    credential_resolver=lambda p,k:RESP)
    try:
        result_queue.put(store.finish_verified(claim,proof).status)
    except Exception as exc:
        result_queue.put('ERROR:'+type(exc).__name__)


class SecureCommitTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path=str(Path(self.tmp.name)/'client.sqlite')
        self.remote_path=str(Path(self.tmp.name)/'remote.sqlite')
        self.keys=KeyPolicyStore(self.path,authorizer=authorize)
        self.remote_keys=KeyPolicyStore(self.remote_path,authorizer=authorize)
        self.s=SecuredReconciliationStore(self.path,keys=self.keys,provider='vendor',audience='market',
               credential_resolver=lambda p,k:{('RESPONSE_VERIFY','response-1'):RESP}[(p,k)])
        self.s.register_publisher('publisher','public-key-fixed')
        self.s.submit('job1','publisher')
        claim=self.s.claim('job1')
        self.assertTrue(self.s.complete(claim,'persisted result'))
        self.delivery=self.s.enqueue('job1')
        self.assertEqual(dispatch_one(self.s,self.delivery,AmbiguousSink()).status,'UNCERTAIN')
        with self.s._conn() as c:
            row=c.execute('SELECT * FROM delivery_outbox WHERE delivery_id=?',(self.delivery,)).fetchone()
            self.key=row['idempotency_key']; self.sha=row['payload_sha256']
        self._install(self.keys,'REQUEST_SIGN','request-1',REQ)
        self._install(self.keys,'RESPONSE_VERIFY','response-1',RESP)
        self._install(self.remote_keys,'REQUEST_VERIFY','request-1',REQ)
        self._install(self.remote_keys,'RESPONSE_SIGN','response-1',RESP)
        self.recipient=VerifiedRecipient(policies=self.remote_keys,provider='vendor',audience='market',
               secret_resolver=lambda p,k:{('REQUEST_VERIFY','request-1'):REQ,
                                           ('RESPONSE_SIGN','response-1'):RESP}[(p,k)],
               status_lookup=lambda k: RemoteLookup('DELIVERED',k,self.sha,'receipt-123'),
               clock=time.time)

    def _install(self,store,purpose,kid,secret):
        store.provision(provider='vendor',audience='market',purpose=purpose,key_id=kid,secret=secret,
                        actor='authorized-operator')
        store.rotate(provider='vendor',audience='market',purpose=purpose,key_id=kid,
                     actor='authorized-operator',now=time.time())

    def client(self,transport=None,nonce=None):
        secrets={('REQUEST_SIGN','request-1'):REQ,('RESPONSE_VERIFY','response-1'):RESP}
        return PolicyBoundSignedEvidenceAdapter(key_store=self.keys,
            secret_resolver=lambda p,k:secrets[p,k],
            endpoint='https://evidence.example.org/v1/delivery-status',
            allowed_host='evidence.example.org',provider='vendor',audience='market',
            transport=transport or (lambda url,headers,timeout,max_bytes:self.recipient.handle(
                method='GET',url=url,headers=headers)),
            nonce_factory=(lambda:nonce) if nonce else None, timeout_seconds=1)

    def test_authenticated_full_commit(self):
        r=secure_reconcile_one(self.s,self.delivery,self.client())
        self.assertEqual(r.status,'DELIVERED')
        self.assertEqual(self.s.trusted_receipt(self.delivery),'receipt-123')
        self.assertTrue(self.s.verify_audit_chain(self.delivery))

    def test_missing_status_is_not_retried(self):
        self.recipient.status_lookup=lambda k: RemoteLookup('NOT_FOUND',k)
        r=secure_reconcile_one(self.s,self.delivery,self.client())
        self.assertEqual(r.status,'QUARANTINED')
        self.assertIsNone(self.s.trusted_receipt(self.delivery))

    def test_bare_legacy_sink_cannot_finalize_secure_store(self):
        class Forged:
            supports_reconciliation=True
            read_only_lookup=True
            def lookup(self,*,idempotency_key):
                return RemoteLookup('DELIVERED',idempotency_key,self.sha,'forged')
        sink=Forged(); sink.sha=self.sha
        with self.assertRaises(PermissionError):
            secure_reconcile_one(self.s,self.delivery,sink)
        with self.assertRaises(PermissionError):
            reconcile_one(self.s,self.delivery,sink)
        self.assertIsNone(self.s.trusted_receipt(self.delivery))

    def test_direct_finish_denied_even_with_signed_proof(self):
        claim=self.s.start_reconciliation(self.delivery)
        proof=self.client().lookup(idempotency_key=self.key)
        self.assertIsInstance(proof,VerifiedRemoteLookup)
        with self.assertRaises(PermissionError):
            self.s.finish_reconciliation(claim,proof)
        self.assertEqual(self.s.finish_verified(claim,proof).status,'DELIVERED')

    def test_unverified_claim_remains_quarantined(self):
        claim=self.s.start_reconciliation(self.delivery)
        evidence=RemoteLookup('DELIVERED',self.key,self.sha,'forged')
        out=self.s.finish_verified(claim,evidence)
        self.assertEqual((out.status,out.reason),('QUARANTINED','UNTRUSTED_OR_REVOKED_SIGNED_EVIDENCE'))

    def test_response_key_revoked_between_verification_and_commit(self):
        claim=self.s.start_reconciliation(self.delivery)
        proof=self.client().lookup(idempotency_key=self.key)
        self.keys.revoke(provider='vendor',audience='market',purpose='RESPONSE_VERIFY',
                         key_id='response-1',actor='authorized-operator')
        r=self.s.finish_verified(claim,proof)
        self.assertEqual(r.status,'QUARANTINED')
        self.assertIsNone(self.s.trusted_receipt(self.delivery))

    def test_request_key_revoked_between_verification_and_commit(self):
        claim=self.s.start_reconciliation(self.delivery)
        proof=self.client().lookup(idempotency_key=self.key)
        self.keys.revoke(provider='vendor',audience='market',purpose='REQUEST_SIGN',
                         key_id='request-1',actor='authorized-operator')
        r=self.s.finish_verified(claim,proof)
        self.assertEqual(r.status,'QUARANTINED')

    def test_publisher_revoked_during_transport(self):
        def delayed(url,headers,timeout,max_bytes):
            response=self.recipient.handle(method='GET',url=url,headers=headers)
            self.s.revoke('publisher')
            return response
        r=secure_reconcile_one(self.s,self.delivery,self.client(transport=delayed))
        self.assertEqual(r.status,'QUARANTINED')
        self.assertIsNone(self.s.trusted_receipt(self.delivery))

    def test_mismatched_database_rejected(self):
        with self.assertRaises(ValueError):
            SecuredReconciliationStore(str(Path(self.tmp.name)/'other.sqlite'),
                                       keys=self.keys,provider='vendor',audience='market',
                                       credential_resolver=lambda p,k:RESP)

    def test_mismatched_policy_bound_adapter_rejected(self):
        foreign=self.client()
        foreign._key_store=self.remote_keys
        with self.assertRaises(PermissionError):secure_reconcile_one(self.s,self.delivery,foreign)

    def test_no_lease_conflict_and_no_repeat(self):
        self.assertEqual(secure_reconcile_one(self.s,self.delivery,self.client()).status,'DELIVERED')
        self.assertEqual(secure_reconcile_one(self.s,self.delivery,self.client()).status,'NOT_CLAIMED')

    def test_reused_request_nonce_fails_closed(self):
        client=self.client(nonce='f'*32)
        proof=client.lookup(idempotency_key=self.key)
        self.assertIsInstance(proof,VerifiedRemoteLookup)
        with self.assertRaises(Exception):client.lookup(idempotency_key=self.key)

    def test_expired_lease_cannot_finalize(self):
        claim=self.s.start_reconciliation(self.delivery)
        proof=self.client().lookup(idempotency_key=self.key)
        with self.s._conn() as c:
            c.execute('UPDATE reconciliation_leases SET lease_until=1 WHERE delivery_id=?',(self.delivery,))
        self.assertEqual(self.s.finish_verified(claim,proof).status,'STALE')
        self.assertIsNone(self.s.trusted_receipt(self.delivery))

    def test_tampered_receipt_rejected_at_commit(self):
        claim=self.s.start_reconciliation(self.delivery)
        proof=self.client().lookup(idempotency_key=self.key)
        forged=replace(proof,receipt='forged-receipt')
        out=self.s.finish_verified(claim,forged)
        self.assertEqual(out.status,'QUARANTINED')
        self.assertIsNone(self.s.trusted_receipt(self.delivery))

    def test_modified_signed_payload_rejected_at_commit(self):
        claim=self.s.start_reconciliation(self.delivery)
        proof=self.client().lookup(idempotency_key=self.key)
        forged=replace(proof,authenticated_response=proof.authenticated_response+b' ')
        out=self.s.finish_verified(claim,forged)
        self.assertEqual(out.status,'QUARANTINED')

    def test_forged_signature_rejected_at_commit(self):
        claim=self.s.start_reconciliation(self.delivery)
        proof=self.client().lookup(idempotency_key=self.key)
        forged=replace(proof,response_signature='0'*64)
        out=self.s.finish_verified(claim,forged)
        self.assertEqual((out.status,out.reason),('QUARANTINED','UNTRUSTED_OR_REVOKED_SIGNED_EVIDENCE'))

    def test_signed_nonce_mismatch_rejected_at_commit(self):
        claim=self.s.start_reconciliation(self.delivery)
        proof=self.client().lookup(idempotency_key=self.key)
        forged=replace(proof,request_nonce='0'*32)
        self.assertEqual(self.s.finish_verified(claim,forged).status,'QUARANTINED')

    def test_missing_credential_resolver_denied(self):
        with self.assertRaises(TypeError):
            SecuredReconciliationStore(self.path,keys=self.keys,provider='vendor',audience='market',
                                       credential_resolver=None)

    def test_wrong_final_verification_secret_denied(self):
        bad=SecuredReconciliationStore(self.path,keys=self.keys,provider='vendor',audience='market',
                                        credential_resolver=lambda p,k:b'wrong-secret'*3)
        claim=bad.start_reconciliation(self.delivery)
        proof=self.client().lookup(idempotency_key=self.key)
        out=bad.finish_verified(claim,proof)
        self.assertEqual(out.status,'QUARANTINED')

    def test_concurrent_finalizers_only_one_may_commit(self):
        claim=self.s.start_reconciliation(self.delivery)
        proof=self.client().lookup(idempotency_key=self.key)
        with ThreadPoolExecutor(max_workers=8) as pool:
            out=list(pool.map(lambda _:self.s.finish_verified(claim,proof),range(8)))
        self.assertEqual([x.status for x in out].count('DELIVERED'),1)
        self.assertEqual([x.status for x in out].count('STALE'),7)

    def test_one_final_commit_across_independent_processes(self):
        claim=self.s.start_reconciliation(self.delivery)
        proof=self.client().lookup(idempotency_key=self.key)
        ctx=multiprocessing.get_context('spawn')
        q=ctx.Queue()
        processes=[ctx.Process(target=_finalize_from_process,
                               args=(self.path,claim,proof,q)) for _ in range(4)]
        try:
            for p in processes:p.start()
            for p in processes:
                p.join(timeout=15)
                self.assertEqual(p.exitcode,0,'process failed or timed out')
            statuses=[q.get(timeout=3) for _ in processes]
            self.assertEqual(statuses.count('DELIVERED'),1)
            self.assertEqual(statuses.count('STALE'),3)
            self.assertTrue(self.s.verify_audit_chain(self.delivery))
        finally:
            for p in processes:
                if p.is_alive():p.terminate();p.join(timeout=2)
            q.close()

    def test_signed_evidence_replay_after_claim_is_fenced(self):
        claim=self.s.start_reconciliation(self.delivery)
        proof=self.client().lookup(idempotency_key=self.key)
        self.assertEqual(self.s.finish_verified(claim,proof).status,'DELIVERED')
        self.assertEqual(self.s.finish_verified(claim,proof).status,'STALE')

    def test_response_nonce_replay_is_blocked_across_claim_generations(self):
        claim=self.s.start_reconciliation(self.delivery)
        self.recipient.status_lookup=lambda k: RemoteLookup('UNKNOWN',k)
        proof=self.client().lookup(idempotency_key=self.key)
        self.assertEqual(self.s.finish_verified(claim,proof).status,'QUARANTINED')
        newclaim=self.s.start_reconciliation(self.delivery)
        self.assertIsNotNone(newclaim)
        replay=self.s.finish_verified(newclaim,proof)
        self.assertEqual((replay.status,replay.reason),('QUARANTINED','REPLAYED_SIGNED_EVIDENCE'))
        self.assertTrue(self.s.verify_audit_chain(self.delivery))

    def test_migration_is_idempotent(self):
        another=SecuredReconciliationStore(self.path,keys=self.keys,provider='vendor',audience='market',
                                           credential_resolver=lambda p,k:RESP)
        with another._conn() as c:
            row=c.execute('SELECT count(*) FROM sqlite_master WHERE type="table" '
                          'AND name="confirmed_response_nonces"').fetchone()
            self.assertEqual(row[0],1)

    def test_backup_restore_drill(self):
        original=self.s
        proof=self.client().lookup(idempotency_key=self.key)
        claim=original.start_reconciliation(self.delivery)
        self.assertEqual(original.finish_verified(claim,proof).status,'DELIVERED')
        backup=Path(self.tmp.name)/'backup.sqlite'
        with closing(sqlite3.connect(self.path)) as c, closing(sqlite3.connect(backup)) as b:
            c.backup(b)
        with closing(sqlite3.connect(backup)) as c:
            self.assertEqual(c.execute('PRAGMA integrity_check').fetchone()[0],'ok')
        restored=SecuredReconciliationStore(backup,keys=KeyPolicyStore(backup,authorizer=authorize),
                                            provider='vendor',audience='market',credential_resolver=lambda p,k:RESP)
        self.assertEqual(restored.trusted_receipt(self.delivery),'receipt-123')
        self.assertTrue(restored.verify_audit_chain(self.delivery))

if __name__ == '__main__': unittest.main()
