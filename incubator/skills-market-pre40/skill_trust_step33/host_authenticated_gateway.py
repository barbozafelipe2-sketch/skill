"""Host-side signed tenant identity and strict scoped facade for stage33.

Internal service-to-service option. Public users must be authenticated by the
real product's OIDC/JWKS/session middleware before tokens are minted.
No hard-coded credentials or implicit tenant selection.
"""
from __future__ import annotations
from dataclasses import dataclass
import base64
from contextlib import closing
import hashlib
import hmac
import json
import os
import secrets
import sqlite3
import time

from stage33_verified_receipts import VerifiedReceiptStore


def _b64(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b'=').decode('ascii')


def _unb64(value: str) -> bytes:
    if not isinstance(value, str) or not value or any(c not in 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_' for c in value):
        raise PermissionError('bad token encoding')
    raw = base64.urlsafe_b64decode(value + '=' * (-len(value) % 4))
    if _b64(raw) != value:
        raise PermissionError('noncanonical token')
    return raw


def _strict_object(pairs):
    obj = {}
    for k, v in pairs:
        if k in obj:
            raise ValueError('duplicate JSON key')
        obj[k] = v
    return obj


@dataclass(frozen=True)
class Claims:
    tenant: str
    realm: str
    scopes: frozenset[str]
    token_id: str


class HostTokens:
    """No filesystem default. Host sets SKILLS_MARKET_AUTH_SECRET_B64 from a secret manager."""
    def __init__(self, secret: bytes, db_path: str, *, issuer='skills-market-host', audience='skills-market-internal'):
        if not isinstance(secret, bytes) or len(secret) < 32:
            raise ValueError('auth secret must have at least 256 bits')
        if not issuer or not audience or not isinstance(issuer, str) or not isinstance(audience, str):
            raise ValueError('issuer and audience required')
        self.secret, self.path, self.issuer, self.audience = secret, db_path, issuer, audience
        with closing(sqlite3.connect(db_path, timeout=5)) as db:
            db.execute('''CREATE TABLE IF NOT EXISTS stage33_revoked_auth_tokens
                (token_hash TEXT PRIMARY KEY NOT NULL, revoked_at INTEGER NOT NULL)''')
            db.commit()

    @classmethod
    def from_env(cls, db_path: str):
        encoded = os.environ.get('SKILLS_MARKET_AUTH_SECRET_B64')
        if not encoded:
            raise RuntimeError('host auth secret not provisioned')
        return cls(_unb64(encoded), db_path)

    def mint(self, tenant: str, realm: str, scopes: list[str], *, ttl: int = 300, now=None):
        if not (isinstance(tenant, str) and 0 < len(tenant) <= 128
                and isinstance(realm, str) and 0 < len(realm) <= 128
                and isinstance(scopes, list) and 0 < len(scopes) <= 12
                and all(isinstance(s, str) and s in {'jobs:read', 'jobs:submit', 'delivery:operate'} for s in scopes)
                and isinstance(ttl, int) and not isinstance(ttl, bool) and 1 <= ttl <= 900):
            raise ValueError('invalid host identity claims')
        now = int(time.time()) if now is None else now
        data = {'v':1, 'iss':self.issuer, 'aud':self.audience,'tenant':tenant,
                'realm':realm, 'scopes':sorted(set(scopes)), 'iat':now, 'exp':now+ttl,
                'jti':secrets.token_hex(16)}
        packed = json.dumps(data,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
        first = _b64(packed)
        mac = hmac.new(self.secret, b'SKILLS-MARKET-HOST-TOKEN-V1\0'+first.encode(), hashlib.sha256).digest()
        return first+'.'+_b64(mac)

    def verify(self, token: str, scope: str | None, *, now=None) -> Claims:
        try:
            first, second = token.split('.')
            raw = _unb64(first)
            signature = _unb64(second)
            if len(raw) > 2048 or len(signature) != 32:
                raise ValueError('token size')
            mac = hmac.new(self.secret, b'SKILLS-MARKET-HOST-TOKEN-V1\0'+first.encode(), hashlib.sha256).digest()
            if not hmac.compare_digest(mac, signature):
                raise ValueError('bad authentication')
            obj = json.loads(raw.decode('utf-8'), object_pairs_hook=_strict_object)
            if not isinstance(obj, dict) or set(obj) != {'v','iss','aud','tenant','realm','scopes','iat','exp','jti'}:
                raise ValueError('wrong claims')
            issued, expires = obj['iat'], obj['exp']
            now = int(time.time()) if now is None else now
            if (obj['v'] != 1 or obj['iss'] != self.issuer or obj['aud'] != self.audience
                or type(issued) is not int or type(expires) is not int
                or issued > now+30 or expires <= now or expires <= issued or expires - issued > 900
                or type(obj['tenant']) is not str or not 0 < len(obj['tenant']) <= 128
                or type(obj['realm']) is not str or not 0 < len(obj['realm']) <= 128
                or type(obj['jti']) is not str or len(obj['jti']) != 32
                or any(c not in '0123456789abcdef' for c in obj['jti'])
                or type(obj['scopes']) is not list or not obj['scopes']
                or not all(type(s) is str and s in {'jobs:read','jobs:submit','delivery:operate'} for s in obj['scopes'])
                or len(set(obj['scopes'])) != len(obj['scopes']) or (scope is not None and scope not in obj['scopes'])):
                raise ValueError('untrusted claims')
            digest = hashlib.sha256(token.encode()).hexdigest()
            with closing(sqlite3.connect(self.path, timeout=5)) as db:
                blocked = db.execute('SELECT 1 FROM stage33_revoked_auth_tokens WHERE token_hash=?',(digest,)).fetchone()
            if blocked:
                raise ValueError('revoked token')
            return Claims(obj['tenant'], obj['realm'], frozenset(obj['scopes']), obj['jti'])
        except (ValueError, TypeError, AttributeError, OverflowError, UnicodeError) as exc:
            raise PermissionError('invalid authorization') from exc

    def revoke(self, token: str, *, now=None):
        self.verify(token, None, now=now)
        now = int(time.time()) if now is None else now
        with closing(sqlite3.connect(self.path,timeout=5)) as db:
            db.execute('BEGIN IMMEDIATE')
            db.execute('INSERT OR IGNORE INTO stage33_revoked_auth_tokens VALUES (?,?)',
                       (hashlib.sha256(token.encode()).hexdigest(), now))
            db.commit()


class AuthenticatedSkillGateway:
    """No unauthenticated operations exposed. Not a network listener."""
    def __init__(self, store: VerifiedReceiptStore, auth: HostTokens):
        if not isinstance(store, VerifiedReceiptStore):
            raise TypeError('real signed store required')
        self._store, self._auth = store, auth

    def status(self, token: str, operation_id: str):
        c = self._auth.verify(token, 'jobs:read')
        return self._store.get(operation_id, tenant=c.tenant, realm=c.realm)

    def delivery_status(self, token: str, operation_id: str):
        c = self._auth.verify(token, 'jobs:read')
        return self._store.get_delivery(operation_id,c.tenant,c.realm)

    def cancel(self, token: str, operation_id: str):
        c = self._auth.verify(token, 'jobs:submit')
        return self._store.request_cancel(operation_id,c.realm,c.tenant)

    def claim_delivery(self, token: str, operation_id: str, ttl: int = 30):
        c = self._auth.verify(token, 'delivery:operate')
        return self._store.claim_delivery(operation_id,c.tenant,c.realm,ttl=ttl)

    def confirm_delivery(self, token: str, claim: dict, evidence: dict):
        c = self._auth.verify(token, 'delivery:operate')
        return self._store.confirm_signed_receipt(claim,c.tenant,c.realm,evidence)

    def bind_destination(self, token: str, operation_id: str, destination: str):
        c = self._auth.verify(token, 'delivery:operate')
        return self._store.bind_destination(operation_id,c.tenant,c.realm,destination)
