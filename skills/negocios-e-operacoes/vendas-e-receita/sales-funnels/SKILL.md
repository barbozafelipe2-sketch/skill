# SKILL-SL-052 — Sales Funnels

- **ID:** SKILL-SL-052
- **Fonte:** Skills Library (Hermes) — manual local `Sales Funnels`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a desenhar, instrumentar e depurar um funil de vendas como sequência de pequenos "sins" — descoberta → landing page → checkout → entrega → follow-up → segunda compra/assinatura — medindo a conversão por etapa, corrigindo um gargalo por vez e definindo critérios de revisão e de morte do funil antes da campanha começar.

## Quando usar (gatilho)
- Um projeto precisa converter atenção de conteúdo (Instagram/YouTube) em vendas por um caminho próprio.
- Um funil existente converte mal e é preciso localizar a etapa mais fraca.
- Será lançada uma oferta com captura de e-mail, checkout automatizado e camada de assinatura/upsell.
- Checkouts abandonados precisam de recuperação medida separadamente.

## Quando NÃO usar

- Com escassez falsa ou dark patterns — restrição ética do manual, reforçada em produto infantil: a persuasão mira o pai-comprador com honestidade, sem explorar a criança.
- Despejando tráfego num funil cuja etapa mais fraca está quebrada — corrige-se um gargalo por vez, na etapa mais fraca.
- Com dois CTAs por peça ou etapa não medida — uma etapa só existe se for contada (entrou × avançou).

## Entradas
- Oferta central definida: um produto, um comprador, uma promessa, um preço, em uma frase.
- Camada de descoberta (conteúdo curto) e um lead magnet/entrada de baixo atrito.
- Landing page, checkout e entrega automatizáveis (ex.: pagamento via Stripe e POD).
- Instrumentação capaz de contar, por etapa, quantos entraram e quantos avançaram.

## Saídas
- Funil mapeado e instrumentado por etapa, com taxas de conversão calculadas.
- Landing page com um único CTA, prova, garantia e preço/formato/entrega explícitos.
- Sequência de follow-up e e-mail de recuperação de checkout abandonado.
- Planilha semanal de etapas e o único fix em andamento sobre o gargalo.

## Procedimento
1. **Define the core offer and the buyer.** One product, one buyer persona, one promise, one price. Write it in one sentence before building anything.
2. **Map the stages.** Minimum viable funnel: content/discovery → landing page → checkout → thank-you/delivery → follow-up email sequence → repeat/subscription offer.
3. **Build the discovery layer.** Short-form content engineered for the first 1–2 seconds; each piece ends with one call to action pointing to the next stage — never two CTAs.
4. **Create a lead magnet or low-friction entry.** A free sample (e.g., 2 printable workbook pages) exchanged for an email.
5. **Write the landing page.** Headline = the promise; show the product visually; bullet the outcomes; state price, format, and delivery plainly; add proof and a guarantee; one buy button repeated, no competing links.
6. **Set up checkout and delivery as pure automation.** Payment, file delivery, and the POD order must fire without human touch; the human role is approving creative and handling exceptions only.
7. **Write the follow-up sequence.** 4–7 emails: deliver the lead magnet, tell the story behind the product, handle the top objections, present the core offer, present the subscription. Each email has one job.
8. **Instrument everything.** Record per-stage numbers weekly: views → profile/link clicks → landing page visits → email signups → checkouts started → purchases. Compute each conversion rate.
9. **Fix the bottleneck, one variable at a time.** Change the hook, the page headline, or the price presentation — not all three at once — and compare over a fixed window. Work on the weakest stage only until it is no longer the weakest.
10. **Add the second revenue layer.** Once single purchases convert, offer the subscription/upsell to buyers first, then to the email list, then in content.
11. **Build the abandoned-checkout recovery.** One honest recovery email (what they left, what it costs in total, the guarantee) sent while intent is warm; measure its recovery separately.
12. **Set the funnel's review cadence and kill criteria.** Weekly: stage numbers and the one fix in flight. Per campaign: does this funnel beat its own previous window? Predefine what a failing funnel looks like (e.g., a stage stuck below its floor after two honest fixes).

## Ferramentas/permissões
Ferramentas citadas no item: Stripe (checkout, payment links, entrega automatizada) e documentação oficial de criadores Meta/YouTube para posicionamento de links e limitações de conteúdo child-directed. Nenhuma permissão adicional declarada no item.

## Limites e riscos
- Constraint ética, especialmente em produto infantil: persuasão mira o pai-comprador com honestidade — sem escassez falsa, sem dark patterns; a copy fala com o adulto sem explorar a criança.
- Uma etapa só existe se for medida; sem contagem de entrada vs. avanço, não há etapa.
- Não despejar mais tráfego num funil cuja etapa mais fraca está quebrada.
- Atribuição é humilde: confiar na camada de dinheiro (pedidos, signups com timestamp) sobre a camada de alcance; hipóteses do projeto (conversão de Reels-demo e preço da assinatura) seguem não provadas até existirem números por etapa do piloto.

## Critérios de aceite
- One headline stating the buyer outcome
- Product shown visually in the first screen
- Price, format, and delivery method stated plainly
- Proof: sample pages, reviews, or demo
- Guarantee/refund policy visible
- Exactly one call to action, repeated
- Mobile-checked (most social traffic is mobile)
- Record each stage count
- Compute each conversion
- Identify the single weakest stage
- Ship one fix
- Note the result next week
- Every stage countable (entered vs. advanced) before traffic is sent
- Checkout completed on a phone, one-handed, without help
- Abandoned-checkout recovery email live and measured separately
- Funnel kill criteria written (stage floor + two honest fixes) before the campaign starts
- Post-purchase path drawn through delivery, first use, and the second-purchase offer

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
