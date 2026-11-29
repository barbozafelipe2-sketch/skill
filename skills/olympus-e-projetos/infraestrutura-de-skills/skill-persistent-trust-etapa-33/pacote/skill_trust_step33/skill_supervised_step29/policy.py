"""Fail-closed skill authorization decision point; no execution or token issuance."""
from dataclasses import dataclass, asdict
from hashlib import sha256
import json
from typing import Any
from validate_manifest import validate

REALMS = frozenset({'personal', 'commercial'})

@dataclass(frozen=True)
class Principal:
    subject: str
    verified: bool
    realm: str
    tenant_id: str
    scopes: frozenset[str]

@dataclass(frozen=True)
class Request:
    realm: str
    tenant_id: str
    input_payload: dict
    operation_id: str
    estimated_cost_usd: float
    requested_timeout_ms: int
    requested_retries: int

@dataclass(frozen=True)
class Approval:
    subject: str
    realm: str
    tenant_id: str
    skill_id: str
    skill_version: str
    operation_id: str
    payload_sha256: str
    granted: bool

@dataclass(frozen=True)
class Decision:
    allowed: bool
    reasons: tuple[str, ...]


def canonical_hash(payload: dict) -> str:
    return sha256(json.dumps(payload, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False).encode()).hexdigest()


def authorize(manifest: dict, principal: Principal, request: Request, approval: Approval | None = None) -> Decision:
    """Evaluate a trusted manifest against verified host identity and request context.

    Caller MUST authenticate principal and approval out of band. This function cannot
    distinguish forged Python dataclasses from trusted authentication assertions.
    """
    errors = validate(manifest)
    if errors:
        return Decision(False, ('invalid_manifest',))
    reasons = []
    if not principal.verified or not principal.subject.strip(): reasons.append('unverified_identity')
    if principal.realm not in REALMS or request.realm not in REALMS: reasons.append('invalid_realm')
    if not principal.tenant_id or not request.tenant_id: reasons.append('missing_tenant')
    if principal.realm != request.realm or principal.tenant_id != request.tenant_id: reasons.append('realm_or_tenant_mismatch')
    required = set(manifest['permissions']['scopes'])
    if not required.issubset(principal.scopes): reasons.append('missing_scope')
    limits = manifest['limits']
    if not isinstance(request.estimated_cost_usd, (int, float)) or isinstance(request.estimated_cost_usd, bool) or not 0 <= request.estimated_cost_usd <= limits['max_cost_usd']:
        reasons.append('cost_limit')
    if not isinstance(request.requested_timeout_ms, int) or isinstance(request.requested_timeout_ms, bool) or not 0 < request.requested_timeout_ms <= limits['timeout_ms']:
        reasons.append('timeout_limit')
    if not isinstance(request.requested_retries, int) or isinstance(request.requested_retries, bool) or not 0 <= request.requested_retries <= limits['max_retries']:
        reasons.append('retry_limit')
    if not isinstance(request.input_payload, dict):
        reasons.append('invalid_payload')
    if not request.operation_id.strip(): reasons.append('missing_operation_id')
    if manifest['permissions']['approval_required'] or manifest['execution']['side_effects']:
        if not approval or not approval.granted:
            reasons.append('approval_required')
        else:
            try:
                digest = canonical_hash(request.input_payload)
            except (TypeError, ValueError):
                digest = None
                reasons.append('invalid_payload')
            expected = (principal.subject, request.realm, request.tenant_id, manifest['skill_id'], manifest['version'], request.operation_id, digest)
            actual = (approval.subject, approval.realm, approval.tenant_id, approval.skill_id, approval.skill_version, approval.operation_id, approval.payload_sha256)
            if actual != expected: reasons.append('approval_context_mismatch')
    return Decision(not reasons, tuple(sorted(set(reasons))))
