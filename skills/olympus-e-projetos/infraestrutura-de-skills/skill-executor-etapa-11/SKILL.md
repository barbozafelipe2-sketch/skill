# SKILL-CC-PKG-11 — Skill Executor Durable Local Operation Store (Step 11)

- **ID:** SKILL-CC-PKG-11
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_EXECUTOR_ETAPA_11.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Provides a SQLite-backed, local single-host durable operation store (`durable_store.py`): a persistent queue with atomic enqueue, idempotency, atomic claim, leases with epoch fencing, heartbeat, bounded retries with backoff and restart persistence — the reference design for a future PostgreSQL durable executor. It does not execute skills itself.

## Quando usar
- When admitted skill operations (after the step 10 preflight) need durable enqueue/claim/finalize semantics on a single host.
- When the same `(tenant, realm, idempotency_key)` must never create two different operations, and a re-submitted key with an altered plan/payload must be rejected.
- When stale workers must be fenced out after lease expiration.

## Quando NÃO usar
- Como executor de skills: este pacote é só o store durável — ele não executa skills e não inclui execução de worker.
- Em cenário multi-instância/distribuído ou de produção que exija datastore distribuído: SQLite não atende; produção requer PostgreSQL com claims seguros em transação.
- Esperando garantia exactly-once, ou para efeitos externos sem chaves de idempotência do provedor e reconciliação: a semântica é at-least-once, com um único resultado terminal aceito.
- Sem a admissão da etapa 10 rodando antes no host: o store trata o plano recebido como confiável.

## Entradas
- An admitted plan dict with `operation_id`, `tenant_id`, `realm`, `idempotency_key`, `skill_id` and `version` (the store treats a passed plan as trusted — step 10 admission must run first in the host).
- A request payload, `max_attempts` (1–20, default 3) and a SQLite file path.
- Python 3.11+ (stdlib `sqlite3`); the package also bundles the step 6–10 contract, validator, registry and policy files as reference.

## Procedimento
1. Work inside `skill_executor_step11/`; open `Store(path)` — it creates the `operations` table (WAL, `busy_timeout`) with `UNIQUE(tenant, realm, idem_key)`.
2. `enqueue(plan, request_payload, max_attempts=3)`: inside `BEGIN IMMEDIATE`, it hashes plan+payload with `canonical_hash`; an existing key with the same hash returns `(id, False)`, with a different hash raises `Conflict`, otherwise inserts a `QUEUED` row and returns `(id, True)`.
3. `claim(worker, ttl=30)`: atomically claims a ready operation, setting worker, lease and incrementing the epoch.
4. Keep the lease alive with heartbeat; complete with `finalize(...)` or `fail(...)` presenting the matching worker/epoch — stale epochs are rejected (fencing), exhausted leases/attempts end terminally.
5. Reopen the same SQLite file to verify restart persistence of states and results.
6. Run the tests: `python -m unittest -v test_durable_store.py`.

## Saídas
- Persisted operations with states `QUEUED`/`RUNNING`/`SUCCEEDED`/`FAILED`/`CANCELLED`, stored results/errors, attempt counts and lease/epoch data in the local SQLite database.

## Ferramentas/permissões
- Python 3.11+ stdlib only for the store; local filesystem access to the SQLite file.

## Limites e riscos
- Origin is an already-skill code package — STEP 11 of a pipeline — a prototype/reference implementation, not a production executor; reading showed a store only, with no worker execution included.
- SQLite is not a multi-instance distributed datastore; production requires PostgreSQL with transaction-safe claims.
- Lease fencing prevents stale database writes, not duplicate external API calls — external side effects need provider idempotency keys and reconciliation.
- No exactly-once guarantee: at-least-once attempts and a single accepted terminal result only.
- No transactional budget reservations, authenticated principal, cancellation, encrypted secrets or server-side tenancy enforcement.

## Critérios de aceite
- A suíte cobre e aprova: duplicate-key rejection on altered payload, atomic claim across SQLite connections, lease expiration and epoch fencing, heartbeat, bounded retries/backoff, terminal handling of exhausted leases and restart persistence.

## Evidências e testes
- `test_durable_store.py` passes in full.
- Status permanece DOCUMENTED: nenhum teste foi executado nesta auditoria; a evidência acima é o critério documentado no pacote de origem.
