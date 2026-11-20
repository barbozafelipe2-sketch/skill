"""Minimal POSIX limits launcher for signed *trusted* local Python modules.

The parent starts a new session without preexec_fn (safe with heartbeat threads).
This launcher applies resource limits before exec of the original worker.py.
It does NOT sandbox untrusted Python code.
"""
import os
import pathlib
import resource
import sys


def main():
    if len(sys.argv) != 6:
        raise SystemExit(64)
    module, cpu_raw, memory_raw, output_raw, worker = sys.argv[1:]
    if worker != 'worker.py' or not module.isidentifier() or not module.startswith('skill_'):
        raise SystemExit(64)
    cpu, memory, output = int(cpu_raw), int(memory_raw), int(output_raw)
    if not 1 <= cpu <= 300 or not 10485760 <= memory <= 8 * 1024**3 or not 1 <= output <= 4 * 1024**2:
        raise SystemExit(64)
    resource.setrlimit(resource.RLIMIT_CPU, (cpu, cpu + 1))
    resource.setrlimit(resource.RLIMIT_AS, (memory, memory))
    resource.setrlimit(resource.RLIMIT_FSIZE, (output, output))
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    script = pathlib.Path(__file__).resolve().with_name('worker.py')
    os.execv(sys.executable, [sys.executable, '-I', str(script), module])

if __name__ == '__main__':
    main()
