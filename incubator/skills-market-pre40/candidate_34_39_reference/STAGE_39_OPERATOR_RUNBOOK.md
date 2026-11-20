# Stage 39 incident runbook (reference only)

**If a delivery is uncertain, leave it quarantined.** Do not replay the original external side effect merely because the HTTP client timed out. A remote side effect may have succeeded while the confirmation failed.

1. Stop automatic retries and capture the existing outbox and reconciliation IDs. Do not expose receipt, private payload, HMAC keys, or nonce values.
2. Execute the read-only audit (`stage39_report.py`) against a backed-up single-host SQLite snapshot. Persist the JSON summary with a time-stamped operator record.
3. Fix schema, missing audit triggers and integrity findings **through reviewed migrations**, not manual mutation of the live DB. Audit findings are diagnostic, not a migration script.
4. On expired worker leases, first establish that no subprocess or external request is still active. A lease expiring does not prove the effect did not happen.
5. Reconcile remotely through the pre-provisioned **authenticated signed** read-only lookup; verify nonce, audience, provider, signature, timestamp, idempotency key, payload digest and current publisher/key status. Never trust mere adapter flags.
6. If remote status is NOT_FOUND or UNKNOWN, keep it quarantined pending human adjudication. No blind resend; many remote APIs are eventually consistent.
7. If the evidence is DELIVERED, ensure the final DB transaction simultaneously checks current trust, key state, digest and ownership. The reference checks some of these separately and is not sufficient to certify atomic production finalization.
8. If events or receipts are inconsistent, preserve evidence and seek independent review rather than rewriting the history. Record the checkpoint and rollback instructions.
9. Authorize production only after the real original code, full regression, multi-host staging, live signed HTTPS interoperability, secrets management, and rollback/restore drills have been independently checked.

**Safety boundary:** this package never initiates a payment, publishes content, sends a webhook or fixes an uncertain delivery automatically.
