# SKILL-SL-074 — Data Analysis

- **ID:** SKILL-SL-074
- **Fonte:** Skills Library (Hermes) — manual local `Data Analysis`
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Produce reproducible analysis that informs a specific decision for Felipe — with provenance, frozen metric definitions, logged cleaning, and confidence labels (verified / pending / hypothesis) — so two analysts given the same extract reach the same answer.

## Quando usar (gatilho)
- Any analysis feeding a decision: product readiness, platform metrics, inventory/dedupe sweeps, report claims
- When two sources or two producers' numbers disagree
- When a metric will be reported repeatedly over time

## Quando NÃO usar

- Deduplicando por nome ou título de exibição — dedupe é por chave de conteúdo ou ID único de verdade.
- Reportando o contador de vitrine da plataforma como verdade quando a API devolve outro conjunto — reportam-se os dois números e o gap.
- Emendando tendência através de mudança silenciosa de definição de métrica ou de schema de exportação — versiona-se a definição e recomeça-se a série com nota.
- Transformando correlação de série temporal em causa sem grupo de comparação ou mecanismo — observação e inferência ficam separadas, com rótulo de confiança.

## Entradas
- The decision to inform, in one sentence
- Source datasets/extracts (tables, exports, Drive files, platform insights) with extraction time and timezone per source
- Prior reported numbers for the same question, if any

## Saídas
- Analysis answer tied to the stated decision, with caveats and confidence labels
- Metric definition table, cleaning log, and provenance lines for reported figures
- Filed query/method/extract date for reproducibility

## Limpeza de dados (antes de qualquer análise)

Nenhuma análise começa antes desta passada. Dado bruto não é dado: é uma alegação sobre dados.

**Procedimento:**
1. **Retrato do bruto:** linhas × colunas, tipos reais de cada coluna (não os declarados), e a contagem de problemas por coluna: nulos, vazios disfarçados ("-", "N/A", 0 onde 0 é impossível), duplicatas exatas e duplicatas por chave.
2. **Decisões de limpeza, uma por tipo de problema, todas registradas:**
   - **Nulo:** descartar a linha, preencher (com o quê e por quê) ou marcar como desconhecido — nunca preencher em silêncio; a escolha muda o resultado e entra no relatório.
   - **Duplicata:** definir a chave do que conta como "o mesmo" registro antes de remover; duplicata removida sem chave declarada é dado apagado sem critério.
   - **Tipo errado:** converter com registro de quantos valores falharam na conversão (data em texto livre, número com separador local) — falha de conversão vira nulo declarado, nunca zero silencioso.
   - **Outlier:** separar "erro de digitação" (corrige ou remove, com evidência) de "valor extremo real" (fica, e a análise o declara). Outlier removido só por ser extremo é censura estatística.
3. **Padronização:** categorias com grafias variantes viram uma só (mapa de sinônimos registrado); unidades convertidas pra uma única por coluna, com a conversão declarada.
4. **Relatório de qualidade (saída obrigatória):** problemas encontrados por tipo, decisão tomada em cada um, linhas antes × depois. A análise seguinte cita este relatório — número sem relatório de limpeza é número sem procedência.
5. **O bruto não é tocado:** limpeza acontece em cópia; o arquivo original fica intacto pra auditoria e repetição.

**Critério de aceitação:** qualquer análise entregue referencia seu relatório de limpeza; reproduzir a limpeza a partir do bruto + decisões registradas gera o mesmo conjunto limpo.

> **Emenda aplicada em 2026-12-14 — Programa 100 Capacidades, capacidade 31:** seção incorporada de `capacidades-100/melhorias/EMENDA-data-analysis--cap31-limpeza-de-dados.md`, mescla aprovada pelo Felipe.

## Procedimento
1. Write the decision in one sentence: what will Felipe do differently depending on the answer?
2. Inventory the sources: database tables, exports, Drive files, platform insights. Note the extraction time and the timezone of each source.
3. Profile before analyzing: row counts, null rates, date ranges, duplicate keys, and impossible values. Compare the profile against expectation before any cleaning — a row count wildly off means the extraction is wrong; stop and fix the pull, not the data.
4. Clean with a log: every removed row, merged duplicate, or corrected value is recorded so cleaning can be audited. Keep the raw extract untouched; clean on a copy. If cleaning would remove more than a small fraction of the data, report the data-quality problem and its size as the finding instead of quietly analyzing survivors.
5. Freeze metric definitions in a small table before computing anything: name, numerator, denominator, time window, timezone, owner.
6. Analyze in layers: totals first, then segments, then time series. Compare like with like — same weekday, same window, same cohort. Inspect distributions, not only averages.
7. Run sensitivity checks (pick at least two: shift timezone, trim outliers, tighten duplicate rule, shorten window, drop largest segment). If the conclusion flips under a reasonable variation, report the range and the fragility, not the preferred number.
8. Present the answer with its caveats attached: what was verified, what is still pending, and what would change the conclusion. Attach a provenance line to every figure (value · source · extracted at · definition version · coverage note).
9. File the query, the extract date, and the method next to the result.
10. Reconcile against any prior number for the same question: explain the difference in the report itself — definition changed, coverage grew, or the world moved.

## Ferramentas/permissões
- PostgreSQL / Supabase querying and exporting; spreadsheet tooling as applicable
- MDN JavaScript Date/Intl for timezone handling; content hashes (e.g., MD5) for identity/dedupe
- Nenhuma ferramenta específica além das fontes de dados envolvidas — conhecimento procedimental

## Limites e riscos
- Dedupe on a content key or true unique ID, never on display names/titles
- A platform headline counter is not truth when its API returns a different set — report both numbers and the gap
- Separate observation from inference; correlation in a time series is not causation without a comparison group or mechanism
- Small samples get small claims; segment findings found by exploration are hypotheses until they hold in the next period's data
- Never splice a trend across a silently changed metric definition or an unexamined API/export schema change — version definitions and restart the series with a note
- Absence is data: record missing days, empty categories, and sources that returned nothing

## Critérios de aceite
- Decision the analysis must inform is written in one sentence
- Source, extraction time, and timezone recorded for every dataset
- Row counts, nulls, and duplicate keys profiled before analysis, and compared against expectation
- Metric definitions frozen in a table before computing
- Cleaning steps logged and reversible where possible; large cleaning losses reported as findings
- Totals, segments, and time views checked separately
- Distributions inspected, not only averages
- Sensitivity check run on timezone and outliers; fragile conclusions reported as ranges
- Conclusions labeled verified, pending, or hypothesis
- Differences from previously reported numbers explained in the report

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
