# SKILL-CC-KAI-13 — Auditoria de Performance Relativa Berkshire vs S&P 500 (Benchmark Relative Performance Audit)

- **ID:** SKILL-CC-KAI-13
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS Buffett x História da Bolsa — Pesquisa 14-25 Berkshire vs S&P 500 (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Auditar a comparação oficial entre o valor de mercado por ação da Berkshire Hathaway e o retorno total do S&P 500 com dividendos (1965–2025), usando a fonte primária da Berkshire, distinguindo retorno de ação de retorno contábil, períodos irregulares de diferença bruta chamada de alpha, e preparando a análise temporal adicional (janelas móveis, drawdown, tracking error) sem lookahead.

## Quando usar (gatilho)
- Ao citar, comparar ou avaliar o desempenho histórico da Berkshire contra o S&P 500.
- Ao montar uma auditoria de performance relativa de um ativo contra um benchmark de retorno total.
- Quando for preciso evitar alegações falsas como "Buffett sempre protegeu em crises" ou tratar diferença em pontos percentuais como alpha.

## Quando NÃO usar
- Para chamar diferença anual em pontos percentuais de alpha — alpha exige benchmark, risco, modelo e testes adequados.
- Para alegar que Buffett "sempre protegeu em crises" — o histórico tem perda maior que o benchmark (1974, -48,7% vs -26,4%) e longos intervalos de underperformance.
- Para tratar desempenho histórico como replicável hoje ou prova de retorno futuro — tamanho, acesso a capital, seguros, tributação e governança afetam a replicabilidade.
- Para recalcular ganhos totais a partir de CAGRs arredondados ou tratar 1965–1967 como anos civis homogêneos.

## Entradas
- Contrato da skill proposta no documento: `asset_returns`, `benchmark_total_returns`, `calendar_alignment`, `corporate_actions`, `dividends`, `observation_period`, `source_asof`, `decision_at`, `source_uri`, `source_hash`, `currency`, `license`, `tenant_scope`.
- Fonte primária: Berkshire Hathaway Annual Report 2025, tabela "Berkshire's Performance vs. the S&P 500" (e cópia oficial da carta 2025).

## Saídas
`CAGR_asset`, `CAGR_benchmark`, `cumulative_relative_wealth`, `annual_active_returns`, `rolling_window_comparisons`, `drawdowns`, `tracking_error`, `uncertainty`, `evidence_refs`, `anomalies`, `status`.

## Procedimento
1. Consultar a fonte primária (Annual Report 2025 da Berkshire) — fonte oficial tem precedência sobre resumo secundário divergente.
2. Registrar as convenções da tabela: compara variação anual no valor de mercado por ação da Berkshire com retorno total do S&P 500 com dividendos; não somar dividendos novamente ao S&P.
3. Preservar os resultados oficiais publicados: CAGR 1965–2025 Berkshire 19,7% vs S&P 500 10,5% (diferença de 9,2 pp); ganho total 1964–2025 Berkshire +6.099.294% vs S&P 500 +46.061%. Não recalcular ganhos totais a partir de CAGRs arredondados alegando equivalência exata; não calcular CAGR por média aritmética.
4. Tratar o calendário irregular explicitamente: 1965 e 1966 encerrados em 30/09; 1967 contém 15 meses até 31/12; anos seguintes seguem ano civil — não tratar 1965–1967 como anos civis homogêneos.
5. Registrar anos de underperformance e de risco a partir da tabela (exemplos documentados, não exaustivos): 1999 (-19,9% vs +21,0%), 2009 (+2,7% vs +26,5%), 2019, 2020, 2023, 2025; resiliência/risco: 1974 (-48,7% vs -26,4% — perda maior, sem rótulo de proteção garantida), 2008 (-31,8% vs -37,0%), 2022 (+4,0% vs -18,1%), 2015 (-12,5% vs +1,4%).
6. Distinguir diferença anual em pontos percentuais de retorno relativo composto e de alpha: alpha requer benchmark, risco, modelo e testes adequados; diferenciar análise descritiva de inferência causal sobre habilidade.
7. Protocolo adicional (não executado no documento): extrair a tabela integral 1965–2025 em formato estruturado preservando versão e hash; reconciliar ano a ano com o PDF oficial; a partir de 1968, computar janelas móveis 3/5/10/20 anos, CAGR relativo, anos de underperformance, tracking error, drawdown anual e recuperação.
8. Não usar dados de 2025 para selecionar retrospectivamente períodos ou estratégias que seriam conhecidos em 1980; comparar com versões de benchmark adequadas e registrar custos, dividendos, liquidez e efeitos tributários.
9. Emitir as saídas com um dos estados: VERIFIED_SOURCE, COMPUTED_UNVERIFIED, INCONCLUSIVE ou VALIDATED — VALIDATED apenas com testes e reconciliação. Períodos com retornos faltantes => INCONCLUSIVE; moedas diferentes entre ativo e benchmark => rejeitar sem conversão.

## Ferramentas/permissões
Nenhuma ferramenta específica — conhecimento procedimental. Isolamento de tenant, respeito à licença da fonte e nenhuma execução real de ordens.

## Limites e riscos
- O desempenho histórico da Berkshire não implica que a estratégia possa ser copiada hoje, nem comprova retorno futuro; tamanho, acesso a capital, seguros, tributação, aquisições e governança afetam a replicabilidade.
- O histórico contém riscos, grandes perdas e longos intervalos de underperformance.
- No documento: pipeline automatizado, rolling windows, regressão de fatores, causalidade, backtest, integração, CI e deploy NÃO foram testados; pendentes a extração/reconciliação dos 61 pares anuais e os cálculos reprodutíveis.

## Critérios de aceite
Checklist e testes propostos T01–T20 do documento, incluindo: T01 retorno da Berkshire é preço de mercado por ação, não book value; T02 S&P inclui dividendos (não somar de novo); T03/T04 CAGR e ganho total oficiais preservados; T05 períodos 1965–1967 não homogêneos; T06 1999 -19,9% vs +21,0%; T07 1974 -48,7% sem rótulo de proteção; T11 rolling window sem informação após a decisão; T12 diferença em pp não chamada de alpha; T14 faltantes => INCONCLUSIVE; T16 tenant diferente => DENY; T18 resultado determinístico para mesmo snapshot/versão; T20 nenhuma ordem real executada.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
