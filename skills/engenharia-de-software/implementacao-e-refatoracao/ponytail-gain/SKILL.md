---
name: ponytail-gain
description: >
  Show ponytail's measured savings (code, cost, speed) from the benchmark.
  One-shot display. Use for /ponytail-gain, "what does ponytail save",
  "ponytail impact".
---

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

---

## Adendo Olympus — ficha SKILL MODE (auditoria 2026-12-03, lote 9)

- **Ficha local:** v1.0.1 · **Status:** DOCUMENTED (importada de DietrichGebert/ponytail, MIT; corpo preservado).
- **Quando usar / NÃO usar:** só para exibir o placar de benchmark da suíte Ponytail. NÃO usar para estimar economia num repositório real — o próprio corpo veda número por-repo (sem baseline, não há subtração honesta); economia local contável é a do `/ponytail-debt`.
- **Entradas:** o pedido de exibição (`/ponytail-gain` ou equivalente). Nenhum dado do repositório é entrada.
- **Saídas:** o placar em ASCII exatamente como publicado na fonte, sem números novos.
- **Ferramentas/permissões:** nenhuma; exibição one-shot que não muda modo, não escreve arquivos nem persiste estado (já declarado no corpo).
- **Limites / referência sinalizada:** os números vêm de `benchmarks/results/2026-10-07-agentic.md` e do README upstream, **arquivos não importados nesta instalação** (a pasta local só tem SKILL.md e skill.yaml) — os valores são portanto DOCUMENTED da fonte, não reverificáveis localmente; modelo/tarefas do benchmark (Opus 5.5, 39 tarefas) não descrevem o ambiente do Felipe.
- **Critérios de aceite:** placar exibido sem alteração dos percentuais, com a fronteira de honestidade do corpo mantida e nenhum número por-repo inventado.

## Changelog da auditoria (2026-12-03)
- 2026-12-03 — Auto-auditoria lote 9: adicionado este Adendo Olympus com ficha SKILL MODE e a sinalização de que a fonte dos números (arquivo de benchmark upstream) não foi importada localmente. Corpo importado preservado. Nenhuma promoção a TESTED.
