# Step 11 — Durable local operation store (prototype)

SQLite-backed **local single-host** persistent queue. Does not execute skills, contact external providers, charge accounts, or authenticate users. Intended as a reference implementation for future PostgreSQL durable executor.

## Features
- Atomic enqueue with `(tenant, realm, idempotency_key)` uniqueness; same key with altered plan/payload is rejected.
- Persistent operation states and results, bounded retries and backoff.
- Atomic claim with `BEGIN IMMEDIATE` across SQLite connections.
- Lease expiration, epoch fencing against stale workers, heartbeat, and terminal handling of exhausted leases.
- Restart persistence.

## Run tests
`python -m unittest -v test_durable_store.py`

## Known limits / next work
- SQLite is not a multi-instance distributed datastore. Use PostgreSQL with transaction-safe claims in production.
- Lease fencing prevents stale database writes, **not** duplicate external API calls. External side effects need provider idempotency keys and reconciliation.
- No transactional budget reservations, worker execution, authenticated principal, cancellation, encrypted secrets, or server-side tenancy enforcement.
- Admission contract from step 10 must run before enqueue in the host. Store treats passed plan as trusted.
- No guarantee of exactly-once execution; at-least-once attempts and single accepted terminal result only.
- Production needs tenant-aware read APIs, retention, metrics, failure injection, and schema migrations.
