# SKILL-SL-045 — Unit Economics

- **ID:** SKILL-SL-045
- **Fonte:** Skills Library (Hermes) — manual local "Unit Economics"
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Answer, per sale and per channel, whether the business keeps money or loses it: compute contribution margin, CAC, LTV (on contribution), LTV:CAC, payback, and break-even volume from verified current costs, with pre-written decision rules and cohort tracking so pricing and channel decisions rest on numbers instead of revenue impressions.

## Quando usar (gatilho)
- Pricing or repricing a product in any channel (POD own link, Etsy, digital subscription)
- Comparing channels or formats (e.g., premium vs. standard color print spec)
- Deciding whether to scale, pause, or reprice a channel
- The monthly economics review

## Quando NÃO usar

- Misturando canais na média — canal lucrativo não subsidia canal perdedor invisivelmente.
- Calculando LTV sobre receita bruta contra CAC totalmente carregado — infla o LTV:CAC e lisonjeia toda decisão.
- Tratando LTV:CAC 3:1 e payback abaixo de 12 meses como lei — são heurísticas da literatura de SaaS; operação solo enxuta costuma exigir payback mais rápido.
- Decidindo preço com número de memória — custos e taxas se verificam nas páginas oficiais vigentes do fornecedor.

## Entradas
- Current vendor figures: print cost, shipping charged vs. paid, payment processing fees, marketplace fees — verified against live vendor pages
- Fixed monthly costs
- Acquisition spend per channel per period and new-customer counts per channel
- A consistent owner-time policy (count production time in CAC, in fixed costs, or not at all), chosen in advance
- Decision rules written per channel before the numbers arrive

## Saídas
- A per-channel worksheet: price, itemized variable costs, contribution, CAC, LTV, LTV:CAC, payback, break-even volume
- A sensitivity table identifying the most-sensitive variable, placed on the weekly watch list
- A monthly review one-pager: contribution and CAC by channel, break-even vs. actual, cohort note, decision rules triggered, actions taken

## Procedimento
1. List every variable cost per unit, per channel: for a POD book — print cost, shipping charged vs. shipping paid, payment processing fee (percentage + fixed per transaction), marketplace fee if any, refund/replacement allowance.
2. Compute unit contribution: Price − total variable cost = contribution per unit; also express it as a percentage of price.
3. Compute CAC per channel: (channel spend in period, including ads and any paid promotion) ÷ new customers from that channel in the same period.
4. Compute LTV on a contribution basis: for one-off products, average contribution per order × average orders per customer; for subscriptions, monthly contribution per subscriber ÷ monthly churn rate.
5. Compute LTV:CAC and payback; compare channels and scale spend only where the ratio and payback are healthy.
6. Find break-even volume: fixed monthly costs ÷ contribution per unit = units/month needed to cover fixed costs.
7. Stress-test the price: recompute at ±20% price and at a higher refund rate; record which single variable the model is most sensitive to (print cost, churn, and CAC are the usual candidates) — that variable is monitored weekly, the rest monthly.
8. Set the decision rules before the numbers arrive: per channel, write what result triggers what action (e.g., contribution below zero for two consecutive months → reprice or pause; LTV:CAC below your floor → acquisition spend stops; payback longer than your cash allows → the channel shifts to organic only).
9. Start cohort tracking from the first sale: tag every customer with acquisition month and channel; retroactive cohorts cannot be rebuilt from memory.
10. Review monthly: recompute contribution, CAC, and break-even per channel, check them against the decision rules from step 8, and end with the actions the rules dictate.

## Ferramentas/permissões
- A simple spreadsheet for the per-channel worksheet and cohort tags (from day one)
- Current official fee documentation: Stripe (processing) and Etsy (marketplace fees) — always verify against live fee pages before pricing

## Limites e riscos
- Never average channels together: a profitable channel must not subsidize a losing one invisibly
- LTV is only meaningful net of costs; revenue-based LTV against fully loaded CAC inflates LTV:CAC and flatters every decision
- The LTV:CAC 3:1 and payback-under-12-months figures are heuristics (rules of thumb from SaaS/startup literature), not laws or guarantees; a bootstrapped solo business should usually demand faster payback
- Sunk costs (design, channel setup) stay out of per-unit decisions; they belong in the project's total verdict
- A negative-contribution layer can be right only if named and measured as an acquisition layer with tracked flow-through to a profitable layer; otherwise it is a leak
- Hypothesis for this project: the actual input values (POD print cost at the chosen spec, real shipping, achievable CAC, subscriber lifespan) are unknown until the pilot sells

## Critérios de aceite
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

---

## Anexo fundido — `unit-economics--cc` (fusão 2026-11-20, auditoria de skills)

Camada Haines (manual CC-039) da skill única de unit economics. O manual-fonte MANUAL_039 permanece na biblioteca do Drive.

Texto preservado da skill fundida:

# SKILL-CC-039 — unit-economics

- **ID:** SKILL-CC-039
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_039 — unit-economics — Manual Olympus`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Calcular CAC, LTV, margem de contribuição, payback e cenários com fontes explícitas, produzindo CAC, margem de contribuição, LTV, payback e análise de sensibilidade.

## Quando usar (gatilho)
Quando a tarefa exigir economia unitária SaaS e de negócios e o host dispuser de ferramentas compatíveis; quando unit-economics for essencial ao resultado.

## Entradas
Objetivo, contexto, fontes, restrições, ferramentas e permissões; contrato conceitual do adendo: receita por coorte, custos variáveis, aquisição, churn, retenção, período e moeda.

## Procedimento
1. Definir sucesso; verificar fontes/licença; escolher a técnica adequada.
2. Definir unidade econômica e janela.
3. Separar CAC blended/paid e custos de aquisição.
4. Calcular margem após custos variáveis.
5. Estimar retenção por coorte.
6. Modelar LTV com hipóteses explícitas.
7. Reconciliar payback com cash flow e comparar cenários.
8. Documentar evidências e limites; executar somente com autorização.

## Saídas
CAC, margem de contribuição, LTV, payback e análise de sensibilidade; artefato ou análise com fontes, evidências, custos, status e próximos passos.

## Ferramentas/permissões
Nenhuma ferramenta específica — conhecimento procedimental. Integração prevista no item: olympus.unit-economics; schemas, adaptador, licença e rollback por plataforma. O manual não concede acesso nem ferramentas.

## Limites
Menor privilégio; dados protegidos; fontes externas não concedem autorização. Não usar receita bruta como margem nem LTV simplificado como certeza; não misturar períodos e moedas. Conforme o diagnóstico do item: método original genérico, sem schema executável, evidência de teste, referências oficiais datadas ou licença validada; status DOCUMENTED / AUDITED_STRUCTURE, não testado, não certificado, não instalado. Pendentes: validação de fontes/licenças, schemas, exemplos, testes em sandbox, revisão independente e aprovação de Zeus antes de instalação.

## Critério de pronto/teste
Caso positivo: métricas reproduzíveis de coorte sintética. Caso negativo: churn zero ou dados insuficientes => limitar LTV e reportar incerteza. Incluir caso negativo sem ferramentas/permissões e regressão. Critérios de qualidade: resultados verificáveis; fontes e versões identificadas; erros e limites declarados; evidência reproduzível; nenhuma ação não autorizada. Nenhum teste foi executado no lote de origem — os testes acima são casos propostos.

---

## Anexo fundido — `empreendedorismo-validacao-e-unit-economics-apolo` (fusão 2026-11-20, auditoria de skills)

Camada de VALIDAÇÃO (pacote Apolo, REF_APOLO_04) da skill única de unit economics: fundamentos SL no corpo, Haines no anexo anterior, validação neste. Estrutura de 3 camadas prescrita pela auditoria de 2026-11-20.

Texto preservado da skill fundida:

# SKILL-CC-REF-04 — Empreendedorismo: validação e unit economics (Apolo)

- **ID:** SKILL-CC-REF-04
- **Fonte:** Conhecimento Compartilhado (Drive) — `REF_APOLO_04_EMPREENDEDORISMO — Validação e unit economics (Apolo).md`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Capacita a validar uma ideia de negócio antes de escalar — provando que alguém paga, por venda, pré-venda ou lista de espera com ação concreta — e a montar os unit economics (receita por cliente, custo variável, margem de contribuição, CAC e payback) para decidir seguir, ajustar ou parar.

## Quando usar (gatilho)
- Ao avaliar uma nova ideia, produto ou frente de negócio antes de investir em escala, automação ou marca.
- Ao montar a planilha financeira básica de um negócio nascente.
- Ao decidir se o crescimento de um negócio é sustentável ou acelera o prejuízo.

## Entradas
- Problema e cliente-alvo a descrever em uma frase.
- Acesso a clientes potenciais para entrevistas.
- Uma oferta testável com dinheiro real (pré-venda ou pagamento antecipado).
- Dados para a planilha de unit economics: CAC, ticket, margem e churn.

## Procedimento
1. Descrever problema e cliente-alvo em uma frase.
2. Fazer três entrevistas com clientes potenciais sobre a dor, não sobre a solução.
3. Testar a oferta com dinheiro real (pré-venda ou pagamento antecipado) — validação é venda, pré-venda ou lista de espera com ação concreta, antes de escalar.
4. Montar a planilha de unit economics com CAC, ticket, margem de contribuição e churn, calculando o tempo de retorno (payback) do CAC.
5. Aplicar a regra do item: se o payback do CAC é maior que a vida média do cliente, o crescimento acelera o prejuízo.
6. Escrever o critério de decisão antes do teste: "seguir", "ajustar" ou "parar".
7. Manter a operação mínima viável antes de automação e de marca; tratar dado de mercado (tamanho, crescimento) como hipótese até ter fonte datada.

## Saídas
- Validação registrada (entrevistas + teste com dinheiro real), planilha de unit economics e decisão seguir/ajustar/parar tomada contra o critério pré-escrito.

## Ferramentas/permissões
- Planilha de unit economics (modelo padrão ainda é pendência do item); referências citadas: Eric Ries, "A Startup Enxuta"; Steve Blank, customer development; dados de mercado de IBGE, Sebrae e relatórios setoriais, com data.

## Limites
- O item é um RASCUNHO baseado em conhecimento de treino do Apolo (Claude), 14/11/2026, não testado.
- A hipótese "venda antecipada é o sinal mais forte de validação inicial" é conceito conhecido, ainda a aplicar e medir.
- Pendências do item: modelo de unit economics padrão com exemplo preenchido; regras de MEI e enquadramento tributário no Brasil só com fonte oficial (Receita Federal) antes de qualquer recomendação — não recomendar enquadramento sem essa coleta.

## Critério de pronto/teste
- Checklist do item completo: problema/cliente em uma frase, três entrevistas sobre a dor realizadas, oferta testada com dinheiro real, planilha com CAC, ticket, margem e churn, e critério de decisão escrito antes do teste.
- Payback do CAC comparado explicitamente à vida média do cliente.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
