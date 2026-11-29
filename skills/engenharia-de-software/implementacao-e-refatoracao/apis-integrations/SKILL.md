# SKILL-SL-077 — APIs & Integrations

- **ID:** SKILL-SL-077
- **Fonte:** Skills Library (Hermes) — manual local `APIs & Integrations`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Integrate external APIs and connectors so an integration is only called "connected" after its permissions, failure modes, and security boundary have each been exercised and observed — with a dated one-page record distinguishing verified from untested operations.

## Quando usar (gatilho)
- Connecting or first using any provider API/connector (GitHub, Netlify, Supabase, Gmail, Drive, Instagram, etc.)
- Adding writes, webhooks, or batch operations to an existing integration
- Re-verifying an integration after a provider-side change or on its renewal cadence

## Quando NÃO usar
- Quando não há API ou conector externo envolvido — código puramente local, sem integração com provedor, não precisa deste processo de verificação.
- Como atalho para declarar uma integração "conectada" só porque o conector está vinculado ou a conta está linkada — conexão não é capacidade verificada (ver Limites e riscos); esta skill é o processo de verificação, não um substituto dele.

## Entradas
- Provider's official documentation for the exact operations needed (auth model, scopes, rate limits, pagination, error format)
- Credential storage location (approved vault or env var name — never values)
- A known record whose correct contents are already known by another route, for the smoke test

## Saídas
- Working integration with least-privilege credentials in vault/env vars
- Smoke-test and boundary-test results
- One-page integration record: verified vs untested operations, limits, boundary result, dates, renewal cadence

## Procedimento
1. Read the provider's official documentation for the exact operations needed: auth model, scopes, rate limits, pagination, and error format.
2. Register credentials with the minimum scopes; record where they live (vault or env var name) without recording values.
3. Build a read-only smoke test first: authenticate, fetch one known record, and confirm the fields match ground truth known by another route — not just the API's own consistency. Reads before writes, always, when meeting a new API.
4. Exercise one write on a harmless target, then read it back. Only then batch.
5. Implement pagination and cursor handling explicitly; never assume the first page is the whole dataset. Reconcile the total: compare records fetched across all pages against any total the provider reports; investigate a mismatch before using the data.
6. Add idempotency keys or existence checks to every create operation the provider supports.
7. For webhooks: verify the signature, store the event ID, reject replays, and process asynchronously.
8. Test the security boundary directly: call a protected route without credentials and confirm it refuses (401/403); test an expired or wrong-scope token the same way. A boundary test that unexpectedly succeeds stops all other work on that integration — it is an incident, not a backlog item.
9. Write the integration's one-page record: operations verified, operations untested, limits observed, outside-the-code controls (dashboard toggles, account settings, DNS, allowlists) each with a probe and last-verified date or marked ASSUMED, and the date of the last live check.
10. Schedule the record's renewal: re-verify on a cadence and after any provider-side change notice.

## Ferramentas/permissões
- Provider official documentation and APIs (e.g., GitHub REST, Netlify, Supabase, Stripe as reference for idempotency/webhook signatures)
- Approved vault or environment variables for credential storage — never repos, docs, or chat

## Limites e riscos
- Connection is not capability: a linked connector that never performed an operation is unverified, and must be reported as such
- Respect rate limits as hard stops: a 429 ends work on that provider for the run; do not route around it via another endpoint or faster retries
- Assume payloads lie: validate response shape and key fields; a 200 with an error body is an error (401/403 = stop and fix credentials/scope; 404 = wrong ID or no access; 5xx = bounded retry)
- Webhooks are untrusted input until the signature verifies and the event is deduplicated
- A health endpoint answering "ok" proves the code runs, not that authentication is enforced — the boundary must be probed, including controls configured outside the code
- Version your assumptions: record the doc version or check date behavior was verified against

## Critérios de aceite
- Official docs read for auth, scopes, limits, and pagination
- Credentials stored in vault or env vars, minimum scopes only
- Read-only smoke test passed against a known record with known contents
- One write exercised and read back before any batch
- Pagination handled; full-dataset counts reconciled against provider totals
- Idempotency or existence check on create operations
- Webhook signatures verified and event IDs deduplicated
- Unauthenticated request to a protected route confirmed refused; wrong-scope token tested
- Integration record lists verified vs untested operations, with dates
- Re-verification cadence set; record renewed after provider changes

## Evidências e testes
Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED. As evidências previstas são os resultados do smoke test somente-leitura e do teste de fronteira registrados no registro de uma página da integração, conforme os Critérios de aceite acima.
