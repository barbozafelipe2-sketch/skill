"""New integration regressions for stages 34+35 reference code only."""
from __future__ import annotations
import concurrent.futures
import math
import os
from pathlib import Path
import sys
import tempfile
import threading
import time
import unittest

from revocable_jobs import Claim, run_job
from durable_outbox import OutboxStore, dispatch_one

class CountingSink:
    supports_idempotency = True
    def __init__(self):
        self.calls = 0
        self.lock = threading.Lock()
    def publish(self, payload, *, idempotency_key):
        with self.lock:
            self.calls += 1
        return 'remote:' + idempotency_key

class InvalidReceiptSink:
    supports_idempotency = True
    def publish(self, payload, *, idempotency_key):
        return 'R' * 513

class PipelineHardeningTests(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.root=Path(t.name)
        self.store=OutboxStore(self.root/'db.sqlite3')
        self.store.register_publisher('pub', 'ed25519:fixed-key')

    def test_run_enqueue_dispatch_restart_and_replay_fenced(self):
        self.store.submit('j1', 'pub')
        outcome = run_job(self.store, 'j1', [sys.executable, '-c', 'print("confirmed")'])
        self.assertEqual(outcome.status, 'COMPLETED')
        d=self.store.enqueue('j1')
        sink=CountingSink()
        other=OutboxStore(self.root/'db.sqlite3')
        self.assertEqual(dispatch_one(other,d,sink).status,'DELIVERED')
        self.assertEqual(dispatch_one(self.store,d,sink).status,'NOT_CLAIMED')
        self.assertEqual(sink.calls, 1)
        self.assertIsNotNone(self.store.trusted_receipt(d))
        self.store.revoke('pub')
        self.assertIsNone(other.trusted_receipt(d))
        self.assertIsNone(other.public_result('j1'))
        self.assertEqual(sink.calls,1)

    def test_revoke_while_worker_active_blocks_enqueue(self):
        marker=self.root/'started'
        self.store.submit('j1', 'pub')
        script=(f'import pathlib,time;pathlib.Path({str(marker)!r}).write_text("yes");'
                'time.sleep(10);print("private")')
        results=[]
        t=threading.Thread(target=lambda: results.append(run_job(
            self.store,'j1',[sys.executable,'-c',script],heartbeat_interval=.02)))
        t.start()
        deadline=time.monotonic()+3
        while not marker.exists() and time.monotonic()<deadline:
            time.sleep(.01)
        self.assertTrue(marker.exists())
        other=OutboxStore(self.root/'db.sqlite3')
        other.revoke('pub')
        t.join(timeout=3)
        self.assertFalse(t.is_alive())
        self.assertEqual(results[0].status, 'CANCELLED')
        with self.assertRaises(PermissionError):
            self.store.enqueue('j1')
        self.assertIsNone(self.store.public_result('j1'))

    def test_revoke_after_claim_before_spawn_does_not_start_code(self):
        marker=self.root/'should-not-exist'
        class RevokeOnClaim(OutboxStore):
            def claim(inner, job_id, lease_seconds=10):
                claim=super().claim(job_id,lease_seconds=lease_seconds)
                inner.revoke('pub')
                return claim
        custom=RevokeOnClaim(self.root/'db.sqlite3')
        custom.submit('j1','pub')
        script=f'import pathlib;pathlib.Path({str(marker)!r}).write_text("bad")'
        result=run_job(custom,'j1',[sys.executable,'-c',script])
        self.assertEqual(result.status,'CANCELLED')
        self.assertFalse(marker.exists())

    def test_output_limit_enforced_while_process_alive(self):
        marker=self.root/'would-stay'
        self.store.submit('j1','pub')
        script=('import os,time;os.write(1,b"x"*1000000);time.sleep(8)')
        started=time.monotonic()
        out=run_job(self.store,'j1',[sys.executable,'-c',script],
                    heartbeat_interval=.01,max_output_bytes=8192)
        self.assertEqual(out.status,'FAILED')
        self.assertEqual(out.reason,'OUTPUT_TOO_LARGE')
        self.assertLess(time.monotonic()-started,3.0)
        self.assertIsNone(self.store.public_result('j1'))

    def test_oversized_remote_receipt_is_quarantined_without_exception(self):
        self.store.submit('j1','pub')
        c=self.store.claim('j1')
        self.assertTrue(self.store.complete(c,'result'))
        d=self.store.enqueue('j1')
        response=dispatch_one(self.store,d,InvalidReceiptSink())
        self.assertEqual(response.status,'UNCERTAIN')
        self.assertEqual(self.store.delivery_metadata(d)['status'],'UNCERTAIN')
        self.assertEqual(dispatch_one(self.store,d,CountingSink()).status,'NOT_CLAIMED')

    def test_invalid_lease_values_rejected(self):
        self.store.submit('j1','pub')
        for bad in (float('nan'),float('inf'),-1,0):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):self.store.claim('j1',lease_seconds=bad)
        claim=self.store.claim('j1')
        for bad in (float('nan'),float('inf'),-1,0):
            with self.subTest(heartbeat=bad):
                with self.assertRaises(ValueError):self.store.heartbeat(claim,lease_seconds=bad)
        self.assertTrue(self.store.complete(claim,'result'))
        d=self.store.enqueue('j1')
        for bad in (float('nan'),float('inf'),-1,0):
            with self.subTest(delivery=bad):
                with self.assertRaises(ValueError):self.store.claim_delivery(d,lease_seconds=bad)

    def test_mismatched_claim_cannot_fail_or_close_other_publisher(self):
        self.store.submit('j1','pub')
        claim=self.store.claim('j1')
        attacker=Claim('j1','different-publisher',claim.token)
        self.assertFalse(self.store.fail(attacker,'INJECTED'))
        self.assertFalse(self.store.close_cancelled(attacker))
        self.assertEqual(self.store.get_job('j1')['status'],'RUNNING')
        self.assertTrue(self.store.complete(claim, 'result'))

    def test_fast_output_limit_avoids_disk_buffer_file(self):
        self.store.submit('j1','pub')
        result=run_job(self.store,'j1',[sys.executable,'-c', 'print("0123456789" * 2000)'],
                       max_output_bytes=256,heartbeat_interval=.01)
        self.assertEqual(result.reason,'OUTPUT_TOO_LARGE')
        self.assertFalse(any(p.suffix in ('.out','.log') for p in self.root.iterdir()))

    def test_parallel_publish_claim_stays_unique(self):
        self.store.submit('j1','pub')
        c=self.store.claim('j1')
        self.assertTrue(self.store.complete(c,'data'))
        d=self.store.enqueue('j1')
        sink=CountingSink()
        def dispatch(_):return dispatch_one(OutboxStore(self.root/'db.sqlite3'),d,sink).status
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
            states=list(pool.map(dispatch,range(6)))
        self.assertEqual(states.count('DELIVERED'),1)
        self.assertEqual(sink.calls,1)

    def test_invalid_worker_constraints_do_not_claim_job(self):
        self.store.submit('j1','pub')
        for kw in ({'heartbeat_interval':float('nan')},
                   {'timeout_seconds':float('inf')},
                   {'grace_seconds':-1},
                   {'max_output_bytes':0}):
            with self.subTest(kw=kw):
                with self.assertRaises(ValueError):
                    run_job(self.store,'j1',[sys.executable,'-c','pass'],**kw)
        self.assertEqual(self.store.get_job('j1')['status'],'QUEUED')

if __name__=='__main__':unittest.main()
