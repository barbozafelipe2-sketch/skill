"""Stage 39: fail-closed, read-only incident and release-evidence audit tests."""
import hashlib
import json
import sqlite3
import tempfile
import time
import unittest
import zipfile
from pathlib import Path
from contextlib import closing

from key_rotation import KeyPolicyStore
from remote_reconciliation import ReconciliationStore, RemoteLookup, reconcile_one
from durable_outbox import dispatch_one
from safety_gate import ReadOnlyAudit, assess_release, export_sanitized_report, PROOF_NAMES


class Ambiguous:
    supports_idempotency = True
    def publish(self,payload,*,idempotency_key):
        raise TimeoutError('remote effect cannot be determined')


class ReadOnlySink:
    supports_reconciliation = True
    read_only_lookup = True
    def __init__(self,sha): self.sha=sha;self.publishes=0
    def lookup(self,*,idempotency_key):
        return RemoteLookup('DELIVERED',idempotency_key,self.sha,'very-private-receipt')
    def publish(self,*args,**kwargs):
        self.publishes+=1
        raise AssertionError('never publish')


def permit(op,actor,provider,audience,purpose,kid):
    return actor=='verified-owner-session'


class Stage39AuditTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.db=Path(self.tmp.name)/'delivery.sqlite3'
        self.kdb=Path(self.tmp.name)/'keys.sqlite3'
        self.s=ReconciliationStore(self.db)
        self.s.register_publisher('private-publisher-identifier', 'fixed-public-key')
        self.s.submit('private-job-identifier','private-publisher-identifier')
        self.assertTrue(self.s.complete(self.s.claim('private-job-identifier'),'SECRET-PAYLOAD-DO-NOT-EXPORT'))
        self.did=self.s.enqueue('private-job-identifier')
        with self.s._conn() as c:
            self.drow=dict(c.execute('SELECT * FROM delivery_outbox WHERE delivery_id=?',(self.did,)).fetchone())
        self.keys=KeyPolicyStore(self.kdb,authorizer=permit)
        self.keys.provision(provider='provider',audience='audience',purpose='REQUEST_VERIFY',key_id='kid',secret=b'A'*32,actor='verified-owner-session')
        self.keys.rotate(provider='provider',audience='audience',purpose='REQUEST_VERIFY',key_id='kid',now=time.time(),actor='verified-owner-session')
        self.audit=ReadOnlyAudit(self.db,key_db=self.kdb)

    def codes(self,report): return [f.code for f in report.findings]

    def test_healthy_reference_is_clear_for_independent_review(self):
        report=self.audit.scan()
        self.assertTrue(report.ok_to_request_review)
        self.assertEqual(report.scanned['deliveries'],1)
        self.assertEqual(report.scanned['keys'],1)

    def test_no_key_db_blocks(self):
        self.assertIn('KEY_DB_NOT_PROVIDED',self.codes(ReadOnlyAudit(self.db).scan()))

    def test_missing_delivery_db_blocks(self):
        report=ReadOnlyAudit(self.db.with_name('missing.sqlite3'),key_db=self.kdb).scan()
        self.assertIn('DELIVERY_DB_UNREADABLE_OR_ABSENT',self.codes(report))
        self.assertFalse(report.ok_to_request_review)

    def test_missing_key_db_blocks(self):
        report=ReadOnlyAudit(self.db,key_db=self.kdb.with_name('missing.sqlite3')).scan()
        self.assertIn('KEY_DB_UNREADABLE_OR_ABSENT',self.codes(report))

    def test_does_not_modify_sqlite_files(self):
        before=[hashlib.sha256(p.read_bytes()).hexdigest() for p in (self.db,self.kdb)]
        self.audit.scan()
        after=[hashlib.sha256(p.read_bytes()).hexdigest() for p in (self.db,self.kdb)]
        self.assertEqual(before,after)

    def test_delivered_missing_receipt_is_blocker(self):
        with self.s._conn() as c:
            c.execute("UPDATE delivery_outbox SET status='DELIVERED',receipt=NULL WHERE delivery_id=?",(self.did,))
        self.assertIn('DELIVERED_RECEIPT_INVALID',self.codes(self.audit.scan()))

    def test_delivered_payload_tamper_detected(self):
        with self.s._conn() as c:
            c.execute("UPDATE delivery_outbox SET status='DELIVERED',receipt='valid' WHERE delivery_id=?",(self.did,))
            c.execute("UPDATE jobs SET result_text='MODIFIED' WHERE job_id='private-job-identifier'")
        self.assertIn('DELIVERED_PAYLOAD_DIGEST_MISMATCH',self.codes(self.audit.scan()))

    def test_receipt_on_uncertain_state_is_blocker(self):
        with self.s._conn() as c:
            c.execute("UPDATE delivery_outbox SET status='UNCERTAIN',receipt='must-be-none' WHERE delivery_id=?",(self.did,))
        self.assertIn('RECEIPT_ON_NONDELIVERED',self.codes(self.audit.scan()))

    def test_revoked_publisher_cannot_leave_ready_delivery(self):
        self.s.revoke('private-publisher-identifier')
        with self.s._conn() as c:
            c.execute("UPDATE delivery_outbox SET status='READY' WHERE delivery_id=?",(self.did,))
        self.assertIn('REVOKED_PUBLISHER_ACTIVE_DELIVERY',self.codes(self.audit.scan()))

    def test_revoked_publisher_cannot_leave_running_job(self):
        self.s.revoke('private-publisher-identifier')
        with self.s._conn() as c:
            c.execute("UPDATE jobs SET status='RUNNING' WHERE job_id='private-job-identifier'")
        self.assertIn('REVOKED_PUBLISHER_ACTIVE_JOB',self.codes(self.audit.scan()))

    def test_stale_dispatch_is_warning_not_automatic_retry(self):
        d=self.s.claim_delivery(self.did)
        with self.s._conn() as c:
            c.execute('UPDATE delivery_outbox SET lease_until=0 WHERE delivery_id=?',(self.did,))
        report=self.audit.scan()
        self.assertIn('STALE_DISPATCH_LEASE',self.codes(report))
        self.assertTrue(report.ok_to_request_review)

    def test_stale_running_job_warning(self):
        self.s.submit('another-job','private-publisher-identifier')
        self.assertIsNotNone(self.s.claim('another-job'))
        with self.s._conn() as c:
            c.execute("UPDATE jobs SET lease_until=0 WHERE job_id='another-job'")
        self.assertIn('STALE_JOB_LEASE',self.codes(self.audit.scan()))

    def _reconcile(self):
        self.assertEqual(dispatch_one(self.s,self.did,Ambiguous()).status,'UNCERTAIN')
        sink=ReadOnlySink(self.drow['payload_sha256'])
        self.assertEqual(reconcile_one(self.s,self.did,sink).status,'DELIVERED')
        self.assertEqual(sink.publishes,0)

    def test_hash_chain_valid(self):
        self._reconcile()
        r=self.audit.scan()
        self.assertTrue(r.ok_to_request_review)
        self.assertGreaterEqual(r.scanned['reconciliation_events'],2)

    def test_hash_chain_tamper_detected(self):
        self._reconcile()
        with self.s._conn() as c:
            c.execute('DROP TRIGGER no_reconciliation_event_update')
            c.execute('UPDATE reconciliation_events SET result_code=? WHERE delivery_id=? AND seq=1',('INJECTED',self.did))
        self.assertIn('RECONCILIATION_CHAIN_INVALID',self.codes(self.audit.scan()))

    def test_hash_chain_deleted_event_detected(self):
        self._reconcile()
        with self.s._conn() as c:
            c.execute('DROP TRIGGER no_reconciliation_event_delete')
            c.execute('DELETE FROM reconciliation_events WHERE delivery_id=? AND seq=1',(self.did,))
        self.assertIn('RECONCILIATION_CHAIN_INVALID',self.codes(self.audit.scan()))

    def test_key_fingerprint_corruption_detected(self):
        with closing(sqlite3.connect(self.kdb, isolation_level=None)) as c:
            c.execute("UPDATE signing_key_policies SET fingerprint='invalid'")
        self.assertIn('INVALID_KEY_POLICY_RECORD',self.codes(self.audit.scan()))

    def test_expired_active_key_is_warning(self):
        with closing(sqlite3.connect(self.kdb, isolation_level=None)) as c:
            c.execute('UPDATE signing_key_policies SET expires_at=?',(time.time()-1,))
        self.assertIn('EXPIRED_OR_FUTURE_ACTIVE_KEY',self.codes(self.audit.scan()))

    def test_missing_tables_block(self):
        bad=Path(self.tmp.name)/'empty.sqlite3'
        with closing(sqlite3.connect(bad)):
            pass
        report=ReadOnlyAudit(bad,key_db=self.kdb).scan()
        self.assertIn('MISSING_DELIVERY_TABLE_JOBS',self.codes(report))
        self.assertFalse(report.ok_to_request_review)

    def test_missing_reconciliation_audit_trigger_blocks_review(self):
        with self.s._conn() as c:
            c.execute('DROP TRIGGER no_reconciliation_event_delete')
        report=self.audit.scan()
        self.assertIn('DELIVERY_AUDIT_TRIGGER_MISSING_NO_RECONCILIATION_EVENT_DELETE',self.codes(report))
        self.assertFalse(report.ok_to_request_review)

    def test_missing_signing_audit_trigger_blocks_review(self):
        with closing(sqlite3.connect(self.kdb, isolation_level=None)) as c:
            c.execute('DROP TRIGGER signing_events_no_update')
        report=self.audit.scan()
        self.assertIn('KEY_AUDIT_TRIGGER_MISSING_SIGNING_EVENTS_NO_UPDATE',self.codes(report))
        self.assertFalse(report.ok_to_request_review)

    def test_empty_key_table_fails_closed(self):
        with closing(sqlite3.connect(self.kdb, isolation_level=None)) as c:
            c.execute('DELETE FROM signing_key_policies')
        self.assertIn('NO_KEY_POLICIES',self.codes(self.audit.scan()))

    def test_fk_orphan_detected_without_foreign_key_enforcement(self):
        with self.s._conn() as c:
            c.execute('PRAGMA foreign_keys=OFF')
            c.execute("UPDATE delivery_outbox SET job_id='job-no-longer-exists' WHERE delivery_id=?",(self.did,))
        self.assertIn('DELIVERY_FOREIGN_KEY_VIOLATION',self.codes(self.audit.scan()))

    def test_invalid_clock_rejected(self):
        with self.assertRaises(ValueError):self.audit.scan(now=float('inf'))
        with self.assertRaises(ValueError):self.audit.scan(now=True)

    def test_reports_do_not_expose_raw_records_or_secrets(self):
        self._reconcile()
        bundle=export_sanitized_report(self.audit.scan(),assess_release(self.audit.scan()))
        for secret in (b'SECRET-PAYLOAD-DO-NOT-EXPORT',b'private-job-identifier',
                       b'private-publisher-identifier',b'very-private-receipt'):
            self.assertNotIn(secret,bundle)
        self.assertIn(b'ORIGINAL_STAGE33_NOT_VERIFIED',bundle)

    def test_delivered_can_predate_publisher_revocation(self):
        self._reconcile()
        self.s.revoke('private-publisher-identifier')
        self.assertNotIn('REVOKED_PUBLISHER_ACTIVE_DELIVERY',self.codes(self.audit.scan()))

    def test_release_gate_blocks_missing_original_and_independent_tests(self):
        report=assess_release(self.audit.scan())
        self.assertEqual(report.decision,'BLOCKED')
        self.assertFalse(report.automated_production_approval)
        self.assertIn('ORIGINAL_STAGE33_NOT_VERIFIED',report.blockers)
        self.assertIn('EVIDENCE_MISSING_CROSS_HOST_CONCURRENCY',report.blockers)

    def test_release_gate_blocks_wrong_sha(self):
        zip_path=Path(self.tmp.name)/'stage33.zip'
        zip_path.write_bytes(b'not-stage33')
        report=assess_release(self.audit.scan(),original_stage33_zip=zip_path,
                              original_stage33_sha256='0'*64)
        self.assertIn('ORIGINAL_STAGE33_HASH_MISMATCH',report.blockers)

    def test_supplied_evidence_only_qualifies_for_independent_review(self):
        z=Path(self.tmp.name)/'stage33.zip'
        with zipfile.ZipFile(z, 'w') as arch:
            arch.writestr('src/publisher_trust.py', '# sqlite publisher trust revoke worker')
            arch.writestr('tests/test_trust.py', '# test suite placeholder fixture')
        sha=hashlib.sha256(z.read_bytes()).hexdigest()
        evidence={name:'https://example.org/independent/'+name for name in PROOF_NAMES}
        report=assess_release(self.audit.scan(),original_stage33_zip=z,
                              original_stage33_sha256=sha,independent_evidence=evidence)
        self.assertEqual(report.decision,'INDEPENDENT_REVIEW_REQUIRED')
        self.assertFalse(report.automated_production_approval)
        self.assertFalse(report.blockers)

    def test_external_evidence_must_have_locator(self):
        evidence={name:'javascript:alert(1)' for name in PROOF_NAMES}
        report=assess_release(self.audit.scan(),independent_evidence=evidence)
        self.assertFalse(report.evidence_present)

    def test_concurrent_dirty_write_is_not_observed(self):
        self.assertTrue(self.audit.scan().ok_to_request_review)
        # WAL reader should use committed snapshot, not see uncommitted receipt.
        c=sqlite3.connect(self.db, isolation_level=None)
        try:
            c.execute('BEGIN IMMEDIATE')
            c.execute("UPDATE delivery_outbox SET status='DELIVERED',receipt=NULL WHERE delivery_id=?",(self.did,))
            report=self.audit.scan()
            self.assertNotIn('DELIVERED_RECEIPT_INVALID',self.codes(report))
            c.rollback()
        finally:
            c.close()

if __name__=='__main__': unittest.main()
