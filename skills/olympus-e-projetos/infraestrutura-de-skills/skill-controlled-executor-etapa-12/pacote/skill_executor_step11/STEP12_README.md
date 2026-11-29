# Etapa 12/40 — Controlled Local Skill Executor

Adds `controlled_executor.py` and `test_controlled_executor.py` to the exact Step 11 prototype.

- Executes a trusted, explicitly registered in-process pure Python function.
- Checks persisted operation ownership, lease, fencing epoch, request hash, pinned skill version, input schema, output schema and no declared external side effects.
- Writes result to SQLite using Step 11's fenced finalize.
- Demonstrates real execution of `olympus.unit-economics` (revenue minus variable_cost).

## Run
`python -m unittest discover -v`

## Security and production limitations
This is **not** a sandbox: a malicious or buggy callable can access process resources, do I/O, block, or ignore the manifest. Only trusted, reviewed, pure local adapters may be registered. No OS-level isolation, enforced timeout, real cost meter, distributed PostgreSQL workers, provider idempotency, external tools, user authentication, or network permissions. The code checks that the persisted plan and input match, but does not reauthorize the original admission or prove a trusted caller. In-process function execution can outlive its lease; stale results are rejected at finalization, but external effects cannot be rolled back. Failed preflight validation leaves the operation RUNNING until its lease expires; a production scheduler must classify/reconcile it. This prototype should not be deployed to production.
