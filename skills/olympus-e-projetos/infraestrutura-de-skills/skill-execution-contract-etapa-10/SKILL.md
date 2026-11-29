# SKILL-CC-PKG-10 — Skill Execution Contract and Homologation Gate (Step 10)

- **ID:** SKILL-CC-PKG-10
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_EXECUTION_CONTRACT_ETAPA_10.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Provides a fail-closed, preflight-only execution contract that integrates the unchanged step 6 schema, step 7 validator, step 8 local registry and step 9 policy function, returning a standardized `ExecutionEnvelope` with status `REJECTED` or `READY_FOR_EXECUTOR` — never an execution, a success, or an authorization token.

## Quando usar
- As the homologation/preflight gate before handing any skill operation to an executor.
- When an exact immutable registered manifest and dependency lock must be proven before execution.
- When errors must be reported in a safe envelope that never echoes user inputs, tokens or approval evidence.

## Quando NÃO usar
- Como executor: este pacote é só preflight — não executa workflows, não chama APIs externas, não persiste operações e o status `READY_FOR_EXECUTOR` não é uma execução, um sucesso nem um token de autorização.
- Como fronteira de segurança de produção: é uma implementação local de referência, explicitamente não uma fronteira de segurança de produção.
- Sem um host confiável autenticando `Principal`/`Approval`: valores fornecidos pelo chamador podem ser forjados se o host não os autenticar.
- Para skills do tipo `knowledge`, que são `NOT_EXECUTABLE` neste contrato.

## Entradas
- Manifest satisfying the v0.1 contract (`skill_contract_v01/skill-manifest.schema.json`; see `manifest.example.json` — e.g. `olympus.unit-economics`), the registry `records` and an optional dependency `lock`.
- Host-authenticated `Principal`, `Request` and optional `Approval` from the step 9 policy module.
- Python 3.11+ and the `jsonschema` package; run from the `skill_execution_step10/` directory.

## Procedimento
1. Install the dependency (`jsonschema`) and work inside `skill_execution_step10/`, which bundles `execution_contract.py`, `policy.py`, `registry.py`, `validate_manifest.py` and `skill_contract_v01/`.
2. Call `preflight(manifest, records, principal, request, approval=None, lock=None)`.
3. Let it validate in order: manifest against the contract (`INVALID_MANIFEST`); exact registered manifest match (`VERSION_MISMATCH`); policy via `authorize(...)` (`UNAUTHORIZED`, `APPROVAL_REQUIRED`, `POLICY_DENIED`); dependency lock (`LOCK_MISMATCH`, `DEPENDENCY_ERROR`); executability — only workflow/tool kinds, `knowledge` is `NOT_EXECUTABLE`; input payload against the manifest `input_schema` with `Draft202012Validator` (`INVALID_INPUT`).
4. Accept only `READY_FOR_EXECUTOR` as "may proceed to an executor"; treat `REJECTED` with its error codes as final for that request.
5. Require the downstream executor to independently enforce authenticated identity, policy and approval, idempotency, quota reservations, cancellation, retry safety, output schema and audit logging at the point of action.
6. Run the tests: `python -m unittest discover -s . -p 'test_execution_contract.py' -v`.

## Saídas
- `ExecutionEnvelope` (operation_id, skill_id, version, manifest_sha256, realm, tenant_id, status, errors, dependency_lock) serializable via `as_dict()`, with safe error codes: `INVALID_MANIFEST`, `INVALID_INPUT`, `UNAUTHORIZED`, `APPROVAL_REQUIRED`, `POLICY_DENIED`, `DEPENDENCY_ERROR`, `LOCK_MISMATCH`, `VERSION_MISMATCH`, `NOT_EXECUTABLE`, `INTERNAL_ERROR`.

## Ferramentas/permissões
- Python 3.11+, `jsonschema`; no external APIs, persistence, payments or signing are performed by this package.

## Limites e riscos
- Origin is an already-skill code package — STEP 10 of a pipeline — not a standalone production skill; reading showed a local reference implementation, explicitly not a production security boundary.
- Preflight only: it does not execute workflows, call external APIs, authenticate users, persist operations or reserve funds; there are no side effects until a durable operation ledger and runtime reauthorization exist.
- Caller-supplied Principal/Approval can be forged unless the trusted host authenticates them.
- `jsonschema` validates the user-provided schema; manifest schema validation may not prove semantic safety of arbitrary complex JSON schemas.
- The registry uses local files and is not concurrency-safe across hosts.

## Critérios de aceite
- Homologation gates hold: exact immutable manifest + lock, valid input and request bounds, host-verified identity/realm/tenant/scope/approval, only workflow/tool kinds reach the executor, and adverse tests confirm no secret payload leaks into error envelopes.

## Evidências e testes
- `test_execution_contract.py` passes in full.
- Status permanece DOCUMENTED: nenhum teste foi executado nesta auditoria; a evidência acima é o critério documentado no pacote de origem.
