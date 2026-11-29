# SKILL-CC-PKG-07 — Validador do Skill Contract v0.1 (Etapa 07)

- **ID:** SKILL-CC-PKG-07
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_VALIDATOR_ETAPA_07.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Validar manifestos de skill contra o JSON Schema do Skill Contract v0.1 (etapa 06) e contra políticas conservadoras adicionais de segurança, sem instalar nem executar nenhuma skill — é a porta de entrada de qualidade do pipeline: nenhum manifesto avança para registro/catálogo sem passar por esta validação.

## Quando usar (gatilho)
- Antes de registrar, catalogar ou ativar uma skill cujo manifesto segue o Skill Contract v0.1.
- Ao revisar um manifesto novo ou alterado e precisar de um veredito PASS/FAIL reproduzível.
- Ao conferir dependências de um manifesto contra um diretório de manifestos já registrados (IDs ausentes e ciclos).

## Quando NÃO usar
- Para instalar, registrar ou executar skills: o validador só emite PASS/FAIL sobre o manifesto — registro é a etapa 08 e execução pertence a etapas posteriores.
- Como prova de segurança ou certificação da skill: ele não valida permissões em runtime, assinaturas de fornecedores, licenças nem custos reais; o status declarado no manifesto é declarativo, não evidência.
- Para manifestos fora do Skill Contract v0.1: o schema aplicado é o da etapa 06.

## Entradas
- Manifesto JSON da skill (campos do contrato v0.1: `schema_version`, `skill_id`, `version` SemVer, `title`, `kind` — `knowledge`/`workflow`/`tool`), `description`, `input_schema`/`output_schema` em JSON Schema, `permissions` (`scopes`, `approval_required`, `data_classification`), `execution` (`mode`, `idempotency`, `side_effects`), `limits` (`timeout_ms`, `max_retries`, `max_cost_usd`), `dependencies`, `tests`, `status`, `source_manuals`).
- O pacote extraído, contendo `validate_manifest.py`, `skill_contract_v01/skill-manifest.schema.json`, `skill_contract_v01/manifest.example.json` (exemplo `olympus.unit-economics`) e `test_validator.py`.
- Opcional: `--registry-dir` com uma pasta de manifestos JSON confiáveis, para checagem de dependências.
- Python com `jsonschema>=4.18,<5`.

## Procedimento
1. Instalar a dependência: `python -m pip install 'jsonschema>=4.18,<5'`.
2. Rodar o validador sobre o manifesto: `python validate_manifest.py skill_contract_v01/manifest.example.json` (substituir pelo manifesto alvo). O script carrega o schema original da etapa 06 (`skill_contract_v01/skill-manifest.schema.json`) e aplica `Draft202012Validator`; erros de schema abortam as demais checagens.
3. Interpretar as políticas adicionais aplicadas por `validate()` em `validate_manifest.py`:
   - Efeitos externos (`execution.side_effects=true`) exigem `permissions.approval_required=true`, ao menos um `permissions.scopes` não vazio, `execution.idempotency='required'` e modo diferente de `reasoning`.
   - Skill `kind='knowledge'` só pode usar `mode='reasoning'` e sem efeitos externos.
   - Autodependência (`skill_id` dentro de `dependencies`) é rejeitada.
4. Para conferir dependências, rodar com `--registry-dir pasta_com_manifestos_json`: o validador monta o registro a partir dos JSON da pasta (rejeita `skill_id` duplicado), acusa dependências ausentes e detecta ciclos alcançáveis a partir do manifesto de entrada (DFS com conjuntos visiting/visited).
5. Ler o resultado: exit 0 e `PASS: manifest valid under v0.1 schema and policy` = válido; exit 1 com linhas `FAIL: ...` = inválido (listar cada erro); exit 2 com `ERROR: ...` = falha de leitura/parse.
6. Rodar a suíte do próprio pacote para confirmar o validador: `python -m unittest discover -v -p 'test_validator.py'`.

## Saídas
- Veredito no terminal (PASS ou lista de FAILs prefixados por `schema:`, `policy:` ou `dependency:`) e código de saída 0/1/2. Nenhum arquivo é gerado; nada é instalado ou executado.

## Ferramentas/permissões
- Python 3 + biblioteca `jsonschema` (Draft 2020-12). Leitura local de arquivos apenas; nenhuma permissão externa, rede ou credencial.

## Limites e riscos
- Origem é um pacote de código já-skill — ETAPA 07 de um pipeline de 40 etapas (Skill Contract/Registry/Catalog/Worker) — não uma skill de uso final isolada; ele pressupõe o contrato da etapa 06, embutido na subpasta `skill_contract_v01/`.
- O validador NÃO valida: permissões em runtime, compatibilidade semântica de versões, assinaturas de fornecedores, licenças nem custos reais (limitações declaradas no README do pacote).
- O schema v0.1 aceita dependências como strings de ID sem intervalos de versão; verificação de versões é trabalho posterior (feita na etapa 08).
- O `--registry-dir` precisa ser confiável: ele é a fonte da verdade das dependências na checagem.
- Status declarados no manifesto (`documented` etc.) são declarativos, não evidência — validação aprovada não certifica a skill.

## Critérios de aceite
- [ ] `validate_manifest.py` sobre `manifest.example.json` retorna PASS (exit 0).
- [ ] Um manifesto com efeito externo sem aprovação/escopo/idempotência retorna FAIL com os erros `policy:` correspondentes.
- [ ] Com `--registry-dir`, dependência ausente e ciclo são detectados e reportados.
- [ ] `python -m unittest discover -v -p 'test_validator.py'` passa integralmente.

## Evidências e testes
- Status DOCUMENTED: o roteiro de teste acima é a suíte do próprio pacote de origem (`test_validator.py`); nenhum teste foi reexecutado nesta auditoria (2026-11-29).
