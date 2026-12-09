---
name: agent-sort
description: Build an evidence-backed ECC install plan for a specific repo by sorting skills, commands, rules, hooks, and extras into DAILY vs LIBRARY buckets using parallel repo-aware review passes. Use when ECC should be trimmed to what a project actually needs instead of loading the full bundle.
metadata:
  origin: ECC
---

# Agent Sort

Use this skill when a repo needs a project-specific ECC surface instead of the default full install.

The goal is not to guess what "feels useful." The goal is to classify ECC components with evidence from the actual codebase.

## When to Use

- A project only needs a subset of ECC and full installs are too noisy
- The repo stack is clear, but nobody wants to hand-curate skills one by one
- A team wants a repeatable install decision backed by grep evidence instead of opinion
- You need to separate always-loaded daily workflow surfaces from searchable library/reference surfaces
- A repo has drifted into the wrong language, rule, or hook set and needs cleanup

## Non-Negotiable Rules

- Use the current repository as the source of truth, not generic preferences
- Every DAILY decision must cite concrete repo evidence
- LIBRARY does not mean "delete"; it means "keep accessible without loading by default"
- Do not install hooks, rules, or scripts that the current repo cannot use
- Prefer ECC-native surfaces; do not introduce a second install system

## Outputs

Produce these artifacts in order:

1. DAILY inventory
2. LIBRARY inventory
3. install plan
4. verification report
5. optional `skill-library` router if the project wants one

## Classification Model

Use two buckets only:

- `DAILY`
  - should load every session for this repo
  - strongly matched to the repo's language, framework, workflow, or operator surface
- `LIBRARY`
  - useful to retain, but not worth loading by default
  - should remain reachable through search, router skill, or selective manual use

## Evidence Sources

Use repo-local evidence before making any classification:

- file extensions
- package managers and lockfiles
- framework configs
- CI and hook configs
- build/test scripts
- imports and dependency manifests
- repo docs that explicitly describe the stack

Useful commands include:

```bash
rg --files
rg -n "typescript|react|next|supabase|django|spring|flutter|swift"
cat package.json
cat pyproject.toml
cat Cargo.toml
cat pubspec.yaml
cat go.mod
```

## Parallel Review Passes

If parallel subagents are available, split the review into these passes:

1. Agents
   - classify `agents/*`
2. Skills
   - classify `skills/*`
3. Commands
   - classify `commands/*`
4. Rules
   - classify `rules/*`
5. Hooks and scripts
   - classify hook surfaces, MCP health checks, helper scripts, and OS compatibility
6. Extras
   - classify contexts, examples, MCP configs, templates, and guidance docs

If subagents are not available, run the same passes sequentially.

## Core Workflow

### 1. Read the repo

Establish the real stack before classifying anything:

- languages in use
- frameworks in use
- primary package manager
- test stack
- lint/format stack
- deployment/runtime surface
- operator integrations already present

### 2. Build the evidence table

For every candidate surface, record:

- component path
- component type
- proposed bucket
- repo evidence
- short justification

Use this format:

```text
skills/frontend-patterns | skill | DAILY | 84 .tsx files, next.config.ts present | core frontend stack
skills/django-patterns   | skill | LIBRARY | no .py files, no pyproject.toml       | not active in this repo
rules/typescript/*       | rules | DAILY | package.json + tsconfig.json            | active TS repo
rules/python/*           | rules | LIBRARY | zero Python source files             | keep accessible only
```

### 3. Decide DAILY vs LIBRARY

Promote to `DAILY` when:

- the repo clearly uses the matching stack
- the component is general enough to help every session
- the repo already depends on the corresponding runtime or workflow

Demote to `LIBRARY` when:

- the component is off-stack
- the repo might need it later, but not every day
- it adds context overhead without immediate relevance

### 4. Build the install plan

Translate the classification into action:

- DAILY skills -> install or keep in `.claude/skills/`
- DAILY commands -> keep as explicit shims only if still useful
- DAILY rules -> install only matching language sets
- DAILY hooks/scripts -> keep only compatible ones
- LIBRARY surfaces -> keep accessible through search or `skill-library`

If the repo already uses selective installs, update that plan instead of creating another system.

### 5. Create the optional library router

If the project wants a searchable library surface, create:

- `.claude/skills/skill-library/SKILL.md`

That router should contain:

- a short explanation of DAILY vs LIBRARY
- grouped trigger keywords
- where the library references live

Do not duplicate every skill body inside the router.

### 6. Verify the result

After the plan is applied, verify:

- every DAILY file exists where expected
- stale language rules were not left active
- incompatible hooks were not installed
- the resulting install actually matches the repo stack

Return a compact report with:

- DAILY count
- LIBRARY count
- removed stale surfaces
- open questions

## Handoffs

If the next step is interactive installation or repair, hand off to:

- `configure-ecc`

If the next step is overlap cleanup or catalog review, hand off to:

- `skill-stocktake`

If the next step is broader context trimming, hand off to:

- `strategic-compact`

## Output Format

Return the result in this order:

```text
STACK
- language/framework/runtime summary

DAILY
- always-loaded items with evidence

LIBRARY
- searchable/reference items with evidence

INSTALL PLAN
- what should be installed, removed, or routed

VERIFICATION
- checks run and remaining gaps
```

---

## Auditoria Olympus — estrutura SKILL MODE (Auto-auditoria 2026-12-03)

- **ID:** agent-sort · **Versão:** 1.0.1 · **Status:** TESTED (2026-12-08 — ver Evidências).
- **Entradas:** repositório alvo acessível, inventário ECC (skills/commands/rules/hooks) a classificar.
- **Saídas:** o formato já definido na seção Output Format (STACK / DAILY / LIBRARY / INSTALL PLAN / VERIFICATION).
- **Quando NÃO usar:** fora do ecossistema ECC; para decidir instalações sem acesso ao repositório real (a evidência vem do repo, não de preferência genérica); para apagar itens — LIBRARY não é exclusão.
- **Ferramentas/permissões:** leitura e grep no repositório alvo; escrita apenas do plano/roteador propostos. Instalar ou remover componentes exige aprovação do usuário.
- **Limites:** as "parallel review passes" do corpo pressupõem subagentes do ambiente de origem; no Olympus vale o teto anti-swarm do Felipe (1 coordenador + poucos especialistas, com teto de custo) — adaptar as passadas a esse limite.
- **Critérios de aceite:** toda decisão DAILY com evidência concreta do repo citada; plano de instalação coerente com a stack detectada; seção VERIFICATION preenchida com checagens feitas e lacunas restantes.

### Evidências
- TESTED em 2026-12-08 — aplicada ao repo real zeus-proxy: stack lida por evidência (206 .mjs, 0 .py/.go/.rs/.ts/.tsx, 19 .sql, npm/Node 22, Netlify, Playwright, .mcp.json context7), tabela de evidências de 16 superfícies, DAILY=7 todos com evidência concreta citada, LIBRARY=9 (incompatíveis fora do plano), install plan coerente sem segundo sistema, VERIFICATION com lacuna declarada, repo alvo intocado (git status 0) — ~/workspace/skill-testing/agent-sort-test/REPORT.md + PLAN.md

### Changelog
- 2026-12-08 — Teste real (programa horário de skills): promovida a TESTED.
- 2026-12-03 — Auto-auditoria lote 1: adicionados Entradas, Quando NÃO usar, Ferramentas/permissões, Limites (incl. teto anti-swarm do Olympus) e Critérios de aceite; versão inicial registrada. Versão: 1.0.1.
