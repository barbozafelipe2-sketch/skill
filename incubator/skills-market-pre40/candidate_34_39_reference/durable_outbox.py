"""Candidate stage 35: persistent outbox with publisher-trust fencing.

This is a reference extension of stage-34's SQLite prototype, NOT a migration
or a guarantee of atomicity across external sinks. A sink must guarantee stable
idempotency keys and expose a way to reconcile ambiguous delivery.
"""
from __future__ import annotations

import hashlib
import math
import sqlite3
import time
import uuid
from dataclasses import dataclass
from typing import Protocol

from revocable_jobs import JobStore


@dataclass(frozen=True)
class DispatchClaim:
    delivery_id: str
    job_id: str
    publisher_id: str
    token: str
    idempotency_key: str


@dataclass(frozen=True)
class DispatchOutcome:
    delivery_id: str
    status: str
    reason: str | None = None


class IdempotentSink(Protocol):
    # This declaration is an adapter contract, not independent verification.
    supports_idempotency: bool

    def publish(self, payload: str, *, idempotency_key: str) -> str:
        """Return a durable delivery receipt; can raise on ambiguous failure."""
        ...


class OutboxStore(JobStore):
    """One local SQLite DB; no multi-host or external-side-effect atomicity."""

    def __init__(self, path):
        super().__init__(path)
        with self._conn() as c:
            c.executescript("""
                CREATE TABLE IF NOT EXISTS delivery_outbox (
                    delivery_id TEXT PRIMARY KEY NOT NULL,
                    job_id TEXT UNIQUE NOT NULL REFERENCES jobs(job_id),
                    publisher_id TEXT NOT NULL REFERENCES publisher_trust(publisher_id),
                    payload_sha256 TEXT NOT NULL,
                    idempotency_key TEXT NOT NULL UNIQUE,
                    status TEXT NOT NULL DEFAULT 'READY' CHECK(status IN
                        ('READY','CLAIMED','CANCEL_REQUESTED','CANCELLED',
                         'DELIVERED','QUARANTINED','UNCERTAIN')),
                    attempt_token TEXT,
                    attempt_count INTEGER NOT NULL DEFAULT 0,
                    lease_until REAL,
                    receipt TEXT,
                    failure_code TEXT,
                    created_at REAL NOT NULL,
                    updated_at REAL NOT NULL
                );
                CREATE INDEX IF NOT EXISTS ix_delivery_outbox_status
                    ON delivery_outbox(status,lease_until);
                CREATE INDEX IF NOT EXISTS ix_delivery_outbox_publisher
                    ON delivery_outbox(publisher_id,status);
            """)

    def revoke(self, publisher_id: str) -> None:
        """Trust + queued jobs + delivery cancellation in ONE transaction."""
        with self._conn() as c:
            c.execute('BEGIN IMMEDIATE')
            row = c.execute('SELECT 1 FROM publisher_trust WHERE publisher_id=?',
                            (publisher_id,)).fetchone()
            if row is None:
                raise KeyError('unknown publisher')
            now = time.time()
            c.execute('UPDATE publisher_trust SET revoked_at=COALESCE(revoked_at,?) '
                      'WHERE publisher_id=?', (now, publisher_id))
            c.execute("UPDATE jobs SET status='CANCEL_REQUESTED',"
                      'cancel_requested_at=COALESCE(cancel_requested_at,?) '
                      "WHERE publisher_id=? AND status='RUNNING'", (now, publisher_id))
            c.execute("UPDATE jobs SET status='CANCELLED',finished_at=?,"
                      "failure_code='PUBLISHER_REVOKED' "
                      "WHERE publisher_id=? AND status='QUEUED'", (now, publisher_id))
            c.execute("UPDATE delivery_outbox SET status='CANCELLED',"
                      "failure_code='PUBLISHER_REVOKED',updated_at=? "
                      "WHERE publisher_id=? AND status='READY'", (now, publisher_id))
            c.execute("UPDATE delivery_outbox SET status='CANCEL_REQUESTED',"
                      "failure_code='PUBLISHER_REVOKED_IN_FLIGHT',updated_at=? "
                      "WHERE publisher_id=? AND status='CLAIMED'", (now, publisher_id))
            c.commit()

    @staticmethod
    def _digest(payload: str) -> str:
        return hashlib.sha256(payload.encode('utf-8')).hexdigest()

    @staticmethod
    def _valid_payload(c: sqlite3.Connection, job_id: str,
                       publisher_id: str, expected_sha256: str) -> str | None:
        row = c.execute("SELECT j.result_text FROM jobs AS j "
                        "JOIN publisher_trust p ON p.publisher_id=j.publisher_id "
                        "WHERE j.job_id=? AND j.publisher_id=? "
                        "AND j.status='COMPLETED' AND p.revoked_at IS NULL",
                        (job_id, publisher_id)).fetchone()
        if row is None or row['result_text'] is None:
            return None
        result = row['result_text']
        return result if OutboxStore._digest(result) == expected_sha256 else None

    def enqueue(self, job_id: str) -> str:
        """Idempotent enqueue only for currently trusted, completed jobs."""
        with self._conn() as c:
            c.execute('BEGIN IMMEDIATE')
            row = c.execute("SELECT j.publisher_id,j.result_text FROM jobs j "
                            "JOIN publisher_trust p ON p.publisher_id=j.publisher_id "
                            "WHERE j.job_id=? AND j.status='COMPLETED' "
                            "AND p.revoked_at IS NULL", (job_id,)).fetchone()
            if row is None or row['result_text'] is None:
                raise PermissionError('job not completed or publisher revoked')
            sha = self._digest(row['result_text'])
            current = c.execute('SELECT delivery_id,payload_sha256 FROM delivery_outbox '
                                'WHERE job_id=?', (job_id,)).fetchone()
            if current:
                if current['payload_sha256'] != sha:
                    raise PermissionError('outbox payload changed')
                c.commit()
                return current['delivery_id']
            delivery_id = uuid.uuid4().hex
            # Stable across retries and process restarts. No PII or payload inside key.
            stable_key = 'skill-delivery:v1:' + hashlib.sha256((row['publisher_id'] + '\x00' + job_id).encode()).hexdigest()
            now = time.time()
            c.execute('INSERT INTO delivery_outbox('
                      'delivery_id,job_id,publisher_id,payload_sha256,idempotency_key,created_at,updated_at) '
                      'VALUES(?,?,?,?,?,?,?)',
                      (delivery_id, job_id, row['publisher_id'], sha, stable_key, now, now))
            c.commit()
            return delivery_id

    def claim_delivery(self, delivery_id: str, lease_seconds: float = 15) -> DispatchClaim | None:
        if not math.isfinite(lease_seconds) or lease_seconds <= 0:
            raise ValueError('positive finite lease required')
        with self._conn() as c:
            c.execute('BEGIN IMMEDIATE')
            row = c.execute('SELECT * FROM delivery_outbox WHERE delivery_id=?',
                            (delivery_id,)).fetchone()
            if not row or row['status'] != 'READY':
                c.commit()
                return None
            payload = self._valid_payload(c, row['job_id'], row['publisher_id'], row['payload_sha256'])
            if payload is None:
                c.execute("UPDATE delivery_outbox SET status='CANCELLED',"
                          "failure_code='TRUST_OR_PAYLOAD_INVALID',updated_at=? "
                          'WHERE delivery_id=?', (time.time(), delivery_id))
                c.commit()
                return None
            token = uuid.uuid4().hex
            now = time.time()
            c.execute("UPDATE delivery_outbox SET status='CLAIMED',attempt_token=?,"
                      'attempt_count=attempt_count+1,lease_until=?,updated_at=? '
                      "WHERE delivery_id=? AND status='READY'",
                      (token, now + lease_seconds, now, delivery_id))
            c.commit()
            return DispatchClaim(delivery_id, row['job_id'], row['publisher_id'],
                                 token, row['idempotency_key'])

    @staticmethod
    def _matches(row: sqlite3.Row | None, claim: DispatchClaim) -> bool:
        return bool(row and row['attempt_token'] == claim.token
                    and row['publisher_id'] == claim.publisher_id
                    and row['job_id'] == claim.job_id
                    and row['idempotency_key'] == claim.idempotency_key)

    def preflight(self, claim: DispatchClaim) -> str | None:
        """Revalidate trust+payload+token immediately before external dispatch.

        NOTE: still cannot atomically fence a sink outside the SQLite DB.
        """
        with self._conn() as c:
            c.execute('BEGIN IMMEDIATE')
            row = c.execute('SELECT * FROM delivery_outbox WHERE delivery_id=?',
                            (claim.delivery_id,)).fetchone()
            if not self._matches(row, claim):
                c.commit()
                return None
            if row['status'] != 'CLAIMED':
                c.commit()
                return None
            if row['lease_until'] is None or row['lease_until'] <= time.time():
                c.execute("UPDATE delivery_outbox SET status='QUARANTINED',"
                          "failure_code='LEASE_EXPIRED',updated_at=? WHERE delivery_id=?",
                          (time.time(), claim.delivery_id))
                c.commit()
                return None
            payload = self._valid_payload(c, claim.job_id, claim.publisher_id,
                                          row['payload_sha256'])
            if payload is None:
                c.execute("UPDATE delivery_outbox SET status='CANCEL_REQUESTED',"
                          "failure_code='TRUST_OR_PAYLOAD_INVALID',updated_at=? "
                          'WHERE delivery_id=?', (time.time(), claim.delivery_id))
                c.commit()
                return None
            c.commit()
            return payload

    def delivered(self, claim: DispatchClaim, receipt: str) -> bool:
        """Commit receipt only when publisher and payload are still trusted."""
        if not isinstance(receipt, str) or not receipt or len(receipt) > 512:
            raise ValueError('receipt must be nonempty and at most 512 characters')
        with self._conn() as c:
            c.execute('BEGIN IMMEDIATE')
            row = c.execute('SELECT * FROM delivery_outbox WHERE delivery_id=?',
                            (claim.delivery_id,)).fetchone()
            if (not self._matches(row, claim) or row['status'] != 'CLAIMED'
                or row['lease_until'] is None or row['lease_until'] <= time.time()
                or self._valid_payload(c, claim.job_id, claim.publisher_id,
                                       row['payload_sha256']) is None):
                c.commit()
                return False
            c.execute("UPDATE delivery_outbox SET status='DELIVERED',receipt=?,updated_at=? "
                      "WHERE delivery_id=? AND status='CLAIMED' AND attempt_token=?",
                      (receipt, time.time(), claim.delivery_id, claim.token))
            c.commit()
            return True

    def uncertain(self, claim: DispatchClaim, code: str) -> bool:
        """Never retry an ambiguous send automatically, even after worker crash."""
        if (not isinstance(code, str) or not code or len(code) > 100
                or not all(ch.isupper() or ch.isdigit() or ch == '_' for ch in code)):
            raise ValueError('safe short failure code required')
        with self._conn() as c:
            c.execute('BEGIN IMMEDIATE')
            row = c.execute('SELECT * FROM delivery_outbox WHERE delivery_id=?',
                            (claim.delivery_id,)).fetchone()
            if not self._matches(row, claim) or row['status'] not in ('CLAIMED','CANCEL_REQUESTED'):
                c.commit()
                return False
            c.execute("UPDATE delivery_outbox SET status='UNCERTAIN',failure_code=?,updated_at=? "
                      'WHERE delivery_id=? AND attempt_token=?',
                      (code, time.time(), claim.delivery_id, claim.token))
            c.commit()
            return True

    def quarantine_expired_deliveries(self, now: float | None = None) -> int:
        """Unknown external outcome: manual reconciliation is required."""
        with self._conn() as c:
            c.execute('BEGIN IMMEDIATE')
            t = time.time() if now is None else now
            cur = c.execute("UPDATE delivery_outbox SET status='QUARANTINED',"
                            "failure_code='UNKNOWN_REMOTE_SIDE_EFFECT',updated_at=? "
                            "WHERE status IN ('CLAIMED','CANCEL_REQUESTED') "
                            'AND lease_until <= ?', (time.time(), t))
            c.commit()
            return cur.rowcount

    def delivery_metadata(self, delivery_id: str) -> dict | None:
        """No payload, attempt token or receipt (treat receipt as internal)."""
        with self._conn() as c:
            row = c.execute('SELECT delivery_id,job_id,publisher_id,status,attempt_count,'
                            'lease_until,failure_code,created_at,updated_at '
                            'FROM delivery_outbox WHERE delivery_id=?',
                            (delivery_id,)).fetchone()
            return dict(row) if row else None

    def trusted_receipt(self, delivery_id: str) -> str | None:
        """Revocation hides historic local delivery acknowledgments."""
        with self._conn() as c:
            c.execute('BEGIN IMMEDIATE')
            row = c.execute('SELECT o.receipt FROM delivery_outbox o '
                            'JOIN publisher_trust p ON p.publisher_id=o.publisher_id '
                            "WHERE o.delivery_id=? AND o.status='DELIVERED' "
                            'AND p.revoked_at IS NULL', (delivery_id,)).fetchone()
            c.commit()
            return row['receipt'] if row else None


def dispatch_one(store: OutboxStore, delivery_id: str, sink: IdempotentSink, *,
                 lease_seconds: float = 15) -> DispatchOutcome:
    """One delivery attempt; crash/timeouts -> QUARANTINED, not silent retry.

    The sink MUST implement durable idempotency and remote status reconciliation;
    `supports_idempotency` is a declaration from the trusted adapter code, not proof.
    """
    if getattr(sink, 'supports_idempotency', None) is not True:
        raise PermissionError('verified idempotent sink adapter required')
    claim = store.claim_delivery(delivery_id, lease_seconds=lease_seconds)
    if claim is None:
        return DispatchOutcome(delivery_id, 'NOT_CLAIMED', 'NOT_READY_OR_REVOKED')
    data = store.preflight(claim)
    if data is None:
        return DispatchOutcome(delivery_id, 'BLOCKED', 'REVOCATION_OR_FENCING')
    try:
        receipt = sink.publish(data, idempotency_key=claim.idempotency_key)
    except Exception:
        store.uncertain(claim, 'REMOTE_RESULT_UNKNOWN')
        return DispatchOutcome(delivery_id, 'UNCERTAIN', 'RECONCILIATION_REQUIRED')
    if not isinstance(receipt, str) or not receipt or len(receipt) > 512:
        store.uncertain(claim, 'INVALID_RECEIPT')
        return DispatchOutcome(delivery_id, 'UNCERTAIN', 'RECONCILIATION_REQUIRED')
    if store.delivered(claim, receipt):
        return DispatchOutcome(delivery_id, 'DELIVERED')
    # The external sink may have received content. Fail closed locally.
    store.uncertain(claim, 'ACK_REJECTED_AFTER_SEND')
    return DispatchOutcome(delivery_id, 'UNCERTAIN', 'RECONCILIATION_REQUIRED')
