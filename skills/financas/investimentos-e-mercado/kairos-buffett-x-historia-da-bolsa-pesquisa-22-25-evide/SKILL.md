# SKILL-CC-KAI-21 — KAIROS Buffett x História da Bolsa — Evidência e Confiança

- **ID:** SKILL-CC-KAI-21
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS Buffett x História da Bolsa — Pesquisa 22-25 Evidência e Confiança (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Pontuar a força da evidência de cada afirmação e, separadamente, a confiança preditiva calibrada, usando classificação qualitativa, oito dimensões auditáveis, gates bloqueantes e métricas de calibração (Brier e complementos), sem transformar convicção subjetiva ou descrição histórica em probabilidade de lucro.

## Quando usar (gatilho)
- Ao avaliar se uma afirmação descritiva, causal, preditiva ou normativa está sustentada.
- Ao decidir se uma previsão pode ser expressa como probabilidade calibrada.
- Ao emitir um Evidence Card antes de promover padrão, backtest ou conclusão.

## Quando NÃO usar
- Para transformar convicção subjetiva ou descrição histórica em probabilidade de lucro.
- Para usar linguagem de "80% de chance" sem modelo calibrado — sem calibration_metrics, confidence_status = NOT_ASSESSED.
- Para herdar a classe de evidência do documento — a classificação é por afirmação, não por documento.
- Como ordem financeira ou autorização de paper trade.

## Entradas
- claim, claim_type (DESCRIPTIVE | CAUSAL | PREDICTIVE | NORMATIVE), decision_at
- source_snapshots, dataset_manifest, validation_runs, forecast_log, outcome_log
- license, tenant_scope
- Referências: Pesquisas 16/25 (seleção point-in-time), 21/25 (qualidade da decisão) e 23/25 (biblioteca de padrões)

## Saídas
- evidence_card, dimension_assessments, evidence_strength, confidence_status
- calibration_report, contraindications, missing_evidence, next_tests, trace_id
- status (NOT_ASSESSED, INCONCLUSIVE, LIMITED, MODERATE, STRONG, LEAKAGE_DETECTED, REJECTED)

## Procedimento
1. Distinguir as três dimensões não intercambiáveis: EVIDENCE_STRENGTH (suporte da afirmação), PREDICTIVE_CONFIDENCE (calibração observada de previsões futuras; não é confiança subjetiva do LLM) e DECISION_QUALITY (aderência ex ante a regras). Nenhuma equivale a probabilidade de lucro.
2. Identificar a afirmação específica e seu tipo; recuperar fontes, snapshots e permissões.
3. Verificar integridade temporal e cobertura; verificar método, cálculos, baseline e reprodutibilidade.
4. Avaliar as oito dimensões, cada uma PASS/PARTIAL/FAIL/UNKNOWN com evidência e justificativa: D1 SOURCE_PROVENANCE, D2 TEMPORAL_VALIDITY, D3 DATA_COVERAGE, D4 METHOD_REPRODUCIBILITY, D5 ROBUSTNESS, D6 INDEPENDENT_REVIEW, D7 CLAIM_FIT, D8 UNCERTAINTY_DISCLOSURE. Falha crítica temporal bloqueia alegação preditiva.
5. Aplicar os gates G1–G10: fonte ausente/fabricada => INSUFFICIENT; dado posterior à decisão => LEAKAGE_DETECTED e bloquear validação; sem delistings => não validar seleção histórica; backtest sem custos => não alegar performance líquida; holdout reutilizado para tuning => invalidar confirmatório; padrão DESCRIPTIVE_HISTORICAL não recebe PREDICTIVE_VALIDATED automaticamente; projeção sem evento/horizonte/amostra => NOT_ASSESSED; revisão adversarial ausente => registrar limitação; dados insuficientes => INCONCLUSIVE; tenant/licença inválidos => bloquear.
6. Classificar qualitativamente por afirmação (não herdar classe do documento): STRONG, MODERATE, LIMITED, INSUFFICIENT ou NOT_ASSESSED. Evitar score numérico arbitrário; escala quantitativa futura exige pesos/thresholds pré-registrados e validados. STRONG descritivo não implica previsão validada.
7. Para afirmações preditivas, exigir previsões ex ante maturadas: definir evento binário y_i, previsão p_i em [0,1] registrada antes do desfecho, horizonte, população e maturação; calcular Brier Score = (1/N) * soma (p_i - y_i)^2 e complementos (reliability diagram, ECE com bins documentados, log loss com clipping explicitado, intervalos/bootstrap adequados, comparação com climatologia/baselines). Distinguir acurácia, discriminação (AUC) e calibração. Não usar linguagem de "80% de chance" sem modelo calibrado.
8. Registrar contraevidências e limitações e preencher o Evidence Card (claim_id, claim_text, claim_type, asof, sources/hashes/licenses, data_coverage, methodology, point_in_time_integrity, dimension_assessments, evidence_strength, rationale, counterevidence, limitations, validation_runs, reviewer, confidence_status, forecast_definition, forecast_sample_size, calibration_metrics, calibration_baseline, last_reviewed_at, version, trace_id). Sem calibration_metrics, confidence_status = NOT_ASSESSED; nunca gerar métricas fictícias. Claim causal exige desenho de identificação; correlação isolada não basta.
9. Emitir relatório e versionar a avaliação append-only; revisões não sobrescrevem avaliações antigas.

## Ferramentas/permissões
- Nenhuma ferramenta específica — conhecimento procedimental. A saída não deve ser usada como ordem financeira nem autorização de paper trade.

## Limites e riscos
- Estado do documento: protocolo de avaliação e testes propostos; SEM probabilidades calibradas, backtest ou código implementado.
- Metodologia proposta para o Kairos, não atribuída literalmente a Graham/Buffett/Hagstrom.
- Exemplo de Brier no documento (p=[0,8;0,3], y=[1;0] => 0,065 com N=2) é apenas aritmético, sem inferência de calibração. Hipóteses H1–H6 não testadas.

## Critérios de aceite
- Testes de aceitação propostos T01–T25 (não executados), incluindo: fonte inventada ou claim sem fonte => INSUFFICIENT; dado posterior a decision_at => LEAKAGE_DETECTED; delistings ausentes bloqueiam validação; backtest sem custos não declara retorno líquido; holdout para tuning invalida validação; evento sem horizonte => NOT_ASSESSED; forecast sem timestamp ex ante fora da calibração; resultado não maturado excluído; p fora de [0,1] rejeitado; Brier individual 0,04 (p=0,8,y=1) e 0,09 (p=0,3,y=0) e conjunto 0,065; N=2 não sustenta calibração; AUC boa não implica calibração; ECE sem bins => INCONCLUSIVE; score quantitativo sem validação proibido; revisão não sobrescreve versão anterior; tenant inválido => DENY; nenhuma ordem real.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
