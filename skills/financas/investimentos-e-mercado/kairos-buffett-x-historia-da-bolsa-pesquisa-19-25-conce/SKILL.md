# SKILL-CC-KAI-18 — Auditoria de Concentração, Diversificação e Risco de Carteira (Portfolio Concentration & Risk Audit)

- **ID:** SKILL-CC-KAI-18
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS Buffett x História da Bolsa — Pesquisa 19-25 Concentração Diversificação e Risco (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Distinguir quantidade nominal de posições de diversificação econômica efetiva, identificando concentração, correlações, exposições compartilhadas (inclusive look-through de ETFs), liquidez e risco de perdas conjuntas de uma carteira, ampliando os riscos por empresa (etapa 18) para riscos conjuntos — sem pressupor que diversificação elimina perdas sistêmicas.

## Quando usar (gatilho)
- Ao auditar a concentração de uma carteira por emissor, setor, país, moeda, classe ou beneficiário econômico.
- Ao verificar se ETFs/tickers diferentes escondem as mesmas exposições subjacentes.
- Ao estimar perdas em cenários de estresse e choques conjuntos antes de qualquer decisão de rebalanceamento.

## Quando NÃO usar
- Para pressupor que diversificação elimina perdas sistêmicas, ou que correlação histórica baixa garante proteção futura.
- Para rotular concentração calculada como VaR — HHI mede concentração de capital, não correlação, risco de cauda ou liquidez.
- Para aplicar HHI long-only a carteiras long-short ou alavancadas sem convenção separada de gross/net exposure.
- Para autorizar rebalanceamento — recomendações de risco não são autorização; nenhuma ordem real.

## Entradas
- Contrato da skill proposta no documento: `portfolio_id`, `decision_at`, `holdings_asof`, `weights`, `cash`, `lookthrough_holdings`, `security_master`, `sector_country_currency`, `return_history_asof`, `covariance_method`, `liquidity_data`, `fundamentals_risk_flags`, `benchmark`, `stress_scenarios`, `source_license`, `tenant_scope`.
- Documentos reabertos no documento: Pesquisa 15/25 (falhas de tese/concentração/value traps) e Pesquisa 18/25 (qualidade financeira e solvência).

## Saídas
`concentration_by_dimension`, `HHI`, `effective_positions`, `overlap_exposures`, `factor_exposures`, `correlation_diagnostics`, `covariance_quality`, `stress_losses`, `liquidity_warnings`, `fundamental_risk_aggregation`, `missing_inputs`, `confidence`, `counterarguments`, `trace_id`, `source_refs`, `status`.

## Procedimento
1. Mapear as sete dimensões de risco: D1 concentração por emissor, setor, país, moeda, classe e beneficiário econômico, mapeando ADRs, holdings e exposições indiretas para evitar duplicação; D2 correlação/covariância histórica com janelas, frequência, regime e estimadores documentados (correlação passada não garante estabilidade futura); D3 fatores comuns (mercado, duration/juros, crédito, inflação, crescimento, energia, dólar, liquidez); D4 risco de cauda e estresse (drawdown, quedas simultâneas, perda condicional, gaps — sem extrapolar normal sem teste); D5 liquidez e concentração operacional (volume, bid-ask, market impact, capacidade de saída, restrições, contraparte); D6 risco fundamental agregado (peso de empresas com dívida/caixa/solvência deteriorados, reaproveitando a etapa 18); D7 risco de modelo (janelas curtas, dados ausentes, estimativas instáveis, parâmetros com hindsight).
2. Calcular concentração long-only plenamente investida: pesos w_i >= 0 com soma = 1; HHI = soma(w_i^2); número efetivo de posições N_eff = 1/HHI (HHI > 0). Exemplo do documento: pesos 40%, 25%, 15%, 10%, 10% => HHI = 0,265 e N_eff = 3,7736; pesos iguais de 20% => HHI = 0,2 e N_eff = 5.
3. Registrar que concentração de capital não mede correlação, risco de insolvência nem diversificação econômica; em carteiras long-short ou alavancadas, especificar convenção separada de gross/net exposure — HHI long-only não se aplica automaticamente.
4. Estimar a variância de carteira sigma_p^2 = w' Sigma w apenas com matriz de covariância compatível e positiva semidefinida, destacando erros de estimação; matriz não PSD => rejeitar ou corrigir com método auditado.
5. Aplicar choques: P&L linear aproximado = soma(w_i × shock_i), válido apenas como simplificação — não usar para derivativos não lineares sem aviso.
6. Confrontar os contraexemplos C01–C08: cinco techs com HHI mínimo mas concentração setorial alta; ETFs diferentes com holdings sobrepostos; ativos pouco correlacionados em mercado calmo que caem juntos sob choque sistêmico; duration longa e ações perdendo juntos em choque inflacionário; ativo ilíquido concentrado com risco de saída não capturado por volatilidade; moedas diferentes com mesma exposição ao dólar/ciclo; múltiplos emissores frágeis gerando risco agregado de solvência; covariância com poucas observações gerando falsa precisão.
7. Consolidar exposições look-through sem dupla contagem (ETFs sobrepostos, dois tickers da mesma companhia agregados por emissor), converter moedas point-in-time ou separar a exposição cambial, não misturar retorno total com retorno de preço, e propagar os flags fundamentais da etapa 18.
8. Emitir status: VALIDATED (só com reconciliação de holdings e testes independentes), COMPUTED_UNVERIFIED, DATA_INCOMPLETE, INCONCLUSIVE ou REJECTED. Recomendações de risco não implicam autorização de rebalanceamento; nenhuma ordem real.

## Ferramentas/permissões
Nenhuma ferramenta específica — conhecimento procedimental. Políticas do documento: point-in-time, segregação por tenant, licenças, snapshots versionados e sem ordens reais.

## Limites e riscos
- Metodologia, exemplos matemáticos e contrato especificados; sem backtest, código integrado ou teste automatizado no documento.
- Hipóteses H1–H6 (fatores explicam perdas conjuntas melhor que contagem de posições; overlap de ETFs; covariância regularizada; estresse de correlação alta; filtros de liquidez; risco fundamental + exposição) não executadas — exigem holdings point-in-time, delistings, regimes, holdout temporal e pré-registro.
- Cálculos são adaptação quantitativa proposta para o Kairos, não regras literais de Buffett/Graham; correlação histórica baixa não é garantia de proteção e concentração calculada não é estimativa de VaR.

## Critérios de aceite
Testes propostos T01–T25 do documento, incluindo: T01 pesos [0,4; 0,25; 0,15; 0,1; 0,1] => HHI 0,265 e N_eff 3,7736; T02 cinco pesos de 0,2 => HHI 0,2 e N_eff 5; T03 pesos que não somam 1 => validar/rejeitar ou normalizar com política explícita; T04 peso negativo => classificar long-short, sem HHI long-only silencioso; T05 ETFs sobrepostos => exposição consolidada sem dupla contagem; T07 ativos correlacionados => alerta mesmo com HHI baixo; T08 covariância não PSD => rejeitar/corrigir; T09 observações insuficientes => INCONCLUSIVE; T11 choque conjunto -20% em duas posições de 50% => perda linear -20%; T15 liquidez ausente => UNKNOWN, não "líquido"; T17 dados após `decision_at` => LEAKAGE; T20 determinístico; T21 tenant incorreto => DENY; T23 correlação baixa não vira garantia; T24 concentração não rotulada como VaR; T25 nenhuma ordem real.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
