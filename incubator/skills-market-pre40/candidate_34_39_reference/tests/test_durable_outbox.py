import concurrent.futures
from contextlib import closing
import os
import sqlite3
import tempfile
import threading
import time
import unittest
from pathlib import Path

from durable_outbox import OutboxStore, dispatch_one, DispatchClaim


class FakeSink:
    supports_idempotency = True

    def __init__(self):
        self.lock = threading.Lock()
        self.events = {}
        self.calls = 0

    def publish(self, payload, *, idempotency_key):
        with self.lock:
            self.calls += 1
            if idempotency_key not in self.events:
                self.events[idempotency_key] = payload
            return 'receipt:' + idempotency_key


class AmbiguousSink:
    supports_idempotency = True

    def publish(self, payload, *, idempotency_key):
        raise TimeoutError('sink may have committed')


class UnsafeSink:
    supports_idempotency = False

    def publish(self, payload, *, idempotency_key):
        raise AssertionError('must never be invoked')


class Stage35Tests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.db = str(Path(self.tmp.name) / 'market.db')
        self.s = OutboxStore(self.db)
        self.s.register_publisher('pub', 'ed25519:key:fixed')
        self.s.submit('job-1','pub')
        self.claim = self.s.claim('job-1')
        self.assertTrue(self.s.complete(self.claim,'secret output'))

    def queue(self):
        return self.s.enqueue('job-1')

    def test_normal_delivery_and_receipt(self):
        d = self.queue()
        sink = FakeSink()
        out = dispatch_one(self.s,d,sink)
        self.assertEqual(out.status,'DELIVERED')
        self.assertEqual(sink.calls,1)
        self.assertEqual(list(sink.events.values()),['secret output'])
        self.assertTrue(self.s.trusted_receipt(d).startswith('receipt:'))
        self.assertEqual(self.s.delivery_metadata(d)['status'],'DELIVERED')

    def test_duplicate_enqueue_has_one_delivery_id(self):
        self.assertEqual(self.queue(),self.queue())

    def test_double_dispatch_only_sends_once(self):
        d = self.queue()
        sink = FakeSink()
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
            results = list(ex.map(lambda _:dispatch_one(OutboxStore(self.db),d,sink),range(10)))
        self.assertEqual([r.status for r in results].count('DELIVERED'),1)
        self.assertEqual(sink.calls,1)

    def test_revoke_cancels_queued_outbox(self):
        d=self.queue()
        self.s.revoke('pub')
        sink=FakeSink()
        self.assertEqual(dispatch_one(self.s,d,sink).status,'NOT_CLAIMED')
        self.assertEqual(sink.calls,0)
        self.assertEqual(self.s.delivery_metadata(d)['status'],'CANCELLED')

    def test_revoke_cancels_claimed_outbox(self):
        d=self.queue()
        c=self.s.claim_delivery(d)
        self.s.revoke('pub')
        self.assertIsNone(self.s.preflight(c))
        self.assertFalse(self.s.delivered(c,'receipt'))
        self.assertEqual(self.s.delivery_metadata(d)['status'],'CANCEL_REQUESTED')

    def test_second_instance_observes_revocation(self):
        d=self.queue()
        other=OutboxStore(self.db)
        other.revoke('pub')
        self.assertIsNone(self.s.claim_delivery(d))

    def test_revoked_result_unavailable_even_after_delivery(self):
        d=self.queue()
        dispatch_one(self.s,d,FakeSink())
        self.s.revoke('pub')
        self.assertIsNone(self.s.trusted_receipt(d))
        self.assertIsNone(self.s.public_result('job-1'))

    def test_revocation_after_preflight_cannot_commit_receipt(self):
        d=self.queue()
        c=self.s.claim_delivery(d)
        self.assertEqual(self.s.preflight(c),'secret output')
        self.s.revoke('pub')
        self.assertFalse(self.s.delivered(c,'remote-succeeded'))
        self.assertTrue(self.s.uncertain(c,'ACK_REJECTED_AFTER_SEND'))
        self.assertEqual(self.s.delivery_metadata(d)['status'],'UNCERTAIN')

    def test_ambiguous_sink_is_not_retried(self):
        d=self.queue()
        out=dispatch_one(self.s,d,AmbiguousSink())
        self.assertEqual(out.status,'UNCERTAIN')
        self.assertEqual(self.s.delivery_metadata(d)['status'],'UNCERTAIN')
        self.assertEqual(dispatch_one(self.s,d,FakeSink()).status,'NOT_CLAIMED')

    def test_reject_sink_without_idempotency(self):
        d=self.queue()
        with self.assertRaises(PermissionError):
            dispatch_one(self.s,d,UnsafeSink())
        self.assertEqual(self.s.delivery_metadata(d)['status'],'READY')

    def test_no_sensitive_payload_or_token_in_metadata(self):
        d=self.queue()
        c=self.s.claim_delivery(d)
        view=repr(self.s.delivery_metadata(d))
        self.assertNotIn(c.token,view)
        self.assertNotIn('secret output',view)
        self.assertNotIn('receipt:',view)
        self.assertNotIn(self.claim.token,repr(self.s.get_job('job-1')))

    def test_bad_token_rejected(self):
        d=self.queue()
        c=self.s.claim_delivery(d)
        tampered=DispatchClaim(c.delivery_id,c.job_id,c.publisher_id,'forged',c.idempotency_key)
        self.assertIsNone(self.s.preflight(tampered))
        self.assertFalse(self.s.delivered(tampered,'bad'))
        self.assertFalse(self.s.uncertain(tampered,'INVALID'))
        self.assertEqual(self.s.preflight(c),'secret output')

    def test_expired_lease_quarantines(self):
        d=self.queue()
        c=self.s.claim_delivery(d,lease_seconds=.02)
        time.sleep(.03)
        self.assertIsNone(self.s.preflight(c))
        self.assertEqual(self.s.delivery_metadata(d)['status'],'QUARANTINED')
        self.assertIsNone(self.s.claim_delivery(d))

    def test_quarantine_expired_after_restart(self):
        d=self.queue()
        self.s.claim_delivery(d,lease_seconds=.01)
        time.sleep(.02)
        self.assertEqual(OutboxStore(self.db).quarantine_expired_deliveries(),1)
        self.assertEqual(self.s.delivery_metadata(d)['status'],'QUARANTINED')

    def test_tampered_result_cannot_be_delivered(self):
        d=self.queue()
        with closing(sqlite3.connect(self.db)) as c, c:
            c.execute("UPDATE jobs SET result_text='altered' WHERE job_id='job-1'")
        self.assertIsNone(self.s.claim_delivery(d))
        self.assertEqual(self.s.delivery_metadata(d)['status'],'CANCELLED')

    def test_tamper_after_claim_fails_preflight(self):
        d=self.queue()
        c=self.s.claim_delivery(d)
        with closing(sqlite3.connect(self.db)) as connection, connection:
            connection.execute("UPDATE jobs SET result_text='altered' WHERE job_id='job-1'")
        self.assertIsNone(self.s.preflight(c))
        self.assertFalse(self.s.delivered(c,'pretend'))

    def test_cannot_enqueue_unfinished_or_unknown_job(self):
        self.s.submit('job-2','pub')
        with self.assertRaises(PermissionError):self.s.enqueue('job-2')
        with self.assertRaises(PermissionError):self.s.enqueue('none')

    def test_cannot_enqueue_after_revocation(self):
        self.s.revoke('pub')
        with self.assertRaises(PermissionError):self.queue()

    def test_reject_empty_receipt(self):
        d=self.queue()
        c=self.s.claim_delivery(d)
        with self.assertRaises(ValueError):self.s.delivered(c,'')

    def test_idempotency_key_remains_stable_after_object_restart(self):
        d=self.queue()
        claim=OutboxStore(self.db).claim_delivery(d)
        self.assertTrue(claim.idempotency_key.startswith('skill-delivery:v1:'))
        with closing(sqlite3.connect(self.db)) as connection:
            stored = connection.execute('SELECT idempotency_key FROM delivery_outbox WHERE delivery_id=?', (d,)).fetchone()[0]
        self.assertEqual(claim.idempotency_key, stored)

    def test_revoke_during_sink_inflight_marks_unknown_but_no_local_receipt(self):
        d=self.queue()
        entered=threading.Event()
        release=threading.Event()
        class BlockingSink(FakeSink):
            def publish(inner, payload, *, idempotency_key):
                entered.set()
                self.assertTrue(release.wait(timeout=3))
                return super().publish(payload,idempotency_key=idempotency_key)
        sink=BlockingSink()
        got=[]
        thread=threading.Thread(target=lambda:got.append(dispatch_one(self.s,d,sink)))
        thread.start()
        self.assertTrue(entered.wait(timeout=3))
        self.s.revoke('pub')
        release.set()
        thread.join(timeout=3)
        self.assertFalse(thread.is_alive())
        self.assertEqual(got[0].status,'UNCERTAIN')
        self.assertIsNone(self.s.trusted_receipt(d))
        self.assertEqual(self.s.delivery_metadata(d)['status'],'UNCERTAIN')
        # This is the admitted non-atomic gap: remote sink can receive after revoke.
        self.assertEqual(sink.calls,1)

    def test_claim_rejected_after_cancelled_jobs_trust(self):
        d=self.queue()
        with closing(sqlite3.connect(self.db)) as c, c:
            c.execute("UPDATE jobs SET status='FAILED' WHERE job_id='job-1'")
        self.assertIsNone(self.s.claim_delivery(d))
        self.assertEqual(self.s.delivery_metadata(d)['status'],'CANCELLED')


if __name__ == '__main__':
    unittest.main()
