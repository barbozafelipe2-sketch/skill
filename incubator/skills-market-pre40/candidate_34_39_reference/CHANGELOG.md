# Change log (local reference only)

## Stage 39/40 candidate — 2026-11-19

- Added `safety_gate.py`: read-only consistent-snapshot SQLite audit of delivery/outbox, foreign keys, receipt invariants, revoked work, stale leases, reconciliation hash chain and key registry.
- Added fail-closed evidence inventory. It cannot approve or deploy production, even with supplied evidence links.
- Added redacted JSON export and `stage39_report.py` CLI with never-successful release status.
- Added 32 new tests (30 consistency/security cases + 2 CLI cases).
- Added incident response runbook and preserved stage-38 and prior reference source.

## Stage 38/40 candidate — 2026-11-19

- Persistent key-policy metadata with explicit authorized provisioning, rotation, expiry, VERIFY_ONLY grace, revocation and immutable policy event log.
- Atomic signed-request validation + nonce consumption under one SQLite transaction; demonstrated duplicate rejection across Python processes sharing the DB.
- Read-only signed recipient reference and policy-bound remote client; previous 37 protocol retained.
- Added 21 new stage-38 tests.

## Regression base

- 115 original reference tests from stages 34–37, not the 208 stage-33 project tests.
- Stage 38 21 tests, stage 39 32 tests: **168 reference tests total**, pending final re-run.

## Not included

- Original stage-33 archive/source, real authenticated HTTPS service, actual multi-host database, CI/commit, production deploy, Google Drive ZIP upload or system migration.

## Pré-40 — verificação adversarial v2 (19/11/2026)
- Corrigido `check_stage33_zip.py`: limites de ZIP compactado antes de hashing; SHA-256 em streaming, rejeição de caminhos não canônicos, nomes Unicode não NFC, arquivos especiais e conteúdo criptografado; CRC validado integralmente em cada membro, sem extrair ou executar.
- Corrigido `safety_gate.py`: um arquivo falso com hash coincidente com o informado não satisfaz mais o gate. A admissão exige inspeção estática e CRC completo do ZIP; o resultado continua apenas `INDEPENDENT_REVIEW_REQUIRED`, nunca aprovação de produção.
- Adicionados `test_stage33_intake_hardening.py` (10 cenários) e `test_gate_archive_integrity.py` (4 cenários). Atualizado fixture antigo `test_safety_gate.py` para ZIP íntegro.
- Evidência de falha anterior reproduzida: `dir/./test.py` e `dir/test.py` eram aceitos simultaneamente; corrupção após 256 KiB era ignorada pela inspeção parcial. Ambos rejeitados após correção.
- Os 208 testes originais da etapa 33 não foram executados, pois o ZIP canônico não foi recuperado. Código do produto, banco real, CI e produção não foram alterados.
- Refinamento final: o gate exige ao menos um arquivo de testes e referência de código para SQLite, publicador ou revogação; ZIP vazio/irrelevante não qualifica para revisão independente. Dois testes adicionais: total **213/213**.
