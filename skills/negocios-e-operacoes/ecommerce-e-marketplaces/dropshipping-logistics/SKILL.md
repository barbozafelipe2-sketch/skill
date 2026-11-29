# SKILL-SL-064 — Dropshipping Logistics

- **ID:** SKILL-SL-064
- **Fonte:** Skills Library (Hermes) — manual local `Dropshipping Logistics`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Govern the logistics of any supplier-ships, zero-inventory venture Felipe runs: vet suppliers in writing, sample on the worst lane before listing, publish honest buffered delivery windows built from the four separate clocks (processing, line-haul, customs, last-mile), design the returns flow before the first sale, and monitor supplier performance weekly — because Felipe is the seller of record and owns every outcome he does not control.

## Quando usar (gatilho)
When vetting a dropshipping supplier, writing shipping/returns policy for a supplier-shipped product, setting delivery windows per market, configuring tracking and customer messaging, reviewing supplier performance, handling returns and defects, or planning a product's exit.

## Quando NÃO usar

- Prometendo 'envio rápido' sem número — a janela se publica como faixa com buffer, montada dos quatro relógios (processamento, transporte internacional, alfândega, última milha).
- Listando pra um mercado cuja lane ainda não foi amostrada — input desconhecido significa mercado não vendido ainda.
- Culpando o fornecedor pro cliente — o Felipe é o seller of record; a falha do fornecedor é dele perante o comprador.
- Usando o endereço de casa do Felipe como destino de devoluções — a rota de returns se desenha antes da primeira venda, sem endereço residencial.

## Entradas
- Supplier candidates with fulfillment locations and stated processing times
- Destination markets to serve (US first for Felipe) and carriers' published service standards
- The storefront's checkout and automated email capability for tracking and cadence messages
- Current FTC Mail/Internet Order Rule guidance and the channel's seller policies

## Saídas
- A vetted supplier with written answers on processing, lost parcels, and defects — or a documented walk-away
- Per-lane published delivery windows built from the four clocks plus buffer
- Published shipping, returns, and replacement policies reachable before checkout
- A weekly supplier scorecard with a defined pause rule, and a monthly return cause-code review
- A backup source or delist plan for every hero product

## Procedimento
1. Vet the supplier: business registration, years operating, fulfillment location(s), average processing time (before the carrier even sees the parcel), packaging quality, and whether they offer branded or neutral packaging. Ask how they handle lost parcels and defective items — in writing. A supplier who will not put processing times and defect handling in writing is answering the question: walk away before the sample order.
2. Order samples: buy the exact SKU at retail through a normal customer path, to the farthest market Felipe intends to serve — the worst lane sets the honest window. Record processing days, transit days, tracking quality, packaging condition, and product match against the listing photos.
3. Map the shipping lanes: for each destination market, establish the realistic delivery window from the sample orders and the carrier's published service standards. Build it as processing (supplier's normal case) + line-haul transit + customs allowance where applicable + last-mile + a buffer of 2–3 days, published as a range ("X–Y business days"), never as the best case. If any input is unknown, the lane is not sold into yet.
4. Write the policies before the first sale: shipping page (who ships, from where, window per region), returns page (window, who pays return shipping, refund timing), and a defective/damaged replacement rule — including returns routing that is not Felipe's home address. Publish them where a buyer can find them before checkout, and read each as the angriest plausible customer.
5. Connect tracking to the customer: every order gets a tracking number emailed automatically; no silent gap between payment and first tracking scan.
6. Set the communication cadence: confirmation at purchase (with the honest window repeated), a notice when the order enters processing, tracking at first scan, and a delivery follow-up that asks about the product while a defect can still be fixed quietly. Each message is short, factual, and carries the order number.
7. Monitor weekly on a supplier scorecard: processing days (target vs actual), on-time delivery %, defect reports per 100 orders, support tickets per 100 orders. A supplier degrading on any two metrics gets paused.
8. Run the return flow as designed: log every return and defect with its cause code (LATE · DAMAGED · WRONG · NOT-AS-DESCRIBED · CHANGED-MIND · LOST). Two consecutive months of the same code on one product triggers a listing fix, a supplier conversation, or a delist. Review monthly — the cause codes are the supplier's real report card.
9. Plan the exit per product: keep a second source or a delist decision ready for every hero product; single-supplier dependence is a standing risk.

## Ferramentas/permissões
Carrier published service standards (USPS, UPS, FedEx), the storefront platform's fulfillment and automated-email tooling, and FTC guidance; no specific tool is mandated — this is primarily a procedural discipline.

## Limites e riscos
- Felipe is the seller of record: the supplier's failure is legally and reputationally his; "the supplier did it" is never an acceptable customer answer.
- Disclosure is not optional: hiding a long international transit time behind vague wording is a policy violation, not a tactic; never write "fast shipping" without a number next to it.
- Margins must survive the bad week: the margin must absorb one refund plus one reshipment per ten orders.
- The supplier-ships pattern is tested in Felipe's operation only via print-on-demand books; a third-party merchandise line holding the same standard is a hypothesis until sample orders produce real processing and transit numbers.

## Critérios de aceite
- Supplier vetted in writing: registration, fulfillment location, processing time, lost/defective policy
- Sample order placed, received, timed, and inspected before listing — on the worst lane to be served
- Delivery window per region written as a buffered range, with the four clocks summed
- Shipping, returns, and replacement policies published and reachable before checkout
- Automatic tracking email configured for every order; no silent gap after payment
- Customer message cadence set: confirmation, processing, tracking, delivery follow-up
- Margin survives one refund plus one reshipment per ten orders
- Supplier scorecard reviewed weekly; pause rule defined
- Returns logged with cause codes and reviewed monthly
- Backup source or delist plan exists for every hero product

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
