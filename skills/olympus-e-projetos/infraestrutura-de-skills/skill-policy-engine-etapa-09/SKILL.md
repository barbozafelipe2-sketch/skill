# SKILL-CC-PKG-09 — Skill Policy Engine (Etapa 09)

- **ID:** SKILL-CC-PKG-09
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_POLICY_ENGINE_ETAPA_09.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita decidir, de forma fail-closed e puramente local, se uma skill descrita por manifesto do contrato v0.1 pode ser autorizada para um principal num realm/tenant, com escopos, limites de custo/timeout/retries e aprovação vinculada ao payload — sem executar nada: `policy.py` expõe `authorize(manifest, principal, request, approval=None) -> Decision(allowed, reasons)`.

## Quando usar
- Antes de qualquer execução de skill, como ponto de decisão de autorização (etapa 09/40 do pipeline).
- Quando é preciso negar por manifesto inválido, identidade não verificada, escopo ausente, realm/tenant incompatível ou limites excedidos.
- Quando um efeito externo exige aprovação positiva vinculada a sujeito, realm, tenant, skill, versão, operação e SHA-256 do payload.

## Quando NÃO usar
- Não usar como autorização de infraestrutura: `Decision(allowed=True)` é apenas uma decisão local e não concede acesso.
- Não usar como verificação de identidade ou de assinatura de tokens: a engine não verifica assinatura de tokens, origem da sessão nem identidade do aprovador.
- Não usar como enforcement de custo ou rate limit: sem contador de orçamento persistente, concorrência ou rate limit nesta camada.

## Entradas
- Manifesto válido contra `skill_contract_v01/skill-manifest.schema.json` (validado por `validate_manifest.py`).
- `Principal` (subject, verified, realm `personal`/`commercial`, tenant_id, scopes), `Request` (realm, tenant, payload, operation_id, custo estimado, timeout, retries) e, se houver efeito externo, `Approval` — todos autenticados pelo host, fora de banda.
- Python 3.11+ e pacote `jsonschema`.

## Procedimento
1. Instalar a dependência: `python -m pip install jsonschema`, a partir da pasta `skill_policy_step09/`.
2. Validar o manifesto com `validate(manifest)`; se houver erros, retornar `Decision(False, ('invalid_manifest',))`.
3. Montar `Principal`, `Request` e `Approval` somente a partir de identidade/aprovação autenticadas pelo host — objetos Python não são credenciais.
4. Chamar `authorize(...)`: ela acumula razões de negação — `unverified_identity`, `invalid_realm`, `missing_tenant`, `realm_or_tenant_mismatch`, `missing_scope`, `cost_limit`, `timeout_limit`, retries fora dos `limits` do manifesto e `approval_required`/aprovação não vinculada (hash canônico do payload via `canonical_hash`).
5. Tratar `allowed=True` apenas como decisão local: o executor deve revalidar contexto e autorização imediatamente antes de cada efeito externo.
6. Rodar a suíte: `python -m unittest discover -s . -p 'test_policy.py' -v`.

## Saídas
- `Decision(allowed: bool, reasons: tuple[str, ...])` — decisão e motivos de negação, sem emissão de token nem execução.

## Ferramentas/permissões
- Python 3.11+, `jsonschema`; arquivos do pacote: `policy.py`, `validate_manifest.py`, `test_policy.py` e `skill_contract_v01/` (schema, exemplo e README do contrato v0.1).

## Limites e riscos
- Origem é um pacote de código já-skill — ETAPA 09 de um pipeline de 40 etapas — não uma skill isolada pronta para produção; a leitura evidenciou um componente de decisão local, implementado e testado localmente, não integrado nem implantado.
- NÃO verifica assinatura de tokens, origem da sessão nem identidade do aprovador; identidade/aprovações forjadas pelo chamador não são detectáveis aqui.
- `Decision(allowed=True)` não concede autorização de infraestrutura.
- Sem contador de orçamento persistente, concorrência, rate limit ou enforcement real de custo; validação de payload contra `input_schema` e de resultado contra `output_schema` fica para o executor.
- Nenhum endpoint, banco, segredo, provedor de IA ou sistema pessoal/comercial conectado.

## Critérios de aceite
- `test_policy.py` passa integralmente.
- Casos adversos negam como esperado: manifesto inválido, identidade não verificada, realm/tenant divergente, escopo faltante, custo/timeout/retries acima do manifesto e efeito externo sem aprovação vinculada ao SHA-256 do payload.

## Evidências e testes
- Suíte do pacote de origem: `python -m unittest discover -s . -p 'test_policy.py' -v` — componente registrado como implementado e testado localmente na origem.
- Nesta auditoria (2026-11-29) nenhum teste foi reexecutado; o status permanece DOCUMENTED.
