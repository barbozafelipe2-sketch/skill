"""Stage 34: SQLite-fenced publisher revocation and subprocess cancellation.

Self-contained reference implementation. Integrate the SQL trust table and command
scheduler with stage 33 after auditing its exact schema; this is NOT an in-place patch.
"""
from __future__ import annotations

import os
import math
import threading
from contextlib import contextmanager
import signal
import sqlite3
import subprocess
import time
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence


@dataclass(frozen=True)
class Claim:
    job_id: str
    publisher_id: str
    token: str


@dataclass(frozen=True)
class Outcome:
    job_id: str
    status: str
    reason: str | None = None


class JobStore:
    """All trust checks and state transitions use BEGIN IMMEDIATE on one SQLite DB."""

    def __init__(self, path: str | Path):
        self.path = str(path)
        self.initialize()

    @contextmanager
    def _conn(self):
        conn = sqlite3.connect(self.path, timeout=5, isolation_level=None)
        try:
            conn.row_factory = sqlite3.Row
            conn.execute("PRAGMA busy_timeout=5000")
            conn.execute("PRAGMA foreign_keys=ON")
            yield conn
        except BaseException:
            conn.rollback()
            raise
        finally:
            conn.close()

    def initialize(self) -> None:
        with self._conn() as c:
            c.execute("PRAGMA journal_mode=WAL")
            c.executescript("""
                CREATE TABLE IF NOT EXISTS publisher_trust (
                    publisher_id TEXT PRIMARY KEY NOT NULL,
                    public_key TEXT NOT NULL,
                    revoked_at REAL
                );
                CREATE TABLE IF NOT EXISTS jobs (
                    job_id TEXT PRIMARY KEY NOT NULL,
                    publisher_id TEXT NOT NULL REFERENCES publisher_trust(publisher_id),
                    status TEXT NOT NULL DEFAULT 'QUEUED' CHECK(status IN
                        ('QUEUED','RUNNING','CANCEL_REQUESTED','CANCELLED',
                         'COMPLETED','FAILED','QUARANTINED')),
                    attempt_token TEXT,
                    heartbeat_at REAL,
                    lease_until REAL,
                    cancel_requested_at REAL,
                    finished_at REAL,
                    result_text TEXT,
                    failure_code TEXT,
                    CHECK(status != 'COMPLETED' OR result_text IS NOT NULL)
                );
                CREATE INDEX IF NOT EXISTS ix_jobs_publisher_status
                    ON jobs(publisher_id,status);
            """)

    @staticmethod
    def _trusted(c: sqlite3.Connection, publisher_id: str) -> bool:
        row = c.execute("SELECT revoked_at FROM publisher_trust WHERE publisher_id=?",
                        (publisher_id,)).fetchone()
        return row is not None and row["revoked_at"] is None

    def register_publisher(self, publisher_id: str, public_key: str) -> None:
        if not publisher_id or not public_key:
            raise ValueError("publisher_id and public_key required")
        with self._conn() as c:
            c.execute("BEGIN IMMEDIATE")
            existing = c.execute("SELECT public_key FROM publisher_trust WHERE publisher_id=?",
                                 (publisher_id,)).fetchone()
            if existing and existing["public_key"] != public_key:
                raise PermissionError("publisher public key replacement rejected")
            if not existing:
                c.execute("INSERT INTO publisher_trust(publisher_id, public_key) VALUES(?,?)",
                          (publisher_id, public_key))
            c.commit()

    def submit(self, job_id: str, publisher_id: str) -> None:
        with self._conn() as c:
            c.execute("BEGIN IMMEDIATE")
            if not self._trusted(c, publisher_id):
                raise PermissionError("publisher not trusted")
            c.execute("INSERT INTO jobs(job_id,publisher_id) VALUES(?,?)", (job_id, publisher_id))
            c.commit()

    def revoke(self, publisher_id: str) -> None:
        """Persist revocation and cancel queued/running jobs atomically."""
        with self._conn() as c:
            c.execute("BEGIN IMMEDIATE")
            row = c.execute("SELECT 1 FROM publisher_trust WHERE publisher_id=?",
                            (publisher_id,)).fetchone()
            if row is None:
                raise KeyError("unknown publisher")
            now = time.time()
            c.execute("UPDATE publisher_trust SET revoked_at=COALESCE(revoked_at,?) "
                      "WHERE publisher_id=?", (now, publisher_id))
            c.execute("UPDATE jobs SET status='CANCEL_REQUESTED', "
                      "cancel_requested_at=COALESCE(cancel_requested_at,?) "
                      "WHERE publisher_id=? AND status='RUNNING'", (now, publisher_id))
            c.execute("UPDATE jobs SET status='CANCELLED', finished_at=?, "
                      "failure_code='PUBLISHER_REVOKED' "
                      "WHERE publisher_id=? AND status='QUEUED'", (now, publisher_id))
            c.commit()

    def claim(self, job_id: str, lease_seconds: float = 10) -> Claim | None:
        if not math.isfinite(lease_seconds) or lease_seconds <= 0:
            raise ValueError("lease_seconds must be positive and finite")
        with self._conn() as c:
            c.execute("BEGIN IMMEDIATE")
            row = c.execute("SELECT publisher_id,status FROM jobs WHERE job_id=?", (job_id,)).fetchone()
            if row is None:
                c.commit()
                return None
            if row["status"] != "QUEUED":
                c.commit()
                return None
            if not self._trusted(c, row["publisher_id"]):
                c.execute("UPDATE jobs SET status='CANCELLED',finished_at=?, "
                          "failure_code='PUBLISHER_REVOKED' WHERE job_id=?",
                          (time.time(), job_id))
                c.commit()
                return None
            now = time.time()
            token = uuid.uuid4().hex
            c.execute("UPDATE jobs SET status='RUNNING',attempt_token=?, "
                      "heartbeat_at=?, lease_until=? WHERE job_id=? AND status='QUEUED'",
                      (token, now, now + lease_seconds, job_id))
            c.commit()
            return Claim(job_id, row["publisher_id"], token)

    def heartbeat(self, claim: Claim, lease_seconds: float = 10) -> bool:
        """Fail closed on missing trust, revoked publisher, stale token or status."""
        if not math.isfinite(lease_seconds) or lease_seconds <= 0:
            raise ValueError("lease_seconds must be positive and finite")
        with self._conn() as c:
            c.execute("BEGIN IMMEDIATE")
            row = c.execute("SELECT status,attempt_token,publisher_id,lease_until FROM jobs WHERE job_id=?",
                            (claim.job_id,)).fetchone()
            if row is None or row["attempt_token"] != claim.token or row["publisher_id"] != claim.publisher_id:
                c.commit()
                return False
            if row["status"] != "RUNNING" or not self._trusted(c, claim.publisher_id):
                if row["status"] == "RUNNING":
                    c.execute("UPDATE jobs SET status='CANCEL_REQUESTED', "
                              "cancel_requested_at=COALESCE(cancel_requested_at,?) WHERE job_id=?",
                              (time.time(), claim.job_id))
                c.commit()
                return False
            if row["lease_until"] is None or row["lease_until"] <= time.time():
                c.execute("UPDATE jobs SET status='QUARANTINED', "
                          "failure_code='STALE_LEASE',finished_at=? WHERE job_id=?",
                          (time.time(), claim.job_id))
                c.commit()
                return False
            now = time.time()
            c.execute("UPDATE jobs SET heartbeat_at=?,lease_until=? WHERE job_id=?",
                      (now, now + lease_seconds, claim.job_id))
            c.commit()
            return True

    def complete(self, claim: Claim, result_text: str) -> bool:
        """Result commit is fenced by trust, attempt token and job status."""
        with self._conn() as c:
            c.execute("BEGIN IMMEDIATE")
            row = c.execute("SELECT status,attempt_token,publisher_id,lease_until FROM jobs WHERE job_id=?",
                            (claim.job_id,)).fetchone()
            if row is None or row["attempt_token"] != claim.token or row["publisher_id"] != claim.publisher_id:
                c.commit()
                return False
            if row["status"] != "RUNNING" or not self._trusted(c, claim.publisher_id):
                if row["status"] in ("RUNNING", "CANCEL_REQUESTED"):
                    c.execute("UPDATE jobs SET status='CANCELLED',finished_at=?, "
                              "failure_code='PUBLISHER_REVOKED' WHERE job_id=?",
                              (time.time(), claim.job_id))
                c.commit()
                return False
            if row["lease_until"] is None or row["lease_until"] <= time.time():
                c.execute("UPDATE jobs SET status='QUARANTINED', "
                          "failure_code='STALE_LEASE',finished_at=? WHERE job_id=?",
                          (time.time(), claim.job_id))
                c.commit()
                return False
            c.execute("UPDATE jobs SET status='COMPLETED',result_text=?,finished_at=? "
                      "WHERE job_id=? AND status='RUNNING' AND attempt_token=?",
                      (result_text, time.time(), claim.job_id, claim.token))
            c.commit()
            return True

    def close_cancelled(self, claim: Claim, reason: str = "PUBLISHER_REVOKED") -> bool:
        with self._conn() as c:
            c.execute("BEGIN IMMEDIATE")
            cur = c.execute("UPDATE jobs SET status='CANCELLED',finished_at=?,failure_code=? "
                            "WHERE job_id=? AND publisher_id=? AND attempt_token=? "
                            "AND status IN ('RUNNING','CANCEL_REQUESTED')",
                            (time.time(), reason, claim.job_id, claim.publisher_id, claim.token))
            c.commit()
            return cur.rowcount == 1

    def fail(self, claim: Claim, reason: str) -> bool:
        with self._conn() as c:
            c.execute("BEGIN IMMEDIATE")
            row = c.execute("SELECT status,publisher_id,attempt_token FROM jobs WHERE job_id=?",
                            (claim.job_id,)).fetchone()
            if (not row or row["attempt_token"] != claim.token
                or row["publisher_id"] != claim.publisher_id):
                c.commit()
                return False
            if row["status"] != "RUNNING" or not self._trusted(c, claim.publisher_id):
                if row["status"] in ("RUNNING", "CANCEL_REQUESTED"):
                    c.execute("UPDATE jobs SET status='CANCELLED',finished_at=?, "
                              "failure_code='PUBLISHER_REVOKED' WHERE job_id=?",
                              (time.time(), claim.job_id))
                c.commit()
                return False
            c.execute("UPDATE jobs SET status='FAILED',finished_at=?,failure_code=? "
                      "WHERE job_id=? AND publisher_id=? AND attempt_token=?", (time.time(), reason, claim.job_id, claim.publisher_id, claim.token))
            c.commit()
            return True

    def public_result(self, job_id: str) -> str | None:
        """Only supported read/publication path: trust checked inside read transaction.

        External delivery is NOT atomic with SQLite revocation; see README.
        """
        with self._conn() as c:
            c.execute("BEGIN IMMEDIATE")
            row = c.execute("SELECT j.result_text FROM jobs j JOIN publisher_trust p "
                            "ON p.publisher_id=j.publisher_id "
                            "WHERE j.job_id=? AND j.status='COMPLETED' "
                            "AND p.revoked_at IS NULL", (job_id,)).fetchone()
            result = row["result_text"] if row else None
            c.commit()
            return result

    def get_job(self, job_id: str) -> dict | None:
        """Metadata-only inspection. Never expose result_text through this API."""
        with self._conn() as c:
            row = c.execute("SELECT job_id,publisher_id,status,"
                            "heartbeat_at,lease_until,cancel_requested_at,finished_at,"
                            "failure_code FROM jobs WHERE job_id=?", (job_id,)).fetchone()
            return dict(row) if row else None

    def quarantine_expired(self, now: float | None = None) -> int:
        """No automatic reclaims: old subprocess could still run on another worker."""
        with self._conn() as c:
            c.execute("BEGIN IMMEDIATE")
            cur = c.execute("UPDATE jobs SET status='QUARANTINED',failure_code='STALE_LEASE', "
                            "finished_at=? WHERE status IN ('RUNNING','CANCEL_REQUESTED') AND lease_until < ?",
                            (time.time(), now if now is not None else time.time()))
            c.commit()
            return cur.rowcount


def _group_exists(group_id: int) -> bool:
    if os.name != "posix":
        return False
    try:
        os.killpg(group_id, 0)
        return True
    except ProcessLookupError:
        return False


def _terminate_tree(proc: subprocess.Popen, grace_seconds: float) -> None:
    """Best-effort POSIX process-group kill (does not contain setsid/double-fork escapes)."""
    if os.name == "posix":
        group_id = proc.pid
        try:
            os.killpg(group_id, signal.SIGTERM)
        except ProcessLookupError:
            pass
        deadline = time.monotonic() + grace_seconds
        while time.monotonic() < deadline and _group_exists(group_id):
            time.sleep(.01)
        # KILL descendants even if the original process exited after launching them.
        if _group_exists(group_id):
            try:
                os.killpg(group_id, signal.SIGKILL)
            except ProcessLookupError:
                pass
        try:
            proc.wait(timeout=2)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait(timeout=2)
    else:
        # Windows: process-tree containment needs Job Objects, not this fallback.
        if proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=grace_seconds)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait(timeout=2)


def _rejection_outcome(store: JobStore, claim: Claim) -> Outcome:
    store.close_cancelled(claim)
    status = (store.get_job(claim.job_id) or {}).get("status", "QUARANTINED")
    return Outcome(claim.job_id, status, "REVOCATION_OR_FENCING")


def run_job(store: JobStore, job_id: str, argv: Sequence[str], *,
            heartbeat_interval: float = 0.05, grace_seconds: float = 0.2,
            timeout_seconds: float = 30, max_output_bytes: int = 64 * 1024) -> Outcome:
    """Run WITHOUT a shell; kill process group after revocation is observed.

    An unavoidable detection window exists between revoke() and next heartbeat.
    """
    if (not argv or isinstance(argv, (str, bytes))
        or not math.isfinite(heartbeat_interval) or heartbeat_interval <= 0
        or not math.isfinite(timeout_seconds) or timeout_seconds <= 0
        or not math.isfinite(grace_seconds) or grace_seconds < 0
        or not isinstance(max_output_bytes, int) or max_output_bytes <= 0):
        raise ValueError("invalid command or non-positive/non-finite runtime limit")
    claim = store.claim(job_id, lease_seconds=max(heartbeat_interval * 10, 1.0))
    if claim is None:
        return Outcome(job_id, "NOT_CLAIMED", "NOT_QUEUED_OR_REVOKED")
    # Close the gap between DB claim and spawn when revocation already happened.
    # A concurrent revoke *after* this fence still has an unavoidable detection
    # window; it must be followed by heartbeat cancellation and result fencing.
    if not store.heartbeat(claim):
        return _rejection_outcome(store, claim)

    started = time.monotonic()
    proc: subprocess.Popen | None = None
    reader: threading.Thread | None = None
    output = bytearray()
    overflow = threading.Event()
    reader_error: list[BaseException] = []

    def drain_stdout(pipe) -> None:
        """Bound stored output without unbounded disk writes or pipe deadlock."""
        try:
            while True:
                chunk = pipe.read(8192)
                if not chunk:
                    return
                space = max_output_bytes + 1 - len(output)
                if len(chunk) > space:
                    output.extend(chunk[:max(0, space)])
                    overflow.set()
                    return
                output.extend(chunk)
                if len(output) > max_output_bytes:
                    overflow.set()
                    return
        except BaseException as exc:
            reader_error.append(exc)

    try:
        proc = subprocess.Popen(list(argv), stdin=subprocess.DEVNULL,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                start_new_session=(os.name == "posix"), shell=False,
                                bufsize=0)
        assert proc.stdout is not None
        reader = threading.Thread(target=drain_stdout, args=(proc.stdout,), daemon=True)
        reader.start()
        next_beat = started
        while proc.poll() is None:
            now = time.monotonic()
            if overflow.is_set():
                _terminate_tree(proc, grace_seconds)
                if store.fail(claim, "OUTPUT_TOO_LARGE"):
                    return Outcome(job_id, "FAILED", "OUTPUT_TOO_LARGE")
                return _rejection_outcome(store, claim)
            if now >= next_beat:
                if not store.heartbeat(claim):
                    _terminate_tree(proc, grace_seconds)
                    return _rejection_outcome(store, claim)
                next_beat = now + heartbeat_interval
            if now - started >= timeout_seconds:
                _terminate_tree(proc, grace_seconds)
                if store.fail(claim, "PROCESS_TIMEOUT"):
                    return Outcome(job_id, "FAILED", "PROCESS_TIMEOUT")
                return _rejection_outcome(store, claim)
            time.sleep(min(heartbeat_interval / 4, 0.025))

        # Child processes in the same group cannot outlive their parent.
        # Descendants that detach into another session require OS sandboxing.
        if os.name == "posix" and _group_exists(proc.pid):
            _terminate_tree(proc, grace_seconds)
            if store.fail(claim, "DESCENDANTS_STILL_RUNNING"):
                return Outcome(job_id, "FAILED", "DESCENDANTS_STILL_RUNNING")
            return _rejection_outcome(store, claim)

        if reader is not None:
            reader.join(timeout=2)
            if reader.is_alive() or reader_error:
                if store.fail(claim, "OUTPUT_READ_FAILURE"):
                    return Outcome(job_id, "FAILED", "OUTPUT_READ_FAILURE")
                return _rejection_outcome(store, claim)
        if overflow.is_set():
            if store.fail(claim, "OUTPUT_TOO_LARGE"):
                return Outcome(job_id, "FAILED", "OUTPUT_TOO_LARGE")
            return _rejection_outcome(store, claim)
        # Fence before publishing even if the process ended between heartbeats.
        if not store.heartbeat(claim):
            return _rejection_outcome(store, claim)
        if proc.returncode != 0:
            if store.fail(claim, "EXIT_NONZERO"):
                return Outcome(job_id, "FAILED", "EXIT_NONZERO")
            return _rejection_outcome(store, claim)
        if store.complete(claim, output.decode("utf-8", errors="replace")):
            return Outcome(job_id, "COMPLETED")
        return _rejection_outcome(store, claim)
    except BaseException:
        if proc is not None:
            _terminate_tree(proc, grace_seconds)
        try:
            store.fail(claim, "WORKER_EXCEPTION")
        except sqlite3.Error:
            pass
        raise
    finally:
        if proc is not None and proc.stdout is not None:
            proc.stdout.close()
        if reader is not None:
            reader.join(timeout=1)
