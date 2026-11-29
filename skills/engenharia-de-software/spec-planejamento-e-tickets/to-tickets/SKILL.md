---
name: to-tickets
description: Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as text in one file per ticket locally, or native blocking links on a real tracker).
disable-model-invocation: true
---

# To Tickets

- **ID:** SKILL-HERMES-to-tickets
- **Fonte:** github:mattpocock/skills (catalogo.json deste repo)
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Quebrar um plano, uma spec ou a conversa corrente num conjunto de tickets tracer-bullet (fatias verticais completas), cada um declarando suas arestas de bloqueio, publicados no tracker configurado.

## Quando usar
Quando já existe plano, spec ou contexto de conversa suficiente para fatiar o trabalho em tickets demoáveis/verificáveis isoladamente, com dependências explícitas entre eles (ver Process, passos 1–5).

## Quando NÃO usar
- Sem tracker configurado nem vocabulário de triagem fornecido: o corpo manda avisar o usuário para rodar `/setup-matt-pocock-skills` — skill que NÃO existe neste repo (ver Limites e riscos).
- Antes da aprovação do usuário sobre o fatiamento proposto: o passo 4 (quiz) é gate obrigatório antes de publicar.

## Entradas
- O contexto já presente na conversa; se o usuário passar uma referência (caminho de spec, número ou URL de issue), o corpo completo e os comentários dela.
- Opcionalmente, o estado atual do codebase, o glossário de domínio do projeto e os ADRs da área.

## Saídas
- Os tickets aprovados publicados no tracker: um arquivo por ticket em `.scratch/<feature-slug>/issues/<NN>-<slug>.md` (tracker local) ou uma issue por ticket, em ordem de dependência, com label `ready-for-agent` (tracker real) — ver passo 5 e os templates abaixo.

## Procedimento
Seguir o "Process" abaixo (passos 1–5): reunir contexto, explorar o codebase (opcional), rascunhar as fatias verticais com arestas de bloqueio, submeter o fatiamento ao usuário e só então publicar.

Break a plan, spec, or conversation into a set of **tickets**: tracer-bullet vertical slices, each declaring the tickets that **block** it.

The issue tracker and triage label vocabulary should have been provided to you. If not, tell the user to run `/setup-matt-pocock-skills`.

## Process

### 1. Gather context

Work from whatever is already in the conversation context. If the user passes a reference (a spec path, an issue number or URL) as an argument, fetch it and read its full body and comments.

### 2. Explore the codebase (optional)

If you have not already explored the codebase, do so to understand the current state of the code. Ticket titles and descriptions should use the project's domain glossary vocabulary, and respect ADRs in the area you're touching.

Look for opportunities to prefactor the code to make the implementation easier. "Make the change easy, then make the easy change."

### 3. Draft vertical slices

Break the work into **tracer bullet** tickets.

<vertical-slice-rules>

- Each slice cuts a narrow but COMPLETE path through every layer (schema, API, UI, tests): vertical, NOT a horizontal slice of one layer
- A completed slice is demoable or verifiable on its own
- Each slice is sized to fit in a single fresh context window
- Any prefactoring should be done first

</vertical-slice-rules>

Give each ticket its **blocking edges**: the other tickets that must complete before it can start. A ticket with no blockers can start immediately.

**Wide refactors are the exception to vertical slicing.** A **wide refactor** is one mechanical change (rename a column, retype a shared symbol) whose **blast radius** fans across the whole codebase, so a single edit breaks thousands of call sites at once and no vertical slice can land green. Don't force it into a tracer bullet; sequence it as **expand–contract**. First expand: add the new form beside the old so nothing breaks. Then migrate the call sites over in batches sized by blast radius (per package, per directory), each batch its own ticket blocked by the expand, keeping CI green batch to batch because the old form still exists. Finally contract: delete the old form once no caller remains, in a ticket blocked by every migrate batch. When even the batches can't stay green alone, keep the sequence but let them share an integration branch that all block a final integrate-and-verify ticket; green is promised only there.

### 4. Quiz the user

Present the proposed breakdown as a numbered list. For each ticket, show:

- **Title**: short descriptive name
- **Blocked by**: which other tickets (if any) must complete first
- **What it delivers**: the end-to-end behaviour this ticket makes work

Ask the user:

- Does the granularity feel right? (too coarse / too fine)
- Are the blocking edges correct: does each ticket only depend on tickets that genuinely gate it?
- Should any tickets be merged or split further?

Iterate until the user approves the breakdown.

### 5. Publish the tickets to the configured tracker

Publish the approved tickets. **How** depends on the tracker `/setup-matt-pocock-skills` configured; the tickets are the same either way, only the shape of the blocking edges changes:

- **Local files** → write one file per ticket under `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, numbered from `01` in dependency order (blockers first). Each file's "Blocked by" lists the numbers/titles it depends on. Use the per-ticket file template below: one ticket per file, never a single combined file.
- **A real issue tracker (GitHub, Linear, …)** → publish one issue per ticket in dependency order (blockers first) so each ticket's blocking edges can reference real identifiers. Use the platform's native blocking relationship where it has one; otherwise set each ticket's "Blocked by" to the blocking issues. If the source was an existing issue, make each ticket its sub-issue (tracker doc's operation). Apply the `ready-for-agent` triage label unless instructed otherwise; the tickets are agent-grabbable by construction.

Work the **frontier**: any ticket whose blockers are all done. For a purely linear chain that means top to bottom.

Do NOT close or modify any parent issue.

<local-ticket-template>

# <NN>: <Ticket title>

**What to build:** the end-to-end behaviour this ticket makes work, from the user's perspective, not a layer-by-layer implementation list.

**Blocked by:** the numbers/titles of the tickets that gate this one, or "None (can start immediately)".

**Status:** ready-for-agent

- [ ] Acceptance criterion 1
- [ ] Acceptance criterion 2

</local-ticket-template>

<issue-template>

## Parent

A reference to the parent issue on the tracker (if the source was an existing issue, otherwise omit this section).

## What to build

The end-to-end behaviour this ticket makes work, from the user's perspective, not layer-by-layer implementation.

## Acceptance criteria

- [ ] Criterion 1
- [ ] Criterion 2

## Blocked by

- A reference to each blocking ticket, or "None (can start immediately)". Omit this section when blockers were set as native edges.

</issue-template>

In either form, avoid specific file paths or code snippets: they go stale fast. Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.

## Limites e riscos
- Skill de invocação apenas explícita (`disable-model-invocation: true` no frontmatter): não disparar automaticamente.
- Referência sem alvo neste repo: `/setup-matt-pocock-skills`, citada no corpo como pré-requisito de configuração do tracker, NÃO existe neste repositório (verificado no espelho/catalogo em 2026-11-29). Sem tracker configurado por outra via, parar e avisar o usuário em vez de publicar.
- Nunca fechar nem modificar a issue pai (regra do passo 5).
- Evitar caminhos de arquivo e trechos de código nos tickets — ficam obsoletos rápido; exceção apenas para snippet de protótipo que codifica uma decisão melhor que a prosa (ver o fim do corpo).
- Refactors amplos (wide refactors) não seguem o fatiamento vertical: usar a sequência expand–contract descrita no passo 3.
- Status DOCUMENTED: método documentado, não testado nem certificado nesta auditoria.

## Critérios de aceite
- Cada ticket é uma fatia vertical completa (schema, API, UI, testes), demoável/verificável sozinho e dimensionado para uma única janela de contexto nova.
- Arestas de bloqueio declaradas para todos os tickets e fatiamento aprovado pelo usuário no passo 4 antes da publicação.
- Tickets publicados em ordem de dependência (bloqueadores primeiro), um por arquivo/issue, com critérios de aceite em checklist nos templates abaixo.

## Evidências e testes
- Os templates `<local-ticket-template>` e `<issue-template>` do corpo são modelos, não evidência de teste executado.
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
