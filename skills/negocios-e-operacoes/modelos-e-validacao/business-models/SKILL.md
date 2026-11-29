# SKILL-SL-044 — Business Models

- **ID:** SKILL-SL-044
- **Fonte:** Skills Library (Hermes) — manual local "Business Models"
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Compare and design business models on evidence — revenue type, margin structure, who owns the customer, what repeats, what breaks — by drawing the revenue stack (acquisition, core, retention), running unit economics per layer, and testing the riskiest assumption with a narrow real-money pilot judged by repeat purchase.

## Quando usar (gatilho)
- A new venture, product, or channel is proposed and its model needs evaluation
- Choosing between own link vs. marketplace, one-off vs. subscription, or stacking layers
- A pilot is being designed, or an existing model is underperforming and needs an audit
- A quarterly portfolio review across Felipe's businesses

## Quando NÃO usar

- Pra produto sem canal nem mecânica de pagamento — sem as três pernas (valor criado, entregue e pago) é hobby, não modelo.
- Com modelo que exige venda ao vivo diária, lançamentos constantes ou equipe — incompatível com operação de uma pessoa, por melhor que seja a margem.
- Tratando audiência alugada como ativo — toda camada alugada precisa alimentar uma superfície própria.
- Escalando antes do piloto com dinheiro real — o veredito do modelo é a segunda compra, não a venda de lançamento.

## Entradas
- The customer and the job they pay for
- Candidate product shapes (one-off product, subscription, bundle, license, service)
- Current official vendor terms per channel (fees per sale)
- Unit economics inputs per layer (contribution, CAC, LTV, churn — from the Unit Economics manual)

## Saídas
- A one-page model canvas per business (customer/job, offer and shape, channels and customer ownership, revenue type, top costs, riskiest assumption, pilot and verdict metric)
- A revenue stack with each product assigned to exactly one layer, plus per-layer unit economics
- Written kill criteria and a dependency map with a fallback answer per single point of failure

## Procedimento
1. Name the customer and the job: who pays, for what outcome, how often.
2. Map the value proposition to a product shape: one-off product, subscription, bundle, license, or service; write the alternatives down — the first shape imagined is rarely the best.
3. Choose the channel and price the ownership trade: own link (control, no traffic) vs. marketplace (traffic, fees, rented customer) vs. both with distinct jobs; record each channel's cost per sale from the vendor's current official terms.
4. Draw the revenue stack: acquisition layer (what a cold customer buys first), core layer (the repeat purchase), retention layer (subscription, club, series); assign every product to exactly one layer.
5. Run the unit economics per layer (contribution, CAC, LTV, churn) before committing production time; a layer that cannot clear its costs is redesigned or cut on paper.
6. Identify the riskiest assumption (conversion, retention, print cost, reach) and design the smallest test that measures it with real money.
7. Launch the pilot narrow: one product, one channel, one audience; measure the assumption, not vanity reach.
8. Decide by the second purchase: retention and repeat purchase are the model's verdict; expand what repeats, fix or kill what only sold once.
9. Add layers in order of proven demand — the subscription after the book sells, the marketplace after the own link converts — each addition justified by a measured gap.
10. Write the kill criteria before the pilot launches: the verdict metric, its floor, and the sample size or period after which a miss ends the pilot.
11. Map the model's dependencies and single points of failure: for each layer, list what it depends on that you do not control (a POD vendor, a payment processor, a platform's search, a social algorithm) and what you would do if it changed terms or disappeared.
12. Review quarterly: which layer earns, which leaks, which assumption changed; reallocate production time to the earning layer.

## Ferramentas/permissões
- Business Model Canvas vocabulary (Osterwalder & Pigneur / Strategyzer)
- Vendor official documentation for channel terms and fees (BookVault, Lulu, Etsy, Stripe) — always checked live, never quoted from memory

## Limites e riscos
- A business model must cover all three legs — value created, delivered, and paid for; a product with no channel or payment mechanic is a hobby
- Fit the model to the operator: a model needing daily live selling, constant launches, or a team is a bad model for a one-person operation regardless of margins; estimate the weekly operating burden before the revenue
- A rented audience is not an asset: every rented layer must feed an owned surface
- Hypothesis, not proven: that a subscription priced near the book's price retains families past the second charge, that Etsy's discovery justifies its layer, and that the portfolio shares enough operations to beat focus on one

## Critérios de aceite
- Customer and job named for every offer
- Product shape chosen from written alternatives, not default
- Channel ownership trade priced per sale from current official vendor terms
- Revenue stack drawn: acquisition, core, retention layers each with one job
- Unit economics run per layer before production is committed
- Riskiest assumption identified and a real-money pilot designed for it
- Pilot launched narrow: one product, one channel, one audience
- Verdict metric defined as repeat purchase / second charge, not launch sales
- Quarterly model review scheduled
- Weekly operating burden of the model estimated and sustainable for one operator
- Failure mode of each layer named in writing
- Kill criteria for the pilot written before launch (metric, floor, sample size or period)
- Dependency map drawn per layer, with a fallback answer for each single point of failure

---

## Anexo fundido — `servicos-locais-operacao-marketing-e-precificacao` (fusão 2026-11-20, auditoria de skills)

Anexo de fontes e casos do Radar (ex-SKILL-RAD-10): a síntese de serviços locais — Diagnóstico 4L (Mike Andes) e a ficha de precificação de limpeza (Angela Brown) — vive neste anexo como camada de APLICAÇÃO da skill de modelos de negócio à frente de Miami. A skill executável de pricing continua sendo `pricing-strategy`.

Texto preservado da skill fundida:

# SKILL-RAD-10 — Serviços locais: diagnosticar com o framework 4L e precificar limpeza por ficha

- **ID:** SKILL-RAD-10
- **Fonte:** Radar de Criadores — biblioteca temática, capítulo 10 — Serviços locais — operação, marketing e precificação
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Capacitar a operar e precificar negócios de serviços locais com dois métodos complementares: (1) o Diagnóstico 4L (Business Turnaround) — levantar os números reais da empresa, classificar o gargalo entre Liquidez, Leads, Labor e Liderança e montar um plano de virada de 6 semanas na restrição principal; e (2) a precificação de empresa de limpeza por ficha — âncora regional, menu com preço por item, pacotes separados, preço definido pelo walkthrough e defesa por valor, com orçamento automatizado via software de booking.

## Quando usar (gatilho)
- Ao diagnosticar a própria operação de serviços locais do Felipe em Miami, ou ao avaliar prestadores/parceiros.
- Ao montar a tabela de preços e os pacotes da oferta de limpeza recorrente + turnover de STR (nicho nº 1 do plano de Miami).
- Quando uma empresa de serviços fatura alto mas não gera caixa/lucro.

## Entradas
- Os números reais da empresa: receita ano a ano, P&L, balanço e dívida — sem números, não há plano.
- A taxa de limpeza da região (âncora local) e a lista de serviços/extras oferecidos.
- Acesso ao imóvel para o walkthrough que define a condição real.

## Procedimento
1. **Levante os números reais primeiro:** receita ano a ano, P&L, balanço e dívida, abertos e conferidos. Dono de empresa de US$1M que não conhece os próprios KPIs é o caso típico de travamento.
2. **Classifique o gargalo pelo framework 4L:** o crescimento trava por falta de **Liquidez**, de **Leads**, de **Labor** (mão de obra) ou de **Liderança**. O plano ataca a restrição principal identificada.
3. **Teste a precificação contra os custos:** subpreço crônico é o vilão recorrente — no episódio registrado, +20% de preço ≈ 2× o lucro. Como referência de marketing saudável, ~4% da receita numa operação em crescimento.
4. **Resolva a baixa estação com geração de leads,** não com "modo shutdown".
5. **Monte o plano de virada de 6 semanas** focado na restrição principal diagnosticada.
6. **Para limpeza, parta da taxa da região** como âncora — nunca da renda do cliente.
7. **Monte a ficha como menu cristalino:** cada serviço e cada extra (dentro da geladeira, janelas, lavanderia) com preço individual; separe os pacotes (rotina, deep clean, extras) em vez de embutir tudo num valor só.
8. **Deixe o walkthrough mandar no preço:** precifique pela condição real vista no local.
9. **Defenda o preço por valor e por ficha:** "você cobra caro" se responde com o escopo, não com desconto.
10. **Automatize o orçamento:** transforme a ficha em "carrinho" no site com software de booking (ZenMaid, Launch27, Service Autopilot).

## Saídas
- Diagnóstico 4L com o gargalo nomeado e plano de virada de 6 semanas na restrição principal.
- Ficha de preços de limpeza com âncora regional, menu por item, pacotes separados e orçamento via software de booking — gabarito para a tabela da oferta de Miami.

## Ferramentas/permissões
Software de booking citado no capítulo: ZenMaid, Launch27, Service Autopilot. O restante é conhecimento procedimental (levantamento de P&L/balanço/dívida e montagem da ficha).

## Limites
- O formato do Business Turnaround foi confirmado nas transcrições públicas de episódios irmãos da série; o episódio-âncora é de empresa de landscaping (Augusta Lawn Care, franquia com 200+ localidades) — a transferência do diagnóstico para outros serviços locais é aplicação do framework, não dado do episódio.
- Os números de referência (+20% de preço ≈ 2× o lucro; marketing ~4% da receita) são do caso/episódio registrado, não garantias para outra operação.
- O vídeo-âncora de Angela Brown foi selecionado como episódio de método do canal; o vídeo mais assistido dela (técnica doméstica) foi reprovado no filtro e não faz parte desta skill.

## Critério de pronto/teste
- O diagnóstico nomeia um único gargalo principal entre os 4L, sustentado pelos números levantados.
- A ficha de limpeza tem preço individual para cada serviço/extra, pacotes separados e regra de walkthrough definida — nenhum preço "chutado por hora".
- O plano de virada tem horizonte de 6 semanas e ataca a restrição diagnosticada.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
