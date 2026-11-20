"""Stage 36 candidate: reconcile ambiguous external deliveries without re-sending.

The adapter provides remote *read-only* status lookups, not proof of independent
verification. SQL gating and audit are local SQLite reference mechanisms only.
"""
from __future__ import annotations

import hashlib
import json
import math
import sqlite3
import time
import uuid
from dataclasses import dataclass
from typing import Protocol, Literal

from durable_outbox import OutboxStore


@dataclass(frozen=True)
class RemoteLookup:
    status: Literal['DELIVERED', 'NOT_FOUND', 'UNKNOWN']
    idempotency_key: str
    payload_sha256: str | None = None
    receipt: str | None = None
    provider_reference: str | None = None


@dataclass(frozen=True)
class ReconcileClaim:
    delivery_id: str
    token: str
    generation: int
    idempotency_key: str


@dataclass(frozen=True)
class ReconciliationOutcome:
    delivery_id: str
    status: str
    reason: str | None = None


class ReadOnlyReconciliationSink(Protocol):
    supports_reconciliation: bool
    read_only_lookup: bool

    def lookup(self, *, idempotency_key: str) -> RemoteLookup:
        """Read-only lookup; externally authenticated adapter; never publish here."""
        ...


class ReconciliationStore(OutboxStore):
    """Local SQLite reference, DB-transacted fencing and hash-chained audit."""

    def __init__(self, path):
        super().__init__(path)
        with self._conn() as c:
            c.executescript("""
                CREATE TABLE IF NOT EXISTS reconciliation_leases (
                    delivery_id TEXT PRIMARY KEY REFERENCES delivery_outbox(delivery_id),
                    token TEXT,
                    generation INTEGER NOT NULL DEFAULT 0,
                    lease_until REAL NOT NULL DEFAULT 0
                );
                CREATE TABLE IF NOT EXISTS reconciliation_events (
                    delivery_id TEXT NOT NULL REFERENCES delivery_outbox(delivery_id),
                    seq INTEGER NOT NULL,
                    created_at REAL NOT NULL,
                    event_kind TEXT NOT NULL,
                    result_code TEXT NOT NULL,
                    evidence_digest TEXT NOT NULL,
                    prev_hash TEXT NOT NULL,
                    event_hash TEXT NOT NULL,
                    PRIMARY KEY (delivery_id, seq)
                );
                CREATE TRIGGER IF NOT EXISTS no_reconciliation_event_update
                BEFORE UPDATE ON reconciliation_events BEGIN
                  SELECT RAISE(ABORT, 'reconciliation audit is append-only');
                END;
                CREATE TRIGGER IF NOT EXISTS no_reconciliation_event_delete
                BEFORE DELETE ON reconciliation_events BEGIN
                  SELECT RAISE(ABORT, 'reconciliation audit is append-only');
                END;
            """)

    @staticmethod
    def _hash_event(prev: str, delivery_id: str, seq: int, when: float,
                    kind: str, code: str, evidence: str) -> str:
        data = [prev, delivery_id, seq, when, kind, code, evidence]
        return hashlib.sha256(json.dumps(data, separators=(',', ':'), ensure_ascii=True).encode()).hexdigest()

    @classmethod
    def _event(cls, c: sqlite3.Connection, delivery_id: str,
               kind: str, code: str, evidence: str = '') -> None:
        last = c.execute('SELECT seq,event_hash FROM reconciliation_events WHERE delivery_id=? '
                         'ORDER BY seq DESC LIMIT 1', (delivery_id,)).fetchone()
        seq = last['seq'] + 1 if last else 1
        prev = last['event_hash'] if last else '0' * 64
        when = time.time()
        digest = hashlib.sha256(evidence.encode('utf-8')).hexdigest()
        event_hash = cls._hash_event(prev, delivery_id, seq, when, kind, code, digest)
        c.execute('INSERT INTO reconciliation_events '
                  '(delivery_id,seq,created_at,event_kind,result_code,evidence_digest,prev_hash,event_hash) '
                  'VALUES (?,?,?,?,?,?,?,?)',
                  (delivery_id, seq, when, kind, code, digest, prev, event_hash))

    def start_reconciliation(self, delivery_id: str, lease_seconds: float = 30) -> ReconcileClaim | None:
        if (not isinstance(lease_seconds, (float, int)) or isinstance(lease_seconds, bool)
            or not math.isfinite(lease_seconds) or lease_seconds <= 0):
            raise ValueError('positive finite reconciliation lease required')
        with self._conn() as c:
            c.execute('BEGIN IMMEDIATE')
            row = c.execute('SELECT * FROM delivery_outbox WHERE delivery_id=?',
                            (delivery_id,)).fetchone()
            if not row:
                c.commit()
                return None
            now = time.time()
            # An unexpired external send may still be in flight: never race a lookup.
            if row['status'] in ('CLAIMED', 'CANCEL_REQUESTED'):
                if row['lease_until'] is None or row['lease_until'] > now:
                    c.commit()
                    return None
                c.execute("UPDATE delivery_outbox SET status='QUARANTINED',"
                          "failure_code='UNKNOWN_REMOTE_SIDE_EFFECT',updated_at=? "
                          'WHERE delivery_id=?', (now, delivery_id))
            elif row['status'] not in ('UNCERTAIN', 'QUARANTINED'):
                c.commit()
                return None
            lock = c.execute('SELECT token,generation,lease_until FROM reconciliation_leases '
                             'WHERE delivery_id=?', (delivery_id,)).fetchone()
            if lock and lock['token'] is not None and lock['lease_until'] > now:
                c.commit()
                return None
            token = uuid.uuid4().hex
            generation = (lock['generation'] + 1) if lock else 1
            if lock:
                c.execute('UPDATE reconciliation_leases SET token=?, generation=?,lease_until=? '
                          'WHERE delivery_id=?', (token, generation, now + lease_seconds, delivery_id))
            else:
                c.execute('INSERT INTO reconciliation_leases '
                          '(delivery_id,token,generation,lease_until) VALUES (?,?,?,?)',
                          (delivery_id, token, generation, now + lease_seconds))
            self._event(c, delivery_id, 'LOOKUP_START', 'READ_ONLY_LOOKUP', str(generation))
            c.commit()
            return ReconcileClaim(delivery_id, token, generation, row['idempotency_key'])

    @staticmethod
    def _evidence_code(evidence: RemoteLookup | None, expected_key: str,
                       expected_sha: str) -> tuple[str, str | None]:
        """Return classification + optional receipt; never trust external status alone."""
        if not isinstance(evidence, RemoteLookup):
            return 'INVALID_REMOTE_EVIDENCE', None
        if (not isinstance(evidence.idempotency_key, str)
            or evidence.idempotency_key != expected_key
            or not isinstance(evidence.status, str)
            or evidence.status not in ('DELIVERED', 'NOT_FOUND', 'UNKNOWN')
            or (evidence.provider_reference is not None and
                (not isinstance(evidence.provider_reference, str) or
                 len(evidence.provider_reference) > 256))):
            return 'INVALID_REMOTE_EVIDENCE', None
        if evidence.status == 'DELIVERED':
            if (not isinstance(evidence.payload_sha256, str)
                or evidence.payload_sha256 != expected_sha
                or not isinstance(evidence.receipt, str)
                or not 0 < len(evidence.receipt) <= 512):
                return 'INVALID_REMOTE_EVIDENCE', None
            return 'REMOTE_DELIVERED', evidence.receipt
        if evidence.receipt is not None or evidence.payload_sha256 is not None:
            return 'INVALID_REMOTE_EVIDENCE', None
        if evidence.status == 'NOT_FOUND':
            return 'REMOTE_NOT_FOUND_NO_RETRY', None
        return 'REMOTE_UNKNOWN', None

    def finish_reconciliation(self, claim: ReconcileClaim,
                              evidence: RemoteLookup | None = None, *,
                              lookup_failed: bool = False) -> ReconciliationOutcome:
        """Only current unexpired generation may finalize. Atomic trust+payload gate."""
        with self._conn() as c:
            c.execute('BEGIN IMMEDIATE')
            lock = c.execute('SELECT * FROM reconciliation_leases WHERE delivery_id=?',
                             (claim.delivery_id,)).fetchone()
            row = c.execute('SELECT * FROM delivery_outbox WHERE delivery_id=?',
                            (claim.delivery_id,)).fetchone()
            if (not lock or not row or lock['token'] != claim.token
                or lock['generation'] != claim.generation
                or row['idempotency_key'] != claim.idempotency_key):
                c.commit()
                return ReconciliationOutcome(claim.delivery_id, 'STALE', 'FENCED')
            now = time.time()
            if lock['lease_until'] <= now:
                # Old lookup may finish, but cannot commit. A new one can recheck.
                c.execute('UPDATE reconciliation_leases SET token=NULL,lease_until=0 '
                          'WHERE delivery_id=?', (claim.delivery_id,))
                self._event(c, claim.delivery_id, 'LOOKUP_FINISH', 'RECONCILIATION_LEASE_EXPIRED')
                c.commit()
                return ReconciliationOutcome(claim.delivery_id, 'STALE', 'LEASE_EXPIRED')
            if row['status'] not in ('UNCERTAIN', 'QUARANTINED'):
                c.execute('UPDATE reconciliation_leases SET token=NULL,lease_until=0 '
                          'WHERE delivery_id=?', (claim.delivery_id,))
                self._event(c, claim.delivery_id, 'LOOKUP_FINISH', 'STATE_CHANGED')
                c.commit()
                return ReconciliationOutcome(claim.delivery_id, 'STALE', 'STATE_CHANGED')

            code, receipt = ('REMOTE_LOOKUP_ERROR', None) if lookup_failed else self._evidence_code(
                evidence, claim.idempotency_key, row['payload_sha256'])
            # Only a receipt for the EXACT payload may unlock DELIVERED, and never
            # after trust revocation or completed-job modification.
            trusted_payload = self._valid_payload(c, row['job_id'], row['publisher_id'], row['payload_sha256'])
            if code == 'REMOTE_DELIVERED' and trusted_payload is not None:
                status = 'DELIVERED'
                c.execute("UPDATE delivery_outbox SET status='DELIVERED',receipt=?,failure_code=NULL,"
                          'updated_at=? WHERE delivery_id=?', (receipt, now, claim.delivery_id))
            else:
                status = 'QUARANTINED'
                if code == 'REMOTE_DELIVERED':
                    code = 'REMOTE_DELIVERED_BUT_UNTRUSTED'
                c.execute("UPDATE delivery_outbox SET status='QUARANTINED',receipt=NULL,"
                          'failure_code=?,updated_at=? WHERE delivery_id=?',
                          (code, now, claim.delivery_id))
            # Hash the observed evidence but never expose provider receipt in audit.
            evidence_str = json.dumps([getattr(evidence, 'status', None),
                                       getattr(evidence, 'idempotency_key', None),
                                       getattr(evidence, 'payload_sha256', None),
                                       getattr(evidence, 'receipt', None),
                                       getattr(evidence, 'provider_reference', None)],
                                      default=str, separators=(',', ':'))[:4096]
            self._event(c, claim.delivery_id, 'LOOKUP_FINISH', code, evidence_str)
            c.execute('UPDATE reconciliation_leases SET token=NULL,lease_until=0 '
                      'WHERE delivery_id=?', (claim.delivery_id,))
            c.commit()
            return ReconciliationOutcome(claim.delivery_id, status, code)

    def reconciliation_audit(self, delivery_id: str) -> list[dict]:
        """Return event metadata without receipt, lookup token, or raw evidence."""
        with self._conn() as c:
            return [dict(r) for r in c.execute(
                'SELECT seq,created_at,event_kind,result_code,evidence_digest,prev_hash,event_hash '
                'FROM reconciliation_events WHERE delivery_id=? ORDER BY seq', (delivery_id,))]

    def verify_audit_chain(self, delivery_id: str) -> bool:
        events = self.reconciliation_audit(delivery_id)
        prev = '0' * 64
        for n, row in enumerate(events, start=1):
            if (row['seq'] != n or row['prev_hash'] != prev or
                row['event_hash'] != self._hash_event(prev, delivery_id, n,
                                                    row['created_at'], row['event_kind'],
                                                    row['result_code'], row['evidence_digest'])):
                return False
            prev = row['event_hash']
        return True


def reconcile_one(store: ReconciliationStore, delivery_id: str,
                  sink: ReadOnlyReconciliationSink, *,
                  lease_seconds: float = 30) -> ReconciliationOutcome:
    """Single read-only remote lookup. Never sends or retries content."""
    if (getattr(sink, 'supports_reconciliation', None) is not True or
        getattr(sink, 'read_only_lookup', None) is not True):
        raise PermissionError('trusted read-only reconciliation adapter required')
    claim = store.start_reconciliation(delivery_id, lease_seconds=lease_seconds)
    if claim is None:
        return ReconciliationOutcome(delivery_id, 'NOT_CLAIMED', 'NOT_READY_OR_BUSY')
    try:
        evidence = sink.lookup(idempotency_key=claim.idempotency_key)
    except Exception:
        return store.finish_reconciliation(claim, lookup_failed=True)
    return store.finish_reconciliation(claim, evidence)
