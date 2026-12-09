---
name: understand-chat
description: Use when you need to ask questions about a codebase or understand code using a knowledge graph
argument-hint: "[query]"
---

# /understand-chat

Answer questions about this codebase using the knowledge graph in the project's data directory (`.ua/knowledge-graph.json`, or the legacy `.understand-anything/knowledge-graph.json` when that directory is present).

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

1. **Resolve the data directory `$UA_DIR`.** Run `UA_DIR=$([ -d .understand-anything ] && echo .understand-anything || echo .ua)` — this is the legacy `.understand-anything/` when it already exists, otherwise the new `.ua/`. Check that `$UA_DIR/knowledge-graph.json` exists in the current project root. If not, tell the user to run `/understand` first.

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
   - If the committed diff or any working-tree command reports project files, warn before answering that graph-derived context may omit those changes. Suggest: Run `/understand` to refresh the graph.
   - Run the commit diff only when `GRAPH_COMMIT_RAW` resolves successfully. If the graph commit or Git metadata is missing, invalid, or unavailable, give a brief best-effort warning and continue instead of blocking.

3. **Read project metadata only** — use Grep or Read with a line limit to extract just the `"project"` section from the top of the file for context (name, description, languages, frameworks).

4. **Search for relevant nodes** — use Grep to search the knowledge graph file for the user's query keywords: "$ARGUMENTS"
   - Search `"name"` fields: `grep -i "query_keyword"` in the graph file
   - Search `"summary"` fields for semantic matches
   - Search `"tags"` arrays for topic matches
   - Note the `id` values of all matching nodes

5. **Find connected edges** — for each matched node ID, Grep for that ID in the `edges` section to find:
   - What it imports or depends on (downstream)
   - What calls or imports it (upstream)
   - This gives you the 1-hop subgraph around the query

6. **Read layer context** — Grep for `"layers"` to understand which architectural layers the matched nodes belong to.

7. **Answer the query** using only the relevant subgraph:
   - Reference specific files, functions, and relationships from the graph
   - Explain which layer(s) are relevant and why
   - Be concise but thorough — link concepts to actual code locations
   - If the query doesn't match any nodes, say so and suggest related terms from the graph

---

## Adendo Olympus — ficha SKILL MODE (auditoria 2026-12-03, lote 11)

- **Ficha local:** v1.0.1 · **Status:** DOCUMENTED (importada de Egonex-AI/Understand-Anything; corpo preservado sem alteração de método). Estrutura do grafo, leitura eficiente por Grep e checagem de frescor já estavam completos no corpo.
- **Quando NÃO usar:** projeto sem `knowledge-graph.json` gerado (aí a resposta é pedir a geração, não responder de memória); ou pergunta cuja resposta exige o código atual quando o grafo está desatualizado — nesse caso avisar do descompasso, como o passo 2 manda, ou ler o código direto e dizer que a fonte foi o código, não o grafo.
- **Entradas:** a pergunta do usuário (`$ARGUMENTS`) + o grafo em `$UA_DIR/knowledge-graph.json` (`.ua/` ou legado `.understand-anything/`) e o repo git do projeto para a checagem de frescor.
- **Saídas:** resposta ancorada no subgrafo relevante — arquivos, funções e relações nomeados, com a(s) camada(s) envolvida(s); sem nó correspondente, dizer isso e sugerir termos relacionados do grafo.
- **Ferramentas/permissões:** somente leitura (Grep/Read no grafo e comandos git de leitura do passo 2). Nenhuma escrita, nenhuma rede.
- **Sinalizado:** o corpo manda o usuário rodar `/understand` para gerar/renovar o grafo — a skill geradora `understand` **não está instalada** nesta instalação local (conferido em 2026-12-03; ela foi removida da coleção em 2026-11-24). Sem ela, esta skill só responde sobre grafos gerados por outra instalação/cópia do Understand-Anything; declarar esse bloqueio em vez de fingir uma renovação.
- **Critérios de aceite:** frescor checado antes de responder (ou aviso de melhor esforço registrado), resposta cita nós/arestas reais do grafo — nenhum nome de arquivo ou relação inventado fora dele.

## Changelog da auditoria (2026-12-03)
- 2026-12-03 — Auto-auditoria lote 11: adicionado este Adendo Olympus com a ficha SKILL MODE que faltava (Quando NÃO usar, Entradas, Saídas, Ferramentas/permissões, Critérios) e a sinalização de que a geradora `/understand` não está instalada localmente. Corpo importado preservado. Nenhuma promoção a TESTED.
