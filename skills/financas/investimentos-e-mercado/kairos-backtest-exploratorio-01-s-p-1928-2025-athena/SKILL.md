# SKILL-CC-KAI-25 — KAIROS — Backtest Exploratório 01 S&P 1928-2025

- **ID:** SKILL-CC-KAI-25
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS — Backtest Exploratório 01 S&P 1928-2025 (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Executar um backtest exploratório anual do S&P 500 (1928–2025) comparando Buy & Hold, Momentum de sinal anual e Contrarian de sinal anual sobre 98 retornos anuais nominais com dividendos, sem lookahead na regra de posição, e reportar CAGR, riqueza final, max drawdown anual e turnover — deixando explícito que não é um backtest empresarial/Buffett nem um teste de CI.

## Quando usar (gatilho)
- Quando for preciso demonstrar/testar rapidamente regras anuais simples sobre a série histórica do S&P 500.
- Como linha de base exploratória antes de qualquer backtest empresarial point-in-time.
- Quando for necessário quantificar o trade-off CAGR × drawdown dessas três regras nos recortes 1928–2025, 1928–1976 e 1977–2025.

## Quando NÃO usar
- Como backtest empresarial/Buffett ou teste de CI — é backtest exploratório anual sobre série agregada, sem dados point-in-time de empresas.
- Para afirmar superioridade ajustada ao risco do Momentum — ele reduziu o drawdown anual mas perdeu CAGR; isso não prova superioridade.
- Como evidência de previsão ou de seleção de ações individuais.
- Sem declarar as premissas (caixa 0%, sem custos/impostos/inflação) e o caráter exploratório, não confirmatório, da divisão temporal.

## Entradas
- 98 retornos anuais nominais do S&P 500 com dividendos, transcritos da fonte NYU Stern (histretSP, Aswath Damodaran), arredondados a 0,01 ponto percentual — conforme a Pesquisa 04/25 citada no documento.
- Capital inicial de referência (US$ 100 no documento).
- Premissas fixas: caixa rende 0% ao ano, sem T-Bills, taxas, spreads, impostos, dividendos extras ou inflação; S&P tratado como retorno total nominal.

## Saídas
- Tabela de resultados por regra e por recorte (CAGR, riqueza final a partir de US$ 100, max drawdown anual, % de anos investido, turnover).
- Conclusão limitada e lista do que falta para um backtest Buffett de empresas.

## Procedimento
1. Reabrir a fonte efetiva (Pesquisa 04/25 com os 98 retornos transcritos da NYU Stern) e registrar que os retornos não foram reconciliados linha a linha com o XLS original — os resultados são condicionais à transcrição.
2. Definir as regras de posição sem lookahead, com ponto de decisão após o retorno total do ano t-1 ficar conhecido (aproximação de rebalanceamento em início de ano):
   - Buy & Hold: peso S&P_t = 1 em todos os anos.
   - Momentum anual: peso S&P_t = 1 se r_(t-1) > 0, senão 0; em 1928, peso 0.
   - Contrarian anual: peso S&P_t = 1 se r_(t-1) < 0, senão 0; em 1928, peso 0.
3. Evoluir a riqueza por Wealth_(t+1) = Wealth_t × (1 + peso_t × r_t), seguindo o pseudocódigo do documento: `for (i=0;i<98;i++) { w_hold*=1+r[i]; w_mom*=1+(i>0 && r[i-1]>0 ? r[i] : 0); w_contra*=1+(i>0 && r[i-1]<0 ? r[i] : 0); }`.
4. Calcular CAGR = (Wealth_final/Wealth_inicial)^(1/N) − 1, com N = 98.
5. Calcular o max drawdown sobre a riqueza em fechamento anual (pico inicial = 1 na primeira observação) — não sobre preços intradiários ou mensais.
6. Calcular o turnover como soma das transições absolutas de peso, incluindo a primeira alocação, sem incluir venda final; e a fração de anos investido de cada regra.
7. Repetir os cálculos na divisão temporal de 49 + 49 anos (1928–1976 e 1977–2025), reiniciando a riqueza em US$ 100 em cada subperíodo, mas mantendo r[i-1] do histórico para a posição de 1977 (que usa o retorno de 1976).
8. Reportar os resultados calculados no documento como referência: período total — Buy & Hold CAGR 10,018279% (US$ 100 → US$ 1.157.590,84; DD −64,7695%; investido 100%); Momentum CAGR 6,915287% (→ US$ 70.129,55; DD −36,55%; investido 72,4490%; turnover 37); Contrarian CAGR 2,521499% (→ US$ 1.147,80; DD −61,5807%; investido 26,5306%; turnover 36). Treino 1928–1976 — B&H 8,367233%, Momentum 4,711717%, Contrarian 2,726506%. Teste 1977–2025 — B&H 11,694481%, Momentum 9,165230%, Contrarian 2,316901%.
9. Concluir de forma limitada: Buy & Hold superou as duas regras em CAGR nos três recortes nominais; Momentum reduziu o drawdown anual no total mas perdeu CAGR (isso não prova superioridade ajustada ao risco); Contrarian não mostrou vantagem; não há evidência de previsão nem de seleção de ações individuais.

## Ferramentas/permissões
- Cálculo em JS, conforme executado no documento; nenhuma ferramenta específica além disso — conhecimento procedimental. Sem código em repositório, sem CI e sem deploy no documento original.

## Limites e riscos
- Não é backtest empresarial, nem teste de CI; foi executado em cálculo JS, sem suíte automatizada de regressão.
- Os 98 retornos não foram reconciliados linha a linha com o XLS original; resultados condicionais à transcrição arredondada.
- Sem preços diários, execução real, latência, custo ou data exata de disponibilidade do retorno total; resultados sensíveis ao retorno hipotético do caixa, ao timing de rebalanceamento, a custos e à fonte arredondada.
- As regras foram escolhidas para demonstração nesta execução, não pré-registradas; o segundo bloco (1977–2025) é comparação temporal exploratória, NÃO holdout confirmatório independente.
- Para um backtest Buffett de empresas faltam: histórico de empresas inclusive delistadas, fundamentos publicados point-in-time, preços e dividendos ajustados, dados de qualidade e valuation, datas de publicação, benchmark e custos, regras pré-definidas, holdout intocado, licenças e auditoria de vieses — nada disso foi simulado como se estivesse disponível.

## Critérios de aceite
- Aritmética refeita reproduz, a partir dos 98 retornos, os CAGR, riquezas finais, drawdowns e turnovers reportados no passo 8.
- Regras aplicadas sem lookahead: a posição de cada ano depende apenas de r_(t-1), e 1928 tem peso 0 em Momentum e Contrarian.
- Relatório declara explicitamente as premissas (caixa 0%, sem custos/impostos/inflação) e o caráter exploratório, não confirmatório, da divisão temporal.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Resultados e critérios reproduzem o documento de origem; testes de aceitação, CI e integração seguem não executados, conforme os Limites do item.
