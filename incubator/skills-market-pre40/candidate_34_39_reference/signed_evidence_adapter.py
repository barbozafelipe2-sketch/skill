"""Candidate stage 37: authenticated read-only remote reconciliation evidence.

Pure standard-library implementation. The reference assumes a pre-provisioned,
trusted HTTPS recipient supporting the protocol. This client does not create a
server, provision keys, or prove production end-to-end interoperability.
"""
from __future__ import annotations

import hashlib
import hmac
import ipaddress
import json
import re
import secrets
import ssl
import time
from dataclasses import dataclass
from typing import Callable, Mapping
from urllib.parse import quote, urlsplit
from urllib.request import (Request, build_opener, HTTPSHandler, ProxyHandler,
                            HTTPRedirectHandler)

from remote_reconciliation import RemoteLookup, ReconciliationStore, ReconciliationOutcome, reconcile_one


SCHEMA = 'skillmarket.lookup.v1'
REQ_DOMAIN = b'skillmarket-lookup-request-v1\x00'
RESP_DOMAIN = b'skillmarket-lookup-response-v1\x00'
RESPONSE_FIELDS = frozenset({
    'schema', 'provider', 'audience', 'nonce', 'idempotency_key', 'issued_at',
    'status', 'payload_sha256', 'receipt', 'provider_reference',
})
KEY_ID_RE = re.compile(r'^[a-zA-Z0-9._-]{1,64}$')
HEX_64_RE = re.compile(r'^[0-9a-f]{64}$')
KEY_RE = re.compile(r'^[a-zA-Z0-9._:-]{1,200}$')
HOST_RE = re.compile(r'^[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?$')


class EvidenceAuthenticationError(ValueError):
    """Fail-closed validation error; caller must never mark a delivery delivered."""


@dataclass(frozen=True)
class HTTPResponse:
    status: int
    headers: Mapping[str, str] | tuple[tuple[str, str], ...]
    body: bytes


@dataclass(frozen=True)
class SignedEnvelopeLookup(RemoteLookup):
    """Raw authenticated signed response retained for final DB-transaction verification."""
    authenticated_response: bytes = b''
    response_signature: str = ''
    response_key_id: str = ''
    request_nonce: str = ''


def canonical_json(obj: object) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(',', ':'),
                      ensure_ascii=True, allow_nan=False).encode('ascii')


def sign_response(payload: dict, secret: bytes) -> str:
    """Server-side test helper / documented verification protocol.

    Not a production server; secrets must be provisioned out of band.
    """
    return hmac.new(secret, RESP_DOMAIN + canonical_json(payload), hashlib.sha256).hexdigest()


def _strict_json(data: bytes) -> dict:
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise EvidenceAuthenticationError('duplicate response JSON key')
            result[key] = value
        return result

    def no_constant(value):
        raise EvidenceAuthenticationError('non-finite JSON number')

    try:
        decoded = json.loads(data.decode('utf-8'), object_pairs_hook=unique,
                             parse_constant=no_constant)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise EvidenceAuthenticationError('malformed response JSON') from exc
    if not isinstance(decoded, dict):
        raise EvidenceAuthenticationError('response must be an object')
    return decoded


def _normalize_headers(headers: Mapping[str, str] | tuple[tuple[str, str], ...]) -> dict:
    clean = {}
    pairs = headers.items() if isinstance(headers, Mapping) else headers
    try:
        for key, val in pairs:
            if not isinstance(key, str) or not isinstance(val, str):
                raise EvidenceAuthenticationError('invalid response header')
            name = key.strip().lower()
            if name in clean:
                raise EvidenceAuthenticationError('duplicate response header')
            clean[name] = val.strip()
    except (TypeError, ValueError) as exc:
        if isinstance(exc, EvidenceAuthenticationError):
            raise
        raise EvidenceAuthenticationError('invalid response headers') from exc
    return clean


class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def strict_https_get(url: str, headers: dict, timeout_seconds: float, max_response_bytes: int) -> HTTPResponse:
    """Network transport: TLS validation by system CA, no proxy or redirects.

    Redirects and non-200 responses are rejected (no cross-host leak of auth).
    The fixed host is validated before calling this transport.
    """
    req = Request(url, headers=headers, method='GET')
    context = ssl.create_default_context()
    opener = build_opener(ProxyHandler({}), HTTPSHandler(context=context), _NoRedirect())
    with opener.open(req, timeout=timeout_seconds) as resp:
        status = resp.getcode()
        hdrs = tuple(resp.headers.items())
        # Bounded read even when Content-Length is absent/incorrect.
        body = resp.read(max_response_bytes + 1)
        return HTTPResponse(status, hdrs, body)


class SignedEvidenceAdapter:
    """HMAC v1 signed GET: provider/audience/nonce/key/timestamp bound.

    The public feature flags are only for the legacy stage-36 interface. The
    authentication is enforced by this class, not by the flags.
    """
    supports_reconciliation = True
    read_only_lookup = True

    def __init__(self, *, endpoint: str, allowed_host: str, provider: str,
                 audience: str, request_key_id: str, request_secret: bytes,
                 response_keys: Mapping[str, bytes], timeout_seconds: float = 5,
                 max_response_bytes: int = 16384, max_skew_seconds: int = 60,
                 transport: Callable | None = None,
                 nonce_factory: Callable[[], str] | None = None,
                 clock: Callable[[], float] = time.time):
        parts = urlsplit(endpoint)
        if (parts.scheme != 'https' or parts.username or parts.password
            or parts.query or parts.fragment or parts.path != '/v1/delivery-status'
            or parts.port not in (None, 443)):
            raise ValueError('pinned HTTPS endpoint required')
        host = parts.hostname
        if not isinstance(host, str) or host != allowed_host or not HOST_RE.fullmatch(host):
            raise ValueError('endpoint must match exact allowlisted host')
        try:
            ipaddress.ip_address(host)
        except ValueError:
            pass
        else:
            raise ValueError('IP literal endpoints are not allowed')
        if host in ('localhost',) or host.endswith(('.localhost', '.local')):
            raise ValueError('local endpoints not allowed')
        if not isinstance(provider, str) or not re.fullmatch(r'[A-Za-z0-9._:-]{1,128}', provider):
            raise ValueError('provider required')
        if not isinstance(audience, str) or not re.fullmatch(r'[A-Za-z0-9._:-]{1,128}', audience):
            raise ValueError('audience required')
        if not isinstance(request_key_id, str) or not KEY_ID_RE.fullmatch(request_key_id):
            raise ValueError('invalid request key ID')
        if not isinstance(request_secret, bytes) or len(request_secret) < 32:
            raise ValueError('request secret must contain at least 256 bits')
        if (not isinstance(response_keys, Mapping) or not response_keys or
            any(not isinstance(k, str) or not KEY_ID_RE.fullmatch(k) or
                not isinstance(s, bytes) or len(s) < 32 for k, s in response_keys.items())):
            raise ValueError('pin valid response signing keys')
        if (isinstance(timeout_seconds, bool) or not isinstance(timeout_seconds, (int, float))
            or not 0 < timeout_seconds <= 20):
            raise ValueError('bounded timeout required')
        if (type(max_response_bytes) is not int or not 1024 <= max_response_bytes <= 65536):
            raise ValueError('bounded response size required')
        if (type(max_skew_seconds) is not int or not 1 <= max_skew_seconds <= 300):
            raise ValueError('bounded timestamp skew required')
        self.endpoint = endpoint
        self.allowed_host = host
        self.provider = provider
        self.audience = audience
        self.request_key_id = request_key_id
        self._request_secret = request_secret
        self._response_keys = dict(response_keys)
        self.timeout_seconds = float(timeout_seconds)
        self.max_response_bytes = max_response_bytes
        self.max_skew_seconds = max_skew_seconds
        self._transport = transport or strict_https_get
        self._nonce_factory = nonce_factory or (lambda: secrets.token_hex(16))
        self._clock = clock

    def lookup(self, *, idempotency_key: str) -> RemoteLookup:
        if not isinstance(idempotency_key, str) or not KEY_RE.fullmatch(idempotency_key):
            raise EvidenceAuthenticationError('invalid idempotency key')
        nonce = self._nonce_factory()
        if not isinstance(nonce, str) or not re.fullmatch('[0-9a-f]{32}', nonce):
            raise EvidenceAuthenticationError('invalid request nonce')
        issued_at = int(self._clock())
        request = {
            'schema': SCHEMA, 'provider': self.provider, 'audience': self.audience,
            'idempotency_key': idempotency_key, 'nonce': nonce, 'issued_at': issued_at,
            'method': 'GET', 'path': '/v1/delivery-status',
        }
        sig = hmac.new(self._request_secret, REQ_DOMAIN + canonical_json(request),
                       hashlib.sha256).hexdigest()
        headers = {
            'Accept': 'application/json',
            'X-Skill-Request-Key-Id': self.request_key_id,
            'X-Skill-Request-Signature': sig,
            'X-Skill-Request-Nonce': nonce,
            'X-Skill-Request-Timestamp': str(issued_at),
            'X-Skill-Provider': self.provider,
            'X-Skill-Audience': self.audience,
        }
        url = self.endpoint + '?key=' + quote(idempotency_key, safe='')
        response = self._transport(url, headers, self.timeout_seconds, self.max_response_bytes)
        if not isinstance(response, HTTPResponse) or response.status != 200:
            raise EvidenceAuthenticationError('unexpected HTTP response')
        if not isinstance(response.body, bytes) or len(response.body) > self.max_response_bytes:
            raise EvidenceAuthenticationError('oversized or invalid response body')
        rh = _normalize_headers(response.headers)
        ct = rh.get('content-type', '').split(';', 1)[0].strip().lower()
        if ct != 'application/json':
            raise EvidenceAuthenticationError('unexpected media type')
        key_id = rh.get('x-skill-response-key-id', '')
        signature = rh.get('x-skill-response-signature', '')
        if key_id not in self._response_keys or not HEX_64_RE.fullmatch(signature):
            raise EvidenceAuthenticationError('untrusted response signature identity')
        data = _strict_json(response.body)
        if data.keys() != RESPONSE_FIELDS:
            raise EvidenceAuthenticationError('response schema mismatch')
        expected_sig = sign_response(data, self._response_keys[key_id])
        if not hmac.compare_digest(expected_sig, signature):
            raise EvidenceAuthenticationError('signature verification failed')
        if (data['schema'] != SCHEMA or data['provider'] != self.provider
            or data['audience'] != self.audience or data['nonce'] != nonce
            or data['idempotency_key'] != idempotency_key
            or type(data['issued_at']) is not int
            or abs(int(self._clock()) - data['issued_at']) > self.max_skew_seconds
            or data['issued_at'] < issued_at - self.max_skew_seconds):
            raise EvidenceAuthenticationError('replay or binding mismatch')
        status = data['status']
        sha = data['payload_sha256']
        receipt = data['receipt']
        ref = data['provider_reference']
        if (status not in ('DELIVERED', 'NOT_FOUND', 'UNKNOWN') or
            (ref is not None and (not isinstance(ref, str) or len(ref) > 256 or not ref.isprintable()))):
            raise EvidenceAuthenticationError('invalid remote state')
        if status == 'DELIVERED':
            if (not isinstance(sha, str) or not HEX_64_RE.fullmatch(sha)
                or not isinstance(receipt, str) or not 0 < len(receipt) <= 512
                or not receipt.isprintable()):
                raise EvidenceAuthenticationError('invalid delivery evidence')
        elif sha is not None or receipt is not None:
            raise EvidenceAuthenticationError('non-delivered state carries receipt')
        return SignedEnvelopeLookup(status, idempotency_key, sha, receipt, ref,
                                    response.body, signature, key_id, nonce)


def reconcile_signed_one(store: ReconciliationStore, delivery_id: str,
                         sink: SignedEvidenceAdapter, *,
                         lease_seconds: float = 30) -> ReconciliationOutcome:
    """Pinned adapter + timeout shorter than DB lease; old runs are fenced."""
    if not isinstance(sink, SignedEvidenceAdapter):
        raise PermissionError('authenticated adapter required')
    if (not isinstance(lease_seconds, (int, float)) or isinstance(lease_seconds, bool)
        or lease_seconds <= sink.timeout_seconds + 1):
        raise ValueError('lease must exceed HTTP timeout by one second')
    return reconcile_one(store, delivery_id, sink, lease_seconds=lease_seconds)
