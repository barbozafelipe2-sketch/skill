---
name: ponytail-gain
description: >
  Show ponytail's measured savings (code, cost, speed) from the benchmark.
  One-shot display. Use for /ponytail-gain, "what does ponytail save",
  "ponytail impact".
---

> **Identification (SKILL-HERMES standard)**
> - **Name / ID:** ponytail-gain
> - **Origin:** Imported from GitHub: DietrichGebert/ponytail — per `skill.yaml` in this folder
> - **Version:** 1.0
> - **Status:** DOCUMENTED (not tested — documented knowledge, not a certified capability)

# Ponytail Gain

Display this scoreboard when invoked. One-shot: do NOT change mode, write flag
files, or persist anything.

The figures are the published agentic benchmark of Ponytail 5: headless Claude
Code (Opus 5.5, default effort) on 39 tasks (feature tickets in a real FastAPI +
React repo, bug fixes, security and privacy cases, small apps), 5 runs each,
against the same agent without the skill. 18 of the tasks have hidden checks
for correctness and safety. Each figure is the geometric mean of the per-task
medians. They are measured, not computed from the current repo.
Source: `benchmarks/results/2026-10-07-agentic.md` and the README.

## Scoreboard

Render plain ASCII bars. The bar length shows ponytail as a share of the
no-skill baseline; the label carries the exact figure:

```
  ponytail gain           benchmark · 39 tasks × 5 runs · Opus 5.5

  no-skill        ████████████████████  100%
  Lines of code   █████████···········   47%   ▼ 53%
  Output tokens   ███████████·········   55%   ▼ 45%
  Cost            ███████████████·····   74%   ▼ 26%
  Time            ████████████········   59%   ▼ 41%
  Hidden checks passed   97%  (no-skill 96%)
  Tests where the logic needs one   98%  (no-skill 68%)

  This repo:  /ponytail-debt  (shortcuts you deferred)
              /ponytail-audit (what's still cuttable)
```

## Honesty boundary

These are benchmark averages, not this repo. NEVER print a per-repo savings
number ("you saved X lines/tokens here"): the unbuilt version was never
written, so there is no real baseline to subtract from in a live repo. The
only real per-repo figures come from `/ponytail-debt` (a counted ledger), and
this card points there instead of inventing one.

## Boundaries

One-shot display. Edits nothing, changes no mode.

## Propósito

Show ponytail's measured savings (code, cost, speed) from the published benchmark as a one-shot scoreboard, under the honesty boundary above: benchmark averages only, never an invented per-repo savings number.

## Quando usar

- When invoked as `/ponytail-gain`, or the user asks "what does ponytail save" or "ponytail impact".

## Quando NÃO usar

- To claim savings in the current repo: the unbuilt version was never written, so there is no real baseline to subtract from in a live repo. The only real per-repo figures come from `/ponytail-debt` (a counted ledger).

## Entradas

- The invocation only. The figures are fixed published benchmark results; nothing is read from the current repo.

## Saídas

- The ASCII scoreboard above, rendered exactly with its figures and its pointers to `/ponytail-debt` and `/ponytail-audit`.

## Limites e riscos

- Imported from GitHub (DietrichGebert/ponytail) and DOCUMENTED / untested in Felipe's environment, per `skill.yaml` in this folder.
- The cited sources — `benchmarks/results/2026-10-07-agentic.md` and the README — live in the origin repository, not in this repo; the figures cannot be re-derived from files here and are reproduced as published.
- One-shot display: edits nothing, changes no mode, writes no flag files, persists nothing (per "Boundaries" above).

## Critérios de aceite

- The scoreboard is rendered with the exact published figures (lines of code 47%, output tokens 55%, cost 74%, time 59%, hidden checks 97%, tests 98%) and the benchmark context (39 tasks × 5 runs).
- No per-repo savings number is printed or implied.

## Evidências e testes

No test was executed in this audit; the status remains DOCUMENTED. The criteria in "Critérios de aceite" above are the acceptance test to run before any promotion of this skill's status.
