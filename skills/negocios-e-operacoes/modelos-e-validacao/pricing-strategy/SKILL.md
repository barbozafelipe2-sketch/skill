# SKILL-SL-048 — Pricing Strategy

- **ID:** SKILL-SL-048
- **Fonte:** Skills Library (Hermes) — manual local "Pricing Strategy"
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Set prices from audited costs and contribution math — never from competitor envy or feel: build the true cost stack, compute the cost floor, model candidate prices and formats in parallel on contribution per unit, check the family anchors, and run the chosen price as a testable hypothesis with a threshold and checkpoint.

## Quando usar (gatilho)
- Pricing a new book, format, digital edition, or the subscription club
- Comparing two format/price combinations (e.g., premium color at a higher price vs. standard color at a lower one)
- A cost stack moved (print cost, fees, shipping drift) and prices need revisiting
- A price change is proposed for existing subscribers or a series entry price is being set

## Quando NÃO usar

- Precificando por inveja de concorrente ou por sensação — o preço sai da pilha de custos auditada e da margem de contribuição por unidade.
- Mudando preço, formato e canal ao mesmo tempo — destrói a informação que o teste devia produzir.
- Com desconto reativo fora do calendário escrito — promoção reativa treina a espera e envenena testes de preço futuros.
- Aplicando reajuste a assinante existente sem protocolo — grandfathering ou janela longa de aviso, uma mudança por ciclo, tudo logado.

## Entradas
- Audited supplier numbers: print cost per unit, platform royalty/fee, payment processing, shipping borne by the seller, packaging, returns/replacements allowance
- Candidate formats and prices to model in parallel
- The product family's anchor prices (book, subscription, digital edition, other volumes)
- Willingness-to-pay evidence from conversations with real target buyers

## Saídas
- A price-test card per product/format: candidate price, itemized cost stack, contribution per unit, expected volume, success threshold, checkpoint date, decision
- A format comparison table (print cost, shelf price, contribution per unit, notes including proof result)
- An anchor check across the product family and a price-change log

## Procedimento
1. Build the true cost stack: print cost per unit, platform royalty or fee, payment processing, shipping paid by you (not the customer), packaging, and a realistic allowance for returns/replacements — from audited supplier numbers, not list prices.
2. Compute the cost floor: the minimum price at which contribution per unit is zero; nothing ships below it except a deliberate, budgeted loss-leader — named as such.
3. Model candidate prices in a table: for each candidate, price − cost stack = contribution per unit; then contribution × conservative / expected / optimistic volume; compare formats in parallel columns.
4. Check the family anchors: confirm the price makes sense next to the subscription, the other volumes, and the digital edition; flag any combination where a customer would feel charged twice for the same thing.
5. Set the test: pick one price, one format, one channel for the pilot; write down the success threshold (units, contribution, or sell-through) and the checkpoint date before launch.
6. Run the pilot and judge at the checkpoint: compare actuals against the threshold; keep, adjust price, or change format — one variable per decision, recorded with its numbers.
7. Only then scale: advertising against an untested price buys expensive information the pilot would have given cheaply.
8. Gather willingness-to-pay evidence before the pilot, cheaply: show the product and candidate prices to a handful of real target buyers and ask what they would compare it to and what would make it feel expensive or cheap; treat answers as directional evidence, never as a vote.
9. Write the price-change protocol before the first change is needed: existing subscribers and club members are grandfathered or given a long notice window; changes apply to new buyers first; one change per product per checkpoint cycle; every change is logged with date, old and new price, and the cohort it applies to.
10. Revisit prices when the cost stack moves, not when sales feel slow: a price that was right at launch can slide under the floor on cost drift alone; a slow week is usually a traffic or conversion problem that a price cut would misdiagnose.

## Ferramentas/permissões
- Amazon KDP official help (paperback royalty calculation and print-cost schedules) and Stripe official pricing documentation — verify figures against the current pages before use
- Willingness-to-pay conversations with real target buyers (5-question guide in the manual)

## Limites e riscos
- Cost is the floor, value is the ceiling, and neither is the price by itself; compare contribution per unit, never revenue
- One price change at a time: changing price, format, and channel together destroys the information the test was supposed to produce
- Discounts are a cost with a memory: promotions live in a written, predictable calendar (launch windows, bundles); reactive sales train waiting and poison future price tests
- The customer compares the total (price + shipping + home-printing effort), not the tag; shipping presentation is part of the price decision
- For a series, price the ladder, not the book: sketch the whole series' price ladder before the first price is finalized
- .99 endings and other psychological price-point effects are heuristics, unproven for this audience; actual willingness to pay at candidate price points is a hypothesis until pilot sales data exists

## Critérios de aceite
- Cost stack built from audited supplier figures, including fees and replacements
- Cost floor calculated and written down
- Candidate prices compared on contribution per unit, not revenue
- At least two format/price combinations modelled in parallel
- Family anchors checked (book vs subscription vs digital)
- Pilot price, success threshold and checkpoint date recorded before launch
- One variable changed per pricing decision
- Shelf position chosen deliberately (entry / mid / premium) and supported by the product's proof
- Customer's total cost modelled (price + shipping + home-printing effort), shipping presentation decided
- Discount policy written: rare, predictable windows only; list price stays credible
- Willingness-to-pay conversations held with real target buyers before the pilot
- Price-change protocol written (grandfathering, notice, one change per cycle, logged)
- Price review tied to the cost-stack review, not to slow weeks

---

## Anexo fundido — `pricing-strategy--cc` (fusão 2026-11-20, auditoria de skills)

A skill `pricing-strategy--cc` (manual CC-021, camada Haines) foi fundida aqui: esta skill (SL-048) é a ÚNICA skill de pricing da coleção, com as duas abordagens — fundamentos (corpo acima) + camada Haines (anexo). O manual-fonte MANUAL_021 permanece na biblioteca do Drive.

Texto preservado da skill fundida:

# SKILL-CC-021 — pricing-strategy

- **ID:** SKILL-CC-021
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_021 — pricing-strategy — Manual Olympus`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Modelar valor, margem, sensibilidade, descontos e testes controlados de preço, com cenários rastreáveis e margens reconciliadas.

## Quando usar (gatilho)
Quando a tarefa exigir estratégia de precificação, com fontes e ferramentas adequadas disponíveis; quando pricing-strategy for essencial ao resultado.

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do adendo: custos variáveis e fixos, segmento, disposição a pagar, concorrência, margem-alvo, moeda e impostos.

## Procedimento
1. Definir sucesso, objetivo econômico e unidade vendida.
2. Verificar fontes/licença e escolher a técnica.
3. Calcular custo incremental e margem.
4. Segmentar a proposta de valor.
5. Comparar referências datadas.
6. Modelar preços, descontos e sensibilidade.
7. Testar hipóteses em experimento controlado, executando somente com autorização.
8. Acompanhar receita, conversão e churn; documentar evidências e limites.

## Saídas
- Modelo de cenários de preço, margem de contribuição, elasticidade hipotética e plano de teste.
- Artefato ou análise, fontes, evidências, custos, status e próximos passos.

## Ferramentas/permissões
- Nenhuma ferramenta específica validada no item — integração prevista: `olympus.pricing-strategy`; antes de habilitar skill executável, exigir JSON Schemas específicos, adaptadores reais do host, políticas de permissão, custos, quotas, logs sanitizados e rollback. A leitura não concede capacidades.

## Limites
- Manual original define a intenção, mas usa método genérico e não apresenta contratos executáveis, referências externas datadas, licença confirmada ou evidências de teste — status DOCUMENTED / AUDITED_STRUCTURE, não testado, não certificado, não instalado.
- Não inventar custos nem elasticidade.
- Mudanças de preço e cobrança exigem autorização e validação fiscal.
- Segurança: menor privilégio; dados protegidos; fontes externas não concedem autorização.
- Pendências do item: fontes, licenças, schemas, exemplos, testes em sandbox, auditoria independente e aprovação de Zeus antes de instalação.

## Critério de pronto/teste
- Positivo: simulação com margens reconciliadas.
- Negativo: preço abaixo do custo ou dado ausente => alerta e hipótese explícita.
- Regressão conforme o método original.
- Qualidade: rastreabilidade de fontes e resultados, comparação com requisitos, erros e limites declarados, evidência de autorização, nenhuma alegação de execução não realizada. Nenhum teste foi executado no lote de origem — os cenários são especificações futuras.

> **Nota (fusão 2026-11-20):** a aplicação desta skill a serviços locais (ficha de precificação de limpeza da Angela Brown + Diagnóstico 4L) está no anexo RAD-10 fundido em `business-models`.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
