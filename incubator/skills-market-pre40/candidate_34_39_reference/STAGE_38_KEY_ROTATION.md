# Stage 38/40 — persistent HMAC key policy and receiver replay protection

Reference implementation only. No live deployment.

Key transitions: PROVISIONED/PENDING → ACTIVE. A rotation demotes the previous key to VERIFY_ONLY (0–300 seconds) or REVOKED immediately (zero grace), while promoting exactly one key to ACTIVE in a SQLite transaction. REVOKED is never reactivated; key IDs are immutable. Key fingerprints protect against silent reuse, but the actual HMAC secrets must live in an external server-side vault. No request may be accepted if its key is not ACTIVE/VERIFY_ONLY within the signed validity window.

`verify_and_consume()` validates the canonical request, the HMAC and the key's trust state; then inserts `(provider,audience,nonce)` under BEGIN IMMEDIATE in a durable SQLite table. Concurrent workers with the same nonce cannot both succeed. The nonce is retained at least 601 seconds to exceed twice the largest permitted 300-second timestamp skew. The real backend must authorize and rate-limit clients separately.

The receiver is a read-only business adapter; it never retries a delivery. During deployment implement authentic user/admin permissions and separate request/response keys, mutual key registration, TLS, rotation and key-vault procedures, multi-host authoritative DB validation, late in-flight cancellation and reconciliation check inside the final commit. The old stage-36 permissive adapter must not be used to confirm production deliveries.
