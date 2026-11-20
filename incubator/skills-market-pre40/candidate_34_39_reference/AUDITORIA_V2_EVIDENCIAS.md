# Auditoria adversarial do intake 33 e do gate 39 — V2

**Data:** 19/11/2026 (America/New_York). **Escopo:** apenas artefato local de referência das etapas 34–39, sem base original da 33.

## Defeitos reproduzidos no código anterior

1. `check_stage33_zip.py` aceitou o ZIP contendo `dir/./test.py` e `dir/test.py` como dois membros sem sinalizar alias de caminho. Isso poderia induzir comportamento ambíguo na futura extração por ferramentas externas. **Correção:** validar representação canônica de caminhos, normalização NFC e nomes duplicados.
2. Um arquivo `payload.py` de 350.000 bytes teve byte adulterado no offset 310.000. A inspeção anterior leu só os primeiros 256 KiB e devolveu `STATIC_INVENTORY_ONLY_NOT_INTEGRATED` sem detectar CRC incorreto. **Correção:** ler integralmente cada membro em chunks de memória limitada e forçar validação CRC via `zipfile.ZipExtFile`.
3. `assess_release` tratava qualquer arquivo local cujo hash fosse igual ao informado pelo próprio chamador como base original potencialmente revisável. Arquivos que nem eram ZIP podiam produzir `INDEPENDENT_REVIEW_REQUIRED` com URLs de supostas evidências. **Correção:** exigir ZIP válido e inspeção estática completa para avançar a esse estado. Como antes, nenhum estado concede aprovação automática de produção.

## Testes da correção

- `tests/test_stage33_intake_hardening.py`: 10 testes, incluindo Unicode NFD, FIFO, symlink, duplicação de caminhos, corrupção posterior a 256 KiB, corrupção de asset e ZIP íntegro.
- `tests/test_gate_archive_integrity.py`: 4 testes, incluindo arquivo falso, path traversal, CRC inválido e ZIP íntegro que só qualifica para revisão independente.
- Regressão completa no pacote: **211 testes aprovados**. O teste de mutação do ZIP verifica que a própria inspeção não altera os bytes originais.

## Limites e evidência faltante

A inspeção ZIP não valida assinatura do fabricante nem garante que um artefato recuperado é a etapa 33 verdadeira. O nome `skill_trust_step33.zip` aparece no histórico anterior, mas o arquivo/ID de Drive não foi recuperado nesta sessão. Os 208 testes originais e ambiente de produção continuam fora da cobertura. As demais pendências estão na matriz `PENDENCIAS_ANTES_40.md`.

**Gate:** `BLOCKED`; etapa 40/40 não iniciada.

**Complemento final:** o gate também rejeita ZIP vazio ou irrelevante, ainda que o hash fornecido bata, com código `ORIGINAL_STAGE33_SOURCE_LAYOUT_INCOMPLETE`. É um indício estrutural mínimo e não prova identidade, autoria ou equivalência ao projeto original. Dois novos testes elevam a regressão final para **213/213**.
