import hashlib
import sys
import sqlite3
import tempfile
import threading
import time
import unittest
from pathlib import Path
from contextlib import closing

from durable_outbox import dispatch_one
from revocable_jobs import run_job
from remote_reconciliation import (ReconciliationStore, RemoteLookup,
                                   ReconcileClaim, reconcile_one)


class AmbiguousSink:
    supports_idempotency = True
    def publish(self, payload, *, idempotency_key):
        raise TimeoutError('unknown remote outcome')


class LookupSink:
    supports_reconciliation = True
    read_only_lookup = True
    def __init__(self, resolver):
        self.resolver = resolver
        self.lookups = 0
        self.publishes = 0
        self.lock = threading.Lock()

    def lookup(self, *, idempotency_key):
        with self.lock:
            self.lookups += 1
        return self.resolver(idempotency_key)

    def publish(self, payload, *, idempotency_key):
        self.publishes += 1
        raise AssertionError('reconciliation must never publish')


class Stage36Tests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = str(Path(self.tmp.name) / 'state.sqlite3')
        self.s = ReconciliationStore(self.path)
        self.s.register_publisher('publisher', 'public-key-fixed')
        self.s.submit('job1', 'publisher')
        claim = self.s.claim('job1')
        self.assertTrue(self.s.complete(claim, 'result-secret'))
        self.d = self.s.enqueue('job1')
        with self.s._conn() as c:
            self.key = c.execute('SELECT idempotency_key FROM delivery_outbox WHERE delivery_id=?',
                                 (self.d,)).fetchone()['idempotency_key']
            self.sha = c.execute('SELECT payload_sha256 FROM delivery_outbox WHERE delivery_id=?',
                                 (self.d,)).fetchone()['payload_sha256']

    def ambiguous(self):
        self.assertEqual(dispatch_one(self.s, self.d, AmbiguousSink()).status, 'UNCERTAIN')

    def lookup(self, status='DELIVERED', **kw):
        def resolve(key):
            data = dict(status=status, idempotency_key=key,
                        payload_sha256=self.sha if status == 'DELIVERED' else None,
                        receipt='receipt-1' if status == 'DELIVERED' else None)
            data.update(kw)
            return RemoteLookup(**data)
        return LookupSink(resolve)

    def test_full_pipeline_subprocess_to_reconciliation(self):
        self.s.submit('job-pipeline', 'publisher')
        outcome = run_job(self.s, 'job-pipeline', [sys.executable, '-c', 'print("audit-safe")'])
        self.assertEqual(outcome.status, 'COMPLETED')
        delivery = self.s.enqueue('job-pipeline')
        self.assertEqual(dispatch_one(self.s, delivery, AmbiguousSink()).status, 'UNCERTAIN')
        with self.s._conn() as c:
            row = c.execute('SELECT idempotency_key,payload_sha256 FROM delivery_outbox WHERE delivery_id=?',
                            (delivery,)).fetchone()
        sink = LookupSink(lambda k: RemoteLookup('DELIVERED', k, row['payload_sha256'], 'remote-evidence'))
        self.assertEqual(reconcile_one(self.s, delivery, sink).status, 'DELIVERED')
        self.assertEqual(sink.publishes, 0)
        self.assertEqual(self.s.trusted_receipt(delivery), 'remote-evidence')

    def test_nonexistent_delivery_never_invokes_lookup(self):
        sink = self.lookup()
        self.assertEqual(reconcile_one(self.s, 'no-such-delivery', sink).status, 'NOT_CLAIMED')
        self.assertEqual(sink.lookups, 0)

    def test_reconcile_delivered_without_resending(self):
        self.ambiguous()
        sink = self.lookup()
        out = reconcile_one(self.s, self.d, sink)
        self.assertEqual(out.status, 'DELIVERED')
        self.assertEqual(sink.lookups, 1)
        self.assertEqual(sink.publishes, 0)
        self.assertEqual(self.s.trusted_receipt(self.d), 'receipt-1')
        self.assertEqual(reconcile_one(self.s, self.d, sink).status, 'NOT_CLAIMED')
        self.assertEqual(sink.lookups, 1)
        self.assertTrue(self.s.verify_audit_chain(self.d))

    def test_not_found_requires_review_not_resend(self):
        self.ambiguous()
        sink = self.lookup('NOT_FOUND')
        o = reconcile_one(self.s, self.d, sink)
        self.assertEqual((o.status, o.reason), ('QUARANTINED', 'REMOTE_NOT_FOUND_NO_RETRY'))
        self.assertEqual(sink.publishes, 0)
        self.assertEqual(dispatch_one(self.s, self.d, AmbiguousSink()).status, 'NOT_CLAIMED')

    def test_unknown_remains_quarantined(self):
        self.ambiguous()
        self.assertEqual(reconcile_one(self.s, self.d, self.lookup('UNKNOWN')).status, 'QUARANTINED')
        self.assertIsNone(self.s.trusted_receipt(self.d))

    def test_wrong_key_cannot_confirm(self):
        self.ambiguous()
        o = reconcile_one(self.s, self.d, self.lookup(idempotency_key='another-key'))
        self.assertEqual(o.reason, 'INVALID_REMOTE_EVIDENCE')

    def test_wrong_digest_cannot_confirm(self):
        self.ambiguous()
        o = reconcile_one(self.s, self.d, self.lookup(payload_sha256='f' * 64))
        self.assertEqual(o.reason, 'INVALID_REMOTE_EVIDENCE')

    def test_missing_or_oversize_receipt_cannot_confirm(self):
        for receipt in (None, '', 'x' * 513):
            with self.subTest(length=None if receipt is None else len(receipt)):
                s = ReconciliationStore(str(Path(self.tmp.name) / f'x{hashlib.sha256(repr(receipt).encode()).hexdigest()}.sqlite'))
                s.register_publisher('publisher', 'key')
                s.submit('a', 'publisher')
                self.assertTrue(s.complete(s.claim('a'), 'data'))
                d = s.enqueue('a')
                self.assertEqual(dispatch_one(s, d, AmbiguousSink()).status, 'UNCERTAIN')
                with s._conn() as c:
                    row = c.execute('SELECT idempotency_key,payload_sha256 FROM delivery_outbox WHERE delivery_id=?', (d,)).fetchone()
                sink = LookupSink(lambda key: RemoteLookup('DELIVERED', key, row['payload_sha256'], receipt))
                self.assertEqual(reconcile_one(s, d, sink).reason, 'INVALID_REMOTE_EVIDENCE')

    def test_invalid_status_cannot_confirm(self):
        self.ambiguous()
        self.assertEqual(reconcile_one(self.s, self.d, self.lookup('PENDING')).reason, 'INVALID_REMOTE_EVIDENCE')

    def test_invalid_combination_not_found_with_receipt(self):
        self.ambiguous()
        self.assertEqual(reconcile_one(self.s, self.d, self.lookup('NOT_FOUND', receipt='fake')).reason, 'INVALID_REMOTE_EVIDENCE')

    def test_remote_exception_is_quarantined(self):
        self.ambiguous()
        sink = LookupSink(lambda _: (_ for _ in ()).throw(TimeoutError('remote down')))
        self.assertEqual(reconcile_one(self.s, self.d, sink).reason, 'REMOTE_LOOKUP_ERROR')

    def test_revoke_before_lookup_prevents_delivery(self):
        self.ambiguous()
        self.s.revoke('publisher')
        out = reconcile_one(self.s, self.d, self.lookup())
        self.assertEqual(out.reason, 'REMOTE_DELIVERED_BUT_UNTRUSTED')
        self.assertIsNone(self.s.trusted_receipt(self.d))

    def test_revoke_during_lookup_prevents_delivery(self):
        self.ambiguous()
        entered, release = threading.Event(), threading.Event()
        def delayed(key):
            entered.set()
            self.assertTrue(release.wait(3))
            return RemoteLookup('DELIVERED', key, self.sha, 'receipt-post-revoke')
        sink = LookupSink(delayed)
        outcomes = []
        t = threading.Thread(target=lambda: outcomes.append(reconcile_one(self.s, self.d, sink)))
        t.start()
        self.assertTrue(entered.wait(3))
        self.s.revoke('publisher')
        release.set()
        t.join(3)
        self.assertFalse(t.is_alive())
        self.assertEqual(outcomes[0].reason, 'REMOTE_DELIVERED_BUT_UNTRUSTED')
        self.assertIsNone(self.s.trusted_receipt(self.d))

    def test_payload_modified_while_remote_lookup_in_flight(self):
        self.ambiguous()
        entered, release = threading.Event(), threading.Event()
        def delayed(key):
            entered.set()
            self.assertTrue(release.wait(3))
            return RemoteLookup('DELIVERED', key, self.sha, 'valid')
        results = []
        t = threading.Thread(target=lambda:results.append(reconcile_one(self.s, self.d, LookupSink(delayed))))
        t.start()
        self.assertTrue(entered.wait(3))
        with closing(sqlite3.connect(self.path)) as c, c:
            c.execute("UPDATE jobs SET result_text='tampered' WHERE job_id='job1'")
        release.set()
        t.join(3)
        self.assertEqual(results[0].reason, 'REMOTE_DELIVERED_BUT_UNTRUSTED')

    def test_ready_cannot_be_reconciled(self):
        sink = self.lookup()
        self.assertEqual(reconcile_one(self.s, self.d, sink).status, 'NOT_CLAIMED')
        self.assertEqual(sink.lookups, 0)

    def test_inflight_claim_must_wait_until_lease(self):
        self.s.claim_delivery(self.d, lease_seconds=4)
        sink = self.lookup()
        self.assertEqual(reconcile_one(self.s, self.d, sink).status, 'NOT_CLAIMED')
        self.assertEqual(sink.lookups, 0)

    def test_revoke_claimed_then_wait_until_lease(self):
        self.s.claim_delivery(self.d, lease_seconds=0.025)
        self.s.revoke('publisher')
        self.assertEqual(reconcile_one(self.s, self.d, self.lookup()).status, 'NOT_CLAIMED')
        time.sleep(.035)
        self.assertEqual(reconcile_one(self.s, self.d, self.lookup()).reason,
                         'REMOTE_DELIVERED_BUT_UNTRUSTED')

    def test_claimed_expired_can_reconcile_but_never_resend(self):
        self.s.claim_delivery(self.d, lease_seconds=.015)
        time.sleep(.025)
        sink = self.lookup()
        self.assertEqual(reconcile_one(self.s, self.d, sink).status, 'DELIVERED')
        self.assertEqual(sink.publishes, 0)

    def test_restart_reconciliation_survives_db_restart(self):
        self.ambiguous()
        another = ReconciliationStore(self.path)
        self.assertEqual(reconcile_one(another, self.d, self.lookup()).status, 'DELIVERED')
        self.assertTrue(ReconciliationStore(self.path).verify_audit_chain(self.d))
        self.assertEqual(len(ReconciliationStore(self.path).reconciliation_audit(self.d)), 2)

    def test_two_workers_only_one_lookup_at_a_time(self):
        self.ambiguous()
        entered, release = threading.Event(), threading.Event()
        def delayed(key):
            entered.set()
            self.assertTrue(release.wait(3))
            return RemoteLookup('DELIVERED', key, self.sha, 'receipt')
        sink = LookupSink(delayed)
        got = []
        t = threading.Thread(target=lambda:got.append(reconcile_one(ReconciliationStore(self.path), self.d, sink)))
        t.start()
        self.assertTrue(entered.wait(3))
        second = reconcile_one(ReconciliationStore(self.path), self.d, sink)
        self.assertEqual(second.status, 'NOT_CLAIMED')
        release.set()
        t.join(3)
        self.assertEqual(got[0].status, 'DELIVERED')
        self.assertEqual(sink.lookups, 1)

    def test_stale_claim_rejected_after_new_generation(self):
        self.ambiguous()
        old = self.s.start_reconciliation(self.d, lease_seconds=.01)
        time.sleep(.02)
        new = ReconciliationStore(self.path).start_reconciliation(self.d, lease_seconds=1)
        self.assertIsNotNone(new)
        self.assertGreater(new.generation, old.generation)
        self.assertEqual(self.s.finish_reconciliation(old, RemoteLookup('DELIVERED', self.key, self.sha, 'old')).status, 'STALE')
        self.assertEqual(self.s.finish_reconciliation(new, RemoteLookup('DELIVERED', self.key, self.sha, 'new')).status, 'DELIVERED')
        self.assertEqual(self.s.trusted_receipt(self.d), 'new')

    def test_expired_claim_cannot_commit(self):
        self.ambiguous()
        claim = self.s.start_reconciliation(self.d, lease_seconds=.01)
        time.sleep(.025)
        self.assertEqual(self.s.finish_reconciliation(claim, RemoteLookup('DELIVERED', self.key, self.sha, 'late')).status, 'STALE')
        self.assertEqual(self.s.delivery_metadata(self.d)['status'], 'UNCERTAIN')
        self.assertTrue(self.s.verify_audit_chain(self.d))

    def test_audit_is_append_only(self):
        self.ambiguous()
        reconcile_one(self.s, self.d, self.lookup())
        rows = self.s.reconciliation_audit(self.d)
        self.assertEqual([r['seq'] for r in rows], [1, 2])
        self.assertTrue(self.s.verify_audit_chain(self.d))
        with closing(sqlite3.connect(self.path)) as c, c:
            with self.assertRaises(sqlite3.IntegrityError):
                c.execute("UPDATE reconciliation_events SET result_code='HACK' WHERE delivery_id=?", (self.d,))
            with self.assertRaises(sqlite3.IntegrityError):
                c.execute('DELETE FROM reconciliation_events WHERE delivery_id=?', (self.d,))

    def test_audit_chain_detects_modification_if_trigger_bypassed(self):
        self.ambiguous()
        reconcile_one(self.s, self.d, self.lookup())
        with closing(sqlite3.connect(self.path)) as c, c:
            c.execute('DROP TRIGGER no_reconciliation_event_update')
            c.execute("UPDATE reconciliation_events SET result_code='HACK' WHERE delivery_id=? AND seq=1", (self.d,))
        self.assertFalse(self.s.verify_audit_chain(self.d))

    def test_no_secrets_exposed_in_audit_view(self):
        self.ambiguous()
        reconcile_one(self.s, self.d, self.lookup(receipt='superprivate-123'))
        result = str(self.s.reconciliation_audit(self.d))
        self.assertNotIn('superprivate-123', result)
        self.assertNotIn('result-secret', result)
        self.assertNotIn(self.key, result)

    def test_untrusted_adapter_rejected(self):
        self.ambiguous()
        class Unsafe:
            supports_reconciliation = False
            read_only_lookup = False
            def lookup(self, *, idempotency_key):
                raise AssertionError('never call')
        with self.assertRaises(PermissionError):
            reconcile_one(self.s, self.d, Unsafe())
        self.assertEqual(self.s.delivery_metadata(self.d)['status'], 'UNCERTAIN')

    def test_invalid_lease_rejected(self):
        self.ambiguous()
        for lease in (0, -1, float('inf'), float('nan'), False, 'infinite'):
            with self.subTest(lease=lease), self.assertRaises(ValueError):
                self.s.start_reconciliation(self.d, lease)

    def test_unrelated_publisher_isolation(self):
        self.ambiguous()
        self.s.register_publisher('another', 'key2')
        self.s.submit('job2','another')
        self.assertTrue(self.s.complete(self.s.claim('job2'), 'another payload'))
        d2 = self.s.enqueue('job2')
        self.s.revoke('another')
        self.assertEqual(reconcile_one(self.s,self.d,self.lookup()).status,'DELIVERED')
        self.assertEqual(self.s.delivery_metadata(d2)['status'],'CANCELLED')


if __name__ == '__main__':
    unittest.main()
