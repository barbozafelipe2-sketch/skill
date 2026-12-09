---
name: understand-figma
description: Analyze a Figma file via the Figma REST API and generate an interactive design knowledge graph (pages, screens, components, component sets, instances, design tokens) with a kind:"design" dashboard.
argument-hint: "<figma-file-url-or-key> [--language <lang>]"
---

# /understand-figma

Analyzes a Figma file and produces an interactive design knowledge graph in the existing dashboard.

## Prerequisites

- **`FIGMA_TOKEN`** environment variable — a Figma personal access token (create one at https://www.figma.com/settings). If it is missing, STOP and tell the user:
  > Set a Figma token first: create one at figma.com/settings, then `export FIGMA_TOKEN=<token>`.
- Node ≥ 22, pnpm ≥ 10.

> **Security:** the token is read only from the environment and travels only in the `X-Figma-Token` request header. Never write it to the graph, `meta.json`, logs, or intermediate files. This skill makes outbound calls to `api.figma.com` — unlike `/understand`, it is not fully offline. Tell the user this once.

## Phase 0 — Pre-flight

1. Parse `$ARGUMENTS` for a Figma URL or bare file key (the non-flag token) and an optional `--language <lang>`.
2. Resolve `PROJECT_ROOT` to the current working directory. **Resolve the data directory `$UA_DIR`** once and reuse it for every read and write below: `UA_DIR="$PROJECT_ROOT/$([ -d "$PROJECT_ROOT/.understand-anything" ] && echo .understand-anything || echo .ua)"` — the legacy `.understand-anything/` when it already exists, otherwise the new `.ua/`. Because each phase may run in a fresh shell, carry `$UA_DIR` forward like `$PROJECT_ROOT`, re-resolving it with the same line if a later command block needs it.
3. Resolve `PLUGIN_ROOT` and ensure core is built (same logic as `/understand` Phase 0.1.5). If `packages/core/dist/figma/index.js` is missing, run:
   ```bash
   cd "$PLUGIN_ROOT" && (pnpm install --frozen-lockfile 2>/dev/null || pnpm install) && pnpm --filter @understand-anything/core build
   ```
4. `mkdir -p $UA_DIR/intermediate`.

## Phase 1 — FETCH & PARSE (deterministic)

Run the bundled scan script (`<SKILL_DIR>` is this skill's directory):

```bash
FIGMA_TOKEN="$FIGMA_TOKEN" node <SKILL_DIR>/figma-scan.mjs "$PROJECT_ROOT" "<url-or-key>"
```

It writes `$UA_DIR/intermediate/scan-manifest.json` and prints the node counts. Relay the counts to the user. If it exits non-zero, relay stderr and STOP.

> If the scan prints `UP_TO_DATE`, report "Design graph is already up to date for this Figma file version" and STOP. To force a full rebuild, re-run with `UNDERSTAND_FIGMA_FORCE=1` set in the environment.

## Phase 2 — ANALYZE (LLM enrichment)

1. Read `scan-manifest.json`. Group nodes into batches of ~15, grouped by page when possible.
2. For each batch, dispatch a subagent using the `design-analyzer` agent definition (`agents/design-analyzer.md`). Pass:
   - the batch of nodes (`id`, `type`, `name`, `figmaMeta`, child names, token usage),
   - the full list of existing node IDs,
   - `$INTERMEDIATE_DIR = $UA_DIR/intermediate`,
   - the batch number for output naming.
   The agent writes `analysis-batch-<N>.json`.
   Append `$LANGUAGE_DIRECTIVE` if `--language` was provided (reuse `/understand`'s directive text).
3. Run up to **5 batches concurrently**. If a batch fails, log a warning and continue — the manifest is a solid base.

## Phase 3 — MERGE

```bash
node <SKILL_DIR>/figma-merge.mjs "$PROJECT_ROOT"
```

It combines `scan-manifest.json` + `analysis-batch-*.json`, runs `mergeDesignGraph` (validates, re-attaches `kind:"design"`), and writes `knowledge-graph.json` + `meta.json`. Relay the printed stats and any non-`auto-corrected` issues.

## Phase 4 — SAVE & LAUNCH

1. Clean up intermediate files **except** `scan-manifest.json`:
   ```bash
   INTER="$UA_DIR/intermediate"
   find "$INTER" -mindepth 1 -maxdepth 1 -not -name 'scan-manifest.json' -exec rm -rf {} +
   ```
2. Report a summary: project name, counts by node type, edges by type, layers, tour steps, and the path `$UA_DIR/knowledge-graph.json`.
3. Auto-launch the dashboard by invoking the `/understand-dashboard` skill.
---

## Adendo Olympus — ficha SKILL MODE (auditoria 2026-12-03, lote 12)

- **Ficha local:** v1.0.1 · **Status:** DOCUMENTED (importada de Egonex-AI/Understand-Anything; corpo preservado sem alteração de método). Pré-requisitos, segurança do token e as Fases 0–4 já estavam no corpo; os scripts `figma-scan.mjs` (4.326 bytes) e `figma-merge.mjs` (1.780 bytes) estão presentes e não vazios nesta instalação.
- **Quando NÃO usar:** sem `FIGMA_TOKEN` no ambiente (o corpo manda parar), sem autorização do usuário para a chamada externa à API do Figma, ou para analisar código — esta skill é só sobre arquivos de design do Figma.
- **Entradas:** URL ou chave do arquivo Figma + flag opcional `--language <lang>`; `FIGMA_TOKEN` lido **só do ambiente** — nunca colar o valor em arquivo, log ou conversa.
- **Saídas:** `$UA_DIR/knowledge-graph.json` + `meta.json` com `kind:"design"`, resumo de contagens e abertura do dashboard; intermediários removidos exceto `scan-manifest.json`.
- **Ferramentas/permissões:** **rede** — chamadas a `api.figma.com` com o token no header `X-Figma-Token` (a única skill da família que não é offline; avisar o usuário uma vez, como o corpo exige); **execução** dos scripts Node empacotados e, se o core do plugin não estiver construído, `pnpm install` + build no `PLUGIN_ROOT` (Fase 0); despacho de subagentes `design-analyzer` em até 5 lotes concorrentes; **escritas** apenas dentro de `$UA_DIR/`.
- **Sinalizado:** o agente `design-analyzer` e o core `@understand-anything/core` vêm do `PLUGIN_ROOT` do Understand-Anything — sem o plugin instalado, a Fase 0 não se completa e a skill para antes de qualquer chamada. A irmã `understand-dashboard`, invocada na Fase 4, está instalada.
- **Critérios de aceite:** contagens do scan relatadas antes da análise, `knowledge-graph.json` mesclado com as estatísticas e issues não `auto-corrected` relatados, e nenhum rastro do token em grafo, `meta.json`, logs ou intermediários.

## Changelog da auditoria (2026-12-03)
- 2026-12-03 — Auto-auditoria lote 12: adicionado este Adendo Olympus com a ficha SKILL MODE que faltava (Quando NÃO usar, Entradas, Saídas, Ferramentas/permissões — rede ao Figma, token só do ambiente, build via pnpm —, Critérios) e a sinalização da dependência do `PLUGIN_ROOT`. Corpo importado preservado. Nenhuma promoção a TESTED.
