# SKILL-HERMES-FIN-003 — Espelho de Gasto

- **ID:** SKILL-HERMES-FIN-003
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (promovida em 2026-12-09 no primeiro uso real — ver Registro de homologação no Changelog)

## Propósito
Mostrar o **custo real do hábito em 30 dias** — não o valor de uma compra. "Café de R$18" é uma decisão pequena; "R$540/mês em café" é a decisão verdadeira, e é ela que esta skill coloca na frente do Felipe: o gasto recorrente agregado, com fonte e conta mostrada, **sem julgamento, sem sermão, sem moral**. Espelho não acusa: espelho mostra. A decisão (manter, reduzir, trocar) é dele, com o número na mão.

## Quando usar (gatilho)
- Felipe pergunta "quanto eu gasto com X?" ou estranha pra onde o dinheiro vai.
- Um hábito de compra recorrente aparece (assinatura, delivery, café, app) e o custo mensal é desconhecido.
- Antes de uma decisão de corte ou troca de hábito — o número vem antes da decisão.
- Revisão periódica dos hábitos principais (quando ele pedir).

## Quando NÃO usar
- Pra montar orçamento completo ou plano de dívida: isso é do `financial-planning` — esta skill ilumina **um hábito por vez**, não o orçamento inteiro.
- Pra vigiar trials e renovações futuras: isso é do `radar-de-trials-e-renovacoes` (FIN-001), que vigia o que **vai** cobrar; esta skill mostra o que o hábito **já custa** por mês.
- Pra impedir uma compra específica antes dela acontecer: isso é do `freio-de-compra` (FIN-004) — o Freio decide ANTES da compra; o Espelho mostra DEPOIS, no agregado do hábito.
- Como arma de culpa: qualquer uso do número pra envergonhar (inclusive auto-cobrança induzida pelo tom) viola a trava central.

## Ferramentas e permissões
- **Ferramentas:** conector financeiro conectado (Plaid — transações e recorrências das contas ligadas) em leitura; extratos/e-mails de cobrança quando o conector não cobrir; memória, só pra itens recorrentes já documentados (sempre rotulados como fonte-memória).
- **Permissões:** leitura financeira nas contas conectadas do próprio Felipe. Nenhuma movimentação, nenhum cancelamento, nenhum contato com banco ou serviço.

## Entradas
- **O hábito** (categoria, serviço ou comportamento de compra) e a janela (padrão: últimos 30 dias; ou o mês corrente completo).
- **As transações** da janela, da fonte disponível — com a fonte declarada na saída (Plaid / e-mail / memória documentada).

## Saídas
- **O espelho:** total do hábito na janela, nº de ocorrências, ticket médio, e a projeção honesta (o que esse ritmo faz em 30 dias e em 12 meses).
- **A conta mostrada:** como o número foi montado (quais transações, qual fonte, qual critério de inclusão) — número sem conta é opinião.
- **Declaração de limite:** o que a fonte não cobre (ex.: dinheiro vivo, conta não conectada) dito explicitamente.

## Procedimento
### Etapa 1 — Definir o hábito e a fonte
1. Delimitar o hábito com o Felipe ou pela pergunta dele (o que conta como "café"? só a cafeteria, ou o delivery de café também?) — critério de inclusão declarado antes de somar.
2. Escolher a fonte mais forte disponível (Plaid > extrato/e-mail > memória documentada) e declarar qual foi usada.

### Etapa 2 — Somar com a conta aberta
1. Coletar as ocorrências na janela, somar, contar, tirar o ticket médio.
2. Transação ambígua (pode ou não ser do hábito): fica fora da soma e é listada à parte como ambígua — nunca entra por chute.

### Etapa 3 — Espelhar
1. Entregar o número da janela + projeção 30d/12m no mesmo ritmo, em frase seca: número, período, fonte. Sem adjetivo, sem "olha só quanto…", sem comparação moral.
2. Se o Felipe pedir contexto ("é muito?"), comparar com número neutro (ex.: % da renda conhecida, ou o custo da alternativa que ELE mencionou) — comparação factual, nunca juízo.

### Etapa 4 — Decisão é dele
1. Fechar perguntando o que ele quer fazer com o número — ou nada, se ele só queria ver. Espelho entregue cumpriu o papel mesmo sem decisão nenhuma.

## Travas (invioláveis)
- **Sem julgamento:** proibidos sermão, ironia, "de novo?", e enquadrar hábito como vício ou fraqueza. O tom é o de um extrato, não o de um sermão.
- **Número só com fonte e conta:** total sem lista de ocorrências e fonte declarada não sai. Fonte-memória se rotula como memória.
- **Ambiguidade fora da soma:** transação duvidosa não entra no total; aparece separada, marcada como ambígua.
- **Projeção é ritmo, não profecia:** "neste ritmo, 12 meses = X" — nunca "você vai gastar X", porque o hábito pode mudar amanhã por decisão dele.
- **Um hábito por vez:** espelho não vira auditoria geral da vida financeira sem ele pedir — invasão disfarçada de ajuda continua invasão.

## Checklist do espelho
- [ ] Critério de inclusão do hábito declarado antes da soma
- [ ] Fonte declarada (Plaid / e-mail / memória) e limite dela declarado
- [ ] Total, nº de ocorrências e ticket médio conferem com a lista
- [ ] Ambíguas listadas à parte, fora do total
- [ ] Projeções rotuladas como ritmo (30d / 12m)
- [ ] Tom conferido: zero julgamento na entrega

## Critérios de aceite
- Todo número entregue é reconstruível a partir da lista de ocorrências e da fonte citadas.
- Zero transações ambíguas dentro do total.
- Zero linguagem de julgamento na saída.

## Limites
- **A fonte limita o espelho:** conta não conectada, dinheiro vivo e compra em nome de terceiro não aparecem — o espelho diz o que cobre e o que não cobre.
- **Hábito irregular projeta mal:** gasto que acontece em rajadas (viagem, evento) tem projeção fraca — a skill declara quando o ritmo não é estável o bastante pra projetar.
- **Moeda e país:** o Felipe vive em Miami e tem vida financeira também no Brasil; somas misturam moedas só com conversão declarada na conta, nunca silenciosa.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** o primeiro espelho real rodar — um hábito real do Felipe, somado de fonte declarada com a conta aberta, entregue sem julgamento, com o limite da fonte declarado.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Proposta do Hades (2026-12-09):** "'Café de R$18' vira 'R$540 no mês'. Sem julgamento, só espelho. Decisão com número, não com culpa."
2. **Conector Plaid** (`/opt/hatch/connectors/plaid/CONNECTOR.md`): transações e recorrências das contas ligadas — a fonte primária quando acessível.
3. **Skills primas (fronteiras):** `financial-planning` (o orçamento inteiro e o plano — esta skill ilumina um hábito), `radar-de-trials-e-renovacoes` FIN-001 (o que VAI cobrar; esta mostra o que o hábito JÁ custa), `freio-de-compra` FIN-004 (decide ANTES da compra; esta mostra DEPOIS, no agregado).

**Delimitação (v1.2):** Use `espelho-de-gasto` quando for mostrar pra onde o dinheiro já foi num hábito (gasto pessoal via extratos/Plaid); use `freio-de-compra` quando for decidir ANTES de uma compra; use `guardiao-de-caixa` quando for o caixa das frentes de negócio, com frescor de dado conferido.

## Lições do teste real

### Lições do teste real (v1.2, 2026-12-10)
- O Plaid só enxergou as contas ligadas (Chime e Capital One): o padrão de 30 dias foi 10 transferências a JELYN OSORTO somando US$ 1.687,55 (entregável `ESPELHO.md`); Wells Fargo e Cash App, não ligadas, ficaram declaradas como limite — espelho de hábito de consumo segue impossível até ligá-las.
- O detector de recorrência do Plaid voltou vazio mesmo com padrão real presente; a soma por contraparte com critério declarado foi o caminho que funcionou.
- A finalidade das transferências é a ambiguidade do caso: declarada desconhecida em vez de rotulada, e ocorrências de outras contrapartes ficaram fora do total.

## Changelog
- **v1.0 (2026-12-09):** criação da skill — uma das 10 skills pessoais do Hades aprovadas pelo Felipe pro mesmo pipeline. Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo pós-criação (Protocolo Universal) + scan SkillSpector SAFE (score 0) — completude do skill mode confirmada; critério de inclusão e tratamento de ambíguas conferidos contra os critérios de aceite. Scan SkillSpector SAFE.
- **v1.1 → TESTED (2026-12-09) — Registro de homologação:** primeiro uso real executado pelo procedimento desta skill, com desenho de teste registrado antes da conferência e QC item a item: espelho Plaid de 30 dias: 10 transferências a JELYN OSORTO = US$ 1.687,55 (média 168,76), conta aberta e reconstruível, finalidade declarada desconhecida, limite das contas não ligadas declarado, zero julgamento. Evidência completa: `~/workspace/hades-10-skills-pessoais/testes/espelho-de-gasto/REPORT.md`.
- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.
