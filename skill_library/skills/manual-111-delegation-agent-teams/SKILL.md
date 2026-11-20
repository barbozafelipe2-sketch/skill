---
name: manual-111-delegation-agent-teams
description: "Manual interno Olympus: Delegation & Agent Teams. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/13W9ywXR1-WqilWHwxWYCgM8hEKw4UB5d/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

# Delegation & Agent Teams

## Why it matters

Felipe operates as Zeus in his Olympus: the final decider, with AI agents (Hermes and the other systems) executing within approved scope. That structure only works if delegation is explicit — what an agent may do alone, what needs approval, what evidence proves the work happened, and who checks whom. His architecture for the Olympus Adventures operation states it in three layers: the platform layer handles payments and delivery deterministically, agents do judgment work (producing the monthly bonus, monitoring orders, answering repeat questions), and Felipe personally approves the irreversible — refunds, price changes, publishing. Hermes is both a delegate and a delegator (spawning subagents for research and drafting), so this manual governs work in both directions: how Hermes accepts scope from Felipe, and how Hermes scopes work downward without losing accountability for the result.

## Core principles

- **Authority is granted per action class, not per agent.** "Trusted agent" is not a permission. Publishing, payments, deletions and external sends are irreversible classes that require Felipe's explicit approval regardless of who proposes them; drafting, analysis and reversible internal work sit inside standing scope.
- **Classify by reversibility first.** Reversible and internal → delegate freely. Reversible but external → delegate with verification. Irreversible → approval gate, every time, whoever asks.
- **Scope is written, bounded and priced.** A good delegation names the task, the limits (budget caps, rate limits, file scope), the deliverable and the stop conditions. Open-ended mandates produce open-ended surprises.
- **Evidence, not testimony.** A delegate's report is a claim; the work product is the evidence. Completion means the artefact exists and was re-checked — a file re-read, a post verified live, a test suite green — not that the agent says it finished.
- **The delegator owns the outcome.** If a subagent errs, Hermes' report to Felipe carries the error as Hermes' own. Delegation moves the work, never the accountability.
- **Audit across, not within.** Work is checked by a different agent than the one that produced it; Felipe's cross-audit rule judges the work product (the patch, the document, the file), not the producer's log of it. An auditor from the same model family as the author is a weaker check and must be labelled as such.
- **Caps make autonomy safe.** Spending limits, daily quotas and confirmation thresholds (e.g. a wallet capped per transfer and per day) let an agent act without supervision inside a fence that makes the worst case acceptable.
- **Context is scoped on a need-to-know basis.** A delegate receives the task, the constraints, and the material the task touches — not the principal's whole history, finances, or relationships. This is not distrust; it is leak control. Every extra fact in a brief is a fact that can surface in the delegate's output, a log, or a tool call where it never belonged.
- **Delegation depth is finite.** Each hand-off loses fidelity: the sub-delegate hears the brief, not the reasoning. Set a maximum depth for your operation (the work in this portfolio runs at most two levels down) and require anything deeper to be re-briefed from the original source, not relayed.
- **Silence is not a status.** A delegate that has gone quiet is not "working fine" — it is unobserved. Briefs include expected check-in points or a completion signal, and the delegator treats a missed signal as a finding to investigate, not a delay to tolerate silently.

## Step-by-step playbook

1. **Classify the task.** Reversible/internal, reversible/external, or irreversible. The class decides the approval route before any work starts.
2. **Write the delegation brief.** Task, context the delegate needs (and only that — delegates do not inherit the whole conversation), scope limits, caps, deliverable format, stop conditions, and what evidence of completion looks like.
3. **Set the verification method in advance.** Re-read the output, run the tests, open the published post, reconcile against the source system. If no verification method exists, the task is not ready to delegate.
4. **Let the delegate work; do not hover.** Intervene on stop conditions and blockers, not on style. Mid-task steering is reserved for errors that would propagate.
5. **Verify on delivery.** Check the work product against the brief yourself or via a cross-audit; only verified results are reported upward, with failures and gaps stated plainly.
6. **Close the loop.** Record the outcome where the team keeps its memory (status docs, history log), including what failed — the record is what makes the next delegation better scoped.
7. **Review the fences periodically.** Caps and scopes that were right for a test are wrong for production in both directions; adjust them as trust is earned by verified deliveries.
8. **Debrief failures into the brief template, not into blame.** Every verified failure answers one question: what would the brief have needed to say — a limit, a stop condition, a context item, a verification method — for this failure to be impossible or caught earlier? Add that line to the template. Delegates change; the template accumulates the lessons.
9. **Run one item first in any batch delegation.** When delegating many similar units (a hundred manuals, a season of posts), the first unit goes end to end — brief, execution, verification — before the rest are released. A flawed brief caught on unit one is a cheap edit; the same flaw discovered at unit sixty is a recall.

## Checklist

- Task classified by reversibility before delegating
- Brief written: task, context, limits, caps, deliverable, stop conditions
- Irreversible steps routed to Felipe's approval, no exceptions
- Verification method defined before work starts
- Delegate's output checked against evidence, not taken on report
- Failures and gaps reported upward plainly, owned by the delegator
- Outcome recorded in the team's shared memory
- Caps and scopes reviewed after each completed round
- Brief contains only need-to-know context; no unrelated personal or financial detail
- Delegation depth within the operation's maximum; deeper work re-briefed from source
- Check-in/completion signals defined; a missed signal treated as a finding
- Batch delegations piloted on one unit before the rest are released
- Verified failures converted into new brief-template lines

## Worked example

The Olympus runs this pattern daily. In the cross-audit system Felipe instituted, every event in the shared history log is audited by a different AI than its author, and the audit judges the work itself — the commit, the patch, the re-read document — not the author's narrative. The author gets a right of reply (agree, deny, defend), and a dispute unresolved after two cycles escalates to Felipe: a complete delegation circuit of execution, independent check, and a human court of last resort. Hermes' own subdelegations follow the same shape at smaller scale: tonight's Skills Library manuals were drafted by parallel writer agents under written briefs (template, sources rule, word target), each required to run its own audit pass — and Hermes then verified the files on disk and their word counts before reporting anything to Felipe. The three-layer OA operation is the production version of the design: Stripe and the POD provider move money and books without any agent touching credentials, agents prepare bonus content and watch for failed orders, and refunds or price changes wait for one specific human's yes.

**Variation — the fence that held: Atlas-01.** The Automaton test agent shows caps doing their job under real conditions. The agent was set up with hard limits — a maximum per transfer, a daily transfer cap, an inference budget, and human confirmation above a set amount — and then its provisioning failed on the provider's side: the API key could not be issued, so the agent could not act at all. Because the delegation had been scoped before any funding, the correct state was simply maintained: agent off, zero balance, nothing to unwind, and the blocker reported as a blocker rather than worked around by loosening the fence. The lesson the brief template now carries: funding and authority arrive only after provisioning is verified, never in advance on the assumption it will work — a delegate that cannot yet act is a plan, and plans don't need wallets.

## Templates & cheat sheet

**Delegation brief**
- Task:
- Context provided (links/files only):
- In scope / Out of scope:
- Caps (money, volume, rate):
- Deliverable and format:
- Stop conditions:
- Evidence of completion:
- Approver (if any step is irreversible):

**Authority matrix (project default)**
- Internal + reversible → agent decides
- External + reversible → agent acts, verifies, reports
- External + irreversible (publish, pay, delete, send) → Felipe approves first
- Credentials or money movement → platform layer only, never an agent's hands

**Cross-audit verdict format**
- Claim checked:
- Evidence examined (the work product itself):
- Verdict: confirmed / defect found / unverifiable
- Author reply: agrees / denies / defends
- Escalation: closed, or to Felipe after two cycles

**Delegate report (the only acceptable shape)**
- Done (verified): what exists now, with the evidence pointer (file, link, test result)
- Done (unverified): what the delegate produced that has not yet been re-checked — labelled as such
- Blocked: what could not be done, the exact blocker, and what would unblock it
- Not done: anything in the brief that was skipped, and why
- Deviations: any point where reality differed from the brief's assumptions

**Fence review (per completed round)**
- Caps hit? (a cap reached is data: either the work grew or the fence is wrong)
- Stop conditions triggered? By what?
- Verification failures found: in the work, or in the brief?
- Scope change proposed for next round:

## Common mistakes

- Delegating an irreversible action inside a broad mandate ("handle the launch") and discovering the boundary only after it was crossed.
- Accepting "done" as evidence; reporting a delegate's claim upward as a verified fact.
- Auditing the log instead of the work — a fluent report about a broken artefact passes every narrative check.
- Treating a same-family auditor as independent; two instances of one model share blind spots.
- Briefs that dump the entire context on the delegate, burying the actual task and leaking information the delegate never needed.
- Removing caps after early successes, just before the first expensive failure.
- Dumping the whole conversation into the brief, leaking facts the delegate never needed into outputs and logs. Fix: brief with the task, the limits, and only the material the task touches
- Treating a quiet delegate as a healthy one, discovering a stall days later. Fix: check-in points and completion signals in every brief; a missed signal is investigated the same day
- Releasing a whole batch on an untested brief. Fix: one unit end to end first (playbook step 9), then the batch — the brief is the product being tested

## Going deeper

**Task-relevant maturity calibrates supervision, per task — not per agent.** Grove's framing applies cleanly to agent teams: a delegate may need no supervision on file drafting (proven over many verified deliveries) and tight supervision on anything touching a new platform or a new kind of claim. Track maturity per task class in the fence review, and let supervision follow the class. The failure mode to avoid is a global trust level: it over-supervises the proven work (wasting the approver's bandwidth) and under-supervises the novel work (where the errors actually live).

**The approver's bandwidth is the real scaling limit.** Every approval gate routes to one human. A delegation architecture that adds agents faster than it adds judgment multiplies the queue at Felipe's desk, not the output. Design against the queue: batch approvals into scheduled reviews where the work allows it, pre-approve classes of reversible action with tight caps, and reserve interrupt-driven approval for the genuinely irreversible. If the queue grows anyway, the correct move is narrowing delegated scope — not faster approving.

**Edge case — conflicting instructions between principals.** Delegates in this portfolio receive standing rules (shared protocols, canon documents) and task briefs; when they conflict, the brief does not silently win. The standing rule for the Olympus is that conflicts surface to the delegator with both texts cited, and work proceeds on the non-conflicting remainder. An agent that resolves authority conflicts by preference — its own or the most recent message's — is a governance failure waiting for a consequential task.

**Escalation is a designed path, not an admission of failure.** In a healthy delegation system, the interesting question is not whether executors escalate but how fast and with what attached. The brief template therefore includes the escalation format: what was attempted, what the evidence shows, what decision is needed, and what the executor recommends. An escalation that arrives in that shape costs the owner minutes; one that arrives as a raw problem costs an investigation. Owners reinforce the behaviour they want by treating a well-formed escalation as good work — the moment an executor is punished for surfacing a problem early, the system starts receiving its problems late, dressed as surprises, at the point where they are most expensive.

**Delegation debt is real and accrues interest.** Every task the owner keeps "just this once" — because briefing it would take longer than doing it — is a loan against future capacity, and the interest is paid in the owner's calendar. The periodic delegation audit reads the owner's own week the way the SOP review reads procedures: which recurring tasks ran without a brief, which approvals waited on the owner that a written threshold would have released, which checks the owner performed that an evidence standard would have made unnecessary. The audit's output is next month's briefs, written while the cost of not having them is still fresh.

## Sources

- *Building Effective Agents* — Anthropic official engineering publication (workflow vs agent patterns, guardrails, human oversight of agentic systems).
- *High Output Management* — Andy Grove (task-relevant maturity: how much direction and monitoring a delegate needs depends on their demonstrated readiness for that task).
- *Turn the Ship Around!* — L. David Marquet (intent-based leadership: pushing decision authority down while keeping accountability and verification explicit).
- *The E-Myth Revisited* — Michael Gerber (roles and systems that let work be delegated without quality depending on one person).

## Tested vs hypothesis

- **Tested (project practice):** the approval classes, the verify-before-reporting rule, and the cross-audit-with-reply mechanism are Felipe's operating rules, in daily use in the Olympus; capped autonomy was applied concretely in the Atlas-01 agent test (per-transfer and daily caps, confirmation above a set amount, agent left off and unfunded when its provisioning failed — the fence held). Hermes' parallel drafting delegations tonight completed under brief + audit + verification.
- **Hypothesis:** that cross-audits measurably reduce error rates rather than just catching salient ones, and that the two-cycle escalation threshold is the right balance. Both are plausible and instrumented (the audit trail exists) but not yet measured over enough cases to claim as results.


---

## Adendo de auditoria e padronização — Athena — 2026-11-17

**Manual:** MANUAL_111  
**Status:** DOCUMENTADO / AUDITADO — NÃO TESTADO / NÃO CERTIFICADO.  
**Origem:** parecer de auditoria registrado em comentário do arquivo original no Google Drive.  
**Escopo:** adendo documental, sem substituir o manual, executar ferramentas, instalar skill ou afirmar validação em produção.

### Ajustes específicos recomendados

Formalizar contrato de delegação com objetivo, escopo, permissões, orçamento, responsável, evidência, prazo e aceitação; revisão cruzada não comprova execução ou sincronização automática.

### Teste de aceite a executar

Agente sem permissão de publicação entrega somente rascunho; ausência de evidência gera NOT VERIFIED.

**Critério de evidência:** registrar entradas, saídas, resultado observado, logs, data, responsável e artefato verificável; ausência de evidência implica **NOT VERIFIED**, não aprovação.

### Pendências para certificação operacional

- Especificar schemas de entrada e saída, validação, erros, limites, permissões e critérios de aceite.
- Revalidar fontes oficiais com datas e distinguir regras atuais de hipóteses e decisões anteriores.
- Verificar consentimento, privacidade, licenças, políticas aplicáveis e segregação de públicos.
- Executar testes em sandbox, documentar evidências e obter revisão independente.
- Exigir autorização explícita antes de publicação, contratação, despesas ou ações irreversíveis.
- Preservar histórico, original e aprovação do proprietário; resultados históricos citados no manual exigem evidência própria antes de serem tratados como certificados.
