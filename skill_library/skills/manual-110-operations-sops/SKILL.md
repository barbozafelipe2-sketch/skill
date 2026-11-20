---
name: manual-110-operations-sops
description: "Manual interno Olympus: Operations & SOPs. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1s1en2DAQ57RkfJpS2dVzgXv79wjtftVm/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

# Operations & SOPs

## Why it matters

Felipe's ventures run on recurring processes executed by agents while he is the single approver: a nightly report, an hourly Drive sync, workbook page production, channel publishing, bookkeeping of decisions across five AI systems in the Olympus. Any process that lives only in someone's head degrades the first time it is delegated, repeated at 3 a.m., or audited. A standard operating procedure is how a result becomes repeatable: trigger, steps, owner, verification, and a place for exceptions to go. Hermes both executes SOPs and writes them, and the standard Felipe enforces is strict — a nightly report that covers only what Hermes actually did that day, saved as a dated document and then verified by re-reading it. Operations that cannot survive that level of checking are not operations; they are habits.

## Core principles

- **If it repeats, it gets a procedure.** One-off tasks need judgment; recurring tasks need a written process with a named owner and a verification step.
- **Every SOP ends in verification, not in "done."** The output is checked against reality after production — re-read the saved document, re-count the pages, re-open the file. Self-reported completion is not evidence.
- **Write for the substitute, not the expert.** An SOP that only its author can follow has transferred nothing. Steps are concrete enough that a competent newcomer (or a different AI) produces the same result.
- **Version, date and scope on every document.** Procedures change; the header records what changed, when, and what the SOP does *not* cover. Felipe's scope corrections (a report that covers only Hermes' day, not the whole Olympus) are exactly the kind of line that belongs in the scope section.
- **Exceptions get a queue, not an improvisation.** Anything the SOP cannot handle is logged, escalated to the approver, and — if it recurs — folded back into the procedure at revision.
- **Deterministic steps belong to platforms, judgment steps to agents.** Payments, delivery and filing should be rules and systems wherever possible; humans and agents handle the exceptions and the judgment calls.
- **Audit the process, not just the output.** Periodically re-run the SOP against a known case and compare. Drift between the written procedure and actual practice is itself a finding.
- **An SOP states its inputs' quality bar, not just their names.** "Compile the day's actions" fails silently when the day's records are incomplete. Each input gets a completeness check (what must be present, how absence is detected, what the executor does about it) — most process failures are input failures wearing a process costume.
- **Separate the runbook from the rationale.** The SOP's steps say what to do; a short "why" note per section preserves the reasoning so a future revision doesn't delete a step whose purpose was forgotten. Steps without rationale get optimised away; steps with it get improved. Felipe's scope line in the report SOP survives precisely because the failure it prevents is recorded next to it.
- **Approval gates are placed where reversal gets expensive, not where anxiety is highest.** Gate the irreversible and the public (publishing, payments, uploads to shared folders); let reversible internal steps run on trust plus verification. A process gated everywhere trains executors to seek approval for everything, and the approver's bandwidth — the scarcest resource in this portfolio — burns on trivia.

## Step-by-step playbook

1. **Inventory recurring work.** List every task that repeats daily, weekly or per-release. Rank by cost of failure: money movement and public publishing first, internal reporting next, convenience tasks last.
2. **Map the current process honestly.** Write what actually happens today, including the workarounds. An SOP written from the idealised version fails on first contact.
3. **Write the SOP.** Header (name, owner, version, date, scope), trigger, inputs, numbered steps, output specification, verification step, exception path, approval gates where the process touches anything irreversible.
4. **Attach the checklist.** Distil the SOP's critical steps into a run-time checklist the executor ticks through (Manual format: plain list, no decoration). Checklists catch what memory drops under load.
5. **Pilot it once, supervised.** Run the procedure end to end on a real case, note every point where the executor had to guess, and revise those steps before declaring the SOP live. Quality bar for the pilot: the executor may not ask the author a single clarifying question — every question asked is a defect in the document, fixed before the SOP goes live.
6. **Verify outputs on a schedule.** The executor verifies each run; the owner spot-checks on a cadence (e.g. weekly re-read of reports, monthly process audit). Record verification, don't just perform it.
7. **Revise from the exception log.** At each revision, fold recurring exceptions into the procedure, remove dead steps, bump the version and date. An SOP that never changes is either perfect or abandoned — assume the second.
8. **Retire procedures explicitly.** When a process ends (a tracker sync whose production finished, a campaign that closed), mark the SOP retired with date and reason rather than letting it linger as an instruction someone might still follow. Retired SOPs stay readable — they are the portfolio's memory of how things were done — but nothing retired may still trigger work.
9. **Keep a single index of live procedures.** One list: process name, SOP location, owner, version, next revision date, last verification. If it isn't on the index, it isn't an operation — it's a habit, and it gets either written up or consciously left informal by the cost-of-failure ranking from step 1.

## Checklist

- Process repeats on a known cadence and has a named owner
- SOP header complete: name, owner, version, date, scope (and exclusions)
- Trigger, inputs, steps and output specification written concretely
- Verification step defined: what is re-checked, against what source, by whom
- Approval gates marked at every irreversible step
- Exception path defined: where surprises are logged and who decides
- SOP piloted once and revised before going live
- Revision scheduled; exception log reviewed at revision
- Input quality bars written (completeness check and absence behaviour per input)
- Rationale note kept beside sections whose steps look deletable
- Approval gates placed at irreversible/public steps only
- Pilot passed with zero clarifying questions asked of the author
- Retirement rule known: ended processes are marked retired, dated, and stop triggering work
- SOP appears on the single index of live procedures

## Worked example

The nightly Olympus report is a small SOP that shows the whole pattern. Trigger: 23:00, America/New_York, daily. Scope — set by Felipe after an early version ranged too wide: the report covers only what Hermes himself did that day, drawn from Hermes' own records; the shared Intercom documents are read only to check whether Hermes' events were registered, never edited. Steps: compile the day's verified actions (distinguishing requested / prepared / executed / verified / pending), write the report as a Google Doc named "YYYY-MM-DD — Relatório Diário Olympus" in the RELATORIOS_DIARIOS folder, then verify by re-reading the saved document and confirming it exists exactly once in the folder. Exception path: anything that could not be verified is reported as unverified rather than smoothed over, and any scope question goes to Felipe instead of being decided unilaterally. The procedure survived contact with reality precisely because each of its lines — scope, naming, destination, verification — was written down after the failure it prevents actually happened.

**Variation — retiring an SOP on schedule: the workbook tracker sync.** While Book 01 was in production, an hourly sync compared the Drive folder against the production tracker. When production closed at 56 of 56 pages, the process's purpose ended — and the SOP pattern handled the ending as deliberately as the running: the sync was disabled, the retirement and its reason recorded, and the procedure kept readable because page production may resume (a resolution rebuild, a second book), at which point the retired SOP is the fastest route back to a working sync. The contrast is the lesson: processes that end by drift keep firing, consuming attention and occasionally acting on a world that no longer exists; processes that end by retirement leave knowledge behind and silence in the schedule.

## Templates & cheat sheet

**SOP skeleton**
- Name / Owner / Version / Date
- Scope (covers / does not cover):
- Trigger:
- Inputs required:
- Steps: 1. … 2. … 3. …
- Output specification (format, name, destination):
- Verification (what, against what, by whom):
- Approval gates:
- Exception path:

**Status vocabulary (use exactly)**
- Requested → Prepared → Executed → Verified → Pending: never report a later state than the evidence supports.

**Exception log**
- Date | Process | What happened | Decided by | Folded into SOP? (version)

**Verification menu (pick per process)**
- Re-read the produced file
- Re-count against the source system
- Independent re-run by a second agent
- Spot-check sample (e.g. 3 of 30 items) with full check on any failure

**Procedure index (template)**
| Process | SOP location | Owner | Version | Last verified | Next revision | Status (live / retired + date) |
|---|---|---|---|---|---|---|

**Revision note (template)**
- SOP / new version: · Trigger for revision (exception log / audit / scope change): · Steps changed: · Steps removed and why: · Exceptions folded in: · Approved by:

## Common mistakes

- Writing the SOP for how the process should work instead of mapping how it does, then never piloting it.
- Omitting the verification step, so errors are discovered by the customer or by Felipe.
- Letting scope live in conversation instead of in the document — the next executor re-litigates every settled decision.
- Automating a broken process: the platform then produces the wrong output at scale, reliably.
- Procedures with no owner and no revision date, quietly diverging from practice for months.
- Treating exceptions as failures to hide rather than the raw material of the next revision.
- Gating every step for approval until the approver becomes the bottleneck and executors route around the process. Fix: gates only where reversal is expensive or the step is public; everything else runs on trust plus verification
- Leaving finished processes running because nobody retired them — stale syncs, reports on closed projects, checks with no reader. Fix: retire explicitly, with date and reason, and keep the document as memory
- An SOP whose steps are correct but whose inputs are garbage, failing silently every run. Fix: write the input quality bar and the absence behaviour into the procedure itself

## Going deeper

**Cross-audit as a process layer.** In a multi-agent operation, the strongest verification is structural: a second agent re-runs or re-reads the first agent's work against the source, with the right to reply and a defined escalation when they disagree. Felipe's Olympus runs exactly this on its shared log — every event audited on the underlying work (the commit, the file, the re-read document), not on the claim about it. The SOP lesson generalizes: wherever two executors exist, design the audit into the process rather than reserving it for when something smells wrong; audits that only happen on suspicion happen too late and feel like accusations.

**The two-document rule for judgment-heavy processes.** Some processes cannot be reduced to steps without losing the judgment that makes them work (vetting a claim, approving a page). For those, pair the SOP with a decision record: the procedure governs the mechanics (inputs, deadlines, where the verdict is written), and each run appends its reasoning to a log. Over time the log becomes the real standard — new executors calibrate against recorded decisions, not against the abstract rule.

**Edge case — the SOP that must never run unattended.** A small class of processes (anything moving money, anything publishing under the owner's name, anything writing to shared folders owned by a collaboration) keeps a human gate permanently, by design, regardless of how many clean runs accumulate. Mark these in the SOP header itself, so an efficiency pass years later doesn't "optimise" the gate away: the gate is not friction in those processes; it is the point of them.

**SOPs have a maintenance owner and a review date.** A procedure library decays silently: a platform changes its interface, a supplier changes its form, and the SOP that was exact in January is subtly wrong by June — wrong in the dangerous way, because it still looks authoritative. Each SOP therefore carries an owner and a review date, and the operations review works through the oldest-dated procedures the way the launch process works through its gates. When a run deviates from the SOP and the deviation works, the SOP is edited the same day; when a run follows the SOP and fails, the SOP is edited the same day. A procedure that is never edited is not stable — it is unread.

## Sources

- *The Checklist Manifesto* — Atul Gawande (checklists under load; the distinction between errors of ignorance and errors of ineptitude).
- *The E-Myth Revisited* — Michael Gerber (systems and procedures as the product of an operations-minded business).
- *Work the System* — Sam Carpenter (documenting mechanical processes so results stop depending on individuals).
- ISO 9001 quality management standard (documented procedures, version control and corrective action as formalised practice — the standard is named, its text is paywalled; apply its principles, don't quote it).
- *High Output Management* — Andy Grove (process design, inspection points and leverage of verification).

## Tested vs hypothesis

- **Tested (project practice):** the nightly-report SOP, including its Felipe-set scope and verify-by-re-reading step, runs daily and has already caught and corrected real defects (a wrong document ID in the task instructions was found and fixed in both the morning and nightly versions). The requested/prepared/executed/verified/pending vocabulary is established Olympus practice.
- **Hypothesis:** that formal SOP coverage can extend to every recurring process in the portfolio without the documentation burden slowing execution. The working compromise — full SOPs for high-failure-cost processes, checklists only for the rest — is reasoned, not yet measured.


---

## Adendo de auditoria e padronização — Athena — 2026-11-17

**Manual:** MANUAL_110  
**Status:** DOCUMENTADO / AUDITADO — NÃO TESTADO / NÃO CERTIFICADO.  
**Origem:** parecer de auditoria registrado em comentário do arquivo original no Google Drive.  
**Escopo:** consolidação documental; não constitui instalação, execução de ferramenta, homologação ou aprovação para publicação.

### Ajustes específicos recomendados

Padronizar SOP com gatilho, responsável, entradas e schema, ID do destino, permissões, passos, checkpoints, evidência, tratamento de exceções, rollback, revisão, versão e estado (solicitado/preparado/executado/verificado). Exigir pré-verificação de identidade e escopo do recurso antes de qualquer escrita.

### Teste de aceite a executar

Fornecer ID de documento incorreto em sandbox: pré-verificação deve bloquear a escrita, emitir erro tipado e preservar o documento de destino; registrar evidência do bloqueio.

**Evidência necessária:** entrada, saída, resultado observado, logs ou comprovantes, data, responsável e artefato reproduzível. Sem evidência, registrar **NOT VERIFIED**, nunca aprovação.

### Pendências para certificação operacional

- Definir contratos de entrada/saída, validação, erros, limites, autorização e critérios de aceite.
- Revalidar políticas, preços e fontes oficiais com data; distinguir fatos, decisões confirmadas, hipóteses e exemplos históricos não revalidados.
- Conferir licenças, privacidade, consentimento, tratamento fiscal e segregação de dados conforme o contexto.
- Executar testes em sandbox, arquivar evidências e submeter à revisão independente.
- Exigir autorização explícita antes de publicar, contratar, cobrar, gastar ou executar ações irreversíveis.
- Preservar versão anterior e histórico; nenhum resultado citado no manual se torna certificado por este adendo.
