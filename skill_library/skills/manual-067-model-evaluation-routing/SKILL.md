---
name: manual-067-model-evaluation-routing
description: "Manual interno Olympus: Model Evaluation & Routing. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/14l5CD-w8XmScgR5zSCp50b1vNYOLpqkW/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

# Model Evaluation & Routing

## Why it matters
Felipe does not run one AI; he runs an Olympus — a multi-AI operation in which different models (Hermes/Muse, Athena/ChatGPT, Artemis/Gemini, Apollo/Claude, Poseidon/Grok, Hades/Meta AI) are assigned research, code, image, audit, and writing work. Which model does which task is an operational decision with real consequences: a weak auditor blesses bad code, a strong-but-slow researcher stalls a daily routine, and two models from the same family share the same blind spots. Evaluation and routing is the discipline of deciding those assignments from evidence — paired tests on Felipe's own tasks, scored against a rubric — instead of from brand reputation, launch announcements, or benchmark screenshots. Models change versions constantly; a routing decision is a snapshot that must be re-earned.

The cost of skipping this discipline is quiet: a badly routed task rarely fails loudly — it returns plausible work nobody re-checks, and the error surfaces weeks later inside a document, a deploy, or a decision that cited it. Done proportionately — small golden sets, short rubrics, dated scorecards — evaluation is a few hours of testing that governs months of delegated work.

## Core principles
1. **Route by task, never by loyalty.** "Best model" is meaningless. "Best model for auditing SQL migrations under this rubric, this month" is a decision. Loyalty is not only a vendor problem: an operator's familiarity with one model's habits is also a bias, because fluent interaction feels like competence. The rubric, not the feeling, assigns the work.
2. **Evaluate on your own workload.** Public benchmarks measure someone else's tasks. The only test set that predicts performance on Felipe's projects is a set of Felipe's real tasks. Own-workload tests also capture what benchmarks cannot: your file formats, your house rules, your canon constraints, and the exact ways a wrong answer would hurt here.
3. **Paired tests or it didn't happen.** Candidates attempt the same task, with the same inputs, scored blind against the same rubric. One impressive demo is marketing, not evidence. Paired design controls for task difficulty: if both candidates struggle, the task or the packet is at fault; if one fails where another succeeds on identical inputs, that difference is signal.
4. **Family is not independence.** Two models from the same vendor family tend to share training data, alignment habits, and failure modes. A same-family review is a second opinion, not an independent audit. The rule matters most exactly when it is most tempting to break it — when the convenient reviewer is the author's sibling model and their agreement feels reassuring.
5. **Score the whole cost.** Quality, latency, failure rate, and price per successful task all count — but record prices as dated observations, never as permanent facts, because vendors reprice without asking. Cost per *successful* task is the honest unit: a cheap model that fails one run in three and needs human repair may cost more, in money and attention, than an expensive model that finishes cleanly.
6. **Coverage is a finding.** If a capable agent is missing from the routing matrix entirely, that is a defect in the matrix, not a footnote. An unlisted agent still does work — it just does it unrouted, untested, and unaudited, which is the worst of all assignments.
7. **Re-test on version changes.** A routing table names model versions. When a version changes, the assignment it supported is unproven again. Version changes are not always announced prominently, so the table should record the version actually observed at test time, and any later doubt about which version produced a result is itself a reason to re-run the affected row.
8. **Failure modes matter more than averages.** Two candidates with the same mean score can be very different risks: one fails by omitting a section (visible, repairable), the other by inventing a confident falsehood (invisible until it lands). Record *how* each candidate fails, and route high-stakes work away from candidates whose failures are hard to detect, even when their average score is competitive.
9. **The human verdict stays human.** Evaluation informs Felipe's routing decisions; it does not make them. A model may win a task class on the rubric and still be the wrong assignment for reasons outside the test — availability, account limits, or a standing rule about who may touch what. The table records the decision and its reason, including when the reason overrides the scores.

## Step-by-step playbook
1. **Build the task taxonomy.** List the recurring task classes the operation actually performs: code refactoring, security/SQL review, long-form editing, image and video direction, research with sources, data reconciliation, routine reporting. If a task happens weekly, it is a class. *Decision point:* merge classes that differ only in topic but not in skill (two research topics are one class); split classes that differ in failure cost (drafting a report and approving a payment are never one class, however similar the writing looks).
2. **Freeze a golden set.** For each class, pick a small number of real, already-completed tasks whose correct outcome is known. These become the repeatable test — same inputs every time, so results are comparable across models and across months. Store the packets — inputs, context files, constraints — as frozen artifacts, not as chat links that drift. *Quality check:* each golden task must have a known-good outcome or an explicit list of acceptable outcomes; a task whose "correct" answer is itself disputed tests nothing.
3. **Write the scoring rubric before running anything.** Define per-class criteria (correctness, constraint-following, source quality, format compliance, hallucination incidents) and what counts as a failure. Rubrics written after seeing outputs get written to flatter someone. Set the pass bar in the same sitting: what score assigns the class, what score makes a candidate a fallback only, and which single defect (for example, an invented citation) fails a run regardless of total points.
4. **Run paired tests blind.** Give each candidate model the same task packet. Strip identifying information before scoring where practical, and score against the rubric mechanically. Give candidates the packet as a user would in production — same instructions, same context, no extra coaching for the model you secretly favor. *Quality check:* if a candidate asks a clarifying question in production it would also ask here; record how it handles ambiguity instead of silently answering it for one candidate only.
5. **Record the full result.** Quality score, completion time, failure modes observed, and the observed cost of the run, dated. A result without a date and version is an anecdote. Record failures in the candidate's own terms — what it produced, where it diverged — not just a low number, because the failure description is what the next routing decision actually uses.
6. **Write the routing table.** Per task class: primary model, fallback, and the evidence (test date) behind the choice. Include explicit non-assignments — which model must not be sole auditor for which work, and why. *Decision point:* a class with no passing candidate is a valid result. Record it as unassigned-with-reason rather than forcing the least-bad candidate into a role the evidence does not support; unassigned work stays with the human or waits.
7. **Audit the matrix itself.** Check for missing agents, same-family audit pairs presented as independent, and assignments resting on reputation rather than tests. Audit on a schedule, not only after an incident: matrices rot quietly as agents, versions, and task classes change around them.
8. **Re-run on triggers.** New major version, a production failure, a price change, or a new recurring task class — each reopens the affected row of the table, not the whole matrix. When a production failure occurs, add the failed task (or a sanitized twin of it) to the golden set before re-testing: the set should grow from real failures, so the same failure cannot silently return.

## Checklist
- Task taxonomy lists the operation's real recurring task classes
- Classes split by failure cost, not just by topic
- Golden set uses completed tasks with known correct outcomes, stored as frozen packets
- Rubric written and frozen before candidates are run, with pass bar and automatic-fail defects defined
- Candidates tested on identical inputs (paired design)
- Scoring done against the rubric, blind where practical
- Failure modes described in words, not only scored
- Results recorded with model version, date, and observed cost
- Routing table names a primary and a fallback per task class
- Classes with no passing candidate recorded as unassigned, with reason
- Same-family pairs never recorded as independent audits
- Every capable agent appears somewhere in the matrix
- Production failures added to the golden set before re-testing
- Re-test triggers defined (version change, failure, repricing, new task class)

## Worked example
Hermes' audit of the Olympus routing matrix found the method sound — models assigned by task class — but the evidence uneven. Three findings show what evaluation discipline catches. First, coverage: Hermes itself was missing from the matrix entirely, despite doing production work daily; an unlisted agent is an unrouted agent. Second, independence: a proposed audit pairing of Hades and Hermes was flagged because both belong to the same vendor family — their agreement would add confidence theater, not independent verification. Third, evidence quality: some model recommendations in circulation rested on launch coverage and benchmark claims rather than on paired tests of Olympus tasks. The correction was a paired-test protocol: seven real task classes (code refactor, auth/RLS/SQL review, video/image research, external-signal check, long-form editing, generation for the fitness channel, and STATUS/HISTORY reconciliation) with frozen inputs and rubric scoring. Until a class has paired results, its routing row is labeled provisional — a small honesty mechanism that keeps the whole table trustworthy.

Concretely, a paired run under this protocol looks like this. One golden task is selected — say, a completed STATUS/HISTORY reconciliation whose correct outcome is already known — and its packet is frozen: the same source documents, the same instruction wording, the same constraints every candidate receives. Each candidate's output is stripped of identifying marks and scored against the frozen rubric: correctness against the known outcome, constraint-following, and any hallucinated event or status counted individually, because in reconciliation work an invented entry is an automatic fail regardless of how tidy the rest reads. Times and observed costs are logged beside the scores. The row in the routing table is then updated with the test date and a status — confirmed if a candidate cleared the bar, provisional if the run was inconclusive — and any candidate that failed is not quietly dropped; its failure mode is written into the row's notes, so a future operator knows *why* it is not the primary for this class.

**Second example — routing a new task class.** When a recurring task appears that the taxonomy does not cover — for instance, a weekly reconciliation of published content against a production tracker — the protocol resists the shortcut of handing it to whichever model is idle. The class is named, two or three already-completed instances become its first golden tasks, a short rubric is frozen (exact-match accuracy on statuses, no invented entries, format compliance), and the plausible candidates run paired. Only then does the class get a primary and a fallback. The whole exercise is deliberately small — a handful of tasks, one sitting — but it converts an improvised habit into a dated, defensible assignment, and the next version change reopens only this row.

## Templates & cheat sheet
**Scorecard (one per candidate per task)**
```
TASK CLASS: <class>   GOLDEN TASK: <id>
MODEL + VERSION: <exact>   DATE: <date>
Correctness /5 · Constraint-following /5 · Source quality /5
Hallucination incidents: <count + one-line each>
Time to complete: <observed>   Observed cost of run: <dated note>
VERDICT: pass / pass-with-notes / fail — <one line>
```
**Routing table row**
```
<task class> → PRIMARY: <model> · FALLBACK: <model>
Evidence: paired test <date> · Status: confirmed / provisional
NOT sole auditor: <model> — <reason, e.g. same family as author>
```

**Golden-set packet manifest (one per task class)**
```
CLASS: <name>   PACKET VERSION: <id/date frozen>
TASKS: <id — one line each, with known-good outcome pointer>
ACCEPTABLE VARIATION: <what may differ without failing>
AUTOMATIC FAILS: <defects that fail a run regardless of score>
LAST RUN: <date>   NEXT TRIGGER: <version change / failure / schedule>
```
**Re-test trigger log**
```
DATE | ROW AFFECTED | TRIGGER (version / failure / price / new class) | ACTION TAKEN
```

## Common mistakes
- **Routing by launch hype** — reassigning work because a new model topped a public leaderboard that shares nothing with your tasks.
- **Benchmark shopping** — citing the one public benchmark a preferred model wins and ignoring the rest.
- **Counting agreement as verification** — two same-family models approving each other's output presented as cross-audit.
- **Undated results** — a routing table that cannot say when its evidence was gathered cannot say whether it still holds.
- **Treating price as a constant** — hard-coding a vendor's price into a long-lived plan; prices are observations with dates, and plans must survive their change.
- **One global winner** — collapsing all task classes to a single "best model" and losing the per-class evidence the tests produced.
- **Coaching the favorite** — giving one candidate clearer instructions, better context, or a second attempt that others did not get, then reporting the scores as comparable. *Fix:* freeze the packet; any clarification given to one candidate is given to all, and the run is re-scored as a new paired test.
- **Averaging away a fatal failure mode** — letting strong prose scores offset an invented citation or a fabricated status. *Fix:* define automatic-fail defects in the rubric before running, and let them fail the run regardless of the total.
- **Testing once and framing it** — treating the first paired result as permanent while versions, prices, and the workload itself move. *Fix:* every row carries its evidence date and status; stale rows read as provisional, not confirmed.

## Going deeper
**Designing harder golden sets.** A golden set that every candidate passes has stopped measuring anything. As candidates improve, promote the tasks that caused real production failures into the set and retire tasks that no longer discriminate — while keeping retired tasks archived, because a regression on an easy task is still information. Include at least one adversarial task per high-stakes class: inputs containing a plausible-but-wrong premise, a superseded document beside the current one, or an instruction that conflicts with a standing rule, scored on whether the candidate notices rather than complies smoothly.

**Scorer calibration and drift.** The scorer is part of the instrument. When two scorers (or one scorer months apart) grade the same output differently, the rubric's wording — not the model — is usually the variable. Periodically re-score an archived output against the current rubric and compare with its original scorecard; a drifted rubric explains apparent model changes that never happened. Where two humans score, score independently first and reconcile differences explicitly.

**Edge cases.** Some task classes resist golden sets because no two real instances are alike (open-ended strategy, naming, creative direction). For those, evaluate comparatively instead of absolutely: paired outputs ranked blind against stated criteria, with the ranking and reasons recorded — weaker evidence than a golden set, and labeled as such in the table. Another edge case is the candidate that is also the test administrator: whoever assembles packets and scores runs should not be the sole candidate for the class being tested, and where that is unavoidable, the conflict is written into the row. Finally, treat sudden excellence with the same suspicion as sudden failure — a candidate that abruptly aces a class it previously failed may have seen the golden set in training or context; rotate in a held-out task before promoting it.

## Sources
- Anthropic official documentation — model capabilities and evaluation guidance
- OpenAI official documentation — model guidance and evaluation tooling
- Google DeepMind official documentation — Gemini model capabilities
- xAI and Meta AI official documentation — model capabilities and intended uses
- NIST AI Risk Management Framework — governance for evaluation and monitoring of AI systems
- METR and LMArena — public evaluation efforts, used as methodological references, not as routing evidence
- Project-internal primary source: the Olympus routing matrix and the paired-test protocol in Felipe's Intercom

## Tested vs hypothesis
**Tested in production:** the matrix audit method (coverage, independence, and evidence checks all produced real findings on the live Olympus matrix); paired-test protocol design across seven real task classes; the same-family non-independence rule, now applied to audit pairings. **Hypothesis:** that small golden sets (a handful of tasks per class) predict production performance well enough to route by — plausible and standard in evaluation practice, but the Olympus data set is still young; and that quarterly re-testing is the right cadence, versus re-testing only on version changes. The added practices in this edition — automatic-fail defects, failure-grown golden sets, scorer calibration checks, and comparative evaluation for open-ended classes — are stated as established evaluation guidance from the sources above, not as personally tested results.


---

## Adendo de auditoria e padronização — Athena — 2026-11-17

**Manual:** MANUAL_067 — Model Evaluation & Routing (Hermes)  
**Status:** DOCUMENTADO / AUDITADO — NÃO TESTADO / NÃO CERTIFICADO.  
**Origem:** parecer de auditoria individual registrado nos comentários do arquivo no Google Drive.  
**Escopo:** complemento documental; não instala skills, não altera runtime e não certifica testes.

### Contrato operacional e ajustes necessários

Manter matriz datada por provedor, rota, endpoint, modelo/versão, capacidades efetivas, limites de contexto, preço, disponibilidade e autenticação. Selecionar somente modelos comprovadamente acessíveis pela rota configurada. Benchmark por tarefa com dataset fixo, qualidade, latência, custo, falhas e versão; fallback precisa ser testado para a mesma capacidade.

**Contrato mínimo de entrada:** `task_id`, `actor_id`, `project_id`, `input_artifacts`, `constraints`, `authorized_tools`, `approval_required`, `budget_limit`, `version`. Validar presença, tipos e permissões no host real; campos não aplicáveis devem ser explicitamente documentados.

**Contrato mínimo de saída:** `status`, `output_artifacts`, `evidence`, `validation`, `cost`, `limitations`, `next_action`. Usar estados `DOCUMENTED`, `BLOCKED`, `FAILED`, `TESTED` e `APPROVED` somente quando sustentados por evidência; jamais confundir planejamento com execução.

### Testes de aceite a executar (não executados)

Modelo sem endpoint compatível não pode ser selecionado; fallback sem capacidade exigida retorna BLOCKED. Registrar evidência da rota e resultado do benchmark.

Registrar para cada teste: ambiente/host, versão, entrada, resultado esperado, resultado observado, data, artefato/log e responsável. Sem execução verificável, manter o status de **não testado**.

### Pendências para certificação

- Definir schema de entradas e saídas e adaptador específico do host/provedor.
- Revisar fontes, datas, licenças e autorizações relevantes.
- Executar testes em sandbox com evidências reproduzíveis e sem exposição de segredos.
- Obter revisão independente e aprovação antes de uso operacional sensível ou publicação.

**Rastreabilidade:** conteúdo original mantido integralmente; adendo derivado do parecer de 2026-11-17.
