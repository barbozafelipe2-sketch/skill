# SKILL-SL-054 — Meta Ads

- **ID:** SKILL-SL-054
- **Fonte:** Skills Library (Hermes) — manual local `Meta Ads`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a rodar campanhas pagas no Meta (Ads Manager) como amplificador do funil orgânico, somente após o Gate 2: fundações verificadas no Business Manager, Pixel/Conversions API com evento Purchase real, campanhas de prospecção e retargeting separadas, criativos vindos de material orgânico comprovado, orçamento de teste com kill rule prévia, reconciliação contra pedidos reais antes de qualquer escala e log de testes.

## Quando usar (gatilho)
- Gate 2 já passou (prova física corrigida aprovada e checkout testado ponta a ponta) e há criativo orgânico comprovado para promover.
- É preciso prospectar compradores adultos (pais/avós) ou fazer retargeting de visitantes/engajadores que não compraram.
- Um vencedor será avaliado para escala gradual de orçamento.
- A frequência do retargeting ou a fadiga de criativo precisa de rotação planejada.

## Quando NÃO usar
- Antes do Gate 2: nunca anunciar sem prova física aprovada e checkout testado ponta a ponta; mudança de preço, formato ou fulfillment reinicia o gate (ver Limites e riscos).
- Para segmentar produto infantil para crianças — o anúncio é dirigido ao adulto comprador (ver Limites e riscos).
- Para escalar com base só na atribuição da plataforma: em divergência, o livro de pedidos reais vence (ver Limites e riscos).

## Entradas
- Conta de anúncios, método de pagamento e domínio de vendas sob o negócio do próprio Felipe, com domínio verificado.
- Pixel instalado e, quando disponível, Conversions API; evento Purchase testado com pedido real (uma vez por pedido, com valor e moeda).
- Gate 2 confirmado por escrito.
- 3–5 variantes de criativo derivadas de posts orgânicos comprovados.

## Saídas
- Campanhas estruturadas e separadas por objetivo (prospecção e retargeting), com convenção de nome `Project_Objective_Audience_Creative_Date`.
- Log de testes com data, criativo, audiência, gasto, pedidos reconciliados e decisão (kill/iterate/scale).
- Decisão de escala tomada somente contra pedidos reais, com click path auditado no celular.

## Procedimento
1. Verify the foundations in Business Manager: correct ad account ownership under Felipe's own business, payment method, domain verification for the sales domain, and aggregated events configured.
2. Install the Meta Pixel on the checkout and product pages; add the Conversions API through the platform's supported integration when available, and confirm the Purchase event fires once per real order with value and currency.
3. Reconfirm Gate 2 before any spend: physical proof approved, checkout tested with a real end-to-end order, refund path known.
4. Build the prospecting campaign with a Sales objective, broad location and age targeting for the buyer (parents/grandparents), and let creative do the segmentation; keep interest stacks as a separate test cell, not the default.
5. Produce three to five creative variants from proven organic material: the page-demo Reel that already earned sends, the cover carousel, a short problem-solution clip. First three seconds carry the hook.
6. Build the retargeting campaign separately: video viewers, profile engagers, and site visitors who did not purchase, with a shorter, proof-heavy creative.
7. Set a fixed test budget and a kill rule in advance: a variant that spends the test amount with no add-to-cart or purchase signal is paused, not debated.
8. Read results in Ads Manager against the checkout's own records, not platform numbers alone; reconcile attributed purchases with actual orders before scaling anything.
9. Scale only winners, gradually, and only while the product and checkout stay inside what Gate 2 approved; any change to price, format, or fulfillment restarts the gate.
10. Log every test — date, creative, audience, spend, orders — in the project tracker.
11. Audit the click path end to end before the first scale decision. On a phone: tap the ad, land on the page, read the first screen against the ad's promise, complete a purchase. Any mismatch, slow load, or surprise is fixed before more budget.
12. Plan the creative refresh cadence in advance. The refresh pipeline (next organic winners promoted to ads, new proof angles from real buyer questions) is scheduled alongside the campaigns.

## Ferramentas/permissões
Ferramentas citadas no item: Meta Business Manager / Ads Manager, Meta Pixel e Conversions API, e documentação oficial Meta for Business Help Center, Meta Ads Help/Guide e Instagram Help Center. Gastos seguem a regra do Gate 2 e a separação entre decisão de teste e decisão de escala.

## Limites e riscos
- Nunca anunciar antes da prova física e do checkout passarem no Gate 2; qualquer mudança de preço, formato ou fulfillment reinicia o gate.
- Produto infantil é anunciado ao adulto comprador, nunca segmentado para crianças; o criativo não pede que a criança queira, clique ou persuada.
- Orçamento de teste compra informação; orçamento de escala só é liberado contra pedidos reconciliados — as duas decisões têm barras de evidência diferentes.
- Atribuição da plataforma (janelas e dados modelados) não decide dinheiro: em divergência, o livro de pedidos vence.
- Hipótese: prospecção Meta para pais converter com lucro na escala piloto do workbook — não provado até o primeiro teste gated rodar com pedidos reais.

## Critérios de aceite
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

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- A hipótese registrada em Limites e riscos (prospecção Meta para pais converter com lucro na escala piloto do workbook) segue não provada até o primeiro teste gated rodar com pedidos reais.
