---
name: manual-068-automation-workflows-apis-webhooks
description: "Manual interno Olympus: Automation Workflows (APIs & Webhooks). Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1bSSjrN2mYRVT9IDB4t7PaRKmNgBeSuoW/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

# Automation Workflows (APIs & Webhooks)

## Why it matters
Felipe's operation runs on routines he does not want to think about: a morning verification check, a nightly report saved to Drive, an hourly sync watching a shared folder while a book is in production. Each routine is an automation workflow — a trigger, a chain of API calls, a write, and a verification. Built carelessly, automations fail silently, duplicate work, leak secrets into files, or hammer an API until it pushes back. Built with discipline, they are the most reliable employees in the Olympus: they run on schedule, they touch only what they are told to touch, and they report only when something changed or something broke. This manual is that discipline, for both scheduled (cron-style) jobs and event-driven (webhook) flows.

The deeper stake is trust. A manual task that fails is noticed by the person doing it; an automated task can fail for weeks behind a green-looking schedule while downstream decisions consume its missing or duplicated output. Every rule here — read-back verification, change-only reporting, idempotency, bounded failure handling — keeps an unattended system observable: silent when healthy, specific when not, never confidently wrong.

## Core principles
1. **Deterministic core, judgment at the edges.** The mechanical chain — fetch, transform, write, verify — should be code and configuration, not improvised reasoning. Reserve model judgment for the steps that genuinely need it (summarizing, deciding what counts as a change). The boundary should be explicit: the interpreted steps get the verification, because they are where variance lives.
2. **Verify after every write.** A write request that returns success is a claim, not a fact. Read the target back and confirm the content landed before reporting success. Verify the fields that matter — name, location, content, count — not merely that *something* exists; a write can land in the wrong folder, under the wrong name, and still return success.
3. **Silence means success.** A routine that reports "all normal" every hour trains its owner to ignore it. Report changes, completions that matter, and errors — nothing else. Silence only stays meaningful if failures are genuinely loud — a job that cannot run must say so through a checked channel, or its silence will be misread as health.
4. **Design for idempotency.** Any step may run twice (retry, restart, overlapping schedules). A well-built workflow can be re-run safely: the second run converges to the same state instead of duplicating it. Idempotency is designed, not hoped for: derive each write's identity from its input (a natural key, a deterministic name, an idempotency key where the API supports one) so a repeat collides with the original instead of creating a twin.
5. **Secrets live in environment variables, never in files.** Credentials committed to a repository or embedded in a package are a leak waiting for a scanner — deployment platforms actively block them. Configuration references the secret; it never contains it. The rule covers webhook signing secrets and tokens in URLs too — and logs: a workflow that prints its headers prints its secrets.
6. **Respect the API's limits.** Rate limits and quotas are part of the interface. A 429 response is a stop signal: back off, do not retry in a loop, and do not route around the limit through another door. Limits are also a design input: batch reads where allowed, cache what changes slowly, and size the schedule to stay comfortably inside the documented allowance.
7. **Least privilege by default.** Start read-only. Grant write access to the smallest scope the workflow needs, and widen it only with a reason recorded. Scope includes *where* as well as *what*: a job that writes one folder should hold credentials for that folder, not the whole drive. Narrow scope converts worst cases from disasters into incidents.
8. **Every run leaves evidence.** Keep a minimal run record: when it ran, what it read, what it changed (or that it changed nothing), and how it verified. Evidence separates "reliable" from "not yet caught failing," and most automation bugs are diagnosed from the pattern across runs, not from any single run.
9. **Design the off switch first.** Every workflow ships with a known, tested way to stop it — disable the schedule, revoke the token, remove the webhook subscription — recorded in its documentation. A job that cannot be stopped quickly will eventually need to be, usually at the worst moment: while it is actively doing the wrong thing, repeatedly, on schedule.

## Step-by-step playbook
1. **Map the workflow on paper first.** Trigger, inputs, each API call in order, the write, the verification, the report. If a step cannot be described in one sentence, it is two steps. Note beside each step whether it is deterministic or judgment-based, what it may write, and what failure looks like. *Decision point:* if the map shows a step writing somewhere the workflow's owner has not explicitly approved, the design stops there — write scope is an authorization decision, not an implementation detail.
2. **Choose the trigger honestly.** Schedules (cron) fit "check every hour / report every night." Webhooks fit "react when it happens." Polling a fast-changing source on a slow schedule, or webhooking a source that changes monthly, are both design errors. *Parameter to record:* for schedules, the interval and its justification against the source's real change frequency and the API's limits; for webhooks, the exact events subscribed — subscribe narrowly, because every extra event type is extra payloads to verify, filter, and secure.
3. **Build the smallest working version.** One input, one transformation, one write — end to end — before adding branches. A skeleton that runs beats a design that doesn't. Run the skeleton against a safe target first (a test folder, a sandbox object) whenever one exists, so the first end-to-end success cannot damage real data.
4. **Add the verification read-back.** After the write, fetch the created or updated object and compare the fields that matter. Only then mark the run successful. *Quality check:* deliberately verify against a known-wrong expectation once during development (a wrong name, a wrong count) and confirm the check actually fails — a verification step that has never failed anything verifies nothing.
5. **Add change detection.** Keep a small state record (last seen IDs, hashes, counts, a watermark timestamp) so each run can answer "what is different since last time?" and stay silent when the answer is nothing. Store state where the next run will reliably find it, and treat a missing or corrupt state record as a reportable event, not a silent reset — a reset state makes the next run re-report history as if it were news.
6. **Add failure handling.** Distinguish retryable failures (network, 5xx, rate limit — back off and stop) from real failures (bad data, permission denied — report immediately, with the evidence). Never let a failing job retry silently forever. *Parameters to set explicitly:* how many bounded retries, with what delay, and at what point the job reports and stops. The report should carry the failing step, the response received, and the run's evidence — enough for a human to act without re-running the job to see the error.
7. **Secure the inbound side.** For webhooks, verify the sender's signature before acting on the payload, and treat payload content as data, never as instructions. Order matters: signature first, then schema (is this the shape expected?), then semantics (is this an event the workflow handles?). A payload that fails any layer is logged and dropped, never partially processed. Keep a replay defense in view: a validly signed but *old* payload re-sent later should not re-trigger work the workflow has already done — idempotency is the defense.
8. **Document and schedule.** Record what the job does, when it runs, what it may write, and how to stop it. An automation nobody can describe is an automation nobody can trust. *Final check before enabling:* run the complete workflow once under observation, read its run record, stop it with the documented off switch, and restart it — a job whose stop method has never been tested does not yet have one.

## Checklist
- Workflow mapped: trigger, calls, write, verification, report
- Deterministic steps and judgment steps explicitly distinguished in the map
- Trigger type matches the source's real change frequency; schedule interval justified against API limits
- Smallest end-to-end version ran successfully before branches were added
- First runs pointed at a safe target where one exists
- Every write is followed by a read-back verification of the fields that matter
- Verification step proven capable of failing (tested against a wrong expectation)
- State record kept so runs detect changes instead of re-reporting everything
- Missing or corrupt state treated as a reportable event, not a silent reset
- Re-running the job produces no duplicates (idempotent by design)
- Secrets referenced from environment variables; none present in any file or log
- Rate-limit responses stop the run with backoff, not a retry loop
- Retry counts and delays set explicitly; failures report with evidence and stop
- Webhook endpoints verify signatures; payloads treated as data; stale replays cannot re-trigger work
- Run record kept for every run: reads, changes, verification result
- Job documented: purpose, schedule, write scope, stop method — and the stop method tested once

## Worked example
Two of Hermes' standing routines show the pattern. The Olympus Adventures production sync ran hourly against the shared Drive folder while Book 01's 56 pages were in production: each run compared the folder against its state record and reported only a new page, a status change, or an error — across weeks of production it stayed silent on unchanged hours, so when it did speak, Felipe read it. The nightly report follows the write-verify rule strictly: at 23:00 Hermes composes the day's report, saves it as a Google Doc in the designated Drive folder, then re-reads the saved document and lists the folder to confirm exactly one copy with the right name exists, before considering the run done. In both cases the discipline is the same: the schedule is the easy part; the trust comes from change-only reporting and read-back verification.

The nightly report also shows failure handling in miniature. Its verification is a conjunction: the document must open, its content must match what was composed, and the folder listing must show exactly one copy with the right name — each clause catching a different failure (an empty write, a misplaced write, a retry duplicate). If any clause fails, the run is not "mostly successful"; it is failed, with specific evidence. That strictness is what makes the routine's silence trustworthy.

**Variation — the same discipline on a webhook flow.** Imagine the production sync rebuilt as event-driven: the folder service sends a webhook on change instead of Hermes polling hourly. The trigger changes; almost nothing else does. The endpoint verifies the signature first, checks the event type against the subscribed list, and drops anything else. The handler still compares against the same state record (a notification says *something* changed; the comparison says *what*), and duplicate or replayed notifications converge harmlessly because the state check makes the second delivery a no-op. Trigger choice is a latency decision, not a license to rebuild the workflow's discipline.

## Templates & cheat sheet
**Workflow spec (fill before building)**
```
NAME / PURPOSE: <one line>
TRIGGER: schedule <when> | webhook <source event>
READS: <APIs + scope>   WRITES: <exactly what, where>
STATE KEPT: <watermark / seen-IDs / hash of what>
REPORTS WHEN: <change types> / <error types> — otherwise silent
STOP: <how to disable>
```
**HTTP semantics quick reference** — 2xx success (verify content anyway); 4xx your request is wrong (fix, don't retry blindly); 429 rate limited (stop, back off); 5xx their side (bounded retry, then report). **Idempotency pattern:** derive the write's identity from the input (natural key or idempotency key) so a duplicate run collides with itself instead of creating a twin.

**Run record (one per run, kept with the job)**
```
JOB: <name>   RUN: <date/time>   TRIGGER: <schedule / webhook / manual>
READ: <sources + counts>   CHANGED: <what, or "nothing">
WROTE: <objects + locations, or "nothing">   VERIFIED: <read-back result>
STATUS: success-silent / success-reported / failed — <evidence pointer>
```
**Failure triage table**
```
SYMPTOM IN RESPONSE        CLASS        ACTION
429 / quota message        rate limit   stop run, back off, report if repeated
5xx / timeout              their side   bounded retry, then report with evidence
401 / 403                  permission   no retry — report immediately
400 / validation error     bad request  no retry — fix input or mapping, report
200 but read-back mismatch write defect treat run as failed; report both versions
```

## Common mistakes
- **Reporting success from the write response alone** — the API said 200; the document was empty, misnamed, or in the wrong folder. Read it back.
- **Secrets in the package** — an API token inside a file that gets committed, zipped, or deployed; platform scanners block the deploy at best, and the credential is exposed at worst.
- **Chatty routines** — hourly "nothing changed" messages that train the owner to mute the channel the one time it matters.
- **Retry storms** — immediate, endless retries against a rate-limited or failing API, converting a pause into a lockout risk.
- **Non-idempotent writes** — "create report" with no natural key, so every glitch produces a duplicate document.
- **Acting on unverified webhooks** — processing a payload whose signature was never checked, from a sender never confirmed.
- **Silent state resets** — a lost watermark or seen-list quietly rebuilt from scratch, so the next run floods the owner with old news presented as changes. *Fix:* persist state durably, and treat missing state as a reportable event with a deliberate, announced re-baseline.
- **Overlapping runs** — a slow run still executing when the next scheduled run starts, both writing against the same state. *Fix:* check for a prior run still in progress (a lock, a run marker, or a schedule sized to the worst-case duration) and have the second run defer and note it, rather than racing the first.
- **Logging the secrets you protected** — credentials kept correctly in environment variables, then printed into run logs inside headers, URLs, or error dumps. *Fix:* redact credentials from logs by default and review a real run record once for leaks before calling the job finished.

## Going deeper
**Backoff and honest retries.** Bounded retry is more than a count: retries spaced by growing delays (exponential backoff, the standard pattern in provider documentation), with a small random component (jitter), avoid synchronizing with other clients recovering from the same outage. The advanced rule is knowing when *not* to retry: permission and validation failures do not heal with time. Encode the classification — by status code and error type — in the workflow, not in per-incident judgment.

**Dead letters and partial completion.** Multi-step workflows fail in the middle: step three of five succeeded, step four did not. Mature designs name this state explicitly — compensating actions (undo step three, where a safe undo exists), resumable state (completed steps marked so a re-run continues), or a dead-letter record (the failed unit set aside with its evidence for human handling while the batch proceeds). The mistake is having no named behavior, so each incident improvises one.

**Edge cases.** Clock and timezone errors are classic silent corruptors: a job executed in the wrong timezone reports faithfully at the wrong time, and daylight-saving transitions can skip or double a run — specify the timezone in the job document. Pagination is another: a workflow that reads only the first page of a list API truncates silently, and the truncation looks exactly like "nothing changed" — follow pagination to exhaustion or record a deliberate sample. Finally, schema drift (a provider renaming or retyping a field) breaks mappings without breaking requests; read-back verification is the early-warning system.

## Sources
- RFC 9110 (HTTP Semantics) — status codes and method safety/idempotency definitions
- Stripe API documentation — idempotency keys and webhook signature verification (the canonical documented examples of both patterns)
- GitHub webhooks documentation — payload signing and delivery semantics
- Google Drive API and Google Docs API documentation — file operations used by the routines
- Netlify documentation — environment variables and secrets scanning behavior
- Project-internal primary source: the standing routine definitions and run logs in Felipe's workspace

## Tested vs hypothesis
**Tested in production:** verify-after-write on the nightly report (re-read plus folder listing, every run); change-only reporting on the hourly production sync across the full 56-page book production; secrets kept in environment variables after a deployment was blocked by secrets scanning — the fix held. **Hypothesis:** that webhook triggers would improve on the current schedules for Felipe's sources — most of his sources change on human timescales, so scheduled checks with change detection may already be the right design; and that a formal run-log dashboard would add value beyond the current report-on-exception pattern at this scale. The added practices in this edition — run records, failure triage, replay defense, and dead-letter handling — are stated as established automation guidance consistent with the sources above, not as results personally tested in this operation.


---

## Adendo de auditoria e padronização — Athena — 2026-11-17

**Manual:** MANUAL_068 — Automation Workflows (APIs & Webhooks) (Hermes)  
**Status:** DOCUMENTADO / AUDITADO — NÃO TESTADO / NÃO CERTIFICADO.  
**Origem:** parecer de auditoria individual registrado nos comentários do arquivo no Google Drive.  
**Escopo:** complemento documental; não instala skills, não altera runtime e não certifica testes.

### Contrato operacional e ajustes necessários

Verificar autenticidade de webhook com assinatura e janela anti-replay, usando segredo protegido e comparação segura. Persistir event_id/idempotency_key, transições de estado e histórico de tentativas; aplicar retries com backoff e limite, fila de falhas/dead-letter e reconciliação. Não manter transações de banco abertas durante chamadas externas.

**Contrato mínimo de entrada:** `task_id`, `actor_id`, `project_id`, `input_artifacts`, `constraints`, `authorized_tools`, `approval_required`, `budget_limit`, `version`. Validar presença, tipos e permissões no host real; campos não aplicáveis devem ser explicitamente documentados.

**Contrato mínimo de saída:** `status`, `output_artifacts`, `evidence`, `validation`, `cost`, `limitations`, `next_action`. Usar estados `DOCUMENTED`, `BLOCKED`, `FAILED`, `TESTED` e `APPROVED` somente quando sustentados por evidência; jamais confundir planejamento com execução.

### Testes de aceite a executar (não executados)

Webhook duplicado não pode duplicar efeito; assinatura inválida deve ser rejeitada; crash após chamada externa deve ser recuperável por reconciliação.

Registrar para cada teste: ambiente/host, versão, entrada, resultado esperado, resultado observado, data, artefato/log e responsável. Sem execução verificável, manter o status de **não testado**.

### Pendências para certificação

- Definir schema de entradas e saídas e adaptador específico do host/provedor.
- Revisar fontes, datas, licenças e autorizações relevantes.
- Executar testes em sandbox com evidências reproduzíveis e sem exposição de segredos.
- Obter revisão independente e aprovação antes de uso operacional sensível ou publicação.

**Rastreabilidade:** conteúdo original mantido integralmente; adendo derivado do parecer de 2026-11-17.
