"""Candidate stage 39 — read-only incident integrity and release-evidence gate.

Never repairs, retries, publishes, cancels, or marks a task delivered. This tool
operates ONLY on the bundled single-host SQLite reference schema. It is not a
production attestation or a replacement for independent source/CI review.
"""
from __future__ import annotations

import hashlib
import json
import math
import re
import sqlite3
import time
import zipfile
from contextlib import contextmanager
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Optional
from urllib.parse import quote

from remote_reconciliation import ReconciliationStore
from check_stage33_zip import inspect_stage33

HEX64 = re.compile(r'^[a-f0-9]{64}$')
REQUIRED_DELIVERY_TABLES = (
    'publisher_trust', 'jobs', 'delivery_outbox',
    'reconciliation_leases', 'reconciliation_events',
)
REQUIRED_KEY_TABLES = (
    'signing_key_policies', 'received_request_nonces', 'signing_policy_events',
)
PROOF_NAMES = (
    'original_stage33_tests', 'real_https_signed_roundtrip',
    'cross_host_concurrency', 'backup_restore_drill', 'owner_release_approval',
)


def opaque_ref(value: str) -> str:
    """Never export raw job IDs, receipts, publisher IDs, or tokens."""
    return hashlib.sha256(str(value).encode('utf-8')).hexdigest()[:16]


@dataclass(frozen=True)
class Finding:
    severity: str  # BLOCKER or WARNING
    code: str
    reference: str = ''  # hashed


@dataclass(frozen=True)
class AuditReport:
    schema: str
    scanned: dict
    findings: tuple[Finding, ...]
    ok_to_request_review: bool

    def to_dict(self):
        return {'schema': self.schema, 'scanned': dict(self.scanned),
                'findings': [asdict(x) for x in self.findings],
                'ok_to_request_review': self.ok_to_request_review}


@dataclass(frozen=True)
class GateReport:
    schema: str
    decision: str
    blockers: tuple[str, ...]
    evidence_present: tuple[str, ...]
    automated_production_approval: bool = False

    def to_dict(self):
        return asdict(self)


class ReadOnlyAudit:
    def __init__(self, delivery_db: str | Path, *, key_db: str | Path | None = None):
        self.delivery_db = Path(delivery_db)
        self.key_db = Path(key_db) if key_db is not None else None

    @staticmethod
    @contextmanager
    def _snapshot(path: Path):
        if not path.is_file():
            raise FileNotFoundError('SQLite database unavailable')
        # mode=ro is essential: never instantiate Store classes (they create tables).
        uri = 'file:' + quote(str(path.resolve()), safe='/') + '?mode=ro'
        c = sqlite3.connect(uri, uri=True, isolation_level=None, timeout=5)
        try:
            c.row_factory = sqlite3.Row
            c.execute('PRAGMA query_only=ON')
            c.execute('PRAGMA busy_timeout=5000')
            c.execute('BEGIN')
            yield c
            c.rollback()
        finally:
            c.close()

    @staticmethod
    def _tables(c, names, findings, scope):
        existing = {r['name'] for r in c.execute('SELECT name FROM sqlite_master WHERE type=?', ('table',))}
        for name in names:
            if name not in existing:
                findings.append(Finding('BLOCKER','MISSING_' + scope + '_TABLE_' + name.upper()))
        return all(name in existing for name in names)

    @staticmethod
    def _required_triggers(c, findings, scope):
        expected = ('no_reconciliation_event_update','no_reconciliation_event_delete') if scope == 'DELIVERY' else (
            'signing_events_no_delete','signing_events_no_update')
        actual = {r['name'] for r in c.execute("SELECT name FROM sqlite_master WHERE type='trigger'")}
        for name in expected:
            if name not in actual:
                findings.append(Finding('BLOCKER', scope + '_AUDIT_TRIGGER_MISSING_' + name.upper()))
        # Foreign keys may be disabled by a writer. These checks reveal orphaned rows.
        if scope == 'DELIVERY':
            for row in c.execute('PRAGMA foreign_key_check'):
                findings.append(Finding('BLOCKER','DELIVERY_FOREIGN_KEY_VIOLATION',opaque_ref(row[0])))

    @staticmethod
    def _integrity(c, findings, scope):
        try:
            status = c.execute('PRAGMA quick_check(1)').fetchone()[0]
            if status != 'ok':
                findings.append(Finding('BLOCKER',scope + '_SQLITE_INTEGRITY_FAIL'))
                return False
            return True
        except sqlite3.DatabaseError:
            findings.append(Finding('BLOCKER',scope + '_SQLITE_UNREADABLE'))
            return False

    @staticmethod
    def _event_integrity(c, findings):
        # Verify each chain from its first event in the same read snapshot.
        last = {}
        n = 0
        for e in c.execute('SELECT * FROM reconciliation_events ORDER BY delivery_id,seq'):
            n += 1
            did = e['delivery_id']
            seq, prev = last.get(did,(0, '0'*64))
            expected = ReconciliationStore._hash_event(prev,did,e['seq'],e['created_at'],
                e['event_kind'],e['result_code'],e['evidence_digest'])
            if (e['seq'] != seq+1 or e['prev_hash'] != prev or
                    not isinstance(e['event_hash'],str) or
                    not HEX64.fullmatch(e['event_hash']) or
                    e['event_hash'] != expected):
                findings.append(Finding('BLOCKER','RECONCILIATION_CHAIN_INVALID',opaque_ref(did)))
            last[did] = (e['seq'],e['event_hash'])
        return n

    @staticmethod
    def _delivery_invariants(c, findings, now):
        total = 0
        statuses = {}
        query = '''SELECT d.delivery_id,d.status,d.receipt,d.payload_sha256,
                   d.publisher_id,d.lease_until,d.job_id,d.idempotency_key,
                   j.status job_status,j.result_text,j.publisher_id job_publisher,
                   p.revoked_at
                   FROM delivery_outbox d LEFT JOIN jobs j ON j.job_id=d.job_id
                   LEFT JOIN publisher_trust p ON p.publisher_id=d.publisher_id'''
        for d in c.execute(query):
            total += 1
            st = d['status']
            statuses[st] = statuses.get(st,0) + 1
            ref = opaque_ref(d['delivery_id'])
            if d['job_status'] is None or d['publisher_id'] != d['job_publisher']:
                findings.append(Finding('BLOCKER','DELIVERY_JOB_OR_OWNER_INCONSISTENT',ref))
            if not isinstance(d['idempotency_key'],str) or not d['idempotency_key']:
                findings.append(Finding('BLOCKER','MISSING_IDEMPOTENCY_KEY',ref))
            if st == 'DELIVERED':
                if not isinstance(d['receipt'],str) or not 0 < len(d['receipt']) <= 512:
                    findings.append(Finding('BLOCKER','DELIVERED_RECEIPT_INVALID',ref))
                if d['job_status'] != 'COMPLETED' or not isinstance(d['result_text'],str):
                    findings.append(Finding('BLOCKER','DELIVERED_JOB_NOT_COMPLETED',ref))
                elif not isinstance(d['payload_sha256'],str) or hashlib.sha256(
                        d['result_text'].encode('utf-8')).hexdigest() != d['payload_sha256']:
                    findings.append(Finding('BLOCKER','DELIVERED_PAYLOAD_DIGEST_MISMATCH',ref))
                # A delivered item may validly predate later publisher revocation.
            elif d['receipt'] is not None:
                findings.append(Finding('BLOCKER','RECEIPT_ON_NONDELIVERED',ref))
            if d['revoked_at'] is not None and st in ('READY','CLAIMED'):
                findings.append(Finding('BLOCKER','REVOKED_PUBLISHER_ACTIVE_DELIVERY',ref))
            if st == 'CLAIMED' and (d['lease_until'] is None or d['lease_until'] <= now):
                findings.append(Finding('WARNING','STALE_DISPATCH_LEASE',ref))
        for j in c.execute('SELECT j.job_id,j.status,j.lease_until,p.revoked_at '
                            'FROM jobs j JOIN publisher_trust p ON p.publisher_id=j.publisher_id'):
            if j['revoked_at'] is not None and j['status'] in ('QUEUED','RUNNING'):
                findings.append(Finding('BLOCKER','REVOKED_PUBLISHER_ACTIVE_JOB',opaque_ref(j['job_id'])))
            if j['status'] == 'RUNNING' and (j['lease_until'] is None or j['lease_until'] <= now):
                findings.append(Finding('WARNING','STALE_JOB_LEASE',opaque_ref(j['job_id'])))
        return total, statuses

    @staticmethod
    def _key_invariants(c, findings, now):
        keys = 0
        statuses = {}
        for r in c.execute('SELECT * FROM signing_key_policies'):
            keys += 1
            statuses[r['status']] = statuses.get(r['status'],0)+1
            ref = opaque_ref(r['provider'] + '\x00' + r['audience'] + '\x00' + r['purpose']+'\x00'+r['key_id'])
            if (r['status'] not in ('PENDING','ACTIVE','VERIFY_ONLY','REVOKED') or
                    not isinstance(r['fingerprint'],str) or not HEX64.fullmatch(r['fingerprint']) or
                    not r['starts_at'] < r['expires_at']):
                findings.append(Finding('BLOCKER','INVALID_KEY_POLICY_RECORD',ref))
            if r['status']=='ACTIVE' and (r['starts_at'] > now or r['expires_at'] <= now):
                findings.append(Finding('WARNING','EXPIRED_OR_FUTURE_ACTIVE_KEY',ref))
        for row in c.execute("SELECT provider,audience,purpose,COUNT(*) AS n FROM signing_key_policies "
                             "WHERE status='ACTIVE' GROUP BY provider,audience,purpose HAVING COUNT(*)>1"):
            findings.append(Finding('BLOCKER','MULTIPLE_ACTIVE_KEYS',
                                    opaque_ref(row['provider']+row['audience']+row['purpose'])))
        count = c.execute('SELECT count(*) AS n FROM received_request_nonces').fetchone()['n']
        if keys == 0:
            findings.append(Finding('BLOCKER','NO_KEY_POLICIES'))
        return keys, count, statuses

    def scan(self, *, now: float | None = None) -> AuditReport:
        now = time.time() if now is None else now
        if isinstance(now,bool) or not isinstance(now,(int,float)) or not math.isfinite(now):
            raise ValueError('finite audit clock required')
        findings = []
        counts = {'deliveries':0, 'reconciliation_events':0, 'keys':0, 'nonces':0,
                  'statuses':{},'key_statuses':{}}
        try:
            with self._snapshot(self.delivery_db) as c:
                if self._integrity(c,findings,'DELIVERY') and self._tables(c,REQUIRED_DELIVERY_TABLES,findings,'DELIVERY'):
                    self._required_triggers(c,findings,'DELIVERY')
                    counts['deliveries'],counts['statuses']=self._delivery_invariants(c,findings,now)
                    counts['reconciliation_events']=self._event_integrity(c,findings)
        except (sqlite3.DatabaseError,FileNotFoundError,PermissionError,OverflowError,TypeError,ValueError):
            findings.append(Finding('BLOCKER','DELIVERY_DB_UNREADABLE_OR_ABSENT'))
        if self.key_db is None:
            findings.append(Finding('BLOCKER','KEY_DB_NOT_PROVIDED'))
        else:
            try:
                with self._snapshot(self.key_db) as c:
                    if self._integrity(c,findings,'KEY') and self._tables(c,REQUIRED_KEY_TABLES,findings,'KEY'):
                        self._required_triggers(c,findings,'KEY')
                        counts['keys'],counts['nonces'],counts['key_statuses']=self._key_invariants(c,findings,now)
            except (sqlite3.DatabaseError,FileNotFoundError,PermissionError,OverflowError,TypeError,ValueError):
                findings.append(Finding('BLOCKER','KEY_DB_UNREADABLE_OR_ABSENT'))
        findings.sort(key=lambda x:(x.severity,x.code,x.reference))
        return AuditReport('skillmarket.stage39.audit.v1',counts,tuple(findings),
                           not any(f.severity=='BLOCKER' for f in findings))


def assess_release(audit: AuditReport, *, original_stage33_zip: str | Path | None = None,
                   original_stage33_sha256: str | None = None,
                   independent_evidence: Optional[dict[str,str]] = None) -> GateReport:
    """Readiness inventory only: CANNOT authorize production or label TESTED.

    'independent_evidence' values are locators for review, not certification.
    No untrusted string or test count can override the absence of actual evidence.
    """
    if not isinstance(audit,AuditReport) or audit.schema != 'skillmarket.stage39.audit.v1':
        raise TypeError('valid read-only audit required')
    blockers=[f.code for f in audit.findings if f.severity == 'BLOCKER']
    if not original_stage33_zip or not original_stage33_sha256 or not HEX64.fullmatch(original_stage33_sha256):
        blockers.append('ORIGINAL_STAGE33_NOT_VERIFIED')
    else:
        try:
            p=Path(original_stage33_zip)
            if not p.is_file() or p.stat().st_size > 50_000_000:
                raise ValueError('invalid original archive')
            with p.open('rb') as source:
                sha=hashlib.file_digest(source, 'sha256').hexdigest()
            if sha != original_stage33_sha256:
                blockers.append('ORIGINAL_STAGE33_HASH_MISMATCH')
            else:
                # A matching caller-supplied digest is NOT enough: a fake or
                # malformed archive must not qualify for independent review.
                # No extraction or execution of untrusted archive contents.
                inspected = inspect_stage33(p)
                if inspected['sha256'] != sha or inspected['integrity'] != 'FULL_MEMBERS_CRC_CHECKED':
                    blockers.append('ORIGINAL_STAGE33_STATIC_INTAKE_REJECTED')
                elif (not inspected['matching_candidates']['tests'] or
                      not any(inspected['matching_candidates'][term] for term in ('sqlite','publisher','revoke'))):
                    # Prevent a harmless empty/irrelevant ZIP from qualifying as
                    # a stage-33 trust-and-revocation source archive. This is
                    # ONLY a superficial layout check, never provenance proof.
                    blockers.append('ORIGINAL_STAGE33_SOURCE_LAYOUT_INCOMPLETE')
        except (OSError,ValueError,TypeError,zipfile.BadZipFile):
            blockers.append('ORIGINAL_STAGE33_STATIC_INTAKE_REJECTED')
    evidence=[]
    for name in PROOF_NAMES:
        v=(independent_evidence or {}).get(name)
        if isinstance(v,str) and 0 < len(v) <= 2048 and (v.startswith('https://') or v.startswith('sha256:')):
            evidence.append(name)
        else:
            blockers.append('EVIDENCE_MISSING_' + name.upper())
    blockers=tuple(sorted(set(blockers)))
    # Even a populated inventory has not been independently authenticated here.
    return GateReport('skillmarket.stage39.gate.v1',
                      'BLOCKED' if blockers else 'INDEPENDENT_REVIEW_REQUIRED',
                      blockers, tuple(evidence), automated_production_approval=False)


def export_sanitized_report(audit: AuditReport, gate: GateReport) -> bytes:
    """Deterministic evidence bundle with no secret, token, or actual receipt."""
    if not isinstance(audit,AuditReport) or not isinstance(gate,GateReport):
        raise TypeError('validated reports required')
    return json.dumps({'audit': audit.to_dict(),'gate':gate.to_dict()},
                      sort_keys=True,ensure_ascii=True,separators=(',',':')).encode('ascii')
