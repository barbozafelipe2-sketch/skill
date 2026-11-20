"""Stage 38 candidate: durable key *metadata* lifecycle and nonce replay prevention.

For a SINGLE SQLite database shared by all workers on one host. Cryptographic
secrets are never stored here. Admin authorization and secret resolution must
be implemented by a separately authenticated application boundary.
"""
from __future__ import annotations

import hashlib
import hmac
import math
import re
import sqlite3
import time
from pathlib import Path
from contextlib import contextmanager
from typing import Callable

from signed_evidence_adapter import KEY_ID_RE

PURPOSES = frozenset(('REQUEST_SIGN', 'REQUEST_VERIFY', 'RESPONSE_SIGN', 'RESPONSE_VERIFY'))
IDENTITY = re.compile(r'^[A-Za-z0-9._:-]{1,128}$')


class KeyPolicyError(ValueError):
    pass


class ReplayDetected(KeyPolicyError):
    pass


class KeyPolicyStore:
    def __init__(self, path: str | Path, *, authorizer: Callable):
        if not isinstance(path, (str, Path)) or str(path) in ('', ':memory:'):
            raise ValueError('persistent SQLite file path required')
        if not callable(authorizer):
            raise ValueError('external authenticated operator policy required')
        self.path = str(path)
        self._authorize = authorizer
        with self._conn() as c:
            c.executescript('''
                CREATE TABLE IF NOT EXISTS signing_key_policies (
                    provider TEXT NOT NULL, audience TEXT NOT NULL,
                    purpose TEXT NOT NULL, key_id TEXT NOT NULL,
                    fingerprint TEXT NOT NULL, status TEXT NOT NULL,
                    starts_at REAL NOT NULL, expires_at REAL NOT NULL,
                    created_at REAL NOT NULL, changed_at REAL NOT NULL,
                    PRIMARY KEY(provider,audience,purpose,key_id),
                    CHECK(status IN ('PENDING','ACTIVE','VERIFY_ONLY','REVOKED'))
                );
                CREATE UNIQUE INDEX IF NOT EXISTS signing_unique_fingerprint
                ON signing_key_policies(provider,audience,fingerprint);
                CREATE UNIQUE INDEX IF NOT EXISTS signing_unique_active
                ON signing_key_policies(provider,audience,purpose)
                WHERE status='ACTIVE';
                CREATE TABLE IF NOT EXISTS received_request_nonces (
                    provider TEXT NOT NULL, audience TEXT NOT NULL,
                    nonce TEXT NOT NULL, key_id TEXT NOT NULL,
                    issued_at INTEGER NOT NULL, consumed_at REAL NOT NULL,
                    PRIMARY KEY(provider,audience,nonce)
                );
                CREATE INDEX IF NOT EXISTS received_nonces_age
                ON received_request_nonces(consumed_at);
                CREATE TABLE IF NOT EXISTS signing_policy_events (
                    seq INTEGER PRIMARY KEY AUTOINCREMENT,
                    created_at REAL NOT NULL, provider TEXT NOT NULL,
                    audience TEXT NOT NULL, purpose TEXT NOT NULL,
                    key_id TEXT NOT NULL, event TEXT NOT NULL
                );
                CREATE TRIGGER IF NOT EXISTS signing_events_no_delete
                BEFORE DELETE ON signing_policy_events BEGIN
                  SELECT RAISE(ABORT,'key policy audit is append-only');
                END;
                CREATE TRIGGER IF NOT EXISTS signing_events_no_update
                BEFORE UPDATE ON signing_policy_events BEGIN
                  SELECT RAISE(ABORT,'key policy audit is append-only');
                END;
            ''')

    @contextmanager
    def _conn(self):
        c = sqlite3.connect(self.path, timeout=8, isolation_level=None)
        try:
            c.row_factory = sqlite3.Row
            c.execute('PRAGMA busy_timeout=8000')
            c.execute('PRAGMA journal_mode=WAL')
            c.execute('PRAGMA synchronous=FULL')
            yield c
        finally:
            c.close()

    @staticmethod
    def _identity(provider, audience, purpose, key_id=None):
        if (not isinstance(provider, str) or not IDENTITY.fullmatch(provider)
            or not isinstance(audience, str) or not IDENTITY.fullmatch(audience)
            or purpose not in PURPOSES
            or (key_id is not None and (not isinstance(key_id, str) or not KEY_ID_RE.fullmatch(key_id)))):
            raise KeyPolicyError('invalid provider/audience/purpose/key identifier')

    def _admin(self, operation, actor, provider, audience, purpose, key_id):
        # Never treat actor (a string or dict) as proof of authorization.
        # The injected authorizer MUST verify an authenticated principal.
        if self._authorize(operation, actor, provider, audience, purpose, key_id) is not True:
            raise PermissionError('authenticated key administrator required')

    @staticmethod
    def _secret(secret):
        if type(secret) is not bytes or len(secret) < 32:
            raise KeyPolicyError('32+ byte high-entropy secret required')
        return hashlib.sha256(secret).hexdigest()

    @staticmethod
    def _time(value):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
            raise KeyPolicyError('finite time required')
        return float(value)

    def provision(self, *, provider, audience, purpose, key_id, secret, actor,
                  starts_at=0.0, expires_at=4102444800.0):
        self._identity(provider, audience, purpose, key_id)
        self._admin('provision', actor, provider, audience, purpose, key_id)
        fp = self._secret(secret)
        starts, expires = self._time(starts_at), self._time(expires_at)
        if starts >= expires:
            raise KeyPolicyError('invalid key validity interval')
        with self._conn() as c:
            c.execute('BEGIN IMMEDIATE')
            # No silent key overwrite (even if caller uses same fingerprint).
            if c.execute('SELECT 1 FROM signing_key_policies WHERE provider=? AND audience=? '
                         'AND purpose=? AND key_id=?',
                         (provider, audience, purpose, key_id)).fetchone():
                raise KeyPolicyError('key id already registered')
            try:
                now = time.time()
                c.execute('INSERT INTO signing_key_policies VALUES (?,?,?,?,?,?,?,?,?,?)',
                          (provider, audience, purpose, key_id, fp, 'PENDING', starts, expires, now, now))
            except sqlite3.IntegrityError as exc:
                raise KeyPolicyError('secret reuse within provider/audience forbidden') from exc
            self._event(c, provider, audience, purpose, key_id, 'PROVISIONED')
            c.commit()

    @staticmethod
    def _event(c, provider, audience, purpose, key_id, event):
        c.execute('INSERT INTO signing_policy_events '
                  '(created_at,provider,audience,purpose,key_id,event) VALUES (?,?,?,?,?,?)',
                  (time.time(), provider, audience, purpose, key_id, event))

    def rotate(self, *, provider, audience, purpose, key_id, actor,
               grace_seconds=60, now=None):
        self._identity(provider, audience, purpose, key_id)
        self._admin('rotate', actor, provider, audience, purpose, key_id)
        now = self._time(time.time() if now is None else now)
        grace = self._time(grace_seconds)
        if not 0 <= grace <= 300:
            raise KeyPolicyError('grace seconds must be 0..300')
        with self._conn() as c:
            c.execute('BEGIN IMMEDIATE')
            new = c.execute('SELECT * FROM signing_key_policies WHERE provider=? AND audience=? '
                            'AND purpose=? AND key_id=?',
                            (provider, audience, purpose, key_id)).fetchone()
            if not new or new['status'] != 'PENDING' or not new['starts_at'] <= now < new['expires_at']:
                raise KeyPolicyError('new key must be pending and in validity window')
            old = c.execute('SELECT * FROM signing_key_policies WHERE provider=? AND audience=? '
                            'AND purpose=? AND status=?',
                            (provider, audience, purpose, 'ACTIVE')).fetchone()
            if old:
                if grace == 0:
                    c.execute('UPDATE signing_key_policies SET status=?,changed_at=? WHERE '
                              'provider=? AND audience=? AND purpose=? AND key_id=?',
                              ('REVOKED', now, provider, audience, purpose, old['key_id']))
                    self._event(c, provider, audience, purpose, old['key_id'], 'REVOKED_DURING_ROTATION')
                else:
                    c.execute('UPDATE signing_key_policies SET status=?,expires_at=?,changed_at=? '
                              'WHERE provider=? AND audience=? AND purpose=? AND key_id=?',
                              ('VERIFY_ONLY', min(old['expires_at'], now + grace), now,
                               provider, audience, purpose, old['key_id']))
                    self._event(c, provider, audience, purpose, old['key_id'], 'DEMOTED_VERIFY_ONLY')
            c.execute('UPDATE signing_key_policies SET status=?,changed_at=? WHERE '
                      'provider=? AND audience=? AND purpose=? AND key_id=?',
                      ('ACTIVE', now, provider, audience, purpose, key_id))
            self._event(c, provider, audience, purpose, key_id, 'ACTIVATED')
            c.commit()

    def revoke(self, *, provider, audience, purpose, key_id, actor):
        self._identity(provider, audience, purpose, key_id)
        self._admin('revoke', actor, provider, audience, purpose, key_id)
        with self._conn() as c:
            c.execute('BEGIN IMMEDIATE')
            row = c.execute('SELECT status FROM signing_key_policies WHERE provider=? AND audience=? '
                            'AND purpose=? AND key_id=?',
                            (provider, audience, purpose, key_id)).fetchone()
            if not row or row['status'] == 'REVOKED':
                raise KeyPolicyError('unknown or already revoked key')
            c.execute('UPDATE signing_key_policies SET status=?,changed_at=? WHERE '
                      'provider=? AND audience=? AND purpose=? AND key_id=?',
                      ('REVOKED', time.time(), provider, audience, purpose, key_id))
            self._event(c, provider, audience, purpose, key_id, 'REVOKED')
            c.commit()

    def _row(self, c, provider, audience, purpose, key_id):
        return c.execute('SELECT * FROM signing_key_policies WHERE provider=? AND audience=? '
                         'AND purpose=? AND key_id=?',
                         (provider, audience, purpose, key_id)).fetchone()

    def check(self, *, provider, audience, purpose, key_id, secret, now=None,
              verification=False) -> bool:
        self._identity(provider, audience, purpose, key_id)
        fp = self._secret(secret)
        now = self._time(time.time() if now is None else now)
        with self._conn() as c:
            row = self._row(c, provider, audience, purpose, key_id)
            if not row or not row['starts_at'] <= now < row['expires_at']:
                return False
            states = ('ACTIVE', 'VERIFY_ONLY') if verification else ('ACTIVE',)
            return row['status'] in states and hmac.compare_digest(row['fingerprint'], fp)

    def active_id(self, *, provider, audience, purpose, now=None) -> str:
        self._identity(provider, audience, purpose)
        now = self._time(time.time() if now is None else now)
        with self._conn() as c:
            row = c.execute('SELECT key_id FROM signing_key_policies WHERE provider=? AND audience=? '
                            'AND purpose=? AND status=? AND starts_at<=? AND expires_at>?',
                            (provider, audience, purpose, 'ACTIVE', now, now)).fetchone()
            if not row:
                raise KeyPolicyError('no active signing key')
            return row['key_id']

    def consume_nonce(self, *, provider, audience, key_id, nonce, issued_at, max_skew=60,
                      now=None):
        self._identity(provider, audience, 'REQUEST_VERIFY', key_id)
        now = self._time(time.time() if now is None else now)
        if (not isinstance(nonce, str) or not re.fullmatch(r'[0-9a-f]{32}', nonce)
            or type(issued_at) is not int or type(max_skew) is not int
            or not 1 <= max_skew <= 300
            or abs(now - issued_at) > max_skew):
            raise KeyPolicyError('invalid nonce or request timestamp')
        with self._conn() as c:
            c.execute('BEGIN IMMEDIATE')
            try:
                c.execute('INSERT INTO received_request_nonces VALUES (?,?,?,?,?,?)',
                          (provider, audience, nonce, key_id, issued_at, now))
            except sqlite3.IntegrityError as exc:
                raise ReplayDetected('nonce already consumed') from exc
            c.commit()

    def purge_old_nonces(self, *, actor, provider, audience, min_age_seconds=601,
                         now=None):
        self._identity(provider, audience, 'REQUEST_VERIFY')
        self._admin('purge_nonces', actor, provider, audience, 'REQUEST_VERIFY', '*')
        now = self._time(time.time() if now is None else now)
        min_age = self._time(min_age_seconds)
        if min_age < 601:
            raise KeyPolicyError('nonce minimum retention > 2x max clock skew')
        with self._conn() as c:
            c.execute('BEGIN IMMEDIATE')
            cur = c.execute('DELETE FROM received_request_nonces WHERE provider=? AND audience=? '
                            'AND consumed_at<?', (provider, audience, now - min_age))
            n = cur.rowcount
            c.commit()
            return n

    def audit(self):
        with self._conn() as c:
            return [dict(row) for row in c.execute(
                'SELECT seq,created_at,provider,audience,purpose,key_id,event '
                'FROM signing_policy_events ORDER BY seq')]

    def verify_and_consume(self, *, provider, audience, key_id, secret,
                           signature, request, max_skew=60, now=None):
        """HMAC + key status + nonce insertion are a SINGLE SQLite transaction."""
        from signed_evidence_adapter import (REQ_DOMAIN, SCHEMA, canonical_json, HEX_64_RE)
        self._identity(provider, audience, 'REQUEST_VERIFY', key_id)
        fp = self._secret(secret)
        now = self._time(time.time() if now is None else now)
        if (not isinstance(request, dict) or set(request) != {
                'schema', 'provider', 'audience', 'idempotency_key', 'nonce',
                'issued_at', 'method', 'path'}
            or request['schema'] != SCHEMA or request['provider'] != provider
            or request['audience'] != audience or request['method'] != 'GET'
            or request['path'] != '/v1/delivery-status'
            or not isinstance(request['idempotency_key'], str)
            or not re.fullmatch(r'[a-zA-Z0-9._:-]{1,200}',request['idempotency_key'])
            or type(request['issued_at']) is not int
            or type(max_skew) is not int or not 1 <= max_skew <= 300
            or abs(now - request['issued_at']) > max_skew
            or not isinstance(request['nonce'], str) or not re.fullmatch(r'[0-9a-f]{32}',request['nonce'])
            or not isinstance(signature, str) or not HEX_64_RE.fullmatch(signature)):
            raise KeyPolicyError('invalid authenticated request')
        expected = hmac.new(secret, REQ_DOMAIN + canonical_json(request), hashlib.sha256).hexdigest()
        if not hmac.compare_digest(expected, signature):
            raise KeyPolicyError('invalid authenticated request')
        with self._conn() as c:
            c.execute('BEGIN IMMEDIATE')
            row = self._row(c, provider, audience, 'REQUEST_VERIFY', key_id)
            if (not row or row['status'] not in ('ACTIVE','VERIFY_ONLY')
                or not row['starts_at'] <= now < row['expires_at']
                or not hmac.compare_digest(row['fingerprint'],fp)):
                raise KeyPolicyError('untrusted or revoked request key')
            try:
                c.execute('INSERT INTO received_request_nonces VALUES (?,?,?,?,?,?)',
                          (provider,audience,request['nonce'],key_id,request['issued_at'],now))
            except sqlite3.IntegrityError as exc:
                raise ReplayDetected('replayed authenticated request') from exc
            c.commit()

    def verifier_ids(self, *, provider, audience, purpose, now=None):
        self._identity(provider, audience, purpose)
        now = self._time(time.time() if now is None else now)
        with self._conn() as c:
            return tuple(row['key_id'] for row in c.execute(
                "SELECT key_id FROM signing_key_policies WHERE provider=? AND audience=? "
                "AND purpose=? AND status IN ('ACTIVE','VERIFY_ONLY') "
                "AND starts_at<=? AND expires_at>? ORDER BY key_id",
                (provider,audience,purpose,now,now)))
