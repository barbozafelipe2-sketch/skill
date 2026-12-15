---
name: understand-onboard
description: Use when you need to generate an onboarding guide for new team members joining a project
---

# /understand-onboard

Generate a comprehensive onboarding guide from the project's knowledge graph.

## Graph Structure Reference

The knowledge graph JSON has this structure:
- `project` — {name, description, languages, frameworks, analyzedAt, gitCommitHash}
- `nodes[]` — each has {id, type, name, filePath?, summary, tags[], complexity, languageNotes?}
  - Code node types: file, function, class, module, concept
  - Non-code node types: config, document, service, table, endpoint, pipeline, schema, resource
  - Domain/knowledge node types: domain, flow, step, article, entity, topic, claim, source
  - IDs use the node type as prefix, e.g. `file:path`, `function:path:name`, `config:path`, `article:path`
- `edges[]` — each has {source, target, type, direction, weight}
  - Key types: imports, contains, calls, depends_on, configures, documents, deploys, triggers, contains_flow, flow_step, related, cites
- `layers[]` — each has {id, name, description, nodeIds[]}
- `tour[]` — each has {order, title, description, nodeIds[]}

## How to Read Efficiently

1. Use Grep to search within the JSON for relevant entries BEFORE reading the full file
2. Only read sections you need — don't dump the entire graph into context
3. Node names and summaries are the most useful fields for understanding
4. Edges tell you how components connect — follow imports and calls for dependency chains

## Instructions

1. **Resolve the data directory `$UA_DIR`.** Run `UA_DIR=$([ -d .understand-anything ] && echo .understand-anything || echo .ua)` — this is the legacy `.understand-anything/` when it already exists, otherwise the new `.ua/`. Check that `$UA_DIR/knowledge-graph.json` exists. If not, tell the user to run `/understand` first.

2. **Check graph freshness before using graph-derived context**:
   - Read `project.gitCommitHash` from the graph metadata as `GRAPH_COMMIT_RAW`. Resolve it as a commit before using it in any Git diff, then compare it with `git rev-parse HEAD` and inspect project-scoped committed and working-tree changes from the project root:
     ```bash
     GRAPH_COMMIT=$(git rev-parse --verify --end-of-options "${GRAPH_COMMIT_RAW}^{commit}" 2>/dev/null)
     git rev-parse HEAD
     git diff --name-only "$GRAPH_COMMIT" HEAD -- .
     git diff --cached --name-only -- .
     git diff --name-only -- .
     git ls-files --others --exclude-standard -- .
     ```
   - The `-- .` pathspec is required: commits that only touch a sibling monorepo project must not make this graph stale. A hash mismatch alone is not stale when the project diff is empty.
   - Ignore the selected data directory (`.ua/` or legacy `.understand-anything/`) in every command's output because it contains generated graph artifacts, not project source drift.
   - If the committed diff or any working-tree command reports project files, warn before generating the guide that onboarding content may omit those changes. Suggest: Run `/understand` to refresh the graph.
   - Run the commit diff only when `GRAPH_COMMIT_RAW` resolves successfully. If the graph commit or Git metadata is missing, invalid, or unavailable, give a brief best-effort warning and continue instead of blocking.

3. **Read project metadata** — use Grep or Read with a line limit to extract the `"project"` section (name, description, languages, frameworks).

4. **Read layers** — Grep for `"layers"` to get the full layers array. These define the architecture and will structure the guide.

5. **Read the tour** — Grep for `"tour"` to get the guided walkthrough steps. These provide the recommended learning path.

6. **Read file-level structural nodes only** — use Grep to find nodes with file-level types (`file`, `config`, `document`, `service`, `pipeline`, `table`, `schema`, `resource`, `endpoint`) in the knowledge graph. Skip function-level and class-level nodes to keep the guide high-level. Extract each node's `name`, `filePath`, `summary`, and `complexity`.

7. **Identify complexity hotspots** — from the file-level nodes, find those with the highest `complexity` values. These are areas new developers should approach carefully.

8. **Generate the onboarding guide** with these sections:
   - **Project Overview**: name, languages, frameworks, description (from project metadata)
   - **Architecture Layers**: each layer's name, description, and key files (from layers + file nodes)
   - **Key Concepts**: important patterns and design decisions (from node summaries and tags)
   - **Guided Tour**: step-by-step walkthrough (from the tour section)
   - **File Map**: what each key file does (from file-level nodes, organized by layer)
   - **Complexity Hotspots**: areas to approach carefully (from complexity values)

9. Format as clean markdown
10. Offer to save the guide to `docs/UA_ONBOARDING.md` in the project
11. Suggest the user commit it to the repo for the team
---

## Adendo Olympus — ficha SKILL MODE (auditoria 2026-12-03, lote 12)

- **Ficha local:** v1.0.1 · **Status:** TESTED (importada de Egonex-AI/Understand-Anything; corpo preservado sem alteração de método). Referência de estrutura do grafo, leitura eficiente e as seções do guia já estavam completas no corpo.
- **Quando NÃO usar:** projeto sem `knowledge-graph.json` gerado, ou onboarding que precise de processo/time/pessoas (acessos, rituais, responsáveis) — o grafo só sustenta a parte de arquitetura e arquivos; o resto exige fonte humana declarada.
- **Entradas:** o grafo em `$UA_DIR/knowledge-graph.json` (metadados do projeto, layers, tour e nós de nível de arquivo).
- **Saídas:** o guia de onboarding em markdown com as 6 seções do passo 8 (visão geral, camadas, conceitos, tour guiado, mapa de arquivos, hotspots de complexidade); gravação em `docs/UA_ONBOARDING.md` **só se o usuário aceitar a oferta** do passo 10.
- **Ferramentas/permissões:** leitura (Grep/Read no grafo; comandos git somente de leitura na checagem de frescor) e, condicionada ao aceite do usuário, **uma escrita**: o arquivo do guia no projeto. Nenhuma rede, nenhum commit (o passo 11 é sugestão ao usuário, não ato da skill).
- **Sinalizado:** a geradora `/understand`, que o passo 1 manda rodar quando o grafo não existe, **não está instalada** nesta instalação local (conferido em 2026-12-03; removida da coleção em 2026-11-24) — esta skill só gera guias sobre grafos gerados por outra instalação, e grafo desatualizado (passo 2) limita o guia ao estado registrado, com o aviso ao usuário como parte obrigatória da entrega.
- **Critérios de aceite:** todas as seções do guia rastreiam para o grafo (layers nomeiam as seções de arquitetura, tour vira o caminho guiado, hotspots vêm dos maiores valores de `complexity` dos nós de arquivo) e nenhum fato fora do grafo entra sem ser marcado como externo.

## Changelog da auditoria (2026-12-03)
- 2026-12-03 — Auto-auditoria lote 12: adicionado este Adendo Olympus com a ficha SKILL MODE que faltava (Quando NÃO usar, Entradas, Saídas, Ferramentas/permissões — incluindo a escrita condicionada ao aceite —, Critérios) e a sinalização do `/understand` ausente. Corpo importado preservado. Nenhuma promoção a TESTED.


## Evidências de homologação (2026-12-09)

- TESTED pelo programa horário: projeto fictício Atlas Billing com knowledge-graph.json no formato da skill, frescor verificado (commit do grafo == HEAD, diffs vazios ignorando .ua/; negativo de stale detectado), guia com as 6 seções só de nós de arquivo, hotspots por complexity — QC 8/8. Relatório: ~/workspace/skill-testing/understand-onboard-test/REPORT.md; entregável: deliver/UA_ONBOARDING.md.
