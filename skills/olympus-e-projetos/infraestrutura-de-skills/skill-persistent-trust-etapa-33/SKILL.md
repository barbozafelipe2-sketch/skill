# SKILL-CC-PKG-33 — Skill Persistent Trust: Confiança Persistente e Revogação Transacional (Etapa 33)

- **ID:** SKILL-CC-PKG-33
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_PERSISTENT_TRUST_ETAPA_33.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita tornar a confiança em publicadores de skills assinadas persistente e revogável: `signed_unified.py` mantém a tabela `publisher_trust` no mesmo SQLite do catálogo, do orçamento e da fila — chaves públicas vinculadas por SHA-256, revogação persistente que sobrevive à reinicialização — e verifica a confiança dentro de `BEGIN IMMEDIATE` na instalação, na ativação, no enfileiramento e no claim.

## Quando usar
- Quando revogar um publicador precisa bloquear de forma durável novas instalações, ativações, enqueues e claims das skills dele.
- Quando a troca de uma chave pública já registrada para um `key_id` precisa ser rejeitada (substituição de chave não pode passar silenciosamente).

## Quando NÃO usar
- Não usar como serviço de confiança/PKI de produção: a lista de chaves públicas é provisionada pelo host e o banco guarda apenas fingerprint e revogação.
- Não usar esperando que a revogação interrompa uma execução já reivindicada: ela bloqueia apenas novas instalações, ativações, enqueues e claims.
- Não usar para executar código arbitrário: apenas manifestos assinados e módulos Python locais confiáveis.

## Entradas
- Pacote herdado da etapa 32 (pipeline assinado: `signed_package.py`, `signed_catalog.py`, `signed_unified.py`) e chaves públicas confiáveis provisionadas pelo host (`trusted_keys`: `key_id -> chave pública Ed25519`, via `cryptography`).
- Pacote de skill assinado contendo apenas `manifest.json` (mais `signature.json`), com manifesto válido no contrato v0.1.
- Python 3.11+, SQLite local; apenas manifestos assinados e módulos Python locais confiáveis.

## Procedimento
1. Trabalhar em `skill_trust_step33/`; abrir `SignedUnifiedStore(path, trusted_keys)`: ele cria `publisher_trust` e grava o SHA-256 de cada chave; se uma chave já registrada divergir do fingerprint gravado, levanta `ValueError('publisher key changed')`.
2. Instalar somente via `install_signed(blob)`: `verify(...)` confere a assinatura, exige exatamente `{'manifest.json'}`, confere identidade manifesto×metadados e valida o manifesto; `install(...)` sem assinatura levanta `PermissionError('unsigned installation forbidden')`. A proveniência fica em `unified_signed_provenance`.
3. Revogar com `revoke(key_id)` (transação `BEGIN IMMEDIATE`; `key_id` desconhecido → `ValueError`); a revogação é idempotente e persistente — reabrir o store não a reverte.
4. Deixar as verificações `_trusted_tx(...)` atuarem em instalação, ativação (`activate`), `enqueue` e `claim`: sem proveniência, com revogação ativa ou com fingerprint divergente, a operação é recusada/bloqueada (claim revogado marca a operação `FAILED` sem executá-la).
5. Rodar: `python -m unittest discover -p 'test_*.py' -q` — inclui `test_trust33.py` (revogação sobrevive a reabertura, bloqueia ativação/claim/reinstalação, rejeita substituição de chave, idempotência) sobre a suíte herdada.

## Saídas
- Tabela `publisher_trust` (key_id, public_sha256, revoked) e `unified_signed_provenance` no SQLite unificado; bloqueios efetivos de instalação/ativação/enqueue/claim para publicadores revogados ou com chave substituída.

## Ferramentas/permissões
- Python 3.11+, SQLite local, biblioteca `cryptography` (Ed25519); arquivos centrais: `signed_unified.py`, `signed_package.py`, `signed_catalog.py`, sobre o pacote herdado completo (o zip inclui ainda uma cópia aninhada de `skill_supervised_step29/`).

## Limites e riscos
- Origem é um pacote de código já-skill — ETAPA 33 de um pipeline de 40 — extensão do protótipo local da etapa 32, não um serviço de confiança/PKI de produção.
- A revogação impede novos claims, mas **não interrompe** uma execução já reivindicada — isso exigiria vincular a revogação ao heartbeat/cancelamento do subprocesso.
- A lista de chaves públicas é provisionada pelo host; o banco guarda fingerprint e revogação, não um serviço de PKI.
- SQLite local, não homologado para PostgreSQL/múltiplos servidores; nenhuma execução segura de código arbitrário — só manifestos assinados e módulos locais confiáveis.
- O README adverte que a suíte inclui testes herdados repetidos por herança de classes: 208 é o número de casos executados, não de casos únicos.

## Critérios de aceite
- `python -m unittest discover -p 'test_*.py' -q` passa integralmente.
- `test_trust33.py` comprova: revogação sobrevive ao fechamento/reabertura do store, bloqueia ativação, claim (operação vai a `FAILED`) e reinstalação, é idempotente, e substituição de chave pública para o mesmo `key_id` é rejeitada.

## Evidências e testes
- Suíte do pacote de origem: `python -m unittest discover -p 'test_*.py' -q`, incluindo `test_trust33.py`; o README adverte que 208 é o número de casos executados (com repetições por herança de classes), não de casos únicos.
- Nesta auditoria (2026-11-29) nenhum teste foi reexecutado; o status permanece DOCUMENTED.
