# SKILL-SL-023 — Content Calendars

- **ID:** SKILL-SL-023
- **Fonte:** Skills Library (Hermes) — manual local `Content Calendars`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Turn three content operations with one producer into a system: a production-pipeline calendar per channel showing what is planned, in production, waiting on audit, approved, and scheduled — weeks before anything goes public — with the approval gate survivable for the approver.

## Quando usar (gatilho)
- Planning a month of content for a channel; batching production or approvals; reviewing the week (what shipped, what slipped, what the audience answered).
- When a slot's asset changes, a post slips, or a reactive idea wants a place — the calendar, not memory, decides.

## Quando NÃO usar
- Como diário de postagem ou promessa de postar: o calendário é pipeline de produção, e 'auditado' e 'aprovado' são estados separados que não se pulam.
- Planejando um mês de posts dependentes de assets que ainda não existem.
- Carregando o mesmo slot escorregado por três semanas ou apagando slips silenciosamente: reschedule, conversão ou aposentadoria por escrito.

## Entradas
- Cadence per channel: Olympus Adventures Mon/Wed/Fri at launch; Hercules Hub one original post per day; Blue Blood one episode per week plus Shorts spread across the week.
- Assets each slot depends on (workbook page, episode narration, bank item) and the audit checklist (canon, hook, format specs, no-spoiler check).

## Saídas
- A monthly calendar per channel with slot rows (Date | Channel | Format | Working title | Asset | Status | Audit | Approved | Link | First signals), status flow Idea → In production → Audited → Approved → Scheduled → Published, and a weekly review record (shipped, slipped with new dates and reason, pattern answered, change made, blocked dependencies).

## Procedimento
1. Fix the cadence per channel. Decision point: cadence is a promise, not an aspiration — set it at the level the pipeline can sustain in a bad week (illness, tool outage, slow approval round), not the best week. It is cheaper to add a slot to a kept cadence than to apologise for a broken one.
2. Lay out a month at a time. Assign each slot a working title, a format (Reel, carousel, Short, episode), and the asset it depends on. Quality check: read the month as an audience member — does the sequence alternate formats and energy, or cluster three similar posts in a row?
3. Attach the audit checklist to each slot before production starts — canon, hook, format specs, no-spoiler check — so "audited" is a property of the slot, not a memory. The checklist travels with the slot through every status change; if an asset is replaced mid-production, the audit resets.
4. Batch production: shoot or record several slots in one session, then move them through audit together. Batch by dependency, not just by date: all slots needing the same narration session, page renders, or location are produced together, even if their dates sit in different weeks.
5. Collect approvals in one pass. Felipe approves a week (or a month block) at once; approved slots get scheduled through official platform tools only. Present the approval batch in publication order with each slot's audit result visible. Any slot he questions returns to production with a note, without holding the rest of the batch hostage.
6. Publish and log. When a slot goes live, record the link and the first-hours signals on the same calendar row, so planning and analytics share one surface. Log within the day, while context is fresh — the row must describe the published thing, not the intended thing.
7. Review weekly: which slots shipped, which slipped, what the audience answered. Slips move forward explicitly — never silently deleted, so the cadence debt stays visible. The review ends with three written outputs: rescheduled dates for slipped slots, one pattern noticed in the audience's answers, and one change to next week's plan.

## Ferramentas/permissões
- Official platform scheduling tools only (Meta Business, YouTube, TikTok). No scheduling before approval — "scheduled" must mean Felipe has seen and approved the exact post.

## Limites e riscos
- The calendar is a production pipeline, not a posting diary, and never a promise to post: "audited" and "approved" are separate, explicit states, and nothing skips the gate.
- One source of truth per channel; cross-channel mirrors are noted on the anchor channel's calendar. Never plan a month of posts that depend on assets that don't exist yet.
- Slipped slots are rescheduled, converted (a missed demo becomes a Story, a missed beat becomes a Short), or retired in writing with the reason — never carried the same slip forward three weeks running, and never silently deleted.
- For a new channel, the starter variant plans two weeks instead of a month, fixes a modest cadence, and reserves one slot in four as deliberately unplanned; the audit/approval separation, dependencies in the row, and rescheduling of slips do not change.
- Whether a Mon/Wed/Fri cold-start sequence outperforms a cover-first launch for a new children's workbook account is a hypothesis, chosen on reasoned grounds but unproven until a real launch.

## Critérios de aceite
- Cadence per channel defined and visible at the top of the calendar; every slot has a title, format, owner asset, and status.
- Audit checklist attached before production starts; approval state kept separate from production state; scheduling done only through official platform routes.
- Published slots carry their link and first signals; weekly review done, slipped slots rescheduled not erased.
- Cadence set at bad-week capacity, not best-week ambition; each slot names its dependency and unblocker; approval batch presented in publication order, audits visible; replaced assets trigger a fresh audit; weekly review produced its three outputs (reschedules, pattern, change).

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- As hipóteses de cadência do item (ex.: sequência cold-start Mon/Wed/Fri) seguem não provadas até evidência dos próprios calendários em produção.
