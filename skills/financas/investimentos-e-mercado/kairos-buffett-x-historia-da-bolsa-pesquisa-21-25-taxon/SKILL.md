# SKILL-CC-KAI-20 — KAIROS Buffett x História da Bolsa — Taxonomia de Erros e Acertos

- **ID:** SKILL-CC-KAI-20
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS Buffett x História da Bolsa — Pesquisa 21-25 Taxonomia de Erros e Acertos (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Avaliar decisões separando qualidade ex ante (processo, evidência, risco, consistência com regras) de resultado ex post (retorno, perda, benchmark, eventos), usando matriz de quadrantes, taxonomia operacional de 16 falhas e 8 categorias de acerto, para não confundir sorte, habilidade e causalidade.

## Quando usar (gatilho)
- Ao revisar uma decisão/paper trade após o desfecho.
- Ao classificar um erro ou acerto sem reescrever a justificativa original.
- Ao auditar calibração, atribuição e aprendizado a partir de decisões registradas.

## Quando NÃO usar
- Para confundir resultado com qualidade de decisão — lucro não valida método e perda não prova erro de processo.
- Para atribuir causalidade sem contrafactual plausível — nesse caso, UNKNOWN.
- Para reescrever a justificativa original após o desfecho — o registro ex post é append-only e não altera o ex ante.
- Para atribuir as categorias literalmente a Graham ou Buffett — é desenho operacional proposto pro Kairos.

## Entradas
- ex_ante_snapshot congelado em decision_at, decision_at, data_lineage, policy_version
- paper_execution_log, evaluation_horizon, ex_post_market_data, benchmark, costs
- risk_constraints, source_license, tenant_scope
- Referências: Pesquisa 15/25 (falhas de tese/value traps) e 20/25 (walk-forward/holdout/hindsight)

## Saídas
- process_quality_findings, outcome_findings, error_codes, success_codes
- causal_uncertainty, calibration_diagnostics, counterfactual_limits, corrective_actions
- trace_id, reproducibility_hash, status (PENDING_OUTCOME, INCONCLUSIVE, PROCESS_COMPLIANT, PROCESS_DEFECT, REVIEW_REQUIRED, VALIDATED — processo e resultado modelados separadamente)

## Procedimento
1. Congelar e preservar o registro ex ante com os campos do modelo: decision_id, tenant_id, strategy_version, decision_at, source_snapshot_ids, published_at, input_hashes, thesis, counter_thesis, alternatives, intrinsic_value_scenarios, uncertainty, confidence_definition, expected_horizon, risk_budget, position_limits, invalidation_triggers, proposed_paper_action, approval_policy, analyst_version. Dados ausentes ficam explícitos.
2. Classificar na matriz: Q1 processo adequado + resultado favorável (possível acerto, não prova habilidade); Q2 processo adequado + resultado desfavorável (perda compatível com incerteza); Q3 processo inadequado + resultado favorável (lucro não valida método); Q4 processo inadequado + resultado desfavorável (erro de processo observável); Q5 evidência insuficiente => INCONCLUSIVE.
3. Atribuir códigos de falha quando aplicáveis: E01 DATA_ERROR, E02 LOOKAHEAD, E03 SURVIVORSHIP, E04 THESIS_ERROR, E05 VALUATION_ERROR, E06 QUALITY_ERROR, E07 RISK_ERROR, E08 EXECUTION_ERROR, E09 BENCHMARK_ERROR, E10 CALIBRATION_ERROR, E11 OVERFITTING, E12 GOVERNANCE_ERROR, E13 ATTRIBUTION_ERROR, E14 MODEL_DRIFT, E15 COMMUNICATION_ERROR, E16 UNKNOWN.
4. Atribuir códigos de acerto auditáveis quando aplicáveis: A01 PROCESS_COMPLIANCE, A02 EVIDENCE_QUALITY, A03 RISK_DISCIPLINE, A04 FORECAST_CALIBRATION, A05 EXECUTION_FIDELITY, A06 REPRODUCIBILITY, A07 ROBUSTNESS, A08 CORRECTIVE_LEARNING. Nenhum garante lucro.
5. Registrar o ex post sem alterar o ex ante (append-only, com versão e trilha): decision_id, evaluation_at, maturity_policy, observed_total_return, benchmark_total_return, costs, paper_execution_log, outcomes, realized_risks, unanticipated_events, ex_ante_rule_compliance, failure_codes, success_codes, evidence_refs, causal_claim_status, reviewer_id, adjudication, next_hypothesis. Trade não maturado => PENDING_OUTCOME.
6. Aplicar as regras de atribuição R01–R12: revisar processo por critérios ex ante e desfecho separado; ex post só propõe nova hipótese; separar falhas técnicas objetivas de perdas de mercado; calibração exige previsões probabilísticas comparáveis, horizonte e amostra suficiente (Brier/log loss quando apropriado); diferenciar previsão de direção, retorno esperado e alocação; causalidade exige contrafactual plausível, senão UNKNOWN; estratégia nova passa por walk-forward/holdout antes de promoção; registrar experimentos malsucedidos e custo de oportunidade; separar erros corrigíveis de choques imprevisíveis; não recompensar por P&L bruto isolado; revisão adversarial aponta contraprovas; nunca executar ordens reais.
7. Emitir achados de processo e de resultado em estados separados, com ações corretivas e hash de reprodutibilidade.

## Ferramentas/permissões
- Nenhuma ferramenta específica — conhecimento procedimental. Governança: registros append-only, acesso por tenant, licenças, replay determinístico, sem ordens reais.

## Limites e riscos
- Estado do documento: taxonomia, protocolo de atribuição e testes propostos; SEM casos históricos classificados, backtest ou integração. Etapas 05/25 e 16/25 pendentes na data.
- Taxonomia é desenho operacional proposto para o Kairos; não atribuir as categorias literalmente a Graham ou Buffett.
- Não confundir correlação com causalidade nem desfecho negativo com falha metodológica. Hipóteses H1–H6 não testadas.

## Critérios de aceite
- Testes de aceitação propostos T01–T25 (não executados), incluindo: processo adequado + perda não marca erro automático; processo inadequado + lucro não marca qualidade alta; falta de evidência => INCONCLUSIVE; não maturado => PENDING_OUTCOME; alteração ex post da tese bloqueada; documento posterior a decision_at => LOOKAHEAD; exclusão de delisted => SURVIVORSHIP; cotação sem timestamp => DATA_ERROR; split/dividendo ou paper order duplicados => erro tipado; benchmark em moeda diferente => BENCHMARK_ERROR; ganho bruto não prova alpha; revisão adversarial inclui contraevidência; holdout consultado para otimizar => OVERFITTING; tenant divergente => DENY; hash/snapshot preservam replay; nenhuma ordem real.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
