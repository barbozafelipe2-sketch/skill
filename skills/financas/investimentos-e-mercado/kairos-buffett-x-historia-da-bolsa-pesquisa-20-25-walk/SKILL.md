# SKILL-CC-KAI-19 — KAIROS Buffett x História da Bolsa — Walk-Forward e Holdout

- **ID:** SKILL-CC-KAI-19
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS Buffett x História da Bolsa — Pesquisa 20-25 Walk Forward e Holdout (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Validar se regras de seleção, valuation, qualidade e risco preservam desempenho líquido e estabilidade quando aplicadas a períodos futuros nunca usados na calibração, usando desenho walk-forward, holdout intocado, dados point-in-time e controles contra autoengano — sem declarar que uma estratégia funciona por um backtest positivo isolado.

## Quando usar (gatilho)
- Ao testar estratégia de seleção/valuation/qualidade antes de promovê-la.
- Ao separar treino, validação e teste final cronológico.
- Ao auditar vazamento temporal, survivorship bias, custos e reprodutibilidade de um backtest.

## Quando NÃO usar
- Para declarar que uma estratégia funciona por um backtest positivo isolado.
- Para reutilizar período já inspecionado como holdout independente ou otimizar sobre o teste final — consulta repetida anula a independência do holdout.
- Para tratar o calendário exemplificativo do documento como resultado empírico — nenhum backtest histórico foi executado.
- Para chamar retorno excedente bruto de alpha causal ou estatisticamente significativo.

## Entradas
- strategy_id, version, universe_asof, point_in_time_dataset
- training_windows, validation_windows, holdout_window, embargo_policy
- execution_policy, benchmark, cost_model, risk_limits, source_license, tenant_scope
- Universo investível histórico, frequência de decisão, regras de seleção, preço de execução, dividendos, custos, tratamento de caixa e benchmarks definidos ANTES de ver o holdout
- Pesquisas 17/25 (valuation/margem) e 19/25 (concentração/risco) como base de regras

## Saídas
- immutable_manifest, fold_results, aggregate_metrics
- holdout_integrity, leakage_audit, survivorship_audit, execution_realism
- robustness_report, multiple_testing_log, uncertainty, trace_id, status (DESIGN_ONLY, DATA_INCOMPLETE, LEAKAGE_DETECTED, COMPUTED_UNVERIFIED, VALIDATED, REJECTED)

## Procedimento
1. Pré-registrar universo, frequência, regras, execução, dividendos, custos, caixa e benchmarks antes de inspecionar o holdout; separar pesquisa exploratória de teste confirmatório.
2. Estruturar treino (estimar parâmetros só com passado), validação (escolher hiperparâmetros/thresholds entre alternativas pré-registradas) e holdout (avaliação final sem ajustes; consulta repetida para redesenho anula sua independência).
3. Executar walk-forward: para cada origem t, treinar até t, validar em janela anterior a t, congelar parâmetros e avaliar em (t, t+h]; avançar t e só reexecutar conforme política de atualização pré-definida.
4. Aplicar embargo/purge removendo observações com rótulos sobrepostos entre treino/validação/teste.
5. Respeitar a fonte temporal: usar só registros com published_at <= decision_at; distinguir decision_at, published_at, ingested_at, effective_at e revised_at; retificações não reescrevem snapshots antigos; aplicar lag conservador documentado e sensibilidade quando faltarem timestamps.
6. Preservar identificadores permanentes de falências, fusões e delistings; não reconstruir universo histórico com constituintes atuais.
7. Comparar os braços A (múltiplos simples), B (margem conservadora), C (qualidade+margem) e D (benchmark passivo) com as regras de carteira da etapa 19 (concentração por emissor/setor/fator, correlação, liquidez, estresse), em retornos totais, períodos, moeda e calendário equivalentes, com custos, slippage, corporate actions e caixa.
8. Calcular as métricas pré-registradas por fold, agregadas e com incerteza: retorno total e CAGR líquido, excesso sobre benchmark, drawdown máximo, volatilidade, Sharpe/Sortino com taxa livre explícita, turnover, hit rate com cautela, risco de cauda, estabilidade entre regimes, participação de delistings, cobertura e desvio simulação vs. preço exequível. Não escolher retrospectivamente só folds favoráveis.
9. Aplicar os controles C01–C10: congelar código/parâmetros/hipóteses antes do holdout, versionar dados/hashes/manifesto, não otimizar sobre o teste final, manter todos os experimentos (inclusive negativos), registrar quantas estratégias/thresholds foram testados, separar significância estatística de relevância econômica, avaliar crises/inflação/juros altos/mudança de regime, estimar incerteza, validar ledger de carteira/caixa e reproduzir por executor independente.
10. Emitir manifesto imutável e relatório com fold_results, aggregate_metrics, holdout_integrity, leakage_audit, survivorship_audit, execution_realism, robustness_report, multiple_testing_log, uncertainty e status; VALIDATED só após dados reconciliados, execução determinística, auditoria independente e testes pertinentes.

## Ferramentas/permissões
- Nenhuma ferramenta específica — conhecimento procedimental. Nenhuma ordem financeira real.

## Limites e riscos
- Estado do documento: protocolo de validação e exemplos de calendário; SEM backtest histórico executado. Etapas 05/25 e 16/25 permaneciam pendentes na data do documento.
- Calendário exemplificativo (treino 2000–2011, validação 2012–2015, holdout 2016–2019; novo ciclo treino 2000–2015, validação 2016–2019, teste 2020–2023) não é resultado empírico e não garante cobertura/licença de dados; período já inspecionado como holdout não é independente como validação global.
- Hipóteses H1–H6 não testadas. Retorno excedente bruto não é alpha causal nem estatisticamente significativo.

## Critérios de aceite
- Testes de aceitação propostos T01–T25 (não executados no documento), incluindo: published_at após decision_at => LEAKAGE_DETECTED; restatement não altera decisão histórica; delistado permanece no universo; divisão aleatória não substitui holdout cronológico; parâmetros do teste final não recalibrados após inspeção; purge/embargo em janelas sobrepostas; custos >0 reduzem retorno líquido; preços não executáveis rejeitam fill fictício; dividendos/splits contabilizados uma vez; carteira/caixa reconciliam; métricas por fold preservadas mesmo negativas; dados faltantes => DATA_INCOMPLETE; mesma versão/snapshot => resultados reproduzíveis; tenant diferente => DENY; nenhuma ordem real executada.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
