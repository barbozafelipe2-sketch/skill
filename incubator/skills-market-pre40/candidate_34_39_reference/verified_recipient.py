"""Stage 38 candidate: authenticated reference receiver for stage-37 signed GET.

The service validates the exact wire protocol and persists nonce use before
calling a READ-ONLY lookup. Real HTTPS, authorization, rate limits and secret
custody belong to the host deployment. This is a transport-independent core.
"""
from __future__ import annotations

import re
from urllib.parse import parse_qsl, quote, urlsplit
from typing import Callable

from signed_evidence_adapter import (SCHEMA, KEY_RE, HEX_64_RE, HTTPResponse,
                                    canonical_json, sign_response,
                                    _normalize_headers)
from key_rotation import KeyPolicyStore, KeyPolicyError
from remote_reconciliation import RemoteLookup


class RecipientRequestError(ValueError):
    pass


class VerifiedRecipient:
    """Require a mutually provisioned key registry and external secret resolver.

    status_lookup: callable, read-only authoritative source by opaque idempotency key.
    secret_resolver(purpose, key_id): bytes; never logs or persists secrets.
    """
    def __init__(self, *, policies: KeyPolicyStore, provider: str, audience: str,
                 secret_resolver: Callable, status_lookup: Callable,
                 clock: Callable, max_skew_seconds=60):
        if not isinstance(policies, KeyPolicyStore) or not callable(secret_resolver) or not callable(status_lookup):
            raise ValueError('key store, credential resolver and read-only lookup required')
        if type(max_skew_seconds) is not int or not 1 <= max_skew_seconds <= 300:
            raise ValueError('bounded timestamp skew required')
        KeyPolicyStore._identity(provider,audience,'REQUEST_VERIFY')
        self.policies = policies
        self.provider = provider
        self.audience = audience
        self.secrets = secret_resolver
        self.status_lookup = status_lookup
        self.clock = clock
        self.max_skew = max_skew_seconds

    def handle(self, *, method: str, url: str, headers) -> HTTPResponse:
        if method != 'GET':
            raise RecipientRequestError('only read-only GET supported')
        try:
            parsed = urlsplit(url)
            if (parsed.scheme not in ('', 'https') or parsed.username or parsed.password
                or parsed.fragment or parsed.path != '/v1/delivery-status'
                or parsed.query.count('&') or not parsed.query.startswith('key=')):
                raise RecipientRequestError('invalid lookup path')
            q = parse_qsl(parsed.query, keep_blank_values=True, strict_parsing=True)
            if len(q) != 1 or q[0][0] != 'key':
                raise RecipientRequestError('invalid query parameters')
            key = q[0][1]
            if not KEY_RE.fullmatch(key) or parsed.query != 'key=' + quote(key, safe=''):
                raise RecipientRequestError('noncanonical idempotency key')
            rh = _normalize_headers(headers)
            kid = rh.get('x-skill-request-key-id','')
            nonce = rh.get('x-skill-request-nonce','')
            sig = rh.get('x-skill-request-signature','')
            ts = rh.get('x-skill-request-timestamp','')
            if (not ts.isascii() or not re.fullmatch(r'(0|[1-9][0-9]{0,15})',ts)
                or rh.get('x-skill-provider') != self.provider
                or rh.get('x-skill-audience') != self.audience
                or not HEX_64_RE.fullmatch(sig)):
                raise RecipientRequestError('invalid authentication headers')
            request = {'schema':SCHEMA,'provider':self.provider,'audience':self.audience,
                       'idempotency_key':key,'nonce':nonce,'issued_at':int(ts),
                       'method':'GET','path':'/v1/delivery-status'}
            secret = self.secrets('REQUEST_VERIFY',kid)
            self.policies.verify_and_consume(provider=self.provider, audience=self.audience,
                        key_id=kid,secret=secret,signature=sig,request=request,
                        max_skew=self.max_skew,now=self.clock())
        except (KeyPolicyError, ValueError, TypeError, KeyError) as exc:
            # Fail closed: do not touch the delivery lookup on malformed/unauthenticated request.
            raise RecipientRequestError('lookup authentication rejected') from exc
        # Only authenticated unique GET requests reach this callback.
        evidence = self.status_lookup(key)
        if evidence is None:
            evidence = RemoteLookup('UNKNOWN', key)
        if not isinstance(evidence, RemoteLookup) or evidence.idempotency_key != key:
            raise RecipientRequestError('invalid authoritative lookup data')
        if evidence.status not in ('DELIVERED','UNKNOWN','NOT_FOUND'):
            raise RecipientRequestError('invalid authoritative lookup status')
        if evidence.status == 'DELIVERED':
            if (not isinstance(evidence.payload_sha256,str) or not HEX_64_RE.fullmatch(evidence.payload_sha256)
                or not isinstance(evidence.receipt,str) or not 0 < len(evidence.receipt) <= 512
                or not evidence.receipt.isprintable()):
                raise RecipientRequestError('invalid authoritative delivered evidence')
        elif evidence.payload_sha256 is not None or evidence.receipt is not None:
            raise RecipientRequestError('invalid undelivered evidence')
        if (evidence.provider_reference is not None and
            (not isinstance(evidence.provider_reference,str) or len(evidence.provider_reference)>256
             or not evidence.provider_reference.isprintable())):
            raise RecipientRequestError('invalid provider reference')
        payload = {'schema':SCHEMA,'provider':self.provider,'audience':self.audience,
                   'nonce':nonce,'idempotency_key':key,'issued_at':int(self.clock()),
                   'status':evidence.status,'payload_sha256':evidence.payload_sha256,
                   'receipt':evidence.receipt,'provider_reference':evidence.provider_reference}
        kid2 = self.policies.active_id(provider=self.provider,audience=self.audience,
                                        purpose='RESPONSE_SIGN',now=self.clock())
        secret2 = self.secrets('RESPONSE_SIGN',kid2)
        if not self.policies.check(provider=self.provider,audience=self.audience,
                                   purpose='RESPONSE_SIGN',key_id=kid2,secret=secret2,now=self.clock()):
            raise RecipientRequestError('response signing key no longer trusted')
        sig2 = sign_response(payload,secret2)
        return HTTPResponse(200, {'Content-Type':'application/json',
                                  'X-Skill-Response-Key-Id':kid2,
                                  'X-Skill-Response-Signature':sig2},canonical_json(payload))
