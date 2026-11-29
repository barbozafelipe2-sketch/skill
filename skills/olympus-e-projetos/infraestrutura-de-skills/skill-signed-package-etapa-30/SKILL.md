# SKILL-CC-PKG-30 — Signed Skill Package Ed25519 (Etapa 30)

- **ID:** SKILL-CC-PKG-30
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_SIGNED_PACKAGE_ETAPA_30.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Criar e verificar pacotes ZIP **somente de dados** de uma skill, com autenticidade criptográfica: `package.json` canônico lista SHA-256 e tamanho de cada arquivo, e `signature.json` traz a assinatura Ed25519 sobre esse metadado (cobrindo nomes, hashes, tamanhos, `skill_id` e `version`). A verificação só aceita chaves públicas previamente confiáveis, provisionadas pelo host.

## Quando usar (gatilho)
- Ao distribuir um artefato de skill (ex.: só `manifest.json`) entre etapas/hosts e precisar provar quem publicou e que nada foi alterado — superando o SHA-256 solto das etapas anteriores, que não prova identidade.
- Antes de instalar um pacote num catálogo/pipeline que exija proveniência assinada (etapas 31 e 32 consomem exatamente este formato).

## Quando NÃO usar
- Para extrair, instalar ou executar o conteúdo do pacote: esta etapa só cria e verifica o ZIP assinado em memória.
- Para gerar ou armazenar chaves privadas: o pacote não faz isso; a chave privada fica só no ambiente do publicador (em produção, KMS/HSM e rotação).
- Contra um publisher malicioso legitimamente autorizado, ou sem um mapa `trusted_keys` provisionado por host confiável: a confiança vem exclusivamente desse provisionamento.

## Entradas
- Arquivos de dados do pacote como dict `nome -> bytes` (na prática das etapas seguintes, exatamente `manifest.json`).
- `skill_id`, `version` e `key_id` do publicador.
- Para criar: chave privada Ed25519 (somente no ambiente do publicador; o pacote não gera nem armazena chaves privadas — em produção, KMS/HSM e rotação).
- Para verificar: mapa `trusted_keys` de `key_id -> Ed25519PublicKey`, provisionado por host confiável, e opcionalmente `expected_skill_id`/`expected_version`.
- Python 3.11+ e `cryptography>=42,<47` (README registra teste local com 46.0.4).

## Procedimento
1. Instalar o requisito: `pip install 'cryptography>=42,<47'` e colocar `signed_package.py` no `PYTHONPATH`/pasta de trabalho.
2. Criar o pacote com `create(files, skill_id, version, key_id, private_key)`:
   - `_validate_files` impõe limites: máximo 128 arquivos, 2 MiB por arquivo, 8 MiB no total; caminhos POSIX seguros (sem `\\`, sem `/` inicial, sem `.`/`..`, sem caracteres de controle) e nomes `package.json`/`signature.json` reservados.
   - Gera `package.json` canônico (JSON com chaves ordenadas, sem espaços extras) no formato `olympus-skill-package-v1`, assina seus bytes com Ed25519 e monta o ZIP (arquivos ordenados + `package.json` + `signature.json`).
3. Verificar com `verify(blob, trusted_keys, expected_skill_id, expected_version)`, que falha fechado (`PackageError`) se:
   - O ZIP tiver entradas duplicadas, diretórios, symlinks, caminhos inseguros ou exceder os limites de tamanho/quantidade (inclui soma expandida anti-bomba de descompressão).
   - Faltarem `package.json`/`signature.json`, ou eles não estiverem em forma canônica byte a byte.
   - `skill_id`/`version` divergirem do esperado, o `key_id` não estiver em `trusted_keys`, o algoritmo não for Ed25519 ou a assinatura não conferir.
   - O conjunto de arquivos diferir do listado no metadado, ou qualquer SHA-256/tamanho não bater.
4. Usar o retorno de `verify`: `(metadata, contents)` — metadado verificado e dict de conteúdos íntegros, ainda **sem** extrair para disco nem executar nada.
5. Rodar a suíte do pacote: `python -m unittest discover -q` (README registra 14/14 testes aprovados na etapa).

## Saídas
- Na criação: bytes do ZIP assinado (arquivos + `package.json` + `signature.json`).
- Na verificação: tupla `(metadata, files)` com o conteúdo validado em memória, ou exceção `PackageError` com o motivo.

## Ferramentas/permissões
- Python 3.11+ e biblioteca `cryptography` (Ed25519). Sem rede; a confiança vem exclusivamente do mapa de chaves provisionado pelo host.

## Limites e riscos
- Origem é um pacote de código já-skill — ETAPA 30 de um pipeline de 40 etapas; pacote mínimo (só `signed_package.py`, `test_signed_package.py` e README), pensado como bloco das etapas 31 (catálogo assinado) e 32 (pipeline assinado).
- Não extrai, não instala e não executa código; não modifica o catálogo das etapas anteriores; **não é sandbox** e não protege contra um publisher malicioso legitimamente autorizado.
- Não há PKI, revogação distribuída nem assinatura de publisher cadastrada em produção: a confiança depende de provisionamento seguro das chaves públicas, revogação e rotação — responsabilidade do host.
- Validação é em memória com limites fixos; hardening adicional contra ZIPs hostis em escala (uso de memória, decompression bomb) ainda é necessário, conforme o README.

## Critérios de aceite
- [ ] `create` seguido de `verify` com a chave pública correspondente retorna o metadado e os arquivos idênticos ao original (exemplo do README com chave de demonstração).
- [ ] Alterar 1 byte de um arquivo, trocar `skill_id`/`version` ou assinar com chave fora de `trusted_keys` faz `verify` levantar `PackageError`.
- [ ] `python -m unittest discover -q` passa (14/14 registrados no README da etapa).

## Evidências e testes
- Status DOCUMENTED: os 14/14 testes aprovados são o registro do README da origem, não uma reexecução nesta auditoria (2026-11-29). Nenhuma evidência de teste local foi produzida aqui.
