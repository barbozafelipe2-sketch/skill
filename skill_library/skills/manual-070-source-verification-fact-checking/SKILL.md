---
name: manual-070-source-verification-fact-checking
description: "Manual interno Olympus: Source Verification & Fact-Checking. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1gBmCs5UIPSM_qWr3_KjYEXLz2Z-wOl8z/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

# Source Verification & Fact-Checking

## Why it matters

Hermes' work runs on claims: statuses in trackers, summaries in shared documents, other agents' reports of their own work. The Olympus system already learned the failure mode — a log entry can describe work that the underlying artifact does not show. That is why the cross-audit rule exists: every event is audited against the work itself (the commit, the file, the document), never against the text that describes it.

This library is itself an application: every manual names its sources and labels what is tested versus hypothesis. This manual is the method those labels come from.

The stakes compound because Hermes' outputs become other people's inputs: one unverified claim, repeated confidently at each hand-off, acquires the appearance of established fact by circulation alone. Verification at the point of entry is the only cheap place to stop that.

## Core principles

- Verify against the artifact, not the account. A claim about a file is checked by opening the file; a claim about a commit, by reading the commit; a claim about a status, by re-reading the source system.
- Provenance or it didn't happen. Every load-bearing claim carries who said it, when, and where it can be re-checked. Claims without a checkable pointer are marked unverified.
- Date everything. Sources age: prices, policies, and platform rules all carry dates, and a true claim from last year can be a false one today. Record the date a source was consulted.
- Type your sources. Official documentation, statute, primary research, and industry guidance have different weights — and a vendor's marketing page is none of those. The type is stated next to the name, as in this library's manuals.
- Two independent sources for load-bearing claims — or one primary source. 'Independent' means they do not copy each other; ten pages repeating one press release are one source.
- Label tested versus hypothesis. 'We ran it and saw X' and 'we believe X' are different epistemic objects and are never written in the same voice.
- Preserve disagreement. When sources conflict, both claims are kept with provenance and the uncertainty is shown — not averaged into a confident-sounding middle.
- Match the depth of the check to the cost of being wrong. A claim driving a payment, a publication, or another agent's build gets the full playbook; background color gets a lighter pass — but the label records the depth, so a lightly-checked claim is never mistaken for a fully-audited one.
- Absence of evidence is a finding, not a verdict. "The artifact does not mention it" and "the claim is false" are different results; the 'unverifiable' verdict exists so not-found is reported honestly, not rounded into a better-reading verdict.
- The checker is also a source. An audit is itself a claim — what was opened, compared, and found — with the same provenance duties: checked what, when, by whom, and what was not checked.

## Step-by-step playbook

1. Extract the claim precisely: what exactly is asserted, about what, as of when. Most verification failures are claim-reading failures. *Quality check:* restate the claim in one sentence with object and date; if two restatements are possible, that ambiguity is the first finding.
2. Find the primary artifact: the original document, data, filing, commit, or recording — not a summary, thread, or report about it. *Decision point:* if the primary artifact is inaccessible, the verdict ceiling is 'unverifiable' — record it, rather than grading the best available summary as if it were the artifact.
3. Read laterally: before trusting a source, check what independent sources say about that source (the SIFT method's core move). *Parameters:* lateral reading is short by design — a few minutes on who the source is and whether it has standing. Its output is a trust grade, recorded next to the source's type.
4. Check the date and version: is this the current canon (e.g., v5.0) or a superseded draft? Precedence rules decide; when in doubt, the newest dated primary source wins and the conflict is logged. *Quality check:* version evidence comes from the artifact itself (header, metadata, changelog) — a file named "final-v2" is a claim, not proof.
5. Compare claim to artifact line by line. Note matches, mismatches, and what the artifact simply does not address. *Parameter discipline:* point to the exact passage, field, or line deciding each point; "the document disagrees" is not evidence.
6. Record the verdict in a fixed format: claim, verdict (confirmed / contradicted / unverifiable), evidence pointer, date, checker. Fixed formats make audits comparable across agents.
7. Give the author a right of reply (the cross-audit's réplica): disputes run a maximum of two cycles, then escalate to Felipe with both positions intact. *Decision point:* a reply bringing new evidence re-opens the comparison step for that evidence only; a reply that restates the claim changes nothing, and the cycle still advances.
8. File the result where the next checker will find it — an audit that lives in a chat scroll is an audit that will be re-run from zero. *Quality check:* the filed record must let a different agent reproduce the verdict unaided; if it cannot, it is a summary, not an audit.

## Checklist

- [ ] Claim restated precisely (object + date) before checking
- [ ] Primary artifact opened, not a summary of it
- [ ] Source dated and version identified from the artifact itself
- [ ] Source type recorded (official / statute / research / industry / vendor)
- [ ] Independence of corroborating sources confirmed
- [ ] Each point decided by an exact passage/field pointer
- [ ] Verdict recorded in fixed format with evidence pointer
- [ ] Tested vs. hypothesis label applied
- [ ] Conflicts preserved with both provenances, not averaged away
- [ ] Result filed where the next checker will find it

## Worked example

The Olympus cross-audit is the method running as a system. When an agent logs an event — a document updated, a page rebuilt — the audit does not re-read the log entry and nod. It opens the work: the document is re-read and compared against what the event claims (length, content, the specific change), or the repository is checked for the cited commit. Audits have confirmed events exactly, and returned 'approved with reservations' where the work existed but differed in detail. The verdict format keeps those outcomes distinct, the right of reply keeps them fair, and the two-cycle limit keeps them from becoming correspondence: the log is a claim about the work, and only the work can confirm it.

**Variation — verifying a claim with no artifact.** Not every claim points at a file. When a reel or creator asserts a result ("this tool made X in Y days"), the playbook adapts: extract the claim precisely, search for a primary artifact (a named channel, a dated dashboard, a linked account), and when none exists the verdict is 'unverifiable', stated plainly with what was looked for. That word is often the method's most valuable output: a persuasive presentation becomes a correctly-labeled unknown.

## Templates & cheat sheet

**Verdict record (fixed format)**
```
CLAIM: <one sentence, object + date>
ARTIFACT CHECKED: <pointer — file / commit / system + location>
VERDICT: confirmed / contradicted / unverifiable
EVIDENCE: <exact passage, field, or measurement deciding it>
SOURCE TYPE: official / statute / research / industry / vendor
CHECKED: <date> by <checker> · DEPTH: full / light
NOT CHECKED: <out-of-scope items — or "nothing">
```

**Source-type weights (strongest first)**
| Type | Use |
|---|---|
| Primary artifact | Decides claims about itself |
| Statute / official documentation | Decides rules and specifications |
| Primary research | Decides empirical generalizations |
| Industry guidance | Informs practice; does not decide facts |
| Vendor marketing | Evidence of vendor claims only |


## Common mistakes

- Verifying a claim against another claim — checking a log against a summary instead of against the work.
- Treating search snippets and AI summaries as sources; they are pointers to sources, at best.
- Undated sourcing: 'the docs say' without which docs, which version, consulted when.
- Counting repetition as corroboration (the same claim echoed by five outlets that all copied one wire story).
- Smoothing over a conflict to keep a report tidy — the tidy report is how a wrong status survives for weeks.
- Inventing a plausible citation or URL to fill a required field. A missing source is stated as missing.
- **Rounding 'unverifiable' into a verdict** — reporting "probably fine" because the artifact couldn't be opened, converting an access problem into false assurance. *Fix:* record the access ceiling (step 2); the verdict stays 'unverifiable' until the artifact is read, and any decision that cannot wait is labeled as made on an unverified claim.
- **Checking the newest claim against the oldest source** — verifying a current status against a superseded version and reporting a contradiction that is really a version mismatch. *Fix:* version identification (step 4) always precedes comparison; precedence rules decide the standard first.
- **Auditing the easy parts** — confirming simple claims and silently skipping the load-bearing one. *Fix:* the verdict record's NOT CHECKED field is required, forcing an audit to show its gaps.

## Going deeper

- **Verification under time pressure.** When a claim must be used before a full check is possible, use staged labeling: mark it 'unverified — check pending', file the pending check, and complete it on schedule. The failure mode is the label expiring into assumed truth; pending checks need an owner and a date.
- **Adversarial sources.** Some sources are designed to survive casual verification: dashboard screenshots, testimonials without identities, metrics without denominators. Ask what evidence the source *could* have provided and did not — a channel name, a date range, a base figure. Its shape is itself diagnostic; name it in the verdict record.
- **Chain-of-custody for numbers.** Figures degrade as they travel: a rounded number is re-quoted as exact, a range collapses to its best end. When a number is load-bearing, trace it to its first appearance and carry the original form through every reuse. An untraceable figure is unverifiable, however often repeated.
- **Calibrating the checkers.** When multiple agents audit, compare verdicts periodically on the same claims; systematic divergence (one stricter, one more lenient) is fixed by clarifying the standard, not by averaging verdicts.

## Sources

- Stanford History Education Group — Civic Online Reasoning research (Wineburg & McGrew) (primary research) — empirical basis for lateral reading: professional fact-checkers verify by leaving the page, not by scrutinizing it.
- Mike Caulfield — SIFT method (Stop, Investigate the source, Find better coverage, Trace claims) (methodology, openly published) — the four-move verification routine adapted in the playbook.
- International Fact-Checking Network (IFCN) — Code of Principles (standards body code) — non-partisanship, transparency of sources and method — the format discipline for verdicts.
- First Draft News — verification guidance (archived research project) (research / field guidance) — source-grading and provenance practice from newsroom verification work.

## Tested vs hypothesis

Tested in operation: the Olympus cross-audit system (instituted November 2026) applies artifact-over-account verification with a fixed verdict format and right of reply, and this library's manuals are produced under the same rule. Hypothesis: the two-cycle dispute limit is the right escalation threshold — set by Felipe's design and not yet stress-tested by a genuinely contested audit. The "Going deeper" practices are established verification practice from the cited research and newsroom guidance, presented as guidance rather than as procedures already stress-tested inside this operation.


---

## Adendo de auditoria e padronização — Athena — 2026-11-17

**Manual:** MANUAL_070 — Source Verification & Fact-Checking (Hermes)  
**Status:** DOCUMENTADO / AUDITADO — NÃO TESTADO / NÃO CERTIFICADO.  
**Origem:** parecer de auditoria individual registrado nos comentários do arquivo no Google Drive.  
**Escopo:** complemento documental; não instala skills, não altera runtime e não certifica testes.

### Contrato operacional e ajustes necessários

Criar registro de alegações com claim_id, texto literal, fonte primária, URL/artefato, localização exata, data de publicação e consulta, tipo de fonte, veredito, limitações e data de rechecagem. Distinguir SUPPORTED, CONTRADICTED, UNVERIFIABLE e OUTDATED; checar independência real entre fontes e registrar conflitos por versão.

**Contrato mínimo de entrada:** `task_id`, `actor_id`, `project_id`, `input_artifacts`, `constraints`, `authorized_tools`, `approval_required`, `budget_limit`, `version`. Validar presença, tipos e permissões no host real; campos não aplicáveis devem ser explicitamente documentados.

**Contrato mínimo de saída:** `status`, `output_artifacts`, `evidence`, `validation`, `cost`, `limitations`, `next_action`. Usar estados `DOCUMENTED`, `BLOCKED`, `FAILED`, `TESTED` e `APPROVED` somente quando sustentados por evidência; jamais confundir planejamento com execução.

### Testes de aceite a executar (não executados)

Alegação sem artefato rastreável deve receber UNVERIFIABLE, não falsa confirmação. Fonte antiga conflitante deve produzir comparação datada e versionada.

Registrar para cada teste: ambiente/host, versão, entrada, resultado esperado, resultado observado, data, artefato/log e responsável. Sem execução verificável, manter o status de **não testado**.

### Pendências para certificação

- Definir schema de entradas e saídas e adaptador específico do host/provedor.
- Revisar fontes, datas, licenças e autorizações relevantes.
- Executar testes em sandbox com evidências reproduzíveis e sem exposição de segredos.
- Obter revisão independente e aprovação antes de uso operacional sensível ou publicação.

**Rastreabilidade:** conteúdo original mantido integralmente; adendo derivado do parecer de 2026-11-17.
