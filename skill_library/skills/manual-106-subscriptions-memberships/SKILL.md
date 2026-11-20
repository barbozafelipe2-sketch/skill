---
name: manual-106-subscriptions-memberships
description: "Manual interno Olympus: Subscriptions & Memberships. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1FrPy1CDx4hfqZcFPpiXmDagbfdSY-7S7/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

# Subscriptions & Memberships

## Why it matters

A subscription converts one sale into a recurring relationship: predictable monthly revenue, a direct channel to the customer, and compounding value as content accumulates. It is central to Felipe's Olympus Adventures model — a monthly digital subscription at roughly the book's price, delivering 4 bonus pages a month plus an occasional physical treat, alongside the print book sold by POD. It also fits Hercules Hub's training program structure. The model is unforgiving in one specific way: retention, not acquisition, decides whether it works. A subscription that leaks subscribers faster than content can attract them never compounds. Hermes must understand churn math, onboarding, and the delivery cadence cold, because Felipe's plan depends on the *second* accepted charge — the moment a family chooses to stay — more than on the launch.

## Core principles

- **Retention beats acquisition.** With monthly churn c, the average subscriber stays 1/c months. Halving churn doubles average lifetime and therefore doubles LTV — no ad campaign can match that leverage.
- **The product is a promise renewed monthly.** Subscribers pay for the *next* delivery. A visible cadence (what arrives, when) is part of the product, not marketing decoration.
- **Onboarding decides churn.** Cancellations concentrate early; a subscriber who doesn't use the first delivery rarely stays for the third. The first 7–14 days deserve disproportionate design effort.
- **Distinguish voluntary from involuntary churn.** Voluntary = chose to leave (fix with value/onboarding). Involuntary = failed payment card (fix with dunning: retry logic and card-update emails). They have different causes, metrics, and cures.
- **Cohorts tell the truth.** Track each signup month's retention curve separately; blended averages hide whether the product is improving.
- **Pause beats cancel.** Offering a pause or skip option retains subscribers through busy months (for a children's product: travel, school breaks) that would otherwise become permanent losses.
- **Physical touches punch above their cost.** An occasional mailed item (a sticker pack) creates a household presence a PDF cannot — but its cost must live inside the unit economics, not outside them.
- **Keep a production buffer, always.** The cadence is a promise; promises are kept from inventory, not from heroics. Hold at least one full delivery cycle finished and scheduled beyond the current one, so a sick week, a platform outage, or a family emergency never becomes a missed month in front of subscribers.
- **Price changes are retention events.** Raising the price on existing subscribers is a churn decision, not just a revenue one. Grandfathering early members at their founding price costs little at small scale and buys disproportionate loyalty — and the founding cohort is exactly the group whose word of mouth you cannot replace.
- **Design the renewal moment, not just the signup moment.** Acquisition gets the landing page; retention is decided in the seconds a subscriber sees the charge and asks "what did I get for that?" Every renewal should be preceded by visible, recent value — a delivery, a usage reminder, a result — close enough to the charge that the answer is obvious.

## Step-by-step playbook

1. **Define the recurring promise precisely.** What arrives, how much, on what day, in what format. For OA: 4 new bonus pages monthly, delivered by email/download, printable at home.
2. **Price against the anchor product.** The subscription sits next to the book: priced near the book's price, it must feel like "the book keeps growing," not like paying twice. State plainly what print buyers get vs. subscribers.
3. **Build onboarding.** Welcome email with the first delivery immediately (never wait for the 1st of the month), a one-page "start here," and a second touch within the first week pointing at the most-loved content.
4. **Automate billing and delivery.** Platform handles charge → delivery email → access. Failed-payment flow (dunning): automatic retries plus a polite card-update email sequence. No human touches routine billing, ever.
5. **Schedule the value cadence.** Content ready *before* the charge date, announced in advance ("November pages arrive on the 1st"), so renewal day is associated with receiving, not just paying.
6. **Measure monthly.** MRR, active subscribers, gross and net churn, involuntary share of churn, average lifetime, LTV (contribution basis, Manual 19), and cohort retention at months 1, 2, 3.
7. **Run a save-play.** Exit survey on cancel (one question), a pause offer before the cancel confirms, and a win-back email 30–60 days later with the newest content as the reason. Read the exit answers monthly and sort them honestly: "too expensive" after one delivery usually means "not valuable yet" (an onboarding problem), while "my child outgrew it" is a product-ladder problem no save-play fixes.
8. **Add the physical layer deliberately.** E.g., a sticker in month 1 (welcome kit) or quarterly — costed per subscriber, shipped via the cheapest reliable route, announced as a delight, never as the core value.
9. **Engineer the second charge specifically.** The model's verdict moment deserves its own design: the first month's delivery should end by opening the second (a story continued, a set completed next month, a tracker visibly filling). Track month-2 retention as a headline metric from the first cohort onward — not blended into overall churn, where a good month 6 can hide a broken month 2.
10. **Offer an annual option once monthly retention is proven.** An annual plan converts proven stayers into upfront cash and removes eleven renewal decisions — but offered too early it just discounts for people who would have churned. Gate it on evidence: subscribers past their third charge are the audience; the discount is bought with their demonstrated retention, priced inside the unit economics.

## Checklist

- First delivery arrives immediately at signup
- "Start here" guide included
- Day 3–4 email highlights best content
- Day 10–12 email asks one feedback question
- Renewal-day email leads with what they received
- Automatic card retries enabled
- Card-update email within 24h of failure
- Access grace period (days, not instant cut-off)
- Final notice before cancellation
- Win-back offer 30 days later
- New subscribers
- Voluntary cancels
- Failed-payment cancels
- Churn c (split by type)
- MRR
- Average lifetime trend
- Month-2 cohort retention
- Production buffer: next cycle's delivery finished and scheduled
- Renewal-day value touch sent before every charge cycle
- Exit-survey answers reviewed and sorted monthly (value / price / outgrown / payment)
- Price-change policy written (grandfathering terms for founding members)
- Annual option offered only to subscribers past their third charge

## Worked example — Olympus Adventures

Offer: monthly digital subscription priced at roughly the Book 01 print price. Each month: 4 bonus pages (activities/coloring in the same canon and art system, ink-friendly for home printing), delivered on the 1st with a parent email explaining how to use them. Month 1 includes a printable sticker sheet; a physical sticker pack is mailed occasionally (welcome or quarterly), costed inside the subscription's contribution margin. The funnel (Manual 18) feeds it two ways: print buyers are offered the subscription in the post-purchase email ("keep the adventure going"), and the free sample list is offered the subscription as the low-friction first purchase. The metric that validates the whole model is the month-2 retention of the first cohort: if families accept the second charge, the model compounds; if they don't, fix onboarding and first-delivery value before spending anything on more acquisition. Print-at-home cost is a real risk to perceived value — mitigate by designing bonus pages to be ink-light and by keeping the full book itself a print product.

**Variation — Hercules Hub, where the subscriber is the user.** A fitness program subscription inverts the OA case: buyer and user are the same person, and value is proven by the subscriber's own behavior (workouts logged, weeks completed) rather than by a child's delight. The churn drivers shift accordingly: onboarding is a first-week training plan that produces an early visible result; the renewal moment is engineered with progress evidence (the subscriber's own streaks and measurements) instead of a content teaser; and the pause option matters even more, because injury and travel are the classic involuntary-looking cancels that are actually pauses waiting to be offered. The math is identical — lifetime = 1/c, LTV on contribution, cohorts over blends — which is the point: the model transfers, the value evidence changes.

## Templates & cheat sheet

**Churn & retention math**
- Monthly churn rate c = Subscribers who left during month ÷ Subscribers active at start of month
- Retention rate = 1 − c
- Average subscriber lifetime (months) = 1 ÷ c  (e.g., c = 10% → 10 months; c = 20% → 5 months — arithmetic, not a benchmark)
- MRR = Active subscribers × Monthly price
- Net revenue churn accounts for upgrades/downgrades; gross churn counts losses only — report both, never blend silently
- LTV (contribution) = Monthly contribution per subscriber ÷ c
- Cohort table: rows = signup month, columns = % still active at month 1, 2, 3…

**Onboarding sequence (template)**
| When | Message | Job |
|---|---|---|
| Minute 0 | Welcome + first delivery attached/linked | Value before the receipt feeling fades |
| Day 3–4 | "Start here" highlight: the single best item | First use, guided |
| Day 7 | Check-in: one question, one tip | Habit + feedback signal |
| Day 10–12 | Story/progress email (series road ahead) | Open the next delivery |
| 3 days before charge 2 | "What's coming" preview | Renewal value, visible and recent |
| Charge day | Receipt + this month's delivery | Receiving, not just paying |

**Save-play (script skeleton)**
- Cancel clicked → one question: "What's the main reason?" (too expensive / not using it / child outgrew it / payment problem / other)
- If "not using it" or timing → offer pause (1–2 months) before confirming cancel
- If price → show what the next delivery contains; do not discount reflexively
- Confirm cancel cleanly, state exactly when access ends, leave the door open
- 30–60 days later → win-back with the newest delivery as the reason, one link, no guilt copy

## Common mistakes

- Launching acquisition before the first delivery and onboarding exist — paid subscribers churn out of an empty room.
- Measuring only total subscribers, so churn is invisible while the top of the funnel still grows.
- Ignoring involuntary churn, which needs no product improvement at all — only payment retries and emails.
- Making cancellation deliberately hard (dark patterns): short-term retention, long-term chargebacks and reputation damage — and unacceptable for a children's brand.
- Pricing the subscription as an afterthought, untested against the anchor product's price.
- Promising a content cadence the production pipeline cannot sustain; one missed month teaches subscribers to cancel.
- Treating a physical treat as free marketing instead of a costed line in the unit economics.
- Producing each month's delivery in that month, so any disruption becomes a missed promise. Fix: keep a one-cycle production buffer, finished and scheduled, at all times
- Raising prices on the founding cohort to match new-member pricing. Fix: grandfather early members; their retention and referrals are worth more than the difference at small scale
- Offering the annual plan at launch to look established. Fix: gate it on proven month-3+ retention, so the discount buys demonstrated loyalty instead of subsidizing churn

## Going deeper

**Involuntary churn is the cheapest retention you will ever buy.** Failed cards typically account for a substantial share of total churn in consumer subscriptions, and none of it is a value judgment on the product. The full dunning stack — smart retries timed to payday patterns, pre-expiry card-update prompts, a grace period measured in days, and a final notice that says exactly what will be lost — recovers a meaningful fraction of those subscribers at zero content cost. Audit it before commissioning any new content "to reduce churn": you may be fixing the wrong half of the leak.

**Expansion inside the base.** A subscriber who also buys the print book, the next volume, or a gift membership is worth more than a new subscriber and costs nothing to acquire. Design the cross-offers into the delivery rhythm (the bonus pages reference the print book; the print book's back pages invite to the club) rather than running separate campaigns — the subscription's own cadence is the cheapest marketing channel the business owns.

**Edge case — the subscriber's child ages out.** For a children's product, "outgrew it" churn is structural, not a failure: the defense is a product ladder that grows with the reader (Felipe's series is designed exactly this way — the characters age with the audience across the years), plus a graceful exit that converts leavers into gift-buyers and reviewers for the next cohort of younger families. Measure this churn separately; punishing the onboarding team for it corrupts every other retention signal.

**The pause is a retention feature, not a failure state.** Families' lives interrupt subscriptions — travel, a new school term, a tight month — and a member forced to choose between full price and cancellation often chooses cancellation and never returns. A designed pause option (skip a month, keep the membership and its history) converts a permanent churn into a temporary one and signals that the club is run by people who understand its own audience. It belongs in the terms from the start, stated as plainly as the cancellation path, and its usage is tracked as its own metric: a rising pause rate is an early-warning indicator that arrives a full cycle before the cancellation rate moves.

## Sources

- *The Automatic Customer* — John Warrillow (subscription model design and the psychology of recurring revenue).
- *Subscribed* — Tien Tzuo (subscription business strategy and metrics culture).
- *Hooked* — Nir Eyal (habit loops relevant to engagement and retention design).
- David Skok's SaaS metrics writings — churn, LTV, and cohort definitions as used in subscription practice.
- Stripe Billing official documentation (dunning, smart retries, customer portal, pause functionality — verify features against current docs).

## Tested vs hypothesis

- **Established practice:** churn/lifetime arithmetic is definitional; onboarding concentration of cancellations, the voluntary/involuntary churn split, dunning recovery, cohort analysis, and pause-before-cancel are standard subscription practice per the sources above.
- **Hypothesis for this project:** that parents will pay roughly a book's price monthly for 4 bonus pages, that print-at-home is acceptable to them, and that an occasional physical treat measurably improves retention. The retention benefit of the treat in particular is plausible but unproven — the first cohorts' month-2 and month-3 retention, split by who received what, is the test. No external retention benchmark is quoted because none has been verified for children's educational subscriptions.


---

## Adendo de auditoria e padronização — Athena — 2026-11-17

**Manual:** MANUAL_106  
**Status:** DOCUMENTADO / AUDITADO — NÃO TESTADO / NÃO CERTIFICADO.  
**Origem:** parecer de auditoria registrado em comentário do arquivo original no Google Drive.  
**Escopo:** consolidação documental; não constitui instalação, execução de ferramenta, homologação ou aprovação para publicação.

### Ajustes específicos recomendados

Documentar consentimento e termos claros de renovação, cancelamento acessível, entrega mensal, eventos/webhooks idempotentes, retry/dunning, pausa, reembolso, suporte, coortes e retenção. Definir máquina de estados da assinatura e reconciliação de cobrança com direito de acesso.

### Teste de aceite a executar

Reenviar o mesmo webhook de pagamento duas vezes: uma única concessão de acesso/entrega e nenhum débito duplicado. Cancelar e simular próxima renovação: não autorizar nova cobrança quando o cancelamento estiver efetivo.

**Evidência necessária:** entrada, saída, resultado observado, logs ou comprovantes, data, responsável e artefato reproduzível. Sem evidência, registrar **NOT VERIFIED**, nunca aprovação.

### Pendências para certificação operacional

- Definir contratos de entrada/saída, validação, erros, limites, autorização e critérios de aceite.
- Revalidar políticas, preços e fontes oficiais com data; distinguir fatos, decisões confirmadas, hipóteses e exemplos históricos não revalidados.
- Conferir licenças, privacidade, consentimento, tratamento fiscal e segregação de dados conforme o contexto.
- Executar testes em sandbox, arquivar evidências e submeter à revisão independente.
- Exigir autorização explícita antes de publicar, contratar, cobrar, gastar ou executar ações irreversíveis.
- Preservar versão anterior e histórico; nenhum resultado citado no manual se torna certificado por este adendo.
