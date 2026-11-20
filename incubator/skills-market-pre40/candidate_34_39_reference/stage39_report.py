"""Offline read-only stage39 audit CLI. Nonzero exit is deliberately fail-closed."""
from __future__ import annotations

import argparse
import sys
from safety_gate import ReadOnlyAudit, assess_release, export_sanitized_report


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description='Skills Market reference consistency gate (NO DEPLOY)')
    p.add_argument('--delivery-db', required=True)
    p.add_argument('--key-db')
    p.add_argument('--stage33-zip')
    p.add_argument('--stage33-sha256')
    a = p.parse_args(argv)
    try:
        audit = ReadOnlyAudit(a.delivery_db,key_db=a.key_db).scan()
        report = assess_release(audit,original_stage33_zip=a.stage33_zip,
                                original_stage33_sha256=a.stage33_sha256)
        sys.stdout.buffer.write(export_sanitized_report(audit,report) + b'\n')
    except Exception:
        # Avoid leaking paths, SQLite error text, and secret metadata to stdout.
        sys.stderr.write('audit unavailable — fail closed\n')
        return 2
    return 2 if report.decision == 'BLOCKED' else 3


if __name__ == '__main__':
    raise SystemExit(main())
