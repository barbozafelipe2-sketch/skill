"""Step 15: fail-closed admission and durable enqueue for trusted in-process host.
Not an HTTP authentication boundary; caller must supply host-verified Principal.
"""
from dataclasses import dataclass
from execution_contract import admit
from durable_store import Conflict
from policy import Principal, Request

class AdmissionRejected(Exception):
    def __init__(self, errors):
        self.errors = tuple(errors)
        super().__init__(', '.join(self.errors))

@dataclass(frozen=True)
class Enqueued:
    operation_id: str
    created: bool

class AdmissionGateway:
    def __init__(self, store, catalog, *, trusted_identity):
        if not callable(trusted_identity):
            raise ValueError('trusted_identity required')
        self.store, self.catalog, self.trusted_identity = store, dict(catalog), trusted_identity

    def submit(self, session, skill_id, request: Request, *, idempotency_key, approval=None, locked_versions=None, now=None):
        # No Principal accepted as an argument: identity is resolved by trusted host.
        principal = self.trusted_identity(session)
        if not isinstance(principal, Principal) or not principal.verified:
            raise AdmissionRejected(('UNAUTHORIZED',))
        if not isinstance(request, Request):
            raise AdmissionRejected(('INVALID_INPUT',))
        entry = self.catalog.get(skill_id)
        if entry is None:
            raise AdmissionRejected(('UNKNOWN_SKILL',))
        manifest = entry[0] if isinstance(entry, tuple) else entry
        if manifest.get('skill_id') != skill_id:
            raise AdmissionRejected(('INVALID_MANIFEST',))
        if not isinstance(idempotency_key, str) or not idempotency_key.strip():
            raise AdmissionRejected(('IDEMPOTENCY_REQUIRED',))
        result = admit(manifest, principal, request, approval, locked_versions=locked_versions,
                       idempotency_key=idempotency_key)
        if not result.accepted:
            raise AdmissionRejected(result.errors)
        # Current executor is intentionally side-effect-free; never queue remote/unsafe skills.
        if manifest['execution']['side_effects'] or manifest['execution']['mode'] not in ('local','reasoning'):
            raise AdmissionRejected(('EXECUTOR_UNAVAILABLE',))
        # Limit retries to the requested admission budget (attempts includes first run).
        op_id, created = self.store.enqueue(result.execution_plan, request.input_payload,
                                             max_attempts=request.requested_retries + 1, now=now)
        return Enqueued(op_id, created)
