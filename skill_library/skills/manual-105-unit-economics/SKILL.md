---
name: manual-105-unit-economics
description: "Manual interno Olympus: Unit Economics. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1Ko7QyB0GekToiGLxShNdz3PhWcCbq8ti/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

# Unit Economics

## Why it matters

Unit economics answers one question per sale: after the costs that exist *because this sale happened*, does the business keep money or lose it? For Felipe's projects this is the difference between a hobby and a business. Olympus Adventures sells a print workbook through print-on-demand (where print cost and shipping dominate), a digital subscription (where payment fees and churn dominate), and Etsy listings (where marketplace fees stack). Blue Blood books and Hercules Hub programs face the same per-unit question. If Hermes can compute contribution margin, CAC, and LTV correctly for each channel, pricing stops being a guess: the earlier comparison — premium color at US$14.99 leaving only a few dollars per copy versus a cheaper print spec — is exactly a unit-economics decision.

## Core principles

- **Separate variable costs from fixed costs.** Variable costs scale with each unit sold (printing, shipping subsidy, transaction fees, marketplace commission, ad spend per sale). Fixed costs exist anyway (software subscriptions, design tools). Unit economics judges the variable layer; fixed costs are covered by total contribution.
- **Contribution margin is the core metric.** What remains from one sale after its variable costs is what pays for fixed costs and profit.
- **Never mix channels.** POD direct, POD via Etsy, and digital subscription have different fee stacks; compute each separately or averages will hide a losing channel.
- **CAC must be fully loaded.** Ad spend alone understates acquisition cost if content production time and tools are ignored; decide a consistent definition and keep it.
- **LTV is only meaningful net of costs.** Lifetime value should be contribution over the customer's life, not gross revenue — revenue-based LTV flatters every decision.
- **Cash timing matters.** Payback period tells you how long money spent acquiring a customer stays out of the business; a positive-margin business can still fail on cash flow.
- **Averages lie; cohorts tell the truth.** A blended CAC or churn rate hides whether the business is improving or decaying. Track each month's new customers as a cohort and watch their repeat purchase and retention separately — the newest cohort's behavior is the current business; the average is history.
- **The owner's time is a real cost, decided once.** A solo operator who prices contribution without any value on their own hours will "profit" at an hourly rate no job would accept. You do not need a precise salary figure — but you do need one consistent policy (count production time in CAC, or in fixed costs, or not at all) chosen in advance and applied everywhere, so channels stay comparable.
- **A negative-contribution layer can be right — if it is named and measured.** A discovery channel may rationally contribute less, or even lose slightly per unit, if it feeds a profitable retention layer. That is a strategy when the flow-through is tracked (how many discovery buyers become subscribers); it is a leak when it is merely hoped.

## Step-by-step playbook

1. **List every variable cost per unit, per channel.** For a POD book: print cost, shipping charged vs. shipping paid, payment processing fee (percentage + fixed per transaction), marketplace fee if any, refund/replacement allowance.
2. **Compute unit contribution.** Price − total variable cost = contribution per unit. Also express as a percentage of price.
3. **Compute CAC per channel.** (Channel spend in period, including ads and any paid promotion) ÷ new customers from that channel in the same period.
4. **Compute LTV (contribution basis).** For one-off products: average contribution per order × average orders per customer. For subscriptions, use the churn-based formula in the cheat sheet.
5. **Compute LTV:CAC and payback.** Compare channels; scale spend only where the ratio and payback are healthy (see heuristics note in the cheat sheet).
6. **Find break-even volume.** Fixed monthly costs ÷ contribution per unit = units/month needed to cover fixed costs.
7. **Stress-test the price.** Recompute at ±20% price and at a higher refund rate. If the model only works under perfect assumptions, it doesn't work. Record which single variable the model is most sensitive to (print cost, churn, and CAC are the usual candidates) — that variable gets monitored weekly, the rest monthly.
8. **Set the decision rules before the numbers arrive.** Write down, per channel, what result triggers what action: contribution below zero for two consecutive months → reprice or pause; LTV:CAC below your floor → acquisition spend stops; payback longer than your cash allows → the channel shifts to organic only. Deciding the rules in advance keeps a bad month from becoming a bad quarter through hesitation.
9. **Start cohort tracking from the first sale.** Tag every customer with acquisition month and channel. Retroactive cohorts cannot be rebuilt from memory; a simple spreadsheet from day one beats an analytics platform installed in month six.
10. **Review monthly.** Fees, print costs, and ad prices drift; last quarter's margin is not this quarter's. The review recomputes contribution, CAC, and break-even per channel, checks them against the decision rules from step 8, and ends with the actions the rules dictate — not with a discussion about whether to follow them.

## Checklist

- Fees/print costs verified against current vendor pages
- Contribution per channel recomputed (never averaged across channels)
- CAC per channel recomputed, with the owner-time policy applied consistently
- LTV computed on contribution, not revenue, per channel
- LTV:CAC and payback compared against the pre-written decision rules
- Any channel with contribution < 0 paused or repriced — or explicitly named a measured acquisition layer
- Break-even volume vs. actual volume, per channel and total
- Most-sensitive variable identified and on the weekly watch list
- New customers tagged by cohort (month + channel) from the first sale
- Decision rules triggered this month actually executed

## Worked example — Olympus Adventures

Channel A — print book, own link, POD: price P; variable costs = POD print cost + net shipping cost + Stripe-style processing (percentage of P + fixed fee) + a small replacement allowance. Contribution_A = what remains to cover fixed costs and profit. Channel B — same book via Etsy: subtract Etsy's transaction/listing/payment fees from the same price; Contribution_B will be lower, which is acceptable only if Etsy brings buyers the owned funnel could not reach. Channel C — digital subscription at roughly the book's price: variable costs are near zero per month (payment fee + delivery), so contribution per subscriber-month is high — but value depends on how many months the average subscriber stays, which is set by churn (Manual 20). Decision rule this creates: use Etsy as discovery, own link as the margin channel, and the subscription as the retention layer — and never judge the three by revenue, only by contribution.

**Variation — reading a subscription's health from two cohorts.** Suppose the club's first cohort keeps most members past the second charge while the second cohort (acquired through a different post or a marketplace push) cancels heavily at the first renewal. The blended churn rate lands between them and looks acceptable — while actually reporting two different businesses: one acquisition source that finds families who stay, and one that finds families who were never going to. The cohort view converts a mystery ("churn is fine but revenue disappoints") into an instruction: shift acquisition effort to the first source, and examine what the second source promised that the product didn't deliver. This is why step 9 insists on tagging from the first sale: without the tags, this diagnosis is impossible and the fix gets applied to the product instead of the channel.

## Templates & cheat sheet

**Core formulas**
- Contribution per unit = Price − (print/production + shipping net + transaction fees + marketplace fees + refund allowance)
- Contribution margin % = Contribution per unit ÷ Price × 100
- CAC = Total acquisition spend in period ÷ New customers acquired in period
- LTV (one-off) = Contribution per order × Average orders per customer
- LTV (subscription) = Monthly contribution per subscriber ÷ Monthly churn rate
- LTV:CAC = LTV ÷ CAC
- Payback period (months) = CAC ÷ Monthly contribution per customer
- Break-even units = Fixed costs per period ÷ Contribution per unit

**Heuristics (rules of thumb, not laws)**
- LTV:CAC of 3:1 or better is a widely used rule of thumb for a scalable paid-acquisition model (popularized in SaaS/startup literature); below 1:1 you are buying customers at a loss by definition.
- Payback under 12 months is a common venture-era heuristic for subscriptions; a bootstrapped solo business should usually demand faster payback because cash is scarcer.

**Per-channel worksheet**
| Item | Own link | Etsy | Subscription |
|---|---|---|---|
| Price | | | /month |
| Print/production | | | — |
| Shipping (net) | | | — |
| Payment fee | | | |
| Marketplace fees | — | | — |
| Refund allowance | | | |
| **Contribution** | | | |
| CAC | | | |
| **LTV** | | | |

**Sensitivity table (one channel; fill with your computed values)**
| Variable shocked | −20% | Base | +20% | Contribution still ≥ 0? |
|---|---|---|---|---|
| Price | | | | |
| Print/production cost | | | | |
| Refund/replacement rate | | | | |
| Churn (subscriptions) | | | | |
The row that flips the sign first is your most-sensitive variable — monitor it weekly.

**Monthly review one-pager (template)**
- Month: · Contribution by channel: · CAC by channel: · Break-even vs. actual: · Cohort note (newest cohort vs. previous): · Decision rules triggered: · Actions taken:

## Common mistakes

- Computing margin on revenue instead of contribution ("we sold $X" while losing money per unit).
- Forgetting the fixed per-transaction fee, which punishes low-priced items — a key reason very cheap digital products underperform.
- Averaging channels together so a profitable channel subsidizes a losing one invisibly.
- Using revenue-based LTV against a fully loaded CAC (apples vs. oranges), inflating LTV:CAC.
- Ignoring refunds, replacements, and chargebacks — POD and physical goods always have some.
- Treating the 3:1 LTV:CAC heuristic as a guarantee rather than a screening rule.
- Pricing from competitor prices instead of from your own cost stack.
- Reading blended churn or CAC while cohorts diverge underneath. Fix: tag customers by month and channel from the first sale and read the newest cohort separately — it is the current business
- Letting a losing channel run because "it brings exposure" with no flow-through measurement. Fix: either track how many of its buyers reach a profitable layer, or classify it honestly as a cost and cap it
- Recomputing the model only when something feels wrong. Fix: the monthly review runs on the calendar, and the pre-written decision rules — not the mood of the month — dictate the actions

## Going deeper

**Contribution margin vs. gross margin.** Accounting gross margin typically loads in costs (some production overhead, some labor) that contribution margin excludes. For a solo POD business the contribution view is the operational one — it answers "what does one more sale do to the bank account?" — but when comparing against published benchmarks or preparing numbers for a lender or accountant, state which margin you are quoting. Quoting contribution where a benchmark assumes gross margin flatters the business in exactly the way this manual exists to prevent.

**Sunk costs stay out of unit decisions.** The money already spent designing the workbook or building the channel is sunk: it belongs in the project's total verdict, never in the per-unit math of whether to sell one more copy or keep a channel open. A channel with positive contribution is worth running even if the project as a whole has not yet repaid its setup costs; a channel with negative contribution is not rescued by how much was spent building it.

**Price elasticity, handled humbly.** The stress test at ±20% shows arithmetic sensitivity, not demand sensitivity: it cannot tell you how many fewer buyers a higher price produces. The only honest elasticity evidence for a small catalog is an actual price change observed over enough orders, read against the cohort and channel tags — one more reason the instrumentation precedes the experiments.

**Edge case — free shipping.** "Free shipping" is a price structure, not a gift: the shipping cost moves into the product price, where it also raises the base on which percentage fees are computed. Model both structures (shipping charged vs. baked in) per channel; marketplaces that reward free-shipping listings in search may still make the baked-in structure the better contribution once conversion differences are measured — measure, don't assume.

## Sources

- *Financial Intelligence for Entrepreneurs* — Karen Berman & Joe Knight (margin, variable vs. fixed costs, break-even).
- *The Lean Startup* — Eric Ries (innovation accounting; cohort-based measurement).
- *Lean Analytics* — Alistair Croll & Benjamin Yoskovitz (choosing the metric that matters per business model).
- David Skok's SaaS metrics writings — the standard popular reference for CAC, LTV, and payback definitions in subscription businesses.
- Stripe and Etsy official fee documentation (current processing and marketplace fee structures — always verify against the live fee pages before pricing).

## Tested vs hypothesis

- **Established practice:** the formulas above are standard managerial accounting and are arithmetically exact given correct inputs; per-channel separation and contribution-based LTV are textbook practice in the sources named.
- **Hypothesis for this project:** the actual input values — POD print cost at the chosen spec, real shipping cost to buyers, achievable CAC from social content for a children's workbook, and subscriber lifespan. None of these is known until the pilot sells; the manual's job is to make the first real numbers immediately interpretable when they arrive.


---

## Adendo de auditoria e padronização — Athena — 2026-11-17

**Manual:** MANUAL_105  
**Status:** DOCUMENTADO / AUDITADO — NÃO TESTADO / NÃO CERTIFICADO.  
**Origem:** parecer de auditoria registrado em comentário do arquivo original no Google Drive.  
**Escopo:** consolidação documental; não constitui instalação, execução de ferramenta, homologação ou aprovação para publicação.

### Ajustes específicos recomendados

Construir planilha por SKU/canal com receita líquida de impostos quando aplicável, taxas de plataforma e pagamento, custos variáveis (impressão, frete subsidiado, IA, suporte, reembolsos), margem de contribuição, CAC, payback e LTV estimado. Declarar unidades, período, premissas e fonte de cada custo; não confundir faturamento, margem e caixa.

### Teste de aceite a executar

Aumentar frete, taxas e reembolsos em cenário de estresse e recalcular contribuição e payback; impedir decisão positiva quando custos ou volumes essenciais estiverem ausentes.

**Evidência necessária:** entrada, saída, resultado observado, logs ou comprovantes, data, responsável e artefato reproduzível. Sem evidência, registrar **NOT VERIFIED**, nunca aprovação.

### Pendências para certificação operacional

- Definir contratos de entrada/saída, validação, erros, limites, autorização e critérios de aceite.
- Revalidar políticas, preços e fontes oficiais com data; distinguir fatos, decisões confirmadas, hipóteses e exemplos históricos não revalidados.
- Conferir licenças, privacidade, consentimento, tratamento fiscal e segregação de dados conforme o contexto.
- Executar testes em sandbox, arquivar evidências e submeter à revisão independente.
- Exigir autorização explícita antes de publicar, contratar, cobrar, gastar ou executar ações irreversíveis.
- Preservar versão anterior e histórico; nenhum resultado citado no manual se torna certificado por este adendo.
