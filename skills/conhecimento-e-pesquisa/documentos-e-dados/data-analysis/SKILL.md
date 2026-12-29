---
name: data-analysis
description: "Produce reproducible, decision-focused data analysis with provenance, frozen metrics, cleaning logs and confidence labels. Use when analyzing datasets to inform a decision, reconciling conflicting numbers, or establishing a repeatable metric. Triggers: 'analyze this data', 'why do these numbers differ', 'define this metric', 'profile this extract'."
type: workflow
lifecycle: active
---

# Data Analysis

Produce analysis that two independent analysts, given the same extract, reach the same answer. Tie every result to a specific decision Felipe will make.

## When to use
- Analysis that feeds a concrete decision (product readiness, platform metrics, inventory sweeps, report claims).
- Two sources or producers disagree on a number.
- A metric will be reported repeatedly over time.

## When NOT to use
- Deduplicating by display name or title — always use content key or true unique ID.
- Treating a platform headline counter as truth when the API returns a different set — report both and the gap.
- Splicing a trend across a silent metric-definition or schema change — version the definition and restart the series with a note.
- Claiming causation from time-series correlation without a comparison group or mechanism.

## Inputs
- The decision to inform, in one sentence.
- Source extracts with extraction timestamp and timezone.
- Any prior reported numbers for the same question.

## Outputs
- Answer tied to the decision, with caveats and confidence labels (verified / pending / hypothesis).
- Metric definition table, cleaning log, provenance lines for every figure.
- Filed query, method and extract date for reproducibility.

## Mandatory cleaning (before any analysis)

Raw data is an allegation. Clean on a copy; never touch the original.

1. Portrait the raw extract: rows × columns, actual types, counts of nulls, disguised empties ("-", "N/A", impossible zeros), exact and key-based duplicates.
2. Record every cleaning decision:
   - Null: drop, fill (with what and why) or mark unknown — never silent fill.
   - Duplicate: declare the identity key first.
   - Wrong type: convert and log conversion failures (they become declared nulls).
   - Outlier: distinguish transcription error from real extreme; never remove solely for being extreme.
3. Standardize categories (record synonym map) and units.
4. Emit a quality report: problems by type, decision taken, rows before × after. Every subsequent analysis cites this report.
5. Acceptance: replaying the recorded decisions on the raw extract yields the same clean set.

## Procedure
1. Write the decision in one sentence: what will Felipe do differently if the answer changes?
2. Inventory sources and record extraction time + timezone for each.
3. Profile before cleaning: row counts, null rates, date ranges, duplicate keys, impossible values. If the profile is wildly off expectation, stop and fix the extraction.
4. Clean with a full log (see above). If cleaning would discard a large fraction, report the quality problem as the finding.
5. Freeze metric definitions in a table (name, numerator, denominator, window, timezone, owner) before computing anything.
6. Analyze in layers: totals → segments → time series. Compare like-with-like. Inspect distributions, not only averages.
7. Run at least two sensitivity checks (timezone shift, outlier trim, stricter duplicate rule, shorter window, drop largest segment). If the conclusion flips, report the range and the fragility.
8. Label every conclusion verified / pending / hypothesis. Attach a provenance line to every figure (value · source · extracted at · definition version · coverage note).
9. File the query, extract date and method next to the result.
10. Reconcile against any prior number and explain the difference in the report.

## Limits and risks
- Small samples get small claims; exploratory segment findings are hypotheses until they hold in the next period.
- Absence is data: record missing days, empty categories and sources that returned nothing.
- Never turn correlation into causation without mechanism or comparison group.

## Acceptance criteria
- Decision stated in one sentence.
- Extraction time and timezone recorded for every source.
- Profile performed and compared to expectation before cleaning.
- Metric definitions frozen before computation.
- Cleaning fully logged and reversible; large losses reported as findings.
- Sensitivity checks run; fragile conclusions reported as ranges.
- Every figure carries a provenance line and confidence label.
- Differences from prior numbers explained.

## Armadilhas comuns / Common pitfalls
- Limpar o original em vez de uma cópia.
- Preencher nulls silenciosamente sem registrar a decisão.
- Usar nome de exibição como chave de duplicidade.
- Congelar métricas depois de já ter calculado.
- Reportar apenas médias e ignorar distribuições e sensibilidade.
- Transformar correlação temporal em causalidade sem grupo de comparação.

## Verification checklist
- [ ] Decision written in one sentence
- [ ] Raw portrait and quality report produced
- [ ] Metric definition table frozen
- [ ] Sensitivity checks performed
- [ ] Provenance line on every reported figure
- [ ] Original extract left untouched

## Changelog
- v1.0 (anterior): procedimento completo de análise reprodutível.
- v1.1 (2026-12-29): seção Armadilhas comuns adicionada; versão bump. Poseidon daily audit.
