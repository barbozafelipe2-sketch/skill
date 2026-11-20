---
name: manual-114-meta-ads
description: "Manual interno Olympus: Meta Ads. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1MPrrmA7lZHAZDc6ZmYhTgtxBh3kaEGap/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

# Meta Ads

## Why it matters

Meta is where Felipe's discovery already happens. His Instagram accounts carry the audience for all three projects — Olympus Adventures (children's workbook), Blue Blood (adult sci-fi saga), and Hercules Hub (fitness) — and Meta Business Manager is already connected in his stack. Paid Meta campaigns are the amplifier for that organic funnel, not a substitute for it. They matter only at the right moment: Felipe's standing rule is that no scaled ads run before a corrected physical proof of the product exists and the checkout has been tested end to end (his Gate 2 rule). An ad that sends a parent to a broken checkout or an unproven book burns money and trust at the same time. Used after the gate, Meta Ads turns the workbook's social proof into controlled, measurable sales and retargets the warm audience the organic content already built.

## Core principles

- The creative is the targeting. Meta's delivery system reads the image, video, and copy to decide who sees the ad; a clear demo of the product out-performs a clever audience stack.
- One campaign, one job. Prospecting, retargeting, and existing-customer campaigns have different economics and must not share a budget or a success metric.
- Feed the system clean conversion signals. The Meta Pixel and, where possible, the Conversions API should record the real purchase event on Felipe's own checkout, deduplicated, so optimization learns from buyers, not clicks.
- Respect the audience reality of his products. The workbook is bought by parents and grandparents, never targeted at children; child-directed content also loses comments and end screens, so ads speak adult-to-adult about a children's product.
- Test in small, structured batches. Change one variable at a time — hook, format, or offer — and keep a written log, the same evidence discipline used everywhere else in the Olympus.
- Budget follows proof, in stages. Test budget buys information; scale budget is released only against reconciled orders. The two are different decisions with different evidence bars, and merging them ("it feels like it's working, let's push") is how small tests become expensive lessons.
- The landing page is part of the ad. Meta sends the click; the page makes the sale. An ad whose promise and the page's first screen disagree converts at a fraction of its potential — audit the click's whole path (ad → page → checkout) as one artefact before blaming any single element.
- Frequency is a health metric, not a vanity one. A small retargeting pool shown the same creative too often stops seeing it and starts resenting it; watch frequency and rotate proof creative before performance decays, rather than after.

## Step-by-step playbook

1. Verify the foundations in Business Manager: correct ad account ownership under Felipe's own business, payment method, domain verification for the sales domain, and aggregated events configured.
2. Install the Meta Pixel on the checkout and product pages; add the Conversions API through the platform's supported integration when available, and confirm the Purchase event fires once per real order with value and currency.
3. Reconfirm Gate 2 before any spend: physical proof approved, checkout tested with a real end-to-end order, refund path known.
4. Build the prospecting campaign with a Sales objective, broad location and age targeting for the buyer (parents/grandparents), and let creative do the segmentation; keep interest stacks as a separate test cell, not the default.
5. Produce three to five creative variants from proven organic material: the page-demo Reel that already earned sends, the cover carousel, a short problem-solution clip. First three seconds carry the hook.
6. Build the retargeting campaign separately: video viewers, profile engagers, and site visitors who did not purchase, with a shorter, proof-heavy creative (inside pages, answer-key quality, print quality).
7. Set a fixed test budget and a kill rule in advance: a variant that spends the test amount with no add-to-cart or purchase signal is paused, not debated.
8. Read results in Ads Manager against the checkout's own records, not platform numbers alone; reconcile attributed purchases with actual orders before scaling anything.
9. Scale only winners, gradually, and only while the product and checkout stay inside what Gate 2 approved; any change to price, format, or fulfillment restarts the gate.
10. Log every test — date, creative, audience, spend, orders — in the project tracker so the next launch starts from evidence, not memory.
11. Audit the click path end to end before the first scale decision. On a phone: tap the ad, land on the page, read the first screen against the ad's promise, complete a purchase. Any mismatch, slow load, or surprise (shipping appearing late, a format different from the ad's) is fixed before more budget — paid traffic amplifies page defects exactly as efficiently as it amplifies good pages.
12. Plan the creative refresh cadence in advance. Winning creative decays as the audience saturates; the refresh pipeline (next organic winners promoted to ads, new proof angles from real buyer questions) is scheduled alongside the campaigns, so a fatigued winner is replaced from evidence rather than replaced in a panic with untested material.

## Checklist

- Business Manager, ad account, and payment method are under Felipe's own business
- Domain verified and Purchase event tested end to end with a real order
- Gate 2 confirmed: physical proof approved and checkout tested
- Prospecting and retargeting campaigns are separate, each with one objective
- Creative variants come from proven organic posts, hook inside three seconds
- Kill rule and test budget written down before launch
- Platform results reconciled against actual checkout orders
- Test log updated with dates, spend, and outcome per variant
- Test budget and scale budget decided as separate decisions with separate evidence bars
- Click path audited on a phone (ad promise = page first screen = checkout total) before scaling
- Retargeting frequency monitored; proof creative rotated before decay
- Creative refresh pipeline scheduled from proven organic winners

## Worked example

Olympus Adventures, Book 01 pilot. Organic comes first: the cover-reveal carousel and the page-demo Reels run on the dedicated Instagram page, and the demo that earns the most sends becomes the lead ad creative. Gate 2 then gates the spend: the corrected interior proof is approved, the POD link and own checkout pass a real test order. Only then does a Sales campaign launch to parents in the launch market, with the demo Reel as creative one, the cover carousel as creative two, and a short "look inside" clip as creative three. A separate retargeting campaign follows page visitors and 75% video viewers with the answer-key and print-quality proof. Every attributed sale is checked against the POD order list before the budget moves.

**Variation — the same discipline on a service offer (Hercules Hub).** A fitness program changes the conversion event (a signup or application rather than a POD order) and the proof (member results and program structure instead of print quality), but the architecture holds: organic content first proves the creative, the checkout-equivalent (the program's signup and payment path) is tested end to end before spend, prospecting and retargeting stay separate, and the kill rule is written before launch. The instructive difference is the signal ladder's top rung: a service's real conversion is the second month's retention, so the campaign's verdict waits for it — scaling on signups alone would repeat, with ads, the subscription mistake of judging by the first charge.

## Templates & cheat sheet

Naming convention: `Project_Objective_Audience_Creative_Date` (e.g., `OA_Sales_BroadParents_DemoReel_2026-12`).

Creative test matrix — rows: hook (question, demo, result), format (Reel, carousel, single image), proof (inside pages, key, physical copy); test one row change per cell.

Signal ladder: view → profile visit → link click → add to cart → purchase; diagnose a failing campaign by finding the first rung where the drop happens.

**Test log (template)**
| Date | Campaign / creative | Audience | Spend | Signal reached (ladder rung) | Orders (reconciled) | Decision (kill / iterate / scale) |
|---|---|---|---|---|---|---|

**Pre-scale gate (all true before budget increases)**
- Winner identified on reconciled orders, not platform attribution alone
- Click path audited on mobile this week
- Product, price, and fulfillment unchanged since Gate 2 (or the gate re-run)
- Retargeting frequency inside the healthy range set for the test
- Refresh creative ready to replace the winner when it fatigues

## Common mistakes

- Boosting posts from the app instead of building structured campaigns in Ads Manager
- Advertising before the product proof and checkout pass Gate 2
- Targeting children for a children's product instead of the adults who buy it
- Judging by platform-attributed sales without reconciling real orders
- Running prospecting and retargeting in one campaign with one budget
- Scaling a winner whose creative promises something the product page does not show
- Merging the test and scale decisions — raising budget on a feeling before orders reconcile. Fix: scale only against the checkout's own records, per the pre-scale gate
- Letting one creative run until the retargeting pool is saturated and hostile. Fix: watch frequency and rotate proof creative on a schedule, not on a collapse
- Diagnosing a page problem as an ad problem (or the reverse). Fix: audit the whole click path as one artefact before changing either end

## Going deeper

**Attribution windows and honest reading.** Meta's attributed conversions depend on the attribution window and on modelled data where tracking is limited; the same campaign can look profitable in Ads Manager and marginal in the order book. This operation's rule — reconcile against real orders before any scale decision — is the whole defence. Where the two disagree, the order book wins for money decisions, and the platform view is used only for relative comparisons between creatives run under identical settings.

**Creative is a research program, not a lottery.** Each test cell answers a question (does the demo hook beat the question hook for this audience?) and the log preserves the answer. Over a launch season this builds the project's real asset: a ranked library of proven hooks and proof angles for this specific audience, reusable for every later volume — the paid-media equivalent of the SOP library, and the reason test discipline compounds while boosted posts evaporate.

**Edge case — advertising a children's product inside adult rules.** Beyond targeting the buyer, the creative itself must respect the platform's rules for content appealing to children and the project's own ethics: the child in the creative is shown using the product as a parent would film it, claims speak to the adult's decision (learning goals, print quality, screen-free time), and nothing in the ad asks the child to want, click, or persuade. When a winning organic post crosses that line, it does not become an ad — organic reach does not launder an off-policy creative.

**The account is an asset with a compliance history.** Ad accounts accumulate standing: a history of approved ads, resolved disapprovals, and clean payments makes later reviews smoother, while policy strikes persist and compound. This is one more reason the account runs only first-party, on-policy campaigns — a rejected ad is a cost, but a restricted account during launch week is a catastrophe with no appeals timeline that respects the launch calendar. Creative review against the advertising policies happens at the drafting stage, inside the production checklist, not at the moment Ads Manager objects.

## Sources

Meta for Business Help Center and Meta Ads Help (campaign structure, objectives, Advantage tools, Pixel and Conversions API documentation); Meta Ads Guide (formats and specifications); Instagram Help Center (branded content and commerce policies). All mechanics above follow the official documentation; no performance figures are quoted because none are needed to run the process.

## Tested vs hypothesis

Tested in Felipe's operation: organic-first creative selection (the @hub.hercules workflow showed tooling limits and approval discipline before any paid step), the Gate 2 rule itself, and reconciliation of platform numbers against real records. Hypothesis: that Meta prospecting to parents converts profitably for the workbook at pilot scale — unproven until the first gated test runs with real orders, and any expectation about costs or returns before that test is a heuristic, not a fact.


---

## Adendo de auditoria e padronização — Athena — 2026-11-17

**Manual:** MANUAL_114  
**Status:** DOCUMENTADO / AUDITADO — NÃO TESTADO / NÃO CERTIFICADO.  
**Origem:** parecer de auditoria registrado em comentário do arquivo original no Google Drive.  
**Escopo:** adendo documental, sem substituir o manual, executar ferramentas, instalar skill ou afirmar validação em produção.

### Ajustes específicos recomendados

Estabelecer autorização e teto de orçamento, deduplicação pixel/CAPI, consentimento, segmentação permitida, biblioteca de criativos e critérios de parada; ROI só com receita reconciliada.

### Teste de aceite a executar

Evento browser e server com mesmo event_id conta uma conversão; teto de gasto atingido pausa campanha.

**Critério de evidência:** registrar entradas, saídas, resultado observado, logs, data, responsável e artefato verificável; ausência de evidência implica **NOT VERIFIED**, não aprovação.

### Pendências para certificação operacional

- Especificar schemas de entrada e saída, validação, erros, limites, permissões e critérios de aceite.
- Revalidar fontes oficiais com datas e distinguir regras atuais de hipóteses e decisões anteriores.
- Verificar consentimento, privacidade, licenças, políticas aplicáveis e segregação de públicos.
- Executar testes em sandbox, documentar evidências e obter revisão independente.
- Exigir autorização explícita antes de publicação, contratação, despesas ou ações irreversíveis.
- Preservar histórico, original e aprovação do proprietário; resultados históricos citados no manual exigem evidência própria antes de serem tratados como certificados.
