---
name: retro
description: "Conduct a retrospective on a coding session."
disable-model-invocation: true
---

# Retro — Retrospective on a coding session

- **ID:** SKILL-HERMES-retro
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Conduct a retrospective on a coding session, suggesting improvements to the coding agent's environment to improve future runs.

## Quando usar
Quando o usuário pede uma retrospective de uma sessão de codificação (a especificada por ele ou, por padrão, a sessão atual).

## Quando NÃO usar
- Quando o usuário não pediu uma retrospective — a skill é `disable-model-invocation: true`, invocada pelo usuário.
- Para auditar código ou PRs em si: o foco aqui é o ambiente do agente (navegação, checks, standards, acesso a informação), não a revisão do diff.

## Entradas
- A sessão a analisar (logs da sessão nesta máquina; por padrão, a sessão atual).
- Os arquivos de steering e standards do repo (`CLAUDE.md`/`AGENTS.md`, `CODING_STANDARDS.md`, docs e skills), e o comando de check do próprio repo (`package.json`/build-tool, CI workflow).

## Saídas
Candidates for improvement apresentados ao usuário, in order of severity, nas categorias de Navigation, Automated checks, Coding standards, Global AGENTS.md, Tool economy, No-ops e Information access.

## Procedimento
Ver Steps abaixo.

The user has asked for a **retrospective**. You are suggesting improvements to the coding agent's **environment** to improve future runs.

## Steps

1. Call the Skill tool with `writing-for-agents` for the writing style guide.

2. Read the primary sources for the session the user specifies. This may mean searching through session logs on this machine. If the user doesn't specify a session, default to the current one.

3. Look for candidates for improvement in these categories.

- **Navigation**: how easy was it for the agent to find the right files? Are there hidden dependencies between files? Would a **navigation pointer** make it easier? _Use when_ the session took a long time to find a piece of information.
- **Automated checks**: are there automated checks that could catch errors the agent made? Linting, typing, tests, filesystem linters? Read the repo's own check command first (its `package.json`/build-tool `lint`/`check` scripts, its CI workflow), so a check that already exists but sits unwired or silently broken is the finding, not a reinvention. A repo with no **guardrail** (no pre-commit hook and no CI job running its lint/typecheck/test command) is itself a finding: an un-linted repo is a standing missed opportunity, not a neutral default. _Use when_ the agent made a mistake an automated check could have caught, or the repo has no guardrail at all.
- **Coding standards**: should the **reviewer agent** be given a new rule to enforce? Should an existing rule be removed or clarified? Classify the violation first: a **mechanical** one (a fixed syntactic pattern, a banned API, an import shape, a file-location rule) gets a deterministic check, full stop: a custom rule in the repo's own linter, a new pre-commit hook, or a new CI job, whichever the repo's language and existing guardrail make cheapest. Default to building the check over writing the rule. Reserve `CODING_STANDARDS.md` for genuine **judgement calls** (cross-file consistency, "matches the surrounding style," anything no guardrail could ever substitute for). _Use when_ the reviewer agent failed to catch a mistake.
- **Global AGENTS.md**: are there any steering instructions that should be moved to coding standards (or automated checks) instead? _Use when_ the AGENTS.md file is particularly large - in the repo OR the user's global scope.
- **Tool economy**: did the agent make expensive tool calls that could be streamlined? Is there any custom tooling (CLI's, MCP's) that is particularly token-inefficient? _Use when_ the agent made an expensive tool call.
- **No-ops**: look for instructions in steering files that don't modify the agent's behavior. _Use when_ the steering files are large and unwieldy.
- **Information access**: look for opportunities to increase the agent's access to information. Teeing dev server logs, readonly access to third-party services. _Use when_ a crucial piece of information was not available to the agent.

4. Present these candidates to the user, in order of severity.

## Reference

### Implementation vs Review

Remember that all work goes through two stages: implementation and review. The implementation agent has the most **context pressure**. They are responsible for exploration, writing code, and debugging failures.

The review agent has the least context pressure - it receives a diff, so no exploration needed. It often does not need to write code or debug.

This means that the review agent should be responsible for imposing coding standards, not the implementation agent.

### Files

You have access to several files in the repo:

- `CLAUDE.md`/`AGENTS.md`: these files are pushed to the context window of any agent working in this repo. They should be used incredibly sparingly, usually only for **navigation pointers** to other files.
- `CODING_STANDARDS.md`: this file is read during review, not implementation. Add **navigation pointers** to docs folders if the standards file gets more than 1,000 lines long.
- Docs: use docs as references files, pointed to by other files. Look for existing docs before writing new ones.
- Skills: use skills for docs (since their description goes into the agent's context window), or for user-invoked commands. Follow the advice in the `writing-for-agents` skill.

## Limites e riscos
- `CLAUDE.md`/`AGENTS.md` devem ser usados com extrema parcimônia, geralmente só como navigation pointers; `CODING_STANDARDS.md` é lido na review, não na implementation.
- Violações mecânicas pedem um check determinístico (linter customizado, pre-commit hook ou CI job), não uma regra escrita; `CODING_STANDARDS.md` fica reservado a judgement calls.
- Referência interna pendente: o Step 1 chama a skill `writing-for-agents`, que não foi localizada neste repositório (verificado no espelho/catálogo em 2026-11-29) — tratar como referência quebrada até ela existir.

## Critérios de aceite
Candidates apresentados ao usuário em ordem de severidade, fundamentados nas fontes primárias da sessão analisada e, para automated checks, no comando de check real do repo lido antes de propor qualquer check novo.

## Evidências e testes
Nenhum teste executado registrado nesta skill — status DOCUMENTED. A evidência são os candidates fundamentados nos logs da sessão e nos arquivos do repo citados.
