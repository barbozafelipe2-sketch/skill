# Etapa 10/40 — Execution Admission Contract v0.1

Local, dependency-light Python prototype. Requires `jsonschema` (Draft 2020-12).

## Files
- `execution_contract.py`: admission checks, error envelopes, state transition table.
- `policy.py`: step 09 policy engine (unchanged).
- `validate_manifest.py`: step 07 validator (unchanged).
- `skill_contract_v01/`: original step 06 schema and example.
- `test_execution_contract.py`: 15 local tests.

## Contract
`admit(manifest, principal, request, approval, locked_versions, idempotency_key)` returns immutable `Admission` with `accepted`, `state`, `errors` and an execution plan if admitted. No code is executed and no money is spent.

Errors: `INVALID_MANIFEST`, `INVALID_INPUT`, `UNAUTHORIZED`, `DEPENDENCY_UNRESOLVED`, `VERSION_CONFLICT` (reserved), `BUDGET_EXCEEDED`, `TIMEOUT_LIMIT`, `RETRY_LIMIT`, `IDEMPOTENCY_REQUIRED`, `EXECUTOR_UNAVAILABLE` (reserved).

Allowed transitions: ADMITTED -> QUEUED/RUNNING/CANCELLED; QUEUED -> RUNNING/CANCELLED; RUNNING -> SUCCEEDED/FAILED/TIMED_OUT/CANCELLED. These are pure validation functions, **not durable atomic state transitions**.

## Test
`cd skill_execution_step10 && python -m unittest -v test_execution_contract.py`

## Production gate (not yet satisfied)
- Identity and approvals MUST originate from trusted authenticated host context, never client JSON.
- Persist operation and enforce unique tenant/skill/idempotency key transactionally before any external side effect.
- Reserve budget and enforce quota atomically, then reconcile actual provider costs.
- Bind registry lockfile to trusted package digests; verify dependency versions and signatures.
- Enforce output_schema on actual outputs, redact secrets in traces, apply real timeout/retry rules.
- Fencing tokens, durable workers, cancellation, crash recovery, error retryability and audit logging remain unimplemented.
- Existing example is a documented workflow, not an executable skill.

No Zeus Proxy, App Store app, or commercial backend was modified.
