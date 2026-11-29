# SKILL-CC-PKG-32 — Signed Unified Pipeline (Etapa 32)

- **ID:** SKILL-CC-PKG-32
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_SIGNED_PIPELINE_ETAPA_32.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Fechar o pipeline unificado com proveniência assinada de ponta a ponta: instalar manifestos de skills assinados Ed25519 (formato da etapa 30) no armazenamento unificado SQLite (etapas 24/25), persistindo a proveniência em `unified_signed_provenance` e exigindo-a — com a chave ainda confiável — nas operações de ativação, enfileiramento e reivindicação pelo worker. É a versão assinada do pipeline que a etapa 31 fez para o catálogo.

## Quando usar (gatilho)
- Ao operar o pipeline unificado (admissão transacional + worker) sem aceitar instalação sem assinatura, fechando a lacuna que as etapas 24/25 declaravam (SHA-256 não prova publisher).
- Ao precisar que a revogação de um publicador bloqueie novas ativações/enqueues e faça o worker recusar (fail-closed) operações já enfileiradas dele.
- Como estado final de referência do pipeline até a etapa 32, reunindo num só pacote registro, catálogo, orçamento, leases, supervisão e assinatura.

## Quando NÃO usar
- Pela API legada `UnifiedStore` sem assinatura num serviço real: ela continua no pacote só por compatibilidade dos testes; instalação sem assinatura é proibida em `SignedUnifiedStore`.
- Para executar código arbitrário a partir do pacote assinado: só o `manifest.json` é instalado; módulos executáveis continuam sendo uma allowlist local e confiável, separada.
- Esperando revogação distribuída, atômica ou capaz de interromper um subprocesso já iniciado: a revogação é lida do mapa em memória do host e há janela TOCTOU entre verificação e claim.
- Como deploy de produção homologado: é um protótipo local em SQLite, sem autenticação real nem gestão de chaves.

## Entradas
- Pacote ZIP assinado da etapa 30 contendo exatamente `manifest.json`, assinado por chave Ed25519 cujo `key_id` esteja no mapa de confiança.
- Mapa `trusted_keys` (`key_id -> Ed25519PublicKey`) provisionado pelo host confiável — nunca pelo cliente.
- Banco SQLite do armazenamento unificado; módulos Python executáveis continuam sendo uma allowlist local e confiável, separada do manifesto assinado.
- Python + `jsonschema` + `cryptography>=42,<47`. O pacote é o cumulativo mais completo do lote: traz também `signed_catalog.py`/`catalog.py`, `supervised_worker.py`, `lease_control.py`, `supervisor.py`, `recovery.py`, pipelines e `skill_contract_v01/`.

## Procedimento
1. Instalar dependências: `pip install jsonschema 'cryptography>=42,<47'`.
2. Instanciar `SignedUnifiedStore(path, trusted_keys)` (`signed_unified.py`): ele cria a tabela `unified_signed_provenance(skill_id, version, key_id, archive_sha)` ligada a `unified_packages`. O método `install(...)` sem assinatura é proibido e levanta `PermissionError`.
3. Instalar via `install_signed(blob)`:
   - `verify()` da etapa 30 confere assinatura, hashes e limites; exige conteúdo exatamente `{manifest.json}`.
   - Confere identidade pacote == manifesto (`skill_id`/`version`) e valida o manifesto no contrato v0.1.
   - Numa transação `BEGIN IMMEDIATE`, grava pacote + proveniência (`key_id` extraído da assinatura verificada e SHA-256 do arquivo ZIP). Versão já existente só retorna `unchanged` se digest do manifesto e proveniência forem idênticos; senão, conflito imutável. Retorna `(manifest, 'installed'|'unchanged')`.
4. Ativar e enfileirar somente com confiança vigente: `activate(...)` e `enqueue(...)` consultam `trusted(skill_id, version)` (proveniência existe **e** `key_id` ∈ `trusted_keys` atual) e levantam `PermissionError` caso contrário, antes de delegar ao `UnifiedStore` da etapa 24.
5. Executar com `SignedUnifiedWorker`: o `claim(...)` herdado é seguido de nova checagem de confiança do plano reivindicado; se a chave foi revogada, a operação é falhada ('signing key revoked') e o claim retorna `None` — fail-closed para todo o trabalho pendente daquele publicador. A checagem se repete antes da execução.
6. Revogar = remover o `key_id` de `trusted_keys` no host; novas ativações, enqueues e claims daquele publicador passam a falhar.
7. Rodar a suíte completa: `python -m unittest discover -q` (README registra, em 18/11/2026, 180/180 testes aprovados, incluindo 11 novos da etapa — suíte `test_signed_unified32.py`).

## Saídas
- Pipeline unificado em que só existem pacotes com proveniência assinada persistida, e em que ativação, enqueue e claim respeitam o mapa de confiança atual do host.
- Operações de publicadores revogados falhadas em vez de executadas; instalações retornando `(manifest, installed/unchanged)`.

## Ferramentas/permissões
- Python 3 + SQLite local, `jsonschema`, `cryptography` (Ed25519). Escrita apenas no banco local; chaves públicas provisionadas pelo host; sem rede.

## Limites e riscos
- Origem é um pacote de código já-skill — ETAPA 32 de um pipeline de 40 etapas; pacote cumulativo que empilha todas as camadas anteriores (07/08 validador/registro, catálogo, orçamento, 24 admissão, 25 worker, 27 supervisor, 28/29 leases/supervisão, 30 assinatura, 31 catálogo assinado).
- Somente manifestos assinados (`manifest.json`); nenhum código arbitrário é extraído ou executado — a lista de módulos executáveis continua local e confiável.
- Revogação é verificada a partir do mapa de chaves em memória do host: sem propagação distribuída nem registro de revogação transacional.
- A verificação da chave e o claim **não são atômicos** numa única transação: existe janela TOCTOU sob revogação simultânea; e uma revogação após o início do subprocesso não o interrompe — sem garantia de impedir todos os efeitos externos.
- SQLite local; sem homologação PostgreSQL, autenticação real, gestão de chaves nem deploy.
- A API legada `UnifiedStore` continua presente para compatibilidade dos testes — num serviço real, não expor instalação sem assinatura.
- Não há migração automática do catálogo assinado da etapa 31 para este armazenamento; importar exige o pacote original assinado.

## Critérios de aceite
- [ ] `python -m unittest discover -q` passa (180/180 registrados no README, 18/11/2026), incluindo `test_signed_unified32.py`.
- [ ] `install_signed` com pacote válido persiste pacote + proveniência; `install` legado levanta `PermissionError`.
- [ ] `activate`/`enqueue` de versão sem proveniência ou com chave removida levantam `PermissionError`.
- [ ] Revogar a chave após o enqueue faz o `claim` do `SignedUnifiedWorker` falhar a operação e retornar `None`, sem executar o módulo.
- [ ] Reinstalar a mesma versão com bytes/proveniência divergentes é rejeitado como conflito imutável.

## Evidências e testes
- Status DOCUMENTED: os 180/180 testes aprovados (18/11/2026, incluindo `test_signed_unified32.py`) são o registro do README da origem, não uma reexecução nesta auditoria (2026-11-29). Nenhuma evidência de teste local foi produzida aqui.
