"""Safe local SQLite staging backup and restore validation.

Never overwrites an active DB. Caller provides an existing source; backup
writes a NEW file only. Dry-run restore copies into a temp directory and checks
integrity and critical table row counts. Not distributed DR.
"""
from __future__ import annotations
from contextlib import closing
from pathlib import Path
import hashlib
import os
import shutil
import sqlite3
import tempfile
import time

CRITICAL_TABLES = ('operations','publisher_trust','stage33_outbox','stage33_receipt_keys',
                   'stage33_receipt_nonces','stage33_delivery_destination')


def _sha256(path):
    digest=hashlib.sha256()
    with open(path,'rb') as f:
        for chunk in iter(lambda:f.read(1<<20),b''):
            digest.update(chunk)
    return digest.hexdigest()


def _check(db):
    checks=db.execute('PRAGMA quick_check').fetchall()
    if checks != [('ok',)]:
        raise RuntimeError('SQLite quick_check failed')
    foreign=db.execute('PRAGMA foreign_key_check').fetchall()
    if foreign:
        raise RuntimeError('SQLite foreign keys failed')
    found={row[0] for row in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    if not set(CRITICAL_TABLES).issubset(found):
        raise RuntimeError('mandatory trust/outbox tables missing')
    return {tbl:db.execute(f'SELECT COUNT(*) FROM {tbl}').fetchone()[0] for tbl in CRITICAL_TABLES}


def staging_backup(source: str,destination: str):
    src,dst=Path(source).resolve(),Path(destination).resolve()
    if src==dst or not src.is_file() or dst.exists():
        raise ValueError('backup source must exist and destination must be new')
    dst.parent.mkdir(parents=True,exist_ok=True)
    try:
        with closing(sqlite3.connect(f'file:{src}?mode=ro',uri=True,timeout=5)) as source_db:
            before=_check(source_db)
            with closing(sqlite3.connect(dst,timeout=5)) as backup_db:
                source_db.backup(backup_db)
        with closing(sqlite3.connect(f'file:{dst}?mode=ro',uri=True,timeout=5)) as restored_db:
            after=_check(restored_db)
        if before!=after:
            raise RuntimeError('backup rowcount mismatch')
        os.chmod(dst,0o600)
        return {'sha256':_sha256(dst),'size_bytes':dst.stat().st_size,'table_counts':after}
    except BaseException:
        if dst.exists():dst.unlink()
        raise


def staging_restore_dry_run(backup_path:str):
    backup=Path(backup_path).resolve()
    if not backup.is_file():raise ValueError('missing backup')
    with tempfile.TemporaryDirectory(prefix='sm-restore-') as td:
        restored=Path(td)/'dry-run.sqlite'
        shutil.copy2(backup,restored)
        with closing(sqlite3.connect(f'file:{restored}?mode=ro',uri=True,timeout=5)) as db:
            counts=_check(db)
        return {'restored_sha256':_sha256(restored),'same_backup_bytes':_sha256(restored)==_sha256(backup),
                'table_counts':counts,'production_modified':False}
