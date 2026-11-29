# SKILL-CC-PKG-08 — Skill Registry local e imutável (Etapa 08)

- **ID:** SKILL-CC-PKG-08
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_REGISTRY_ETAPA_08.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Manter um registro local, versionado e imutável de manifestos Skill Contract v0.1: registrar cada versão uma única vez (sem sobrescrita), resolver dependências de forma determinística (versão estável mais alta ou pin exato) e gerar/verificar um lockfile com SHA-256 do JSON canônico. O registro não instala, executa, publica nem autoriza skills.

## Quando usar (gatilho)
- Ao consolidar manifestos validados (etapa 07) num inventário local confiável de skills e versões.
- Ao precisar congelar um conjunto de skills+versões num `skills.lock.json` reproduzível.
- Ao verificar se um lockfile ainda corresponde exatamente ao conteúdo registrado.

## Quando NÃO usar
- Para instalar, executar, publicar ou autorizar skills: o registro só inventaria manifestos e gera/verifica o lockfile.
- Como prova de autenticidade ou origem de uma skill: o SHA-256 do JSON canônico só detecta alteração acidental; assinatura criptográfica só chega na etapa 30.
- Para publicação simultânea em múltiplos hosts, controle de acesso, proveniência de pacotes, ranges SemVer ou política de downgrade: nada disso está implementado nesta etapa.

## Entradas
- Manifestos JSON válidos pelo validador da etapa 07 (o pacote embute `validate_manifest.py`, o schema e o exemplo em `skill_contract_v01/`).
- Pasta do registro (ex.: `./registry_data`), criada/gerida pelo `registry.py`.
- Para o lock: IDs das skills raiz e, opcionalmente, pins exatos no formato `--pin skill.id@1.2.3`.
- Python com `jsonschema`.

## Procedimento
1. Instalar a dependência: `python -m pip install jsonschema`.
2. Registrar um manifesto: `python registry.py --registry ./registry_data add skill_contract_v01/manifest.example.json`. Internamente, `register()` valida o manifesto (schema + políticas da etapa 07), valida a versão SemVer, resolve as dependências contra o registro+candidato e grava em `<registry>/<skill_id>/<version>.json` via arquivo temporário + `os.link` (criação exclusiva, sem sobrescrita e resistente a escritores concorrentes). Mesma versão com os mesmos bytes canônicos = `unchanged` (idempotente); mesmos ID/versão com bytes diferentes = erro `immutable version conflict: bump version`.
3. Gerar o lockfile: `python registry.py --registry ./registry_data lock olympus.unit-economics --output skills.lock.json`. O resolver (`resolve()`) trata dependências v0.1 como IDs (não intervalos): escolhe a versão estável mais alta disponível ou o pin exato; pré-releases só entram via pin explícito. A ordem do lockfile é dependências primeiro; cada entrada traz `skill_id`, `version` e `sha256` do JSON canônico.
4. Verificar um lockfile: `python registry.py --registry ./registry_data verify skills.lock.json` — confere existência e digest de cada item e re-resolve com os pins do lock para confirmar dependências e ordem idênticas.
5. Tratar rejeições: ciclos de dependência, dependência ausente, versão fixada inexistente, conflito de versão e alteração de versão já registrada são erros fatais (exit 1 com `ERROR: ...`).
6. Rodar os testes do pacote: `python -m unittest -v test_validator.py test_registry.py`.

## Saídas
- Árvore do registro: `<registry>/<skill_id>/<version>.json` em JSON canônico (chaves ordenadas, uma linha + newline).
- Lockfile JSON (`lock_version: 1`, lista `skills` em ordem dependências-primeiro com SHA-256) e veredito `PASS: lockfile verified` na verificação.

## Ferramentas/permissões
- Python 3 + `jsonschema`; escrita apenas na pasta local do registro e no lockfile indicado. Sem rede, sem credenciais.

## Limites e riscos
- Origem é um pacote de código já-skill — ETAPA 08 de um pipeline de 40 etapas — que embute e depende do validador/contrato das etapas 06–07 (`validate_manifest.py`, `skill_contract_v01/`).
- O SHA-256 do JSON canônico protege contra alterações acidentais; **não é assinatura criptográfica de origem** (autenticidade só chega na etapa 30).
- Ainda **não** implementados (declarado no README): publicação simultânea em múltiplos hosts, controle de acesso, proveniência de pacotes, ranges SemVer, política de downgrade e transações entre registros.
- Não misturar credenciais nem dados do Olympus pessoal com o catálogo comercial (regra do README do pacote).

## Critérios de aceite
- [ ] `add` de um manifesto válido retorna `registered`; repetir com bytes idênticos retorna `unchanged`; alterar o conteúdo na mesma versão é rejeitado.
- [ ] `lock` gera o arquivo com dependências antes dos dependentes e digests conferíveis.
- [ ] `verify` sobre o lockfile gerado imprime `PASS: lockfile verified`; adulterar um manifesto registrado faz a verificação falhar.
- [ ] `python -m unittest -v test_validator.py test_registry.py` passa integralmente.

## Evidências e testes
- Status DOCUMENTED: o critério acima é o roteiro de teste declarado no pacote de origem (`test_validator.py` e `test_registry.py`); nenhum teste foi reexecutado nesta auditoria (2026-11-29).
