# SKILL-SL-038 — Print-on-Demand (BookVault & Lulu)

- **ID:** SKILL-SL-038
- **Fonte:** Skills Library (Hermes) — manual local `Print-on-Demand (BookVault & Lulu)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Run print-on-demand sold through Felipe's own link (BookVault and Lulu as vendors) as an operating discipline: edition defined once, imprint-owned ISBN, dated live print-cost quotes, spec-built files with exact spine, price set from contribution, physical proof before the link opens, author copies as a separate supply line, and distribution as a separate decision.

## Quando usar (gatilho)
- Launching or re-pricing any POD edition through his own link/checkout or Etsy (Olympus Adventures model).
- Comparing BookVault vs. Lulu for an identical spec, or preparing a fallback vendor.
- Ordering proofs/author copies, handling a failed proof or defective copy, or reconciling a first sales cycle.

## Quando NÃO usar

- Abrindo o link de venda antes da prova física aprovada — prova reprovada bloqueia o link; preview de tela não é prova.
- Precificando de memória ou pelo custo do concorrente — preço sai da cotação viva e datada dos dois fornecedores pro spec idêntico, contra o piso de contribuição do Felipe.
- Reusando lombada ou cotação após mudar páginas, papel ou cor — mudança de spec é evento de edição nova: lombada nova, cotação nova, prova nova.
- Esperando que o POD traga tráfego — POD é contrato de fulfillment, não vitrine; tráfego e conversão seguem trabalho do Felipe.

## Entradas
- Edition spec: trim, paper, color, page count.
- ISBN registered under Felipe's imprint.
- Both vendors' current calculators/documentation (quotes are dated and expire) and Felipe's approved contribution floor.
- Approved art, versioned print files (version, date, one-line change note; exactly one version marked current per vendor).

## Saídas
- An edition record with dated vendor comparison, versioned print files, approved proof sign-off, a live sales link mapped to the fulfilling vendor per channel, an author-copy reorder point, and first-cycle reconciliation.

## Procedimento
1. Define the edition once: trim, paper, color, page count — every downstream file, price and proof depends on it.
2. Register the ISBN under Felipe's imprint before files are finalized.
3. Get live print costs from both vendors: enter the exact spec into BookVault's and Lulu's current calculators and record dated quotes side by side, including shipping to the primary market and stated production/delivery times.
4. Build the interior PDF to the chosen vendor's spec (page size, margins, bleed, embedded fonts, print-grade images); if both vendors carry the book, build to the stricter spec or keep one file per vendor.
5. Build the cover as a single wraparound file (back + spine + front) using the vendor's spine calculation for the exact paper and page count; never reuse a spine across page-count changes.
6. Set the price from the quote, not from competitors: price − print cost − channel costs = contribution; check it against Felipe's floor before publishing the link.
7. Order and audit a physical proof in inspection order: trim/margins → page order → color vs. approved art → binding/spine → counted content → barcode.
8. Fix and re-proof if the fix touches layout or color; only then open the sales link. A failed proof blocks the link — log the finding with a photograph, isolate file vs. vendor cause, and prove the corrected state.
9. Connect the link to the storefront (own page/checkout and Etsy) and record which vendor fulfills which channel.
10. Decide distribution separately: if vendor distribution into Amazon/bookstores is on, record the different margin and confirm the listing matches the own-link edition.
11. Set an author-copy rhythm: a standing reorder point (e.g. stock below next month's subscriber count) so club treats never wait on a print queue; author copies are print cost + shipping, no royalty, kept separate from retail fulfillment.
12. Review quarterly: re-run both calculators and re-proof after any vendor paper or process change.
13. Place a test order through the live link, exactly as a customer would, at full price to a real address; confirm the correct vendor fulfills it, tracking appears, and the arriving copy matches the approved proof — any mismatch pauses sales until the cause is found.
14. Set the damaged-and-defective procedure before it is needed: per vendor, how a mis-trimmed/mis-bound/damaged copy is reported, what evidence is required, and who contacts the customer — executable from the record alone.
15. Reconcile the first sales cycle: compare quoted vs. invoiced print cost per order and expected vs. received contribution; investigate any variance before the next price or promotion decision.

## Ferramentas/permissões
nenhuma ferramenta específica — conhecimento procedimental (usa calculadoras e documentação oficiais atuais de BookVault e Lulu)

## Limites e riscos
- POD is a fulfillment contract, not a storefront: traffic and conversion remain Felipe's job.
- Never price from memory or a competitor's cost; never treat screen preview as proof; never open the link before the physical proof is approved.
- Changing page count, paper or color is a new edition event (new spine, new quote, new proof); the customer-facing delivery promise comes from the vendor's realistic performance, not its best case.

## Critérios de aceite
- Edition record fixed (trim, paper, color, page count); ISBN owned by Felipe's imprint and recorded.
- Dated print-cost quotes pulled from both vendors for the identical spec; interior PDF built to vendor spec; wraparound cover built to the exact spine width for this paper and page count.
- Price set from live quote with contribution above Felipe's floor; physical proof ordered, inspected and approved before the link opens.
- Sales link live and mapped to the correct fulfilling vendor per channel; distribution into retailers decided and recorded as a separate switch.
- Author-copy reorder point set; test order placed through the live link and compared against the approved proof on arrival.
- Damaged/defective reporting procedure recorded per vendor before sales open; first-cycle reconciliation done (quoted vs. invoiced print cost, expected vs. received contribution); print files versioned with exactly one version marked current per vendor.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
