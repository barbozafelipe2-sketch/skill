"""Stage 38: policy-bound client refreshes keys for every lookup, never TOFU.

The inbound response key is rechecked after the transport. This does NOT by
itself make a final delivery commit atomic with key revocation: deployment must
put verification-key state and delivery finalization in one authoritative DB.
"""
from __future__ import annotations

from typing import Callable
from dataclasses import dataclass
from signed_evidence_adapter import SignedEnvelopeLookup

from key_rotation import KeyPolicyStore, KeyPolicyError
from signed_evidence_adapter import (SignedEvidenceAdapter, EvidenceAuthenticationError,
                                    _normalize_headers, strict_https_get)


@dataclass(frozen=True)
class VerifiedRemoteLookup(SignedEnvelopeLookup):
    """Bound to the authenticated policy-bound lookup, not to caller flags."""
    provider: str = ''
    audience: str = ''
    request_key_id: str = ''
    request_key_fingerprint: str = ''
    response_key_id: str = ''
    response_key_fingerprint: str = ''


class PolicyBoundSignedEvidenceAdapter(SignedEvidenceAdapter):
    def __init__(self, *, key_store: KeyPolicyStore, secret_resolver: Callable,
                 endpoint: str, allowed_host: str, provider: str, audience: str,
                 timeout_seconds: float = 5, max_response_bytes: int = 16384,
                 max_skew_seconds: int = 60, transport=None, nonce_factory=None,
                 clock=None):
        if not isinstance(key_store, KeyPolicyStore) or not callable(secret_resolver):
            raise ValueError('pinned key policy and secret resolver required')
        self._key_store = key_store
        self._secret_resolver = secret_resolver
        self._transport_underlying = transport or strict_https_get
        self._options = dict(endpoint=endpoint, allowed_host=allowed_host,
                             provider=provider,audience=audience,
                             timeout_seconds=timeout_seconds,
                             max_response_bytes=max_response_bytes,
                             max_skew_seconds=max_skew_seconds,
                             nonce_factory=nonce_factory)
        if clock is not None:
            self._options['clock'] = clock
        self._clock38 = clock
        # Initialize a real pinned parent adapter; per-call instances are rebuilt.
        k = self._active('REQUEST_SIGN')
        verifier_keys = self._keys('RESPONSE_VERIFY')
        super().__init__(**{**self._options, 'request_key_id': k[0],
                            'request_secret': k[1], 'response_keys':verifier_keys,
                            'transport': self._transport_underlying})

    def _now(self):
        import time
        return time.time() if self._clock38 is None else self._clock38()

    def _active(self, purpose):
        key_id = self._key_store.active_id(provider=self.provider if hasattr(self,'provider') else self._options['provider'],
                                    audience=self.audience if hasattr(self,'audience') else self._options['audience'],
                                    purpose=purpose,now=self._now())
        secret = self._secret_resolver(purpose,key_id)
        if not self._key_store.check(provider=self._options['provider'],audience=self._options['audience'],
                                     purpose=purpose,key_id=key_id,secret=secret,now=self._now()):
            raise KeyPolicyError('active signing key unavailable')
        return key_id, secret

    def _keys(self, purpose):
        names = self._key_store.verifier_ids(provider=self._options['provider'],
                   audience=self._options['audience'],purpose=purpose,now=self._now())
        result = {}
        for name in names:
            secret = self._secret_resolver(purpose,name)
            if not self._key_store.check(provider=self._options['provider'],
                      audience=self._options['audience'],purpose=purpose,key_id=name,
                      secret=secret,now=self._now(),verification=True):
                raise KeyPolicyError('pinned response key mismatch')
            result[name] = secret
        if not result:
            raise KeyPolicyError('no accepted response verification keys')
        return result

    def lookup(self, *, idempotency_key: str):
        request_kid, request_secret = self._active('REQUEST_SIGN')
        accepted = self._keys('RESPONSE_VERIFY')
        signed_responses = []
        def policy_transport(url, headers, timeout, max_bytes):
            resp = self._transport_underlying(url,headers,timeout,max_bytes)
            from signed_evidence_adapter import HTTPResponse
            if not isinstance(resp, HTTPResponse):
                raise EvidenceAuthenticationError('invalid transport response')
            header = _normalize_headers(resp.headers)
            incoming_kid = header.get('x-skill-response-key-id','')
            if incoming_kid not in accepted or not self._key_store.check(
                 provider=self._options['provider'],audience=self._options['audience'],
                 purpose='RESPONSE_VERIFY',key_id=incoming_kid,
                 secret=accepted[incoming_kid],now=self._now(),verification=True):
                raise EvidenceAuthenticationError('response key revoked or untrusted')
            signed_responses.append(incoming_kid)
            return resp
        adapter = SignedEvidenceAdapter(**{
            **self._options,'request_key_id':request_kid,'request_secret':request_secret,
            'response_keys':accepted, 'transport':policy_transport})
        result=adapter.lookup(idempotency_key=idempotency_key)
        # Final client-side recheck (still cannot substitute for DB commit guard).
        if not self._key_store.check(provider=self._options['provider'],
                  audience=self._options['audience'],purpose='REQUEST_SIGN',
                  key_id=request_kid,secret=request_secret,now=self._now()):
            raise EvidenceAuthenticationError('request key revoked during lookup')
        if len(signed_responses) != 1:
            raise EvidenceAuthenticationError('exactly one verified response required')
        import hashlib
        kid = signed_responses[0]
        return VerifiedRemoteLookup(
            status=result.status, idempotency_key=result.idempotency_key,
            payload_sha256=result.payload_sha256, receipt=result.receipt,
            provider_reference=result.provider_reference,
            authenticated_response=result.authenticated_response,
            response_signature=result.response_signature,
            response_key_id=result.response_key_id,
            request_nonce=result.request_nonce,
            provider=self._options['provider'], audience=self._options['audience'],
            request_key_id=request_kid,
            request_key_fingerprint=hashlib.sha256(request_secret).hexdigest(),
            response_key_fingerprint=hashlib.sha256(accepted[kid]).hexdigest())
