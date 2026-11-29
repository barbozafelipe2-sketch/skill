# SKILL-CC-PKG-06 — Skill Contract v0.1 (Etapa 6)

- **ID:** SKILL-CC-PKG-06
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_CONTRACT_V0.1_ETAPA_06.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a definir e validar o manifesto de uma skill segundo o Skill Contract v0.1: um schema JSON (Draft 2020-12) que fixa identidade estável, versão SemVer, tipo, contratos de entrada/saída, permissões de menor privilégio, limites de execução/custo e testes declarados — a base contratual de todo o pipeline de skills das etapas seguintes.

## Quando usar (gatilho)
- Ao criar ou revisar o manifesto de uma nova skill do catálogo Olympus.
- Antes de registrar, ativar ou executar qualquer skill — o manifesto precisa passar neste contrato.
- Ao auditar se uma skill declara corretamente escopos, efeitos externos, idempotência e limites.

## Quando NÃO usar
- Como instalador, adaptador, credencial ou auditoria — o manifesto é só especificação.
- Para promover o status a `tested`/`certified` sem relatórios reproduzíveis e aprovação — status é declarativo, não evidência.
- Usando URLs `example.invalid` como endpoint real — o `$id` do schema é provisório.

## Entradas
- Dados da capacidade: `skill_id` estável e único, `version` SemVer, `title`, `description`.
- `kind`: `knowledge` (conhecimento), `workflow` (processo) ou `tool` (ferramenta).
- `input_schema` e `output_schema` em JSON Schema; `permissions` (scopes, approval_required, data_classification).
- `execution` (mode, idempotency, side_effects), `limits` (timeout_ms, max_retries, max_cost_usd), `dependencies`, `tests` e `status`.
- Referência: `manifest.example.json` do pacote (exemplo `olympus.unit-economics`, workflow que calcula contribution = revenue − variable_cost).

## Saídas
- Um manifesto JSON válido contra o schema v0.1, pronto para validação (etapa 7), registro (etapa 8) e consumo pelas etapas seguintes do pipeline.
- Nenhum código executável: manifesto não é instalador, adaptador, credencial nem auditoria.

## Procedimento
1. Extrair o pacote e trabalhar na pasta `skill_contract_v01/`; ler o `README.md` e as 10 regras operacionais antes de escrever o manifesto.
2. Preencher todos os campos obrigatórios do schema (`schema_version` = `0.1.0`, skill_id no padrão `^[a-z][a-z0-9]*(?:[.-][a-z0-9]+)*$`, versão SemVer, título ≥ 3 caracteres, descrição ≥ 10).
3. Declarar `input_schema`/`output_schema` em JSON Schema e prever validação em runtime antes e depois de cada execução.
4. Aplicar menor privilégio em `permissions.scopes`; registrar que `approval_required` não substitui autorização server-side por usuário/projeto/tenant.
5. Para efeitos externos, declarar idempotência apropriada, registro durável e confirmação; nunca tratar `best_effort` como exactly-once. `max_cost_usd` = 0 significa "sem gasto externo permitido", não custo real zero.
6. Apontar `dependencies` apenas para IDs existentes e checar ciclos e versões incompatíveis antes da ativação.
7. Declarar testes positivo, negativo e regressão no manifesto (como no exemplo: valid-numbers, missing-input, zero-revenue).
8. Validar o manifesto contra `skill-manifest.schema.json` e só promover `status` a `tested`/`certified` com relatórios reproduzíveis e aprovação — status é declarativo, não evidência.
9. Respeitar o gate mínimo do README: manifesto validado, contratos testados, identidade/tenant/escopo checados server-side, timeouts/retries/custos limitados, auditoria sem segredos e rollback documentado.

## Ferramentas/permissões
- JSON Schema Draft 2020-12 (validador compatível, ex.: `jsonschema` em Python).
- Nenhuma permissão de execução: o pacote é só especificação (schema + exemplo + README).

## Limites e riscos
- Origem é um pacote de código já-skill, ETAPA 6 de um pipeline de 40 etapas — proposta de especificação, não instalação nem homologação, conforme o próprio README.
- O `$id` do schema usa `https://example.invalid/...`, identificador provisório; não usar URLs `example.invalid` como endpoint real.
- O schema é desenho novo inspirado nos manuais 039/105 (exemplo), 029–033/179 (governança) e 036/056–060 (execução) — não é extração literal dos manuais.
- A leitura evidenciou apenas 3 arquivos no zip (schema, exemplo, README); não há validador nem testes executáveis neste pacote.

## Critérios de aceite
- Manifesto valida sem erros contra `skill-manifest.schema.json`.
- Exemplo `manifest.example.json` continua válido como referência.
- Checklist do gate mínimo do README atendida: testes positivo/negativo/regressão definidos, limites declarados e dependências resolvidas sem ciclos.

## Evidências e testes
- A leitura evidenciou apenas 3 arquivos no pacote (schema, exemplo, README): não há validador nem testes executáveis neste pacote.
- Status permanece DOCUMENTED: nenhuma evidência de teste executado acompanha esta skill.
