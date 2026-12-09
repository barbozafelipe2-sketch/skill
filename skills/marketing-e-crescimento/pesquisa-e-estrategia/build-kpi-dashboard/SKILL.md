# SKILL-HERMES-MKT-029 — Build a KPI Dashboard

- **ID:** SKILL-HERMES-MKT-029
- **Versão:** 1.0.1 (2026-11-29; auditoria 2026-12-03)
- **Status:** TESTED (2026-12-08 — execução real com evidência registrada; ver seção Evidências e testes)
- **Fonte:** prompt nº 29 de Chase Dimond, "30 Marketing ChatGPT Prompts" (Threads, 28/11/2026) — usado só como TEMA. Método construído por pesquisa própria (fontes citadas na seção Fontes).
- **Origem:** encomenda do Felipe (2026-11-29) via Radar Skill Factory: transformar os 30 prompts em skills com método pesquisado.

## Propósito

Construir um painel de KPIs pequeno, dono a dono, que um negócio realmente lê toda semana para decidir — separando indicadores **lagging** (resultado que já aconteceu) de **leading** (motor controlável que antecipa o resultado), organizados numa árvore que liga a meta do negócio às poucas métricas de entrada que a equipe move com o trabalho da semana. Painel que ninguém lê é fracasso declarado: o desenho já nasce com cadência de revisão, dono e regra de poda.

## Quando usar

- Ao estruturar a medição de um negócio, canal ou produto novo (ex.: lançar a operação de um serviço em Miami, um app, um canal de conteúdo com produto).
- Quando já existem relatórios demais e ninguém sabe qual número importa — a skill serve também como poda de um painel existente.
- Na virada de trimestre/ano, ao redefinir metas.

## Quando NÃO usar

- Para interpretar um conjunto de dados pontual (isso é `analyze-marketing-data`, SKILL-HERMES-MKT-028).
- Para transformar o relatório do mês em decisões (isso é `reports-to-decisions`, SKILL-HERMES-MKT-030).
- Como desculpa para instrumentar tudo: se o negócio ainda não tem fonte de dados confiável para uma métrica, ela entra como "a instrumentar", não como número inventado ou estimado à mão toda semana.
- Painel com mais de ~10 métricas no nível principal: isso é relatório, não dashboard — descer o excedente para um nível de detalhe fora da página principal.

## Entradas

1. **Meta de negócio** (obrigatório): uma frase com resultado e prazo (ex.: "40 contratos recorrentes de pool service até dezembro"), não um slogan.
2. **Modelo de receita** (obrigatório): como o negócio ganha dinheiro — transação, assinatura/recorrência, venda de produto, lead para serviço.
3. **Valor central ao cliente** (obrigatório): o momento em que o cliente recebe o valor de verdade (a "virada" do produto/serviço) — base da North Star.
4. **Fontes de dados disponíveis** (obrigatório): o que já é medido com confiança (CRM, plataforma de anúncios, analytics, financeiro) e o que não é.
5. **Equipe e cadência** (desejável): quem pode ser dono de cada métrica e com que frequência o painel será revisto (semanal é o padrão recomendado).

## Saídas

1. **Árvore de KPIs** (1 página): meta → North Star / métrica de resultado → métricas de resultado secundárias (lagging) → métricas de entrada (leading), com as setas de causa presumida explícitas.
2. **Tabela do painel** com, para cada métrica: nome, definição operacional (fórmula + fonte), tipo (leading/lagging), dono (nome/cargo), meta e faixa de alerta, cadência de atualização e de revisão.
3. **Especificação da página do painel**: ordem visual (resultado no topo, motores abaixo), comparação obrigatória (meta e período anterior), espaço fixo para insights escritos e decisões da revisão anterior.
4. **Regras de governança**: quando uma métrica entra, quando sai (poda), quem pode mudar definição e como mudanças são registradas (definição trocada = série nova, nunca reescrever o passado).

## Procedimento

### Etapa 1 — Escrever a meta como resultado mensurável
1. Converter o objetivo em: resultado + número + prazo + unidade (receita, contratos, unidades vendidas, assinantes).
2. Se a meta for vaga ("crescer nas redes"), devolver com 2–3 formulações mensuráveis para escolha — não prosseguir com meta vaga.
3. **Critério de qualidade:** a meta cabe numa frase e um estranho consegue dizer, no fim do prazo, se ela foi batida ou não.

### Etapa 2 — Escolher a North Star Metric (quando houver produto/serviço com uso repetido)
Aplicar os três testes da Amplitude à candidata [2]:
1. **Representa o valor que o usuário recebe?** (não o valor que a empresa extrai — receita e ARPU reprovam neste teste por serem lagging [2]).
2. **Está dentro da esfera de influência de produto/marketing?** A equipe consegue afetá-la com o trabalho dela?
3. **É indicador leading de receita?** Ela se move antes da receita e a antecipa?
Passos:
1. Escrever a frase de valor: "o cliente recebe valor quando ___".
2. Identificar o "jogo" do negócio, na tipologia da Amplitude: **atenção** (tempo do usuário), **transação** (número de trocas) ou **produtividade** (eficiência em concluir a tarefa) [2].
3. Gerar 3–5 candidatas, pontuar nos três testes e escolher UMA. A Amplitude recomenda uma única North Star por produto/P&L, acompanhada de 3–5 **inputs** — fatores complementares que a equipe influencia diretamente e que, juntos, produzem a North Star [2].
4. Para negócio de serviço local sem produto digital (ex.: limpeza de turnover), a "North Star" pode ser operacional: jobs concluídos sem reclamação por semana — desde que passe nos três testes.
5. **Critério de qualidade:** se a candidata pode ser movida diretamente por um desconto ou uma campanha de um dia (sem entregar mais valor), ela é vaidade ou receita disfarçada — reprovada.

### Etapa 3 — Montar a árvore de KPIs
Estrutura obrigatória, de cima para baixo:
1. **Meta de negócio** (Etapa 1).
2. **Métricas de resultado (lagging):** receita, margem, contratos ativos, retenção/churn, unidades vendidas. São o veredito — chegam tarde demais para corrigir o mês, por isso não bastam.
3. **North Star** (Etapa 2), quando existir, entre a meta e os resultados financeiros: ela é leading em relação à receita, mas é resultado em relação aos inputs.
4. **Métricas de entrada (leading, controláveis):** 3–5 inputs da North Star + os motores operacionais do resultado (ex.: leads qualificados/semana, taxa de visita, tempo de resposta, jobs agendados, % de entregas no prazo). Cada input precisa ser algo que uma pessoa nomeada consegue mudar em 1–4 semanas com trabalho concreto.
5. Desenhar as setas como **hipóteses causais** ("acreditamos que X move Y porque ___") e registrar ao lado de cada seta como ela seria testada. Árvore sem hipótese escrita é só organograma de números.
6. **Critério de qualidade:** para cada métrica lagging existe pelo menos um leading acima dela na árvore; para cada leading existe um dono e uma alavanca conhecida. Órfãos saem.

### Etapa 4 — Separar leading de lagging com o teste prático
Classificar cada métrica respondendo a três perguntas:
1. Quando ela se move, o resultado de negócio **já aconteceu** (lagging) ou **ainda vai acontecer** (leading)?
2. A equipe consegue **agir sobre ela nesta semana**? Se não, não é input — é contexto ou resultado.
3. Ela **antecipa** a métrica acima dela na árvore com defasagem conhecida (dias/semanas)?
Exemplos de referência: receita, lucro e churn confirmado = lagging. Ativação, uso do recurso central, leads qualificados, tempo de resposta e NPS recente = leading em relação à receita futura. A Amplitude faz a mesma distinção: indicadores lagging como receita mensal contam o passado; o trabalho de gestão acontece nos leading, mais acima no funil do valor [2]. A lógica é a do Balanced Scorecard de Kaplan & Norton: medidas financeiras descrevem ações já tomadas; são as medidas operacionais (cliente, processo, aprendizado) que funcionam como motores do desempenho financeiro futuro — daí equilibrar os dois tipos no mesmo painel, em vez de gerir só pelo retrovisor financeiro.

### Etapa 5 — Aplicar o filtro de Kaushik a cada métrica candidata
1. Teste dos três "so what?": perguntar três vezes; se não emerge ação ao terceiro nível, a métrica não entra no painel principal [1].
2. Regra das poucas críticas: ficar com as métricas críticas (a Amplitude trabalha com 3–5 inputs para a North Star [2]; no painel inteiro, mirar ≤10 no nível principal).
3. Nenhuma métrica entra sem contexto: cada número do painel é exibido sempre com meta e comparação (período anterior) — métrica sozinha não gera insight, gera pergunta.
4. **Critério de qualidade:** cada métrica aprovada tem, escrita, a frase "quando esta métrica sair da faixa, o dono faz ___".

### Etapa 6 — Preencher a ficha de cada métrica (tabela do painel)
Colunas obrigatórias: nome · definição/fórmula · fonte e responsável pelo dado · tipo (leading/lagging) · dono da métrica · meta · faixa verde/amarela/vermelha · cadência de atualização · cadência de revisão · ação padrão fora da faixa.
Regras:
1. Definição operacional, sem ambiguidade: "lead qualificado = lead que respondeu e tem imóvel ativo na área de atendimento", não "leads bons".
2. Dono é uma pessoa/cargo, não "a equipe". Sem dono, a métrica é decorativa.
3. Meta sem base é chute: derivar de histórico, capacidade ou da árvore (quanto o input precisa valer para a North Star bater a meta?).

### Etapa 7 — Desenhar a página e a rotina de leitura
1. Uma página: resultado (lagging + North Star) no topo; inputs (leading) logo abaixo, na ordem da árvore; rodapé fixo com (a) 3 linhas de insight escrito por um humano, (b) decisões da última revisão e seu status.
2. Kaushik defende que dashboard não é despejo de dados ("data puke"): sem insights escritos e recomendação, o painel transfere a interpretação para quem lê e perde a função [1]. Adotar a regra: número sem comentário em semana de desvio = painel incompleto.
3. Agendar a revisão (30–45 min, semanal ou quinzenal conforme a cadência dos inputs) já na entrega do painel, com pauta fixa: desvios → causa provável → decisão → dono/prazo (a reunião usa a SKILL-HERMES-MKT-030).
4. **Critério de qualidade:** um leitor novo entende em 60 segundos se o negócio está ganhando ou perdendo, e por qual motor.

### Etapa 8 — Poda e manutenção (churn do painel)
1. A cada ciclo (mensal/trimestral), reaplicar o "so what?" a todas as métricas: a que não gerou nenhuma decisão no ciclo sai do nível principal.
2. Registrar toda mudança de definição com data; série histórica não é reescrita retroativamente.
3. Se a North Star parar de antecipar a receita (correlação some por dois ciclos), abrir revisão da árvore — a hipótese causal estava errada, e isso é aprendizado, não vergonha.

## Método e frameworks

### North Star Framework (Amplitude; conceito associado a Sean Ellis)
A Amplitude define o North Star Framework como um modelo de gestão de produto baseado numa única métrica que melhor captura o valor que os clientes derivam do produto [2]. A métrica válida tem três qualidades: representa o valor que o usuário recebe, está dentro da esfera de influência de produto e marketing, e é um indicador leading de receita [2]. O framework inclui ainda um conjunto de **inputs** — tipicamente três a cinco fatores influentes e complementares que a equipe influencia diretamente e que, coletivamente, produzem a North Star [2]. A Amplitude organiza os produtos em três "jogos" (atenção, transação, produtividade) para ajudar a escolher a métrica certa [2], e insiste em UMA North Star por produto: múltiplas "estrelas" destroem o alinhamento que o framework existe para criar [2]. Exemplos do guia: um varejista Fortune 100 usa "número de pedidos mobile entregues" (valor entregue + estratégia mobile, não sessões no app); uma empresa de assinatura pode usar "contas trial com mais de 3 usuários ativos na semana 1" como sinal leading de conversão e renovação [2].

### Leading vs. lagging e a lógica do Balanced Scorecard (Kaplan & Norton)
O Balanced Scorecard nasce da constatação de que medidas financeiras são indicadores de resultado (lagging): relatam ações já tomadas, enquanto medidas operacionais sobre satisfação do cliente, processos internos e capacidade de inovar/aprender são os **motores** do desempenho financeiro futuro. A contribuição prática para esta skill é dupla: (1) todo painel precisa dos dois tipos ligados por hipóteses de causa e efeito — gerir só por lagging é dirigir pelo retrovisor; gerir só por leading é acelerar sem saber se chegou; (2) limitar o número de medidas é parte do método — o scorecard minimiza sobrecarga de informação ao restringir o conjunto acompanhado. Nesta skill, a árvore de KPIs (Etapa 3) é a versão enxuta, para pequenos negócios, dessa cadeia causal: capacidade/processo → cliente/valor (North Star e inputs) → financeiro.

### O filtro de Kaushik: poucas, segmentadas, com insight
Dois princípios de Kaushik amarram o desenho: (a) o teste das três camadas de "so what?" — métrica que não chega a uma ação é eliminada [1]; (b) segmentação — o insight mora no recorte, não no agregado [1]. No painel, isso vira: cada métrica principal tem 1–2 recortes fixos pré-definidos (ex.: por canal, por geografia, novo vs. recorrente), exibidos só quando há desvio, para a página continuar enxuta sem esconder o Simpson (ver SKILL-HERMES-MKT-028).

### Árvore de KPIs como hipótese, não como verdade
A árvore é um modelo causal presumido do negócio. Tratá-la como hipótese testável (Etapa 3, passo 5; Etapa 8, passo 3) é o que separa um painel vivo de um quadro decorativo: quando o input sobe e a North Star não responde, a árvore — não a equipe — é a primeira suspeita.

## Fontes

Nota de pesquisa (2026-11-29): as fontes abaixo foram localizadas via busca e **abertas** nesta sessão; o texto da skill apoia-se no conteúdo efetivamente lido delas. A fonte original do Balanced Scorecard (Harvard Business Review, Kaplan & Norton, 1992) foi localizada na busca, mas a abertura da página foi interrompida por limite de taxa (HTTP 429) do serviço de leitura; a seção correspondente está formulada apenas com o conteúdo do resumo da própria HBR exibido no resultado de busca, sem citação numérica adicional, e a URL não é listada aqui por não ter sido aberta.

1. Avinash Kaushik, "Kill Useless Web Metrics: Apply The 'Three Layers Of So What' Test", Occam's Razor (kaushik.net) — https://www.kaushik.net/avinash/kill-useless-web-metrics-apply-so-what-test/
2. Amplitude, "Every Product Needs a North Star Metric: Here's How to Find Yours" (amplitude.com) — https://amplitude.com/blog/product-north-star-metric?ref=https://product-frameworks.com

## Exemplo trabalhado

**Caso: Hercules Hub — app de fitness.**
Meta: 1.000 assinantes ativos pagantes em 12 meses.

- **Valor central:** o usuário recebe valor quando completa treinos com progressão registrada — não quando baixa o app.
- **North Star candidata aprovada:** "usuários com ≥3 treinos concluídos na semana" — representa valor (treino feito), está sob influência de produto/marketing (programação, lembretes, conteúdo) e antecipa retenção e receita de assinatura (leading em relação à receita, que é lagging [2]). Reprovadas: downloads (vaidade), receita mensal (lagging), DAU bruto (não distingue uso com valor de abertura acidental).
- **Inputs (leading, 4):** (1) % de novos usuários que concluem o 1º treino em 24h (ativação); (2) % que concluem o 2º treino na semana 1 (formação do hábito — lógica análoga ao exemplo de trial da Amplitude [2]); (3) treinos publicados/iniciados por usuário ativo (profundidade); (4) taxa de abertura→início dos lembretes de treino (eficiência do canal próprio).
- **Lagging acompanhados:** assinantes ativos, MRR, churn mensal, LTV.
- **Ficha (exemplo, input 1):** definição = novos cadastros que registram treino concluído ≤24h ÷ novos cadastros; fonte = analytics do app; dono = produto; meta = 45%; alerta <35%; revisão semanal; ação padrão fora da faixa = revisar onboarding e primeiro treino sugerido.
- **Página:** topo com assinantes/MRR/North Star; abaixo os 4 inputs; rodapé com insight da semana e decisão anterior.

## Limites e riscos

- North Star mal escolhida é pior que nenhuma: otimizar a métrica errada organiza a empresa inteira na direção errada. Mitigação: parear a North Star com 1–2 contramétricas (ex.: reclamações, churn) para detectar otimização predatória.
- Leading indicators são hipóteses: a ligação input→resultado pode não existir naquele negócio. A Etapa 8 obriga revalidação periódica.
- Negócios muito pequenos têm ruído semanal alto: usar médias móveis e faixas, não reagir a um único ponto fora da curva.
- Painel sem rotina de revisão marcada vira decoração em ~3 semanas — a entrega desta skill inclui a reunião agendada, não só o desenho.

## Critérios de aceite

- [ ] Meta escrita como resultado + número + prazo.
- [ ] Árvore completa: meta → lagging → North Star (se aplicável) → 3–5 inputs leading, com hipóteses causais escritas por seta.
- [ ] North Star aprovada nos três testes da Amplitude, com as reprovadas e os motivos registrados.
- [ ] ≤10 métricas no nível principal; cada uma passou no teste dos três "so what?".
- [ ] Ficha completa por métrica: definição operacional, fonte, dono nomeado, meta, faixa de alerta, cadências e ação padrão.
- [ ] Página de uma tela, com comparação (meta + período anterior) em todos os números e espaço fixo para insight e decisões.
- [ ] Reunião de revisão agendada e regra de poda definida.

## Evidências e testes

TESTED em 2026-12-08 pelo programa horário — painel de KPIs completo construído para a operação real do Felipe de turnover STR em Miami (pré-lançamento, avatar Remote Rachel): meta mensurável (20 clientes recorrentes ativos até 2027-06-30, receita derivada ≈US$18.000/mês), North Star aprovada nos 3 testes da Amplitude entre 5 candidatas (4 reprovadas com motivo + teste de vaidade + contramétrica), árvore meta → 4 lagging → North Star → 5 leading com 6 hipóteses causais testáveis (H1–H6), classificação leading/lagging pelo teste prático, filtro de Kaushik com frase de ação nas 10 métricas e 3 candidatas eliminadas, ficha completa de exatamente 10 métricas no nível principal (definição operacional, fonte, dono nomeado, meta, faixas, cadências, ação padrão), página de 1 tela com comparação meta+período anterior e rodapé de insight/decisões, reunião semanal agendada na entrega e governança com poda e série-nova. Fontes inexistentes marcadas A INSTRUMENTAR (3), nenhum histórico inventado. QC por script 24/24. Ressalva: o ciclo de revisão semanal ainda não ocorreu (operação pré-lançamento); a reunião está agendada na entrega. Entregável: ~/workspace/skill-testing/build-kpi-dashboard-test/DASHBOARD.md; relatório: REPORT.md na mesma pasta.

---

## Auditoria Olympus — estrutura SKILL MODE (Auto-auditoria 2026-12-03)

- **ID:** SKILL-HERMES-MKT-029 · **Versão:** 1.0.1 · **Status:** DOCUMENTED (não promovida a TESTED nesta auditoria).
- **Ferramentas/permissões:** nenhuma ferramenta própria; lê apenas as fontes de dados que o usuário indicar (CRM, analytics, plataforma de anúncios, financeiro) em modo de leitura para definir métricas. Não altera painéis, não cria instrumentação e não agenda reuniões sem autorização do usuário; métrica sem fonte confiável entra como "a instrumentar", nunca como número inventado.

### Changelog
- 2026-12-03 — Auto-auditoria lote 3: adicionada a única lacuna SKILL MODE (Ferramentas/permissões); demais seções (Propósito, Quando usar/NÃO usar, Entradas, Saídas, Limites, Critérios, Fontes) conferidas e íntegras. Versão 1.0.0 → 1.0.1.
