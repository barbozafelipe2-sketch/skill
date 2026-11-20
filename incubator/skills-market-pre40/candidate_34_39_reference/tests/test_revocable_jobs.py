import os
import sqlite3
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path

from revocable_jobs import JobStore, Claim, run_job


class Stage34Tests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.db = Path(self.tmp.name) / 'trust.db'
        self.store = JobStore(self.db)
        self.store.register_publisher('p1', 'ed25519-pubkey-1')

    def test_success_visible(self):
        self.store.submit('j1','p1')
        out = run_job(self.store,'j1',[sys.executable,'-c',"print('hello')"])
        self.assertEqual(out.status,'COMPLETED')
        self.assertEqual(self.store.public_result('j1'),'hello\n')

    def test_revocation_persists_and_blocks_new_install_admission(self):
        self.store.revoke('p1')
        reloaded = JobStore(self.db)
        with self.assertRaises(PermissionError):
            reloaded.submit('jnew','p1')
        with self.assertRaises(PermissionError):
            reloaded.register_publisher('p1', 'other-key')

    def test_key_swap_rejected(self):
        with self.assertRaises(PermissionError):
            self.store.register_publisher('p1','different-public-key')

    def test_queued_job_cancelled_on_revoke(self):
        self.store.submit('j1','p1')
        self.store.revoke('p1')
        self.assertIsNone(self.store.claim('j1'))
        self.assertEqual(self.store.get_job('j1')['status'],'CANCELLED')

    def test_revocation_observed_on_heartbeat(self):
        self.store.submit('j1','p1')
        claim = self.store.claim('j1')
        self.assertTrue(self.store.heartbeat(claim))
        self.store.revoke('p1')
        self.assertFalse(self.store.heartbeat(claim))
        self.assertEqual(self.store.get_job('j1')['status'],'CANCEL_REQUESTED')
        self.assertTrue(self.store.close_cancelled(claim))

    def test_revocation_prevents_completion_and_publication(self):
        self.store.submit('j1','p1')
        claim = self.store.claim('j1')
        self.store.revoke('p1')
        self.assertFalse(self.store.complete(claim, 'private'))
        self.assertEqual(self.store.get_job('j1')['status'],'CANCELLED')
        self.assertIsNone(self.store.public_result('j1'))

    def test_preexisting_result_hidden_after_revocation(self):
        self.store.submit('j1','p1')
        claim = self.store.claim('j1')
        self.assertTrue(self.store.complete(claim,'secret'))
        self.assertEqual(self.store.public_result('j1'),'secret')
        self.store.revoke('p1')
        self.assertIsNone(self.store.public_result('j1'))

    def test_stale_token_cannot_heartbeat_or_complete(self):
        self.store.submit('j1','p1')
        claim = self.store.claim('j1')
        wrong = Claim('j1','p1','stale-token')
        self.assertFalse(self.store.heartbeat(wrong))
        self.assertFalse(self.store.complete(wrong,'hijack'))
        self.assertTrue(self.store.complete(claim,'legitimate'))

    def test_concurrent_claims_one_winner(self):
        self.store.submit('j1','p1')
        claims = []
        threads = [threading.Thread(target=lambda: claims.append(self.store.claim('j1'))) for _ in range(8)]
        for t in threads:t.start()
        for t in threads:t.join()
        self.assertEqual(sum(x is not None for x in claims),1)

    def test_nonzero_exit(self):
        self.store.submit('j1','p1')
        out = run_job(self.store,'j1',[sys.executable,'-c','import sys;sys.exit(4)'])
        self.assertEqual(out.status,'FAILED')
        self.assertIsNone(self.store.public_result('j1'))

    def test_output_limit(self):
        self.store.submit('j1','p1')
        out = run_job(self.store,'j1',[sys.executable,'-c',"print('z'*1000)"],max_output_bytes=10)
        self.assertEqual(out.reason,'OUTPUT_TOO_LARGE')
        self.assertIsNone(self.store.public_result('j1'))

    def test_process_timeout(self):
        self.store.submit('j1','p1')
        out = run_job(self.store,'j1',[sys.executable,'-c','import time;time.sleep(5)'],timeout_seconds=.1)
        self.assertEqual(out.reason,'PROCESS_TIMEOUT')
        self.assertIsNone(self.store.public_result('j1'))

    def test_revocation_kills_running_process(self):
        self.store.submit('j1','p1')
        outcomes = []
        thread = threading.Thread(target=lambda:outcomes.append(
            run_job(self.store,'j1',[sys.executable,'-c','import time;time.sleep(10)'],heartbeat_interval=.02)))
        thread.start()
        deadline = time.monotonic()+3
        while time.monotonic()<deadline and self.store.get_job('j1')['status'] != 'RUNNING':
            time.sleep(.01)
        self.assertEqual(self.store.get_job('j1')['status'],'RUNNING')
        self.store.revoke('p1')
        thread.join(timeout=3)
        self.assertFalse(thread.is_alive())
        self.assertEqual(outcomes[0].status,'CANCELLED')
        self.assertEqual(self.store.get_job('j1')['status'],'CANCELLED')

    @unittest.skipUnless(os.name=='posix','process-group termination requires POSIX')
    def test_revocation_kills_subprocess_descendant(self):
        self.store.submit('j1','p1')
        marker = Path(self.tmp.name)/'child-survived.txt'
        # The child inherits the parent's process group.
        childscript = f'import time,pathlib;time.sleep(0.8);pathlib.Path({str(marker)!r}).write_text("survived")'
        parent = (f'import subprocess,sys,time;subprocess.Popen([sys.executable,"-c",{childscript!r}]);'
                  'time.sleep(5)')
        outcomes=[]
        thread=threading.Thread(target=lambda: outcomes.append(
            run_job(self.store,'j1',[sys.executable,'-c',parent],heartbeat_interval=.02)))
        thread.start()
        deadline=time.monotonic()+3
        while time.monotonic()<deadline and self.store.get_job('j1')['status']!='RUNNING':
            time.sleep(.01)
        time.sleep(.12)  # Let parent spawn its child before revocation.
        self.store.revoke('p1')
        thread.join(timeout=3)
        self.assertFalse(thread.is_alive())
        time.sleep(.85)
        self.assertFalse(marker.exists(),'descendant was not terminated')
        self.assertEqual(outcomes[0].status,'CANCELLED')

    @unittest.skipUnless(os.name=='posix','process-group termination requires POSIX')
    def test_orphaned_child_is_killed_and_result_not_published(self):
        self.store.submit('j1','p1')
        marker=Path(self.tmp.name)/'orphan_marker.txt'
        child=f'import time,pathlib;time.sleep(0.6);pathlib.Path({str(marker)!r}).write_text("child")'
        parent=f'import subprocess,sys;subprocess.Popen([sys.executable,"-c",{child!r}]);print("parent-exited")'
        outcome=run_job(self.store,'j1',[sys.executable,'-c',parent], heartbeat_interval=.01)
        self.assertEqual(outcome.status,'FAILED')
        self.assertEqual(outcome.reason,'DESCENDANTS_STILL_RUNNING')
        self.assertIsNone(self.store.public_result('j1'))
        time.sleep(.65)
        self.assertFalse(marker.exists())

    @unittest.skipUnless(os.name=='posix','signal handling requires POSIX')
    def test_sigterm_ignored_falls_back_to_sigkill(self):
        self.store.submit('j1','p1')
        ready=Path(self.tmp.name)/'sigterm_ready.txt'
        script=f'import signal,time,pathlib;signal.signal(signal.SIGTERM,signal.SIG_IGN);pathlib.Path({str(ready)!r}).write_text("ready");time.sleep(8)'
        outcome=[]
        t=threading.Thread(target=lambda:outcome.append(run_job(
            self.store,'j1',[sys.executable,'-c',script],heartbeat_interval=.01,grace_seconds=.08)))
        t.start()
        deadline=time.monotonic()+3
        while not ready.exists() and time.monotonic()<deadline:time.sleep(.01)
        self.assertTrue(ready.exists())
        self.store.revoke('p1')
        t.join(timeout=3)
        self.assertFalse(t.is_alive())
        self.assertEqual(outcome[0].status,'CANCELLED')

    def test_concurrent_completion_and_revocation_never_expose_after_revoke(self):
        job='j1'
        self.store.submit(job,'p1')
        claim=self.store.claim(job)
        barrier=threading.Barrier(2)
        result=[]
        def finish():
            barrier.wait()
            result.append(self.store.complete(claim,'sensitive'))
        t=threading.Thread(target=finish)
        t.start()
        barrier.wait()
        self.store.revoke('p1')
        t.join(timeout=3)
        self.assertFalse(t.is_alive())
        self.assertIsNone(self.store.public_result(job))

    def test_separate_store_instance_observes_revocation(self):
        self.store.submit('j1','p1')
        claim=self.store.claim('j1')
        JobStore(self.db).revoke('p1')
        self.assertFalse(self.store.heartbeat(claim))
        self.assertFalse(self.store.complete(claim,'forbidden'))

    def test_unknown_publisher_fails_closed(self):
        with self.assertRaises(PermissionError):
            self.store.submit('j1','unknown')
        with self.assertRaises(KeyError):
            self.store.revoke('unknown')

    def test_status_inspection_does_not_expose_result_text(self):
        self.store.submit('j1','p1')
        claim=self.store.claim('j1')
        self.store.complete(claim,'hidden-until-authorized')
        self.assertNotIn('result_text',self.store.get_job('j1'))

    def test_lease_expiry_quarantine(self):
        self.store.submit('j1','p1')
        claim = self.store.claim('j1',lease_seconds=.05)
        time.sleep(.08)
        self.assertFalse(self.store.heartbeat(claim))
        self.assertFalse(self.store.complete(claim,'late'))
        self.assertIsNone(self.store.public_result('j1'))

    def test_recovery_does_not_claim_expired_job_twice(self):
        self.store.submit('j1','p1')
        self.store.claim('j1', lease_seconds=.01)
        time.sleep(.02)
        self.assertEqual(self.store.quarantine_expired(),1)
        self.assertIsNone(self.store.claim('j1'))
        self.assertEqual(self.store.get_job('j1')['status'],'QUARANTINED')


if __name__=='__main__':
    unittest.main()
