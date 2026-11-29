# SKILL-CC-KAI-16 — Valuation e Margem de Segurança com Gate de Backtest (Margin of Safety Backtest Gate)

- **ID:** SKILL-CC-KAI-16
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS Buffett x História da Bolsa — Pesquisa 17-25 Valuation e Margem de Segurança (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Testar, sob pergunta pré-registrada, se filtros conservadores de valuation — isolados ou combinados com qualidade — melhoram retorno líquido e risco versus valuation simples e benchmark, estimando valor intrínseco apenas com informações conhecidas na data de cada decisão, com fórmula explícita de margem de segurança, valuation por cenários e protocolo anti-hindsight/anti-overfitting.

## Quando usar (gatilho)
- Ao calcular margem de segurança a partir de uma estimativa conservadora point-in-time.
- Ao desenhar um backtest comparando valuation simples, MOS, MOS+qualidade e benchmark passivo.
- Ao auditar um valuation por cenários (DCF) quanto a consistência de denominadores, valor terminal e dupla contagem.

## Quando NÃO usar
- Para afirmar que os braços B ou C superaram o índice, que margem de segurança garante retorno ou que os testes de aceitação passaram — o backtest NÃO foi executado no documento.
- Para reconstruir o universo de 1990 com sobreviventes de 2025, ou fazer backtest de seleção individual com séries anuais agregadas do S&P 500.
- Para tratar haircut arbitrário como valor conservador em produção — ele deve derivar de cenários fundamentados.
- Para usar "alpha" sem modelo de fatores e significância.

## Entradas
- Contrato da skill proposta no documento: `strategy_version`, `decision_at`, `universe_snapshot`, `point_in_time_fundamentals`, `price_total_return_data`, `valuation_assumptions`, `quality_rules`, `portfolio_rules`, `benchmark`, `costs`, `calendar`, `source_licenses`, `tenant_scope`.
- Dados mínimos para backtest real (seção 5 do documento): universo histórico completo com falidas/adquiridas/delistadas, identificadores permanentes e corporate actions, preço ajustado e dividendos, filings com timestamps e restatements, cash flow, capex, dívida, ações diluídas, setor histórico, fatores de risco, custos, liquidez, taxa livre de risco, benchmark total return e licença comercial.

## Saídas
`experiment_manifest`, `data_coverage`, `leakage_audit`, `valuation_scenarios`, `entry_signals`, `trades_paper_only`, `performance_metrics`, `robustness`, `uncertainty`, `failure_cases`, `trace_id`, `reproducibility_hash`, `status`.

## Procedimento
1. Partir da pergunta pré-registrada e das hipóteses alternativas (vantagem some após custos; depende de um regime; qualidade reduz perdas e retorno; valor intrínseco incerto demais para classificar descontos) — nenhuma validada empiricamente no documento.
2. Estruturar os quatro braços com universo, rebalanceamento, pesos, caixa e custos idênticos quando comparáveis: A — valuation simples por múltiplos pré-definidos comparáveis por setor; B — MOS sobre estimativa conservadora point-in-time; C — MOS + filtros de qualidade financeira e solvência definidos antes do teste; D — benchmark passivo S&P 500 total return, mesma moeda e período. Separar teste de seleção da construção de portfólio.
3. Calcular MOS=(V_conservador−P)/V_conservador, com V_conservador>0 e P>=0. Exemplos do documento: P=70, V_central=100 sem haircut => MOS 30%; haircut 25% => V_conservador=75, MOS 6,6667%; haircut 40% => V_conservador=60, MOS -16,6667%. Haircuts são cenários de engenharia, não intervalos de confiança nem atribuição literal a Graham; em produção, o valor conservador deve derivar de cenários fundamentados (cash flow, crescimento, reinvestimento, custo de capital), não de haircut arbitrário.
4. Fazer valuation por cenários: DCF de FCFE/custo de equity ou FCFF/WACC com denominadores coerentes, ponte enterprise-to-equity, dívida líquida, minoritários e ações diluídas; três cenários (downside, base, upside) com premissas versionadas, ranges e sensibilidades; proibir múltiplos incompatíveis, dupla contagem de crescimento e terminal value sem plausibilidade econômica; empresas financeiras exigem modelos próprios; valor intrínseco indefinido ou negativo => INCONCLUSIVE, não margem falsa.
5. Aplicar o protocolo anti-hindsight/anti-overfitting: definir universo e regra antes de olhar o holdout; separar treino/validação/teste cronologicamente com walk-forward expanding/rolling e purge/embargo quando houver sobreposição; congelar dados por `decision_at`; incluir custos, bid-ask, slippage, market impact plausível e impostos em análise separada, limitando turnover; controlar testes múltiplos e seleção de parâmetros; publicar todos os braços e resultados negativos; relatar incerteza, risco de sobrevivência e cobertura; não usar "alpha" sem modelo de fatores e significância.
6. Reportar as métricas pré-definidas: CAGR, retorno acumulado líquido, excesso sobre benchmark, max drawdown, volatilidade, downside deviation, Sharpe/Sortino com premissas, turnover, taxa de acerto, perda permanente, participação dos delistings, concentração, liquidez, cobertura e estabilidade por década — com média, dispersão e intervalos, nunca win rate isolado; testar robustez a pequenas mudanças de premissas, taxas e datas.
7. Emitir status: DESIGN_ONLY, DATA_INCOMPLETE, COMPUTED_UNVERIFIED, VALIDATED ou REJECTED — VALIDATED só após reconciliação e testes independentes. Nunca reconstruir o universo de 1990 com sobreviventes de 2025; séries anuais agregadas do S&P 500 não permitem backtest de seleção individual.

## Ferramentas/permissões
Nenhuma ferramenta específica — conhecimento procedimental. Proibição de qualquer ordem financeira real; acesso por tenant e rastreabilidade.

## Limites e riscos
- Backtest histórico NÃO executado no documento; apenas protocolo quantitativo e testes aritméticos ilustrativos.
- Não afirmar: que a estratégia B ou C superou o índice; que MOS garante retorno; que os testes de aceitação passaram; que existe integração.
- Fonte conceitual: Graham, The Intelligent Investor, cap. 20 — manter a distinção entre o princípio e a adaptação matemática moderna; não houve consulta integral licenciada da obra nesta execução.

## Critérios de aceite
Testes propostos T01–T25 do documento, incluindo: T01 P=70/V=100 => MOS 30%; T02 V_conservador=75 => 6,6667%; T03 V_conservador=60 => -16,6667%; T04 V<=0 => INCONCLUSIVE; T06 filing após a decisão => LEAKAGE; T07 universo sem falidas => SURVIVORSHIP_BIAS; T10 modelos de fluxo/desconto inconsistentes => rejeição; T11 valor terminal desproporcional => alerta; T12 financeira sem valuation adequado => INCONCLUSIVE; T14 custos >0 reduzem retorno líquido; T15 janela de teste não calibra thresholds; T20 mesmo snapshot/parâmetros => determinístico; T23 diferença bruta não chamada de alpha; T24 todos os braços A/B/C/D publicados, inclusive negativos; T25 nenhuma ordem real.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
