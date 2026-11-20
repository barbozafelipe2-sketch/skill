"""Opt-in bounded stream supervisor over the real stage33 SignedLeaseStore.

No legacy entrypoints are exported. POSIX process-group cancellation, bounded
stdout/stderr, and SQLite revocation probes; cannot contain hostile Python code.
"""
from __future__ import annotations
import json
from contextlib import closing
import os
import pathlib
import selectors
import signal
import sqlite3
import subprocess
import sys
import tempfile
import time
from isolated_runner import ExecutionFailure, ExecutionTimeout, OutputLimit, IsolationError
from supervised_worker import Interrupted
from signed_runtime_bridge import SignedLeaseStore, SignedSupervisedWorker

class HardenedSignedWorker(SignedSupervisedWorker):
    def __init__(self, store: SignedLeaseStore, trusted_catalog: dict, *, limits=None,
                 heartbeat_interval=0.2, lease_ttl=3):
        super().__init__(store, trusted_catalog, limits=limits,
                         heartbeat_interval=heartbeat_interval, lease_ttl=lease_ttl)
        if not hasattr(os, 'killpg') or sys.platform == 'win32':
            raise IsolationError('POSIX process groups required')

    def _run(self, module, payload, op, worker, epoch, heartbeat):
        limits = self.limits
        if (not isinstance(limits.output_bytes, int) or not 1 <= limits.output_bytes <= 4*1024*1024
            or not isinstance(limits.cpu_seconds, int) or not 1 <= limits.cpu_seconds <= 300
            or not isinstance(limits.memory_bytes, int) or not 10485760 <= limits.memory_bytes <= 8*1024**3
            or not isinstance(limits.input_bytes, int) or not 1 <= limits.input_bytes <= 4*1024*1024
            or limits.wall_seconds <= 0):
            raise IsolationError('invalid runtime limits')
        body = json.dumps(payload, separators=(',', ':'), allow_nan=False).encode('utf-8')
        if len(body) > limits.input_bytes:
            raise IsolationError('input limit exceeded')
        launcher = pathlib.Path(__file__).with_name('bounded_worker_launcher.py')
        env = {'PATH':'/usr/bin:/bin', 'LANG':'C.UTF-8', 'PYTHONDONTWRITEBYTECODE':'1'}
        with tempfile.TemporaryDirectory(prefix='skill-hardened-') as tmp:
            proc = subprocess.Popen(
                [sys.executable, '-I', str(launcher), module, str(limits.cpu_seconds),
                 str(limits.memory_bytes), str(limits.output_bytes), 'worker.py'],
                cwd=tmp, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                env=env, start_new_session=True, close_fds=True)
            assert proc.stdin and proc.stdout and proc.stderr
            try:
                proc.stdin.write(body)
                proc.stdin.close()
                proc.stdin = None
                sel = selectors.DefaultSelector()
                out, err = bytearray(), bytearray()
                try:
                    sel.register(proc.stdout, selectors.EVENT_READ, out)
                    sel.register(proc.stderr, selectors.EVENT_READ, err)
                    deadline = time.monotonic() + limits.wall_seconds
                    last_probe = 0.0
                    while sel.get_map() or proc.poll() is None:
                        if heartbeat.lost:
                            raise Interrupted('heartbeat lost')
                        now_mono = time.monotonic()
                        if now_mono >= deadline:
                            raise ExecutionTimeout('wall timeout')
                        if now_mono - last_probe >= min(self.heartbeat_interval, 0.1):
                            with closing(sqlite3.connect(self.db_path, timeout=1)) as db:
                                row = db.execute('SELECT status,cancel_requested,worker,epoch,lease_until '
                                                 'FROM operations WHERE id=?',(op,)).fetchone()
                            if (not row or row[0] != 'RUNNING' or row[1] or row[2] != worker
                                or row[3] != epoch or row[4] <= int(time.time())):
                                raise Interrupted('cancelled or stale')
                            last_probe = now_mono
                        for key, _ in sel.select(min(0.05, max(0, deadline-now_mono))):
                            block = os.read(key.fd, min(16384, limits.output_bytes + 1))
                            if not block:
                                sel.unregister(key.fileobj)
                                continue
                            buffer = key.data
                            if len(buffer) + len(block) > limits.output_bytes:
                                raise OutputLimit('stream exceeds output limit')
                            buffer.extend(block)
                    if proc.wait(timeout=0.1):
                        raise ExecutionFailure('trusted worker returned failure')
                    try:
                        result = json.loads(out)
                    except (UnicodeDecodeError, ValueError) as exc:
                        raise ExecutionFailure('invalid worker JSON') from exc
                    if not isinstance(result, dict):
                        raise ExecutionFailure('worker must return object')
                    return result
                finally:
                    sel.close()
            finally:
                # Kill remaining descendants *even if the parent exited*, before reaping.
                try:
                    os.killpg(proc.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                try:
                    proc.wait(timeout=2)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    proc.wait(timeout=2)
                proc.stdout.close()
                proc.stderr.close()
