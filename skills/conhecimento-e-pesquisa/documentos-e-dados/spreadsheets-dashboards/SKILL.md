---
name: spreadsheets-dashboards
description: "Build honest, auditable spreadsheets and dashboards with dated/sourced inputs, traceable formulas, labeled estimates, and a single decision-focused view. Use when creating trackers, what-if analyses, or any number that must survive cross-checking for decisions. Triggers: 'build a tracker', 'what-if analysis', 'dashboard for decision', 'auditable spreadsheet'."
type: workflow
lifecycle: active
version: 1.1
---

# Spreadsheets & Dashboards

- **ID:** SKILL-SL-073
- **Fonte:** Skills Library (Hermes) — manual local `Spreadsheets & Dashboards`
- **Versão:** 1.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## When to use
- Creating or maintaining trackers and comparisons Felipe decides from (credit clean-up, workbook production, publishing margins, loan payments).
- Answering a "what if?" on price, rate, or cost.
- Presenting any number that must survive cross-checking by Felipe or other Olympus AIs.

## When NOT to use
- Reporting a number without date and source — estimates must be labeled as estimates wherever they appear, including from memory.
- Duplicating the spreadsheet to answer "what if?" — scenarios are named input cells, not workbook copies.
- Mixing currencies in the same column — conversions use a dated named exchange-rate input.
- When the problem has become a database (multi-user editing with history, relational joins, thousands of rows with integrity rules) — use Supabase & Databases instead.

## Propósito
Build spreadsheets and dashboards that stay honest and auditable — inputs dated and sourced, derived numbers produced by traceable formulas, estimates labeled, and a dashboard that answers one decision question — so any skeptic can re-derive every figure.

## Entradas
- The decision/question the sheet must answer, written down
- Source data with origin (statement, platform report, audited document) and date for each input
- Currency, unit, and period conventions for the figures involved

## Saídas
- Workbook with separated data / calculation / dashboard layers
- Dashboard showing only decision numbers, each dated and sourced, with assumptions visible
- Named input cells so scenarios run by changing one value
- Dated decision snapshot archived with the project

## Procedimento
1. Start from the decision: write down the question the sheet must answer and the choice it informs. If no decision exists, no sheet gets built.
2. List the source data: identify each input, its origin, and its date. Enter raw values once, in a dedicated data area, exactly as sourced. Every input must be pointable to a document/report/dated observation; a memory-only input is entered and labeled as an estimate.
3. Structure the workbook: data tab, calculation tab, dashboard tab — or the closest equivalent the job allows. Name tabs by content, never "Sheet2."
4. Build formulas, then cross-check them: totals must foot against an independent sum; a second method (hand calculation on one row) must agree before the sheet is trusted. Run the test-value probe — change one input to an extreme, obviously wrong value and confirm every dependent figure moves sensibly; a total that does not react is hard-coded somewhere.
5. Design the dashboard view: the few decision numbers, large, each with its date and source note, plus the trend or comparison that gives it meaning. Nothing else earns space. If two stakeholders need different numbers, use two views over one calculation layer — never two workbooks.
6. Stamp and annotate: as-of date on the dashboard; assumptions listed where a reader will see them, including which figures are estimates.
7. Set the update rhythm: who refreshes which inputs, from what source, how often — written into the sheet or its maintaining routine.
8. Archive decision snapshots: when a sheet drives a real decision, save a dated copy or record the key figures with the decision in the project file, because the live sheet will keep moving.

## Ferramentas/permissões
- Google Sheets (connected to Hermes' tooling; functions, named ranges, protected ranges per Google Workspace documentation)
- Source documents/reports supplying the input figures

## Limites e riscos
- Undated, unsourced numbers are not reportable; estimates must be labeled as estimates wherever they appear
- Scenarios are inputs, not copies — never duplicate the workbook to answer "what if?"
- One currency per column; conversions use a dated named exchange-rate input and are labeled with rate and date
- When a tracker needs multi-user editing history, relational joins, or thousands of rows with integrity rules, it has become a database problem (see Supabase & Databases), not a bigger sheet
- Protect formula and raw-data ranges where tooling allows; edits flow through the marked inputs block

## Critérios de aceite
- The decision or question the sheet serves is written down
- Every input figure has a source and a date recorded; memory-only inputs labeled as estimates
- Raw data is entered once and never edited in place for presentation
- All derived numbers are formulas, traceable to their inputs
- Totals cross-checked by an independent calculation; test-value probe passed
- Estimates are labeled as estimates wherever they appear
- Currency, unit, and period are labeled on every figure
- Scenarios run by changing named input cells, not by copying the workbook
- Dashboard shows only decision numbers, each dated and sourced
- Update owner and cadence are defined
- Decision snapshots archived when the sheet drives a real choice

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.

## Verification checklist
- [ ] Decision question written before building
- [ ] All inputs dated, sourced, and labeled if estimates
- [ ] Data / calculation / dashboard layers separated; tabs named by content
- [ ] Formulas cross-checked; test-value probe passed
- [ ] Dashboard limited to decision numbers with dates/sources
- [ ] Update rhythm and decision snapshot defined

## Armadilhas comuns
- Hardcoded values disguised as formulas.
- Scenario by workbook copy instead of named inputs.
- Undated or unsourced numbers presented as facts.
- Dashboard overloaded with non-decision numbers.
- Missing test-value probe that would reveal broken dependencies.

## Changelog
- v1.0.2: versão original documentada.
- v1.1 (2026-01-01): seção Armadilhas comuns adicionada; triggers na description; version bump (daily audit Poseidon).
