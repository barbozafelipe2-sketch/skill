# SKILL-CAP-035 — Previsão de Tendências em Séries Temporais (Forecasting com Backtest)

- **Fonte:** Programa 100 Capacidades (lista do Felipe, 2026-12-14) — capacidade 35; cobertura prévia só de projeção de caixa (fluxo-de-caixa-projetivo, domínio único)
- **Modo:** SKILL MODE (procedimento executável)
- **Versão:** 1.0 · **Estado:** DOCUMENTED (nasce documentada; homologação só com uso real)
- **Classificação interna:** DOCUMENTED
- **Scan SkillSpector (2026-12-14, --no-llm, pós-criação):** SAFE — score 0, 0 issue(s). Relatório: `scans/cap35-previsao-de-series-temporais.json`

## Objetivo
Projetar valores futuros de uma série histórica (vendas, demanda, preços, audiência, caixa como caso particular) com método declarado, intervalo de incerteza e — indispensável — backtest: a previsão só vale o que o método acerta quando finge não conhecer o passado recente.

## Ativação
Pedido de "projeta os próximos meses", "qual a tendência", "quanto vai vender/crescer", "forecast", ou planejamento que dependa de um número futuro estimado de uma série.

## Entradas
- Série histórica com datas e valores (limpa — passar antes pela limpeza de dados, capacidade 31).
- Horizonte da projeção e a decisão que o número vai alimentar.

## Saídas
- Projeção por período com intervalo (cenário central + faixa), método usado e erro do backtest (MAPE ou equivalente) declarado ao lado de cada número.
- Declaração do que a projeção NÃO captura (ruptura, evento único, mudança de regime).

## Ferramentas e permissões
- Executor de código com pandas/statsmodels ou equivalente; planilha serve pra séries curtas e métodos simples (média móvel, regressão linear).
- Execução local, sem credenciais.

## Procedimento
1. **Olhar a série antes de modelar:** gráfico primeiro. Identificar tendência, sazonalidade (ciclo semanal/mensal/anual), quebras de nível e outliers — o gráfico escolhe o método, não o hábito.
2. **Separar treino e teste:** reservar os últimos períodos (ex.: 20% ou um ciclo sazonal completo) como teste cego. Quem ajusta o método olhando o teste inteiro está decorando, não prevendo.
3. **Começar pelo ingênuo:** prever "amanhã = hoje" (ou "mesmo período do ciclo anterior") e medir o erro. Método sofisticado que não bate o ingênuo no backtest é enfeite — volta pro ingênuo ou justifica.
4. **Aplicar o método escolhido** (média móvel/exponencial, regressão com tendência+sazonalidade, ARIMA/ETS conforme a série), ajustar SÓ no treino e medir o erro no teste.
5. **Projetar com intervalo:** ponto central + faixa derivada do erro do backtest (não de otimismo). Horizonte maior que ~1/3 do histórico disponível = especulação declarada, não previsão.
6. **Entregar** com método, erro medido, intervalo e data de revisão (quando a projeção deve ser refeita com dados novos).

## Critérios de aceitação
- Nenhuma projeção sem backtest com erro declarado.
- Nenhuma projeção pontual sem intervalo.
- Método que perde pro ingênuo no teste é descartado ou sua manutenção é justificada por escrito.

## Testes
- **Positivo:** série mensal com sazonalidade conhecida (ex.: vendas com pico em dezembro) → o método com sazonalidade bate o ingênuo no backtest e a projeção respeita o ciclo.
- **Negativo:** série com quebra de regime no meio (mudança de preço/política) → o procedimento deve detectar a quebra no passo 1 e restringir o treino ao pós-quebra, declarando a série curta.

## Limites e riscos
- Previsão extrapola o passado: evento sem precedente na série (pandemia, concorrente novo, mudança de regra) está fora do modelo por definição — declarar sempre.
- Série curta (<2 ciclos sazonais) não sustenta sazonalidade estimada: projetar só tendência, com intervalo largo e declaração.
- Precisão aparente é o risco nº 1: número com duas casas decimais vindo de backtest com erro de 20% é desonestidade tipográfica — arredondar à precisão do erro.

## Tratamento de erros
- Backtest com erro enorme → a série pode ser imprevisível no horizonte pedido; entregar "não previsível com estes dados" é resultado válido e preferível a número inventado.
- Dados faltantes no meio da série → tratar na limpeza (interpolar só com declaração; nunca em silêncio).

## Evidências de execução
Nenhuma ainda — item DOCUMENTED. A primeira execução real (com saída conferida) é o teste de homologação.
