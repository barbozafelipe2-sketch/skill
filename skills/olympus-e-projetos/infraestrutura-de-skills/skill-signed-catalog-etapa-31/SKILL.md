# SKILL-CC-PKG-31 — SignedCatalog: catálogo SQLite com pacotes assinados (Etapa 31)

- **ID:** SKILL-CC-PKG-31
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_SIGNED_CATALOG_ETAPA_31.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Integrar os pacotes de dados assinados Ed25519 da etapa 30 ao catálogo SQLite da etapa 20: instalar somente pacotes cuja assinatura, hashes, manifesto e identidade conferem, persistindo pacote e proveniência (publicador) na mesma transação, e só ativar/expôr manifestos cuja chave de assinatura continue confiável.

## Quando usar (gatilho)
- Ao operar um catálogo local de skills em que instalar pelo SHA-256 solto (etapa 20) já não basta — é preciso proveniência de publisher verificável.
- Ao precisar revogar um publicador removendo sua chave do mapa de confiança e bloquear ativações e leituras de manifesto dele.
- Como referência de migração do `Catalog` legado para instalação exclusivamente assinada.

## Quando NÃO usar
- Pelo método legado `install(...)` do catálogo base: ele foi desabilitado e levanta `PermissionError`; num serviço real, expor somente `SignedCatalog`, jamais o catálogo legado.
- Para pacotes com código executável ou como sandbox: só aceita pacotes de dados com exatamente `manifest.json`.
- Esperando PKI, lista distribuída de revogação ou propagação de revogação entre instâncias: revogar é só remover a chave do mapa fornecido pelo host.

## Entradas
- Pacote ZIP assinado no formato da etapa 30 contendo exatamente `manifest.json`.
- Mapa `trusted_keys`: `key_id -> chave pública Ed25519`, provisionado por host confiável (nunca pelo cliente).
- Caminho do banco SQLite do catálogo.
- Python 3.11+, `cryptography>=42,<47` e `jsonschema`. O pacote traz todos os módulos de suporte: `catalog.py` (base etapa 20), `signed_package.py`, `registry.py`, `validate_manifest.py` e `skill_contract_v01/` (schema + exemplo).

## Procedimento
1. Instalar dependências: `pip install 'cryptography>=42,<47' jsonschema`.
2. Instanciar `SignedCatalog(path, trusted_keys)` de `signed_catalog.py`. O construtor exige o mapa de chaves (erro se não for dict), inicializa o `Catalog` base e cria a tabela `signed_provenance(skill_id, version, key_id, signed_sha256)`.
3. Instalar somente via `install_signed(zip_bytes)` — o método legado `install(...)` foi desabilitado e levanta `PermissionError`. O fluxo:
   - `verify()` da etapa 30 confere assinatura Ed25519, hashes e limites do ZIP.
   - Exige conteúdo exatamente `{manifest.json}`, parseia o manifesto e confere que `skill_id`/`version` do pacote assinado == os do manifesto.
   - Valida o manifesto com o validador do contrato v0.1 (`validate_manifest.validate`).
   - Numa transação `BEGIN IMMEDIATE`, grava o pacote e a proveniência juntos; a identidade de confiança vem do `key_id` da assinatura verificada, não de metadado do chamador. Mesma versão já instalada só retorna `unchanged` se manifesto, digest do ZIP e `key_id` forem idênticos — qualquer divergência é conflito imutável.
4. Ativar com `activate(realm, tenant, skill_id, version)`: rejeita (`PermissionError`) pacotes sem proveniência assinada ou cuja chave saiu de `trusted_keys`; caso contrário delega à ativação do catálogo base (realm/tenant, dependências fixadas nas versões ativas).
5. Ler o manifesto ativo com `active_manifest(realm, tenant, skill_id)`: falha fechado (retorna `None`) se a chave tiver sido revogada no processo, mesmo com a ativação já gravada.
6. Rodar os testes: `python -m unittest discover -q` na pasta do pacote (suíte `test_signed_catalog.py`).

## Saídas
- Banco SQLite com `packages` + `signed_provenance` consistentes na mesma transação; retorno `installed`/`unchanged` por instalação.
- Ativações por realm/tenant apenas de pacotes com proveniência confiável vigente, e manifesto ativo ou `None` (fail-closed) na leitura.

## Ferramentas/permissões
- Python 3.11+, `cryptography`, `jsonschema`, SQLite local. Escrita apenas no arquivo do banco indicado; sem rede.

## Limites e riscos
- Origem é um pacote de código já-skill — ETAPA 31 de um pipeline de 40 etapas; acumula as camadas das etapas 07/08 (validador/registro), 20 (catálogo, cujo README legado acompanha como `legacy_catalog_README.md`) e 30 (pacote assinado).
- Apenas pacotes de dados com exatamente `manifest.json`, sem código executável; **não é sandbox**.
- Revogação = remover a chave do mapa fornecido pelo host; não há PKI, lista distribuída de revogação nem propagação entre instâncias.
- Verificação da chave e ativação são passos separados, não uma fronteira transacional única: existe janela TOCTOU sob alteração concorrente de confiança.
- O SQLite não está protegido contra outros processos com acesso administrativo ao arquivo.
- A classe base `Catalog` continua no pacote por compatibilidade — um serviço real deve expor somente `SignedCatalog`, jamais o catálogo legado. Sem migração de produção, sem integração ao pipeline unificado (isso é a etapa 32) e sem suporte a código de terceiros.

## Critérios de aceite
- [ ] `install_signed` com pacote válido retorna `installed` e grava pacote + proveniência atomicamente; repetir idêntico retorna `unchanged`.
- [ ] Pacote sem assinatura, com hash divergente ou identidade pacote≠manifesto é rejeitado; `install` legado levanta `PermissionError`.
- [ ] Remover a chave de `trusted_keys` faz `activate` rejeitar e `active_manifest` retornar `None`.
- [ ] `python -m unittest discover -q` passa na pasta do pacote.

## Evidências e testes
- Status DOCUMENTED: o critério acima é o roteiro de teste declarado no pacote de origem (suíte `test_signed_catalog.py`); nenhum teste foi reexecutado nesta auditoria (2026-11-29).
