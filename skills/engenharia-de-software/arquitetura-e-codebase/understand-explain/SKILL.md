---
name: understand-explain
description: Use when you need a deep-dive explanation of a specific file, function, or module in the codebase
argument-hint: "[file-path]"
---

# /understand-explain

Provide a thorough, in-depth explanation of a specific code component.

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
   - If the committed diff or any working-tree command reports project files, warn before explaining that graph-derived context may omit those changes. Suggest: Run `/understand` to refresh the graph.
   - Run the commit diff only when `GRAPH_COMMIT_RAW` resolves successfully. If the graph commit or Git metadata is missing, invalid, or unavailable, give a brief best-effort warning and continue instead of blocking.

3. **Find the target node** — use Grep to search the knowledge graph for the component: "$ARGUMENTS"
   - For file paths (e.g., `src/auth/login.ts`): search for `"filePath"` matches
   - For function notation (e.g., `src/auth/login.ts:verifyToken`): search for the function name in `"name"` fields filtered by the file path
   - Note the exact node `id`, `type`, `summary`, `tags`, and `complexity`

4. **Find all connected edges** — Grep for the target node's ID in the edges section:
   - `"source"` matches → things this node calls/imports/depends on (outgoing)
   - `"target"` matches → things that call/import/depend on this node (incoming)
   - Note the connected node IDs and edge types

5. **Read connected nodes** — for each connected node ID from step 4, Grep for those IDs in the nodes section to get their `name`, `summary`, and `type`. This builds the component's neighborhood.

6. **Identify the layer** — Grep for the target node's ID in the `"layers"` section to find which architectural layer it belongs to and that layer's description.

7. **Read the actual source file** — Read the source file at the node's `filePath` for the deep-dive analysis.

8. **Explain the component in context**:
   - Its role in the architecture (which layer, why it exists)
   - Internal structure (functions, classes it contains — from `contains` edges)
   - External connections (what it imports, what calls it, what it depends on — from edges)
   - Data flow (inputs → processing → outputs — from source code)
   - Explain clearly, assuming the reader may not know the programming language
   - Highlight any patterns, idioms, or complexity worth understanding
---

## Adendo Olympus — ficha SKILL MODE (auditoria 2026-12-03, lote 12)

- **Ficha local:** v1.0.1 · **Status:** DOCUMENTED (importada de Egonex-AI/Understand-Anything; corpo preservado sem alteração de método). Referência de estrutura do grafo, leitura eficiente por Grep e os 8 passos de explicação já estavam completos no corpo.
- **Quando NÃO usar:** projeto sem `knowledge-graph.json` gerado, ou pergunta que se responde melhor lendo o arquivo direto sem o contexto do grafo (aí declarar que a explicação é de leitura direta, não derivada do grafo).
- **Entradas:** o componente alvo (`[file-path]`, arquivo ou `arquivo:função`) + o grafo em `$UA_DIR/knowledge-graph.json` e o arquivo-fonte correspondente.
- **Saídas:** a explicação em contexto do passo 8 (papel na arquitetura, estrutura interna, conexões, fluxo de dados, padrões/complexidade) — texto, sem artefato gravado.
- **Ferramentas/permissões:** **só leitura** (Grep/Read no grafo e no código-fonte, comandos git somente de leitura na checagem de frescor). Nenhuma escrita, nenhuma rede, nenhum commit.
- **Sinalizado:** a geradora `/understand`, que o passo 1 manda rodar quando o grafo não existe, **não está instalada** nesta instalação local (conferido em 2026-12-03; removida da coleção em 2026-11-24) — esta skill só explica sobre grafos gerados por outra instalação, e um grafo desatualizado (passo 2) limita a explicação ao estado que ele registra, com o aviso ao usuário como parte obrigatória da entrega.
- **Critérios de aceite:** o nó alvo é localizado no grafo pelo `id` exato, as conexões citadas vêm de arestas reais (source/target), a camada vem da seção `layers` e a análise de fluxo vem do arquivo-fonte lido, não só do resumo do nó.

## Changelog da auditoria (2026-12-03)
- 2026-12-03 — Auto-auditoria lote 12: adicionado este Adendo Olympus com a ficha SKILL MODE que faltava (Quando NÃO usar, Entradas, Saídas, Ferramentas/permissões — só leitura —, Critérios) e a sinalização do `/understand` ausente. Corpo importado preservado. Nenhuma promoção a TESTED.
