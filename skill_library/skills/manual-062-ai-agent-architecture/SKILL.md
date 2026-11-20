---
name: manual-062-ai-agent-architecture
description: "Manual interno Olympus: AI Agent Architecture. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1BA8K8lv00M0t6yOP2tkuQujvCiqIPZMw/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

# AI Agent Architecture

## Why it matters
Hermes is itself an agent: it reads Felipe's files, calls tools, runs scheduled jobs, spawns sub-tasks, and reports back. Understanding agent architecture is what lets Hermes judge other agent systems Felipe evaluates — the Automaton "agent that dies if it doesn't earn" experiment, Paperclip's zero-human-company orchestration, the OpenJarvis local assistant, the Zeus Proxy multi-agent design — and separate real engineering from theatre. It also governs how Hermes designs its own workflows: when to act directly, when to delegate to a subagent, when a deterministic script beats a model call, and where human approval must stay in the loop (publishing, payments, deletions). For Felipe's operations — agent-run subscription fulfillment for Olympus Adventures, monitored production for Blue Blood — these are design decisions with money attached, not abstractions.

Architecture is also where risk concentrates. A well-designed agent fails visibly, stops within budget, and leaves a trace a human can follow. A poorly designed one fails expansively: it retries expensive calls, invents state after a tool error, or takes an irreversible action a prompt asked it politely not to take. The difference is rarely the model — it is whether state, tools, budgets, and gates were designed as code, or left as hopeful language in a prompt.

## Core principles
1. **An agent is a loop, not a chatbot.** Perceive (gather state) → decide (model call) → act (tool call) → observe (read the result) → repeat until done or stopped.
2. **Tools are the agent's hands; their descriptions are contracts.** A tool with a vague description gets misused. The model only knows what the description and schema tell it.
3. **Prefer workflows for predictable work, agents for open-ended work.** If the steps are known in advance, hard-code the sequence and use model calls inside the steps. Reserve open loops for tasks whose path can't be specified ahead.
4. **Context is a budget.** Everything the agent "knows" mid-task competes for a finite window. Persist state outside the model (files, databases) and load only what's needed — progressive disclosure, not total recall.
5. **Memory is storage plus retrieval policy.** Writing everything down is not memory; being able to find the right note at the right moment is.
6. **Every agent needs a stop condition and a budget.** Max steps, max cost, timeout, and an explicit definition of "done" — otherwise loops run until money or patience runs out.
7. **Approval gates at irreversibility.** Reads can be autonomous; sends, publishes, payments, and deletions wait for a human. This is an architecture decision, made once, enforced by the tool layer — not a per-task judgment call by the model.
8. **Observability is not optional.** Log decisions, tool calls, and costs. An agent you cannot audit is an agent you cannot trust with production work.
9. **Design for partial failure as the normal case.** Tools time out, return partial data, or succeed in a form the next step did not expect. Each step should validate its inputs, handle a defined set of errors explicitly, and either retry with a bounded policy, degrade gracefully, or stop and report — never silently continue on invented state.
10. **Identity and permissions are architecture, not setup details.** Which account the agent acts as, which scopes its tokens carry, and which environments it can touch determine the blast radius of every bug and every injection. Separate read credentials from write credentials where the platform allows it, and keep production access distinct from test access.
11. **Evaluation is part of the architecture.** An agent without a small, repeatable set of test tasks with known-good outcomes cannot be safely changed. Run that set after every prompt, tool, or model change, because agent behavior shifts in ways ordinary unit tests do not capture.

## Step-by-step playbook
1. **Classify the task.** One-shot answer, fixed workflow, or open-ended agent loop? Most "agent" demos are workflows wearing a costume.
   - *Decision point:* If you can write the steps in advance and they do not branch on model judgment, build a workflow. If the branching itself is the work — triage, investigation, open-ended production — an agent loop is justified.
   - *Quality check:* Name the one decision in the task that genuinely requires a model at runtime. If you cannot name it, no agent is needed.
2. **Draw the loop.** Inputs, available tools, the decision the model actually makes at each step, and the exit condition.
   - Draw the failure exits as well as the success exit: max steps reached, budget reached, tool error unrecoverable, human rejection at a gate. A loop diagram with only a happy path is incomplete.
3. **Define the tool contracts.** Name, one-line purpose, typed inputs, what the result looks like, and what errors mean. Write them for a smart stranger.
   - *Parameter guidance:* Keep inputs narrow and typed; prefer enumerated values and explicit IDs over free-text "query" fields wherever the underlying system allows it. Document side effects in the description itself ("this sends an email" must never be discoverable only by running it).
   - *Quality check:* Read each description aloud without the code. Could a careful newcomer predict when *not* to call this tool?
4. **Design the state store.** What persists (files/DB), what is ephemeral (scratch context), and what triggers loading each piece.
   - Decide the source of truth for each state type: task progress, user preferences, and run history rarely belong in the same store. Define how concurrent or resumed runs avoid overwriting each other.
5. **Set the guardrails.** Budgets (steps, tokens, money), allow-listed actions, and the approval-gate list enforced outside the model.
   - *Decision point:* For each tool, classify it once — autonomous, autonomous-with-logging, or gated. Write the classification into configuration, not into the prompt.
6. **Build the smallest version.** One agent, few tools, real task. Resist multi-agent designs until a single agent demonstrably fails at coordination, not before.
   - Use a real task with real data early, on a harmless target. Toy demos hide the integration failures that dominate real runs.
7. **Instrument before scaling.** Trace every run: steps taken, tool errors, cost. Fix the top failure class, not the most interesting one.
   - *Quality check:* Pick one completed trace at random and reconstruct, from the log alone, what the agent did, why, and what it cost. If you cannot, the instrumentation is insufficient.
8. **Add delegation only where it pays.** Subagents earn their keep on parallel, independent, or context-heavy subtasks — and cost coordination overhead everywhere else.
   - Give each subagent a bounded brief, its own budget, and a defined return format. Open-ended delegation ("go research this") without a return contract produces unmergeable results.
9. **Test against the evaluation set.** Run the fixed test tasks after every meaningful change — prompt, tool set, model, or guardrails — and compare outcomes before deploying.
   - Include at least one adversarial case: malformed tool output, contradictory instructions in retrieved content, and a request that should hit an approval gate.
10. **Write the operator's manual.** How a human starts, monitors, pauses, and kills the system, and what an alert means. If Felipe can't stop it from his phone, it isn't finished.
    - Include the recovery procedure, not just the kill switch: how to resume, roll back, or clean up after a stopped run that had already taken partial actions.

## Checklist

- Exit condition written in one sentence
- Failure exits defined (budget, timeout, unrecoverable error, human rejection)
- Budget enforced by code, not by prompt politeness
- Irreversible actions gated outside the model
- Tool descriptions readable by a smart stranger, with side effects stated
- Each tool classified as autonomous, logged, or gated — in configuration
- State source of truth named for each state type
- Full trace of one real run reviewed by a human
- Evaluation set run after the last change to prompts, tools, or model
- Operator can start, pause, kill, and recover the system without reading code
- Known CVEs/advisories checked for every component

## Worked example — auditing Paperclip for Felipe
Felipe sent a reel about Paperclip (paperclipai/paperclip), an open-source system for running "zero-human companies" with org charts of agents. Hermes' architecture audit followed the playbook: the loop and tool model were real (org chart, per-agent and per-project budgets with alerts and auto-pause, approval gates, heartbeats, scheduled routines — all confirmed in the project's own repository documentation). The decisive findings came from steps 5 and 7, not from the feature list: a critical unauthenticated remote-code-execution vulnerability (CVE-2026-41679, CVSS 10.0, fixed in release v2026.416.0) caused by an open-registration default — exactly the class of flaw that appears when approval/identity gates are treated as configuration instead of architecture. Verdict delivered: legitimate architecture, testable only under conditions (latest release, local-only, open signup disabled, network-restricted), and no installation without a written test plan. The framework, not the hype or the fear, produced the recommendation.

The audit is worth studying for its method as much as its verdict. The feature checklist came first and passed — which is why feature checklists alone are dangerous. The decisive step was treating identity as architecture: asking how a new user gets created, and whether the documented gate is enforced by default or merely available. That question — defaults, not capabilities — surfaced the vulnerability class. It generalizes to every evaluation: do not ask "does it have approval gates?" Ask "what happens on a fresh install, with no configuration, if someone reaches it?"

### Variation — applying the same lens to a small internal workflow
The same playbook scales down. Consider a modest internal workflow that prepares a recurring report: gather source data, draft with a model call, and file the result. Classified honestly, it is a workflow, not an agent — the steps are fixed. The architecture work is still real: the gather step gets a read-only credential; the filing step is the only write, and it targets a single designated location; the budget is a step count and a timeout rather than an open loop; the trace is a one-line-per-step log sufficient to reconstruct any run. The variation shows the principle in miniature: most of the value of agent architecture discipline — scoped tools, external state, enforced limits, reviewable traces — applies to workflows too, at a fraction of the complexity. Teams that skip the discipline because "it is only a workflow" rediscover it after the first silent failure.

## Templates & cheat sheet
**Agent design one-pager**
```
TASK CLASS: one-shot / workflow / agent loop
LOOP: perceive → ___ ; decide → ___ ; act via → ___ ; done when → ___
TOOLS: <name — purpose — inputs — failure meaning>
STATE: persists in ___ ; loaded when ___
GUARDRAILS: max steps ___ ; max cost ___ ; approval required for ___
KILL SWITCH: how the human stops it → ___
LOGS: where traces live → ___
```

**Tool classification table — fill in once per system, enforce in configuration**

| Tool type | Default posture | Logging | Example actions |
|---|---|---|---|
| Read / search | Autonomous | Log query and result size | Fetch, list, search, summarize |
| Reversible write | Autonomous with logging | Log before/after state | Draft, tag, file to staging |
| External send | Gated | Log approved content and recipient | Email, message, post |
| Irreversible / financial | Gated, always | Log approval and confirmation | Publish, pay, delete |

**Run review card — five questions for any trace**
```
1. Did it stop at the defined exit, or at a limit?
2. Which tool calls failed, and what did it do next?
3. Did any retrieved content try to redirect the task?
4. What did the run cost, in steps and spend, vs. budget?
5. Would the log alone convince an auditor the result is correct?
```

## Common mistakes
- **Agent-washing a workflow** — paying loop overhead (latency, cost, unpredictability) for a task with known steps.
- **Multi-agent theatre** — dozens of agents debating, where one agent with a checklist and a critic pass would do; coordination cost grows faster than quality.
- **Prompt-level safety** — asking the model nicely not to do dangerous things instead of removing the capability or gating the tool.
- **Infinite context faith** — stuffing the whole history into every call; costs grow, attention dilutes, and old errors get re-read as instructions.
- **No failure semantics** — tools that return ambiguous results, so the agent "recovers" by inventing state.
- **Demo-driven adoption** — installing a system because a 30-second reel looked alive, before checking its security advisories and maintenance state.
- **Happy-path-only design** — specifying what success looks like but never what the agent does on timeout, partial data, or rejection. *Fix:* draw the failure exits in the loop diagram and test at least one of them before production use.
- **Shared credentials across agents** — giving every subagent the same broad token, so one compromised or confused component has the whole system's reach. *Fix:* scope credentials per role and per environment; separate read from write wherever the platform allows.
- **Changing everything at once** — swapping the model, rewriting prompts, and adding tools in a single release, then being unable to attribute the behavior change. *Fix:* change one layer at a time and re-run the evaluation set between changes.

## Going deeper
**Orchestration patterns and when each earns its complexity.** The established patterns from vendor engineering guidance form a ladder: prompt chaining (fixed sequence, each step's output feeding the next), routing (a classifier directs work to specialized handlers), parallelization (independent subtasks run concurrently, then merged), orchestrator–worker (a lead agent decomposes and delegates dynamically), and evaluator–optimizer (one component generates, another critiques, in a bounded loop). Climb only as high as the task demands: each rung adds latency, cost, and failure modes. The diagnostic question is always the same — which specific failure of the simpler pattern justifies the next rung?

**Context engineering as an ongoing discipline.** Beyond the initial design, mature systems manage context actively: summarizing completed phases into compact state records, retrieving long-term notes by relevance rather than recency, and isolating subagent work so its intermediate clutter never enters the main context. Edge case: summarization itself can silently drop a constraint that mattered — keep hard constraints in a persistent, non-summarized block that is re-loaded verbatim each phase.

**Human oversight patterns.** Approval gates are the strongest pattern, but not the only one. Alternatives include post-hoc review queues for low-risk outputs, sampling audits of autonomous actions, and anomaly alerts (cost spikes, unusual tool sequences) that pause the system for inspection. The right pattern depends on reversibility and volume: high-volume reversible work suits sampling; low-volume irreversible work always suits a gate.

**Long-running and resumed agents.** Agents that pause for hours need durable checkpoints and idempotent tools, so a resumed step that already completed does not execute twice. Double-execution on resume is a common production defect; design tool calls that can safely be repeated or that detect their own prior completion.

## Sources
- Anthropic, "Building Effective Agents" — vendor engineering guidance distinguishing workflows from agents (engineering publication).
- Anthropic official documentation — Claude tool use and agent SDK materials (vendor documentation).
- OpenAI official documentation — Agents SDK and function calling guides (vendor documentation).
- Model Context Protocol specification — modelcontextprotocol.io (open standard specification).
- Paperclip project repository documentation — paperclipai/paperclip (primary project source, read directly during the audit).
- NVD entry CVE-2026-41679 — vulnerability record for the Paperclip audit (national vulnerability database).

## Tested vs hypothesis
**Established practice:** the perceive–decide–act loop, typed tool contracts, externalized state, enforced budgets, and human gates on irreversible actions are the documented consensus across vendor engineering guidance and match Hermes' own production architecture (approval before publishing/payments; cron-driven workflows for fixed routines).
**Hypothesis / handle with care:** large-scale multi-agent organizations (100-agent tournaments, zero-human companies) are demonstrated as experiments, not validated as reliable producers — judge-LLM bias and coordination overhead are documented concerns, and no audited case yet shows sustained unsupervised revenue; treat "agents that earn their own keep" as an open research claim, not a business plan.


---

## Adendo de auditoria e padronização — Athena — 2026-11-17

**Manual:** MANUAL_062 — AI Agent Architecture (Hermes)  
**Status:** DOCUMENTADO / AUDITADO — NÃO TESTADO / NÃO CERTIFICADO.  
**Origem:** parecer de auditoria individual registrado nos comentários do arquivo no Google Drive.  
**Escopo:** complemento documental; não instala skills, não altera runtime e não certifica testes.

### Contrato operacional e ajustes necessários

Definir máquina de estados explícita (requested, authorized, running, awaiting_approval, completed, failed, blocked), transições válidas e proprietário de cada ação. Registrar operation_id, tenant_id, actor_id, tool, budget_limit, deadline, attempt e evidências; impor permissões e approval gates no backend, não apenas no prompt. Isolar dados e credenciais por tenant; persistir checkpoints e retomadas após crash. Distinguir desenho proposto de comportamento efetivamente implementado.

**Contrato mínimo de entrada:** `task_id`, `actor_id`, `project_id`, `input_artifacts`, `constraints`, `authorized_tools`, `approval_required`, `budget_limit`, `version`. Validar presença, tipos e permissões no host real; campos não aplicáveis devem ser explicitamente documentados.

**Contrato mínimo de saída:** `status`, `output_artifacts`, `evidence`, `validation`, `cost`, `limitations`, `next_action`. Usar estados `DOCUMENTED`, `BLOCKED`, `FAILED`, `TESTED` e `APPROVED` somente quando sustentados por evidência; jamais confundir planejamento com execução.

### Testes de aceite a executar (não executados)

Duas execuções concorrentes da mesma operação devem produzir no máximo um efeito externo verificável. Negar autorização deve impedir a chamada à ferramenta, inclusive após retry.

Registrar para cada teste: ambiente/host, versão, entrada, resultado esperado, resultado observado, data, artefato/log e responsável. Sem execução verificável, manter o status de **não testado**.

### Pendências para certificação

- Definir schema de entradas e saídas e adaptador específico do host/provedor.
- Revisar fontes, datas, licenças e autorizações relevantes.
- Executar testes em sandbox com evidências reproduzíveis e sem exposição de segredos.
- Obter revisão independente e aprovação antes de uso operacional sensível ou publicação.

**Rastreabilidade:** conteúdo original mantido integralmente; adendo derivado do parecer de 2026-11-17.
