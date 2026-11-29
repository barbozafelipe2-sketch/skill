"""Constrained subprocess runner for trusted Python skill modules (POSIX only).
Not a security boundary against malicious code; use OS/container sandbox for untrusted skills.
"""
from __future__ import annotations
import json, os, subprocess, sys, tempfile, pathlib, signal, resource
from dataclasses import dataclass

class IsolationError(Exception): pass
class ExecutionTimeout(IsolationError): pass
class ExecutionFailure(IsolationError): pass
class OutputLimit(IsolationError): pass

@dataclass(frozen=True)
class Limits:
    wall_seconds: float = 8.0
    cpu_seconds: int = 10
    memory_bytes: int = 512 * 1024 * 1024
    output_bytes: int = 65536
    input_bytes: int = 65536

def _limit_process(limits):
    os.setsid()
    resource.setrlimit(resource.RLIMIT_CPU, (limits.cpu_seconds, limits.cpu_seconds + 1))
    resource.setrlimit(resource.RLIMIT_AS, (limits.memory_bytes, limits.memory_bytes))
    resource.setrlimit(resource.RLIMIT_FSIZE, (limits.output_bytes, limits.output_bytes))
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))

def execute(module: str, payload: dict, *, allowed_modules: set[str], limits: Limits = Limits()) -> dict:
    if sys.platform == 'win32': raise IsolationError('POSIX required')
    if module not in allowed_modules or not module.isidentifier(): raise IsolationError('module not allowlisted')
    if not isinstance(payload, dict): raise IsolationError('payload must be object')
    body = json.dumps(payload, separators=(',', ':'), allow_nan=False).encode()
    if len(body) > limits.input_bytes: raise IsolationError('input too large')
    if min(limits.wall_seconds, limits.cpu_seconds, limits.memory_bytes, limits.output_bytes) <= 0:
        raise IsolationError('invalid limits')
    worker = pathlib.Path(__file__).with_name('worker.py')
    with tempfile.TemporaryDirectory(prefix='skill-run-') as temp:
        env = {'PATH': '/usr/bin:/bin', 'LANG': 'C.UTF-8', 'PYTHONPATH': str(worker.parent), 'PYTHONDONTWRITEBYTECODE':'1'}
        p = subprocess.Popen([sys.executable, '-I', str(worker), module], cwd=temp,
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            env=env, preexec_fn=lambda: _limit_process(limits))
        try:
            out, err = p.communicate(body, timeout=limits.wall_seconds)
        except subprocess.TimeoutExpired:
            os.killpg(p.pid, signal.SIGKILL)
            p.communicate()
            raise ExecutionTimeout('wall clock timeout')
        if len(out) > limits.output_bytes or len(err) > limits.output_bytes:
            raise OutputLimit('output exceeded limit')
        if p.returncode != 0: raise ExecutionFailure('worker failed (exit %s)' % p.returncode)
        try:
            result = json.loads(out)
            if not isinstance(result, dict): raise ValueError()
            return result
        except (ValueError, UnicodeDecodeError): raise ExecutionFailure('invalid worker output')
