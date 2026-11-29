# SKILL-SL-046 — Subscriptions & Memberships

- **ID:** SKILL-SL-046
- **Fonte:** Skills Library (Hermes) — manual local "Subscriptions & Memberships"
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Design and operate a subscription whose retention — not acquisition — makes it compound: a precise recurring promise, onboarding that gets the first delivery used, automated billing with dunning for involuntary churn, a value cadence kept from a production buffer, and a save-play — all engineered around the second accepted charge as the model's verdict moment.

## Quando usar (gatilho)
- Setting up the Olympus Adventures monthly club (4 bonus pages/month plus an occasional physical treat) or a Hercules Hub program subscription
- Churn is rising or month-2 retention is weak and the cause must be diagnosed
- Adding a physical treat layer, a pause option, an annual plan, or a price change for existing members

## Quando NÃO usar

- Dificultando o cancelamento (dark pattern) — retenção curta, chargebacks e dano de reputação; inaceitável numa marca infantil.
- Medindo sucesso por aquisição — o veredito do modelo é a segunda cobrança aceita; retenção compõe, aquisição não.
- Oferecendo plano anual antes da retenção mensal provada — o anual se oferece a quem passou da terceira cobrança.
- Reajustando o preço de membro fundador — mudança de preço em assinante é evento de retenção; fundadores ficam no preço de fundação.

## Entradas
- The anchor product and its price (the subscription is priced against the book)
- A defined recurring promise: what arrives, how much, on what day, in what format
- A billing/delivery platform with automated charge → delivery, retries, and pause support
- Unit economics for the subscription (contribution per subscriber-month, treat cost per subscriber)

## Saídas
- A subscription offer with a precise recurring promise, anchor-checked price, and a written price-change policy (grandfathering terms for founding members)
- An onboarding sequence (welcome + immediate first delivery, day 3–4 highlight, day 7 check-in, day 10–12 story email, pre-charge preview, charge-day receipt + delivery)
- A dunning stack (automatic retries, card-update email within 24h, grace period, final notice) and a save-play with pause offer and win-back
- A monthly metrics set: MRR, churn split by type, cohort retention, month-2 retention, production buffer status

## Procedimento
1. Define the recurring promise precisely: what arrives, how much, on what day, in what format. For OA: 4 new bonus pages monthly, delivered by email/download, printable at home.
2. Price against the anchor product: priced near the book's price, the subscription must feel like "the book keeps growing," not like paying twice; state plainly what print buyers get vs. subscribers.
3. Build onboarding: welcome email with the first delivery immediately (never wait for the 1st of the month), a one-page "start here," and a second touch within the first week pointing at the most-loved content.
4. Automate billing and delivery: platform handles charge → delivery email → access; the failed-payment flow (dunning) runs automatic retries plus a polite card-update email sequence; no human touches routine billing, ever.
5. Schedule the value cadence: content ready before the charge date, announced in advance, so renewal day is associated with receiving, not just paying; keep at least one full delivery cycle finished and scheduled beyond the current one as a production buffer.
6. Measure monthly: MRR, active subscribers, gross and net churn, involuntary share of churn, average lifetime, LTV (contribution basis), and cohort retention at months 1, 2, 3.
7. Run a save-play: exit survey on cancel (one question), a pause offer before the cancel confirms, and a win-back email 30–60 days later with the newest content as the reason; read the exit answers monthly and sort them honestly (value / price / outgrown / payment).
8. Add the physical layer deliberately: e.g., a sticker in month 1 (welcome kit) or quarterly — costed per subscriber, shipped via the cheapest reliable route, announced as a delight, never as the core value.
9. Engineer the second charge specifically: the first month's delivery ends by opening the second (a story continued, a set completed next month, a tracker visibly filling); track month-2 retention as a headline metric from the first cohort onward.
10. Offer an annual option once monthly retention is proven: gate it on evidence — subscribers past their third charge are the audience; the discount is bought with their demonstrated retention, priced inside the unit economics.

## Ferramentas/permissões
- Stripe Billing (dunning, smart retries, customer portal, pause functionality — verify features against current docs)
- Automated email/delivery automation for the charge → delivery flow

## Limites e riscos
- Retention beats acquisition: with monthly churn c, average lifetime is 1/c months — halving churn doubles LTV, which no ad campaign matches
- Never make cancellation deliberately hard (dark patterns): short-term retention, long-term chargebacks and reputation damage — unacceptable for a children's brand
- Price changes on existing subscribers are retention events; grandfather founding members at their founding price
- "Outgrew it" churn in a children's product is structural, not an onboarding failure — measure it separately so it doesn't corrupt other retention signals
- Hypothesis for this project: that parents will pay roughly a book's price monthly for 4 bonus pages, that print-at-home is acceptable, and that an occasional physical treat measurably improves retention — the first cohorts' month-2/3 retention is the test

## Critérios de aceite
- First delivery arrives immediately at signup; "start here" guide included
- Day 3–4 email highlights best content; day 10–12 email asks one feedback question
- Renewal-day email leads with what they received
- Automatic card retries enabled; card-update email within 24h of failure; access grace period (days, not instant cut-off); final notice before cancellation
- Win-back offer 30 days later
- Monthly metrics tracked: new subscribers, voluntary cancels, failed-payment cancels, churn c (split by type), MRR, average lifetime trend, month-2 cohort retention
- Production buffer: next cycle's delivery finished and scheduled
- Renewal-day value touch sent before every charge cycle
- Exit-survey answers reviewed and sorted monthly (value / price / outgrown / payment)
- Price-change policy written (grandfathering terms for founding members)
- Annual option offered only to subscribers past their third charge

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
