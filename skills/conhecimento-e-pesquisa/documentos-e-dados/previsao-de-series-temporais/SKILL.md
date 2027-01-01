---
name: previsao-de-series-temporais
description: "Gera previsões de séries temporais (demanda, métricas, preços) com modelos simples e verificáveis (média móvel, sazonalidade, baseline), intervalo de confiança declarado e backtest obrigatório. Use quando o usuário pedir projeção, forecast ou 'o que esperar nos próximos N períodos'. NÃO use para decisões de alto risco sem dados históricos suficientes ou para extrapolar tendências não-estacionárias. Gatilhos: previsão, forecast, projeção temporal, o que esperar, série temporal."
type: workflow
lifecycle: active
version: 1.0
---

# Previsão de Séries Temporais

## Propósito
Produzir previsões de séries temporais com método declarado, intervalo de confiança e evidência de backtest, nunca apresentando ponto único como certeza.

## Quando usar
- Projeção de demanda, métricas operacionais, preços ou volumes com histórico.
- Baseline para comparação com modelos mais complexos.
- "O que esperar nos próximos N períodos" com dados.

## Quando NÃO usar
- Série com menos de 2 ciclos de sazonalidade ou dados insuficientes.
- Decisão de alto risco (financeiro, saúde, legal) sem validação humana adicional.
- Extrapolação de tendência linear em regime não-estacionário sem declaração explícita de risco.
- Como substituto de análise causal ou modelo econométrico completo.

## Procedimento
1. Inspecionar a série: frequência, lacunas, outliers, sazonalidade, tendência, estacionariedade visual.
2. Declarar horizonte, granularidade e método (média móvel, sazonal naive, Holt-Winters simples, ou baseline declarado).
3. Separar holdout temporal (nunca aleatório) para backtest.
4. Gerar previsão + intervalo (ex.: percentis empíricos ou residual std).
5. Calcular métricas de erro no holdout (MAE, MAPE, bias).
6. Entregar: ponto central, intervalo, método, backtest, limitações e o que invalidaria a previsão.

## Checklist
- [ ] Série inspecionada e frequência declarada
- [ ] Método e horizonte explícitos
- [ ] Holdout temporal usado
- [ ] Intervalo de confiança ou faixa reportada
- [ ] Métrica de erro no backtest calculada
- [ ] Limitações e condição de invalidação escritas

## Armadilhas comuns
- Previsão pontual sem faixa.
- Holdout aleatório (vazamento temporal).
- Ignorar sazonalidade óbvia.
- Extrapolar além do horizonte testado.
- Apresentar modelo complexo sem baseline simples batido.

## Limites
Métodos simples e verificáveis. Dados insuficientes = recusar ou declarar alta incerteza. Não é aconselhamento de investimento ou operacional crítico.

## Changelog
- v1.0 (2026-01-01): expansão do placeholder para skill completa (daily audit Poseidon).
