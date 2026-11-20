"""Pre-40 secure reconciliation lane. Reference only, single authoritative SQLite file.

Legacy ReconciliationStore / reconcile_one are intentionally not trusted entry points.
Use SecuredReconciliationStore + secure_reconcile_one together; the old entry point
is explicitly blocked on this secure store. This is NOT a distributed production gate.
"""
from __future__ import annotations

import hmac
import hashlib
import json
import sqlite3
import time
from pathlib import Path

from remote_reconciliation import (ReconciliationStore, ReconcileClaim,
                                   ReconciliationOutcome)
from rotating_evidence_client import (PolicyBoundSignedEvidenceAdapter,
                                      VerifiedRemoteLookup)
from key_rotation import KeyPolicyStore
from signed_evidence_adapter import RESP_DOMAIN, RESPONSE_FIELDS, _strict_json


class SecuredReconciliationStore(ReconciliationStore):
    def __init__(self, path: str | Path, *, keys: KeyPolicyStore, provider: str, audience: str, credential_resolver):
        if not isinstance(keys, KeyPolicyStore):
            raise TypeError('key policy registry required')
        if not callable(credential_resolver):
            raise TypeError('trusted out-of-band credential resolver required')
        # Exact same resolved local SQLite file. ATTACHed/separate DB transactions
        # would not provide the atomic revocation check we require.
        if Path(path).resolve() != Path(keys.path).resolve():
            raise ValueError('key policies and outbox MUST share authoritative SQLite file')
        if not provider or not audience or not isinstance(provider, str) or not isinstance(audience, str):
            raise ValueError('provider and audience required')
        super().__init__(path)
        self._secure_provider = provider
        self._secure_audience = audience
        self._credentials = credential_resolver
        # Idempotent additive migration; nonce reservation and delivery commit
        # occur under the same BEGIN IMMEDIATE SQLite write transaction.
        with self._conn() as c:
            c.execute('''CREATE TABLE IF NOT EXISTS confirmed_response_nonces (
                provider TEXT NOT NULL, audience TEXT NOT NULL, nonce TEXT NOT NULL,
                delivery_id TEXT NOT NULL REFERENCES delivery_outbox(delivery_id),
                consumed_at REAL NOT NULL,
                PRIMARY KEY (provider,audience,nonce)
            )''')

    def finish_reconciliation(self, *args, **kwargs):
        raise PermissionError('legacy finalization disabled: verified commit required')

    def finish_verified(self, claim: ReconcileClaim, proof: VerifiedRemoteLookup | None = None,
                        *, lookup_failed: bool = False) -> ReconciliationOutcome:
        if not isinstance(claim, ReconcileClaim):
            raise TypeError('valid claim required')
        with self._conn() as c:
            c.execute('BEGIN IMMEDIATE')
            lock = c.execute('SELECT * FROM reconciliation_leases WHERE delivery_id=?',
                             (claim.delivery_id,)).fetchone()
            row = c.execute('SELECT * FROM delivery_outbox WHERE delivery_id=?',
                            (claim.delivery_id,)).fetchone()
            if (not lock or not row or lock['token'] != claim.token
                or lock['generation'] != claim.generation
                or row['idempotency_key'] != claim.idempotency_key):
                c.commit()
                return ReconciliationOutcome(claim.delivery_id, 'STALE', 'FENCED')
            now = time.time()
            if lock['lease_until'] <= now or row['status'] not in ('UNCERTAIN', 'QUARANTINED'):
                code = 'RECONCILIATION_LEASE_EXPIRED' if lock['lease_until'] <= now else 'STATE_CHANGED'
                c.execute('UPDATE reconciliation_leases SET token=NULL,lease_until=0 WHERE delivery_id=?',
                          (claim.delivery_id,))
                self._event(c, claim.delivery_id, 'LOOKUP_FINISH', code)
                c.commit()
                return ReconciliationOutcome(claim.delivery_id, 'STALE', code)

            code, receipt = ('REMOTE_LOOKUP_ERROR', None) if lookup_failed else self._evidence_code(
                proof, claim.idempotency_key, row['payload_sha256'])
            trusted = False
            if isinstance(proof, VerifiedRemoteLookup) and (
                proof.provider == self._secure_provider and
                proof.audience == self._secure_audience and
                proof.idempotency_key == claim.idempotency_key
            ):
                # No elevated trust based on adapter booleans or a bare receipt.
                checks = (
                    ('REQUEST_SIGN', proof.request_key_id,
                     proof.request_key_fingerprint, ('ACTIVE',)),
                    ('RESPONSE_VERIFY', proof.response_key_id,
                     proof.response_key_fingerprint, ('ACTIVE', 'VERIFY_ONLY')),
                )
                trusted = True
                for purpose, key_id, fingerprint, states in checks:
                    if not isinstance(key_id, str) or not isinstance(fingerprint, str):
                        trusted = False
                        break
                    kr = c.execute('SELECT fingerprint,status,starts_at,expires_at '
                                   'FROM signing_key_policies WHERE provider=? AND audience=? '
                                   'AND purpose=? AND key_id=?',
                                   (self._secure_provider,self._secure_audience,purpose,key_id)).fetchone()
                    if (kr is None or kr['status'] not in states
                        or not kr['starts_at'] <= now < kr['expires_at']
                        or not hmac.compare_digest(kr['fingerprint'], fingerprint)):
                        trusted = False
                        break
            # Recompute the response MAC INSIDE the same SQLite write transaction.
            # A fabricated VerifiedRemoteLookup or modified receipt is not evidence.
            if trusted:
                try:
                    body = proof.authenticated_response
                    signature = proof.response_signature
                    key_id = proof.response_key_id
                    if (type(body) is not bytes or len(body)>65536
                        or not isinstance(signature,str) or len(signature)!=64):
                        raise ValueError('invalid signed envelope')
                    secret = self._credentials('RESPONSE_VERIFY',key_id)
                    if type(secret) is not bytes or len(secret)<32:
                        raise ValueError('missing signing secret')
                    digest = hashlib.sha256(secret).hexdigest()
                    if digest != proof.response_key_fingerprint:
                        raise ValueError('secret fingerprint mismatch')
                    actual = hmac.new(secret,RESP_DOMAIN+body,hashlib.sha256).hexdigest()
                    if not hmac.compare_digest(actual,signature):
                        raise ValueError('invalid response MAC')
                    payload = _strict_json(body)
                    if (payload.keys() != RESPONSE_FIELDS
                        or payload['schema']!='skillmarket.lookup.v1'
                        or payload['provider']!=self._secure_provider
                        or payload['audience']!=self._secure_audience
                        or payload['idempotency_key']!=proof.idempotency_key
                        or payload['nonce']!=proof.request_nonce
                        or not isinstance(proof.request_nonce,str) or len(proof.request_nonce)!=32
                        or type(payload['issued_at']) is not int
                        or abs(now-payload['issued_at'])>300
                        or payload['status']!=proof.status
                        or payload['payload_sha256']!=proof.payload_sha256
                        or payload['receipt']!=proof.receipt
                        or payload['provider_reference']!=proof.provider_reference):
                        raise ValueError('signed envelope mismatch')
                except (KeyError,ValueError,TypeError,AttributeError):
                    trusted=False
            if trusted:
                # A previously authenticated response must not confirm a new claim
                # even if its signed timestamp remains inside the clock window.
                try:
                    c.execute('INSERT INTO confirmed_response_nonces '
                              '(provider,audience,nonce,delivery_id,consumed_at) '
                              'VALUES (?,?,?,?,?)',
                              (self._secure_provider,self._secure_audience,
                               proof.request_nonce,claim.delivery_id,now))
                except sqlite3.IntegrityError:
                    trusted = False
                    code = 'REPLAYED_SIGNED_EVIDENCE'
            if not trusted:
                if code != 'REPLAYED_SIGNED_EVIDENCE':
                    code = 'UNTRUSTED_OR_REVOKED_SIGNED_EVIDENCE'
                receipt = None

            valid_payload = self._valid_payload(c, row['job_id'],row['publisher_id'],row['payload_sha256'])
            if code == 'REMOTE_DELIVERED' and trusted and valid_payload is not None:
                outcome_status = 'DELIVERED'
                c.execute("UPDATE delivery_outbox SET status='DELIVERED',receipt=?,failure_code=NULL,updated_at=? "
                          'WHERE delivery_id=?', (receipt, now,claim.delivery_id))
            else:
                outcome_status = 'QUARANTINED'
                if code == 'REMOTE_DELIVERED' and valid_payload is None:
                    code = 'REMOTE_DELIVERED_BUT_UNTRUSTED'
                c.execute("UPDATE delivery_outbox SET status='QUARANTINED',receipt=NULL,"
                          'failure_code=?,updated_at=? WHERE delivery_id=?',
                          (code,now,claim.delivery_id))
            # Store a digest of normalized reference metadata, NOT raw receipt.
            metadata = json.dumps([getattr(proof,'status',None),getattr(proof,'response_key_id',None),
                                   getattr(proof,'provider_reference',None)],separators=(',',':'))
            self._event(c,claim.delivery_id,'LOOKUP_FINISH',code,
                        hashlib.sha256(metadata.encode()).hexdigest())
            c.execute('UPDATE reconciliation_leases SET token=NULL,lease_until=0 WHERE delivery_id=?',
                      (claim.delivery_id,))
            c.commit()
            return ReconciliationOutcome(claim.delivery_id,outcome_status,code)


def secure_reconcile_one(store: SecuredReconciliationStore, delivery_id: str,
                         sink: PolicyBoundSignedEvidenceAdapter, *, lease_seconds: float = 30):
    if not isinstance(store, SecuredReconciliationStore) or not isinstance(sink, PolicyBoundSignedEvidenceAdapter):
        raise PermissionError('secure store and policy-bound signed adapter required')
    if (Path(store.path).resolve() != Path(sink._key_store.path).resolve()
        or store._secure_provider != sink.provider
        or store._secure_audience != sink.audience):
        raise PermissionError('authoritative key and delivery DB mismatch')
    if isinstance(lease_seconds, bool) or not isinstance(lease_seconds, (float,int)) or lease_seconds <= sink.timeout_seconds + 1:
        raise ValueError('lease must exceed authenticated lookup timeout')
    claim = store.start_reconciliation(delivery_id, lease_seconds=lease_seconds)
    if claim is None:
        return ReconciliationOutcome(delivery_id,'NOT_CLAIMED','NOT_READY_OR_BUSY')
    try:
        proof = sink.lookup(idempotency_key=claim.idempotency_key)
    except Exception:
        return store.finish_verified(claim,lookup_failed=True)
    return store.finish_verified(claim,proof)
