# Skills Market — Stage 39/40 (CANDIDATE) — Integrity, incident response and release gate

**Scope:** Python/SQLite single-host **reference**, not the stage-33 project repository or production system.

This archive preserves the reference modules built in stages 34–37 and the new stage-38 and 39 code. The original `SKILL_PERSISTENT_TRUST_ETAPA_33.zip` is not present, so its baseline (208 reported tests) cannot be run or certified in this package.

## Stage 38: key lifecycle and replay control

- `key_rotation.py` defines a persistent key-policy registry: PENDING → ACTIVE → VERIFY_ONLY (brief grace) or REVOKED. Secrets are resolved from outside the DB; only SHA-256 fingerprints are stored. This checks key *identity*, not secret entropy.
- Key administrators are accepted only via a caller-provided authenticated authorization function. The example tests use a fixture and **do not implement actual authentication**.
- `verify_and_consume()` validates request HMAC, key trust and nonce within **one SQLite transaction** to prevent the same request from being accepted twice by separate local workers.
- `verified_recipient.py` implements the receiver-side **transport-independent** core for the stage-37 signed read-only GET. A deployed server needs real HTTPS, host/origin restrictions, limits and authenticated secret custody.
- `rotating_evidence_client.py` refreshes pinned key policy for each request and verifies the key again after receiving the signed response. A key revoked between this check and the delivery commit can still race: the real application must enforce the trust check atomically in its authoritative database.

## Stage 39: forensic auditor and fail-closed release inventory

- `safety_gate.py` opens the reference SQLite databases with `mode=ro`, takes a consistent read transaction and **never writes**.
- It checks schema availability, SQLite quick integrity, relevant foreign keys, append-only triggers, delivery/receipt invariants, payload digest, canceled/revoked work, expired leases, key-policy metadata, nonce counts and hash chains for reconciliation events.
- Incident reports contain codes, aggregated counts and **hashed identifiers only**; they do not export payloads, receipts, secrets or worker lease tokens.
- Hash chains detect unsophisticated/uncoordinated record changes. They **do not prove** integrity against a privileged writer able to recalculate the entire chain, remove the original tail, or replace the SQLite file. Production requires trusted external checkpoint anchoring.
- `assess_release()` is an evidence-inventory gate. Missing original stage-33 archive or digest, missing independent test evidence, a live authenticated HTTPS proof, multi-host stress, backup/restore drill or release authorization → `BLOCKED`. Even with all evidence locators present it returns **`INDEPENDENT_REVIEW_REQUIRED`**, never `APPROVED` or `DEPLOYED`.
- The read-only auditor does **not** repair, clean up, resend, release a quarantine, revoke, or publish. Recovery of uncertain remote effects requires verified read-only lookup and human authorization.

## Running locally

```bash
cd skill_39_safety_gate
python -W error -m unittest discover -s tests -v
python -m compileall -q .
python stage39_report.py --delivery-db /path/to/reference.sqlite3 \
  --key-db /path/to/keys.sqlite3
```

The CLI intentionally exits with a nonzero status (`2` BLOCKED, `3` needs independent review). This exit code must never be treated as a deployment approval.

## Quality and integration limitations

1. **Not integrated** into the real signed catalogue from stage 33; 208 original tests have not been executed here.
2. Uses SQLite/WAL for one host and shared filesystem only; no verified multi-host fencing or cross-region lease consistency.
3. HMAC tests use local fake transport/recipient, not a TLS-secured, separately deployed service.
4. The previous stage-36 `reconcile_one` remains in the reference for compatibility; a production system must route all confirmation through an authenticated adapter with final transactional trust enforcement. Calling its permissive legacy interface directly could accept untrusted evidence.
5. No provider secret vault or key-rotation orchestrator. Role approval and rollback are deployment responsibilities.
6. No live production migration, CI, Git commit, deployment or external side effects performed.

## Next step

First obtain and verify the original stage-33 ZIP and canonical scope for the last steps. Perform an additive migration, integrate the signed adapter and the final transaction gate, run the reported 208 baseline tests plus new tests, then independent HTTPS/multi-worker staging tests, backup restore and deployment approval. The next milestone 40/40 is **not** certified by this reference.
