---
name: data-analysis
description: >
  Produce reproducible data analysis that informs a specific decision, with provenance, frozen metric definitions, logged cleaning, and confidence labels (verified/pending/hypothesis). Ensures two analysts reach the same answer from the same extract. Use for product readiness, platform metrics, inventory sweeps, or reconciling disagreeing numbers. Triggers: "analyze these metrics", "why do the numbers differ", "report on this data", "decision based on data".
---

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

## Verification checklist
- [ ] Decision written in one sentence.
- [ ] Sources inventoried with extraction time and timezone.
- [ ] Profile completed before cleaning; anomalies flagged.
- [ ] Metrics frozen in table.
- [ ] Cleaning logged; raw preserved.
- [ ] Sensitivity checks performed; fragility noted if present.
- [ ] Provenance line on every reported figure.
- [ ] Prior numbers reconciled.
