---
name: implement-spec
description: "Implement the result of /to-spec and /to-tickets in code."
disable-model-invocation: true
---

You have been provided a spec. This spec should have tickets associated with it, describing how to implement the spec.

The issue tracker should have been provided to you. If not, use the Olympus project context (repo + Intercom) as the tracker of record and say so.

The goal is the entire spec implemented on a single **integration branch**, with every ticket resolved the way the issue tracker closes work.

The tickets are not a list of steps. They are a **task graph** with blocking relationships between them. This means there is always a **frontier** of tickets which are ready to be grabbed.

Start every subagent with a fresh context window.

Communication to and from subagents should be sparse. Communicate primarily through **context pointers**: to the spec, tickets, research notes, and previous commits. Don't duplicate information already available via pointers.

**Implementer subagents** should be run in the background where possible for maximum concurrency.

## Steps

1. Read the spec and tickets to understand the task graph.

2. (optional) Use an **exploration subagent** to conduct any exploration required by the tickets - relevant codebase files or external documentation. Ensure the exploration subagent can save files - it should save its markdown notes in a directory outside the repo, accessible by all future subagents. This lets **implementer subagents** focus on implementation rather than exploration.

3. Create the integration branch. If the issue tracker closes work through PRs, or the user asks for one, open a draft PR after the first merge in step 5 (a branch with no commits ahead of main can't open one), marked as closing the spec and tickets.

4. Use a fresh **implementer subagent** for each ticket, each in its own worktree on its own branch. Each implementer subagent:
   - confirms its worktree is based on the integration branch before starting, and resets onto it if not;
   - calls the Skill tool with `tdd` to build the ticket;
   - merges the integration branch tip into its own branch before reporting done

5. Once an **implementer subagent** completes, merge its work to the integration branch with a **merger subagent**.

6. If this changes the **frontier** of available tickets, kick off more **implementer subagents** to work on the new tickets. This allows for maximum concurrency.

7. Once all tickets are complete, call the Skill tool with `code-review` on the integration branch. Fix all issues raised by the code review in a single fresh **implementer subagent**.

8. If a draft PR exists, mark it ready for review. Otherwise, resolve each ticket the way the issue tracker closes work, and report the integration branch.

9. Clean up all **implementer subagent** worktrees.

---

## SKILL MODE — camada Olympus (expansão 2026-11-20, auditoria de skills)

**Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada). Segunda metade do fluxo de `to-spec`: spec aprovada entra, implementação verificada sai.

### Entradas
- A spec publicada (saída de `to-spec`) e seus tickets como grafo de tarefas com bloqueios.
- O repo alvo em branch limpa; convenções de teste do projeto (skill `tdd` + `test-value`).

### Saídas
- A branch de integração com todos os tickets implementados e o code-review final aplicado.
- Relatório por ticket no padrão de evidência do Olympus: solicitado / preparado / executado / verificado / pendente — commit e teste citados, nunca só o relato do subagente.

### Gates de evidência (obrigatórios)
1. Nenhum ticket fecha por relato: fecha por diff + teste passando, conferidos por quem orquestra.
2. Merge para a branch de integração só após o implementador confirmar base correta na branch de integração.
3. O code-review final roda sobre a branch inteira, não por ticket — regressão entre tickets é o defeito que este gate existe para pegar.
4. Push/publicação fora do repo local segue a regra do projeto (no Olympus: GitHub é a fonte da verdade; nada de push sem a autorização do fluxo vigente).

### Limites
- Um subagente por ticket, contexto fresco, comunicação por ponteiros (spec, tickets, notas) — não por transcrição de conversa.
- Ticket ambíguo volta para a spec (ou para `grilling`), não se resolve chutando na implementação.

### Critérios
- Fronteira do grafo respeitada: nenhum ticket começa com dependência aberta.
- Worktrees limpas ao final; nada órfão.

### Testes (critério de pronto)
- Positivo: suíte do projeto verde na branch de integração + relatório de evidências completo.
- Negativo: ticket marcado pronto sem teste executado → reabrir.
