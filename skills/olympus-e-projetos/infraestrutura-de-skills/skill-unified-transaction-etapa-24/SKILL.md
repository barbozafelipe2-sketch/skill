# SKILL-CC-PKG-24 — Unified Transactional Admission (Step 24)

- **ID:** SKILL-CC-PKG-24
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_UNIFIED_TRANSACTION_ETAPA_24.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Admit a skill execution request atomically: in a single SQLite `BEGIN IMMEDIATE` transaction, `unified_store.py` (`UnifiedStore`) checks the tenant-specific active skill version and manifest digest, reserves the budget, and persists the queued operation — so admission can never observe a half-updated catalog, budget, or queue. Duplicate idempotency keys return the existing operation only when the request hash is identical.

## Quando usar (gatilho)
- When separate catalog, budget, and queue writes could race or diverge, and admission must be all-or-nothing.
- When enqueueing work against a tenant's *currently active* version of a skill, with the manifest digest pinned at admission time.
- As the admission half of the unified pipeline that step 25's worker later claims and executes.

## Quando NÃO usar
- To execute admitted work: admission only queues the operation — execution is step 25's worker claim, with its own activation recheck at claim time.
- To validate publisher signatures, enforce dependency locks or replace `CatalogPipeline`: none of that is in this step (signatures arrive at step 32 for the unified store).
- For commercial deployment or non-local stores: this is a trusted local SQLite prototype only, per the package README.

## Entradas
- A SQLite database path for `UnifiedStore` (subclass of `BudgetStore` from `budget.py`, using `durable_store.py` for canonical hashing/conflicts).
- Installed packages: `install(skill_id, version, manifest_sha256)` with a 64-hex-char digest; immutable — same version with a different digest is rejected.
- Activations: `activate(realm, tenant, skill_id, version)` with `realm` in `personal`/`commercial`.
- A funded budget for the (tenant, realm, skill) in the underlying `BudgetStore`.
- An enqueue `plan` dict with non-empty string fields `operation_id`, `tenant_id`, `realm`, `idempotency_key`, `skill_id`, `version`, `manifest_sha256`, plus `estimated_cost_usd` convertible to an exact integer of micro-dollars; a `request_payload`; `max_attempts` between 1 and 20 (default 3).

## Procedimento
1. Set up the package locally (it is a cumulative codebase: `unified_store.py` plus `budget.py`, `durable_store.py`, catalog/pipeline/worker modules and `skill_contract_v01/`), with Python and `jsonschema` available.
2. Create `UnifiedStore(path)` — it enables foreign keys and creates `unified_packages` and `unified_activations` (the latter with a `generation` counter bumped on every re-activation).
3. Register the package digest with `install(...)` and set the tenant's active version with `activate(...)`; both run in their own `BEGIN IMMEDIATE` transactions and roll back on any error.
4. Enqueue with `enqueue(plan, request_payload, max_attempts=3, now=None)`. Inside one `BEGIN IMMEDIATE` transaction it:
   - Looks up (tenant, realm, idempotency_key): if an operation exists, returns `(existing_id, False)` when the stored `request_hash` (canonical hash of plan-minus-`operation_id` + payload) matches, and raises `Conflict` when it differs.
   - Joins `unified_activations` to `unified_packages` and requires the active `(version, manifest_sha256)` to equal the plan's exactly, else `ActivationMismatch`.
   - Reserves budget with a conditional `UPDATE budgets ... WHERE reserved+spent+amount <= limit`; zero rows updated raises `BudgetExceeded`.
   - Inserts the operation as `QUEUED` and a `budget_reservations` row in state `RESERVED`, then commits and returns `(operation_id, True)`.
5. Treat any exception as a full rollback: no operation, no reservation, no partial state.
6. Run the step's tests: `python -m unittest -q test_unified24`.

## Saídas
- A queued operation row plus a matching `RESERVED` budget reservation, created atomically — or a typed failure (`ActivationMismatch`, `BudgetExceeded`, `Conflict`, `InvalidAmount`) with nothing persisted.
- `(operation_id, True)` for a new admission; `(existing_id, False)` for an idempotent replay.

## Ferramentas/permissões
- Python 3 + SQLite local (single file), `jsonschema` for the bundled contract validator. Local file write only; no network, no credentials.

## Limites e riscos
- Origin is an already-skill code package — STEP 24 of a 40-step pipeline; it is a trusted local SQLite prototype that accumulates the earlier steps' modules (catalog, budget, durable store, pipelines, worker) and adds only the unified admission transaction as its delta.
- It does NOT migrate prior `Catalog` tables, validate cryptographic publisher signatures (that arrives at step 32 for the unified store), enforce dependency locks, or replace `CatalogPipeline`.
- Admission does not guarantee activation remains unchanged until execution — an execution-time recheck / transactional claim is still required (delivered by step 25). Existing separate catalog and worker are not silently rewired.
- Never run unknown code based solely on this check. No commercial deployment (per the package README).

## Critérios de aceite
- [ ] `python -m unittest -q test_unified24` passes.
- [ ] Enqueue against the active version+digest succeeds and shows both the `QUEUED` operation and the `RESERVED` reservation.
- [ ] Enqueue with a stale version/digest raises `ActivationMismatch`; over-budget raises `BudgetExceeded`; in both cases no operation row remains.
- [ ] Replaying the same idempotency key with the same payload returns the same operation id with `False`; with a different payload it raises `Conflict`.

## Evidências e testes
- Status DOCUMENTED: the test references in the body (`test_unified24`) are the origin package's declared test suite; no test was re-run in this audit (2026-11-29).
