# SKILL-CC-KAI-23 — KAIROS Buffett x História da Bolsa — Manual Operacional e Skill Reutilizável

- **ID:** SKILL-CC-KAI-23
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS Buffett x História da Bolsa — Pesquisa 24-25 Manual Operacional e Skill Reutilizável (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Operar a skill de coordenação KAIROS MARKET INTELLIGENCE & DECISION AUDIT: recuperar evidências, verificar fontes e temporalidade, rotear análises especializadas, formular contraditório, comparar riscos, classificar evidência e produzir relatório reproduzível de decisão — sem garantir rentabilidade e sem executar ordens reais.

## Quando usar (gatilho)
- Em pedidos nos modos HISTORICAL_RESEARCH, COMPANY_REVIEW, PORTFOLIO_RISK, PAPER_DECISION_REVIEW, STRATEGY_VALIDATION ou PATTERN_LOOKUP.
- Ao consolidar as etapas 04–24 em uma única resposta auditável.
- Ao precisar falhar explicitamente (DATA_INCOMPLETE/INCONCLUSIVE/REJECTED) em vez de fabricar resultado.

## Quando NÃO usar
- Para garantir rentabilidade ou executar ordens reais — o objetivo é rastreabilidade e qualidade de decisão.
- Para presumir que as skills especializadas roteadas existem no código — são contratos propostos, não funções presumidas.
- Para inventar score numérico de confiança enquanto a etapa 22 não estiver concluída — confiança é NOT_ASSESSED até lá.
- Para apresentar o manual como funcionalidade em produção — nenhum código, CI, backtest ou deploy foi executado.

## Entradas
- request_id, tenant_id, mode (um dos seis modos acima), decision_at, instrument_ids, universe, currency, horizon
- data_sources, source_licenses, dataset_versions, portfolio_snapshot, benchmark, strategy_version, constraints, approval_policy
- Identificadores normalizados por security master; timezone, frequência, adjusted/unadjusted e retorno de preço/total definidos explicitamente
- Dependências documentais: etapas 04, 06–15, 17–21 e 23; pendentes na data: 05, 16 e 22

## Saídas
- request_id, trace_id, status (DOCUMENTED_ONLY, DATA_INCOMPLETE, INCONCLUSIVE, COMPUTED_UNVERIFIED, VALIDATED, REJECTED, ERROR), scope, data_asof, sources[], methodology, findings[], counterarguments[], assumptions[], limitations[], risk_flags[], pattern_refs[], process_quality, outcome_status, benchmark_comparison, confidence_status, missing_data[], reproducibility_manifest, required_next_tests[], no_real_trade=true

## Procedimento
1. Aplicar as regras obrigatórias R01–R16 durante todo o fluxo: não fabricar preços/relatórios/fundamentos/rankings/backtests/citações/status; toda conclusão factual aponta fontes, datas, moeda, horizonte e metodologia; published_at posterior a decision_at fora do replay; faltante => DATA_INCOMPLETE/INCONCLUSIVE sem interpolar futuro; qualidade de decisão e retorno são avaliações distintas; padrão descritivo não vira recomendação preditiva sem evidência validada; benchmarks comparáveis em dividendos/moeda/calendário/custos; preservar delistadas e corporate actions; holdout congelado (reuso para tuning invalida); não ignorar concentração/liquidez/insolvência; verificar governança/tenant/licenças antes de expor dados; ordens reais fora de escopo; paper trading só com motor determinístico, ledger e validação independente da IA; revisões append-only; declarar incertezas e contraindicações; nenhum VALIDATED sem execução e verificação independente.
2. STEP 1 AUTHORIZATION: verificar identidade, tenant, escopo e licença; rejeitar tenant inválido.
3. STEP 2 INPUT VALIDATION: schema, tipos, unidades, calendário, moeda, timestamps e limites; rejeitar modos desconhecidos e entradas sem campos necessários.
4. STEP 3 EVIDENCE RETRIEVAL: consultar fontes autorizadas e a biblioteca da etapa 23, preservando source_id/hash.
5. STEP 4 TEMPORAL GATE: filtrar por published_at <= decision_at e disponibilidade real.
6. STEP 5 ANALYSIS ROUTING: chamar apenas skills especializadas disponíveis (histórico/regimes, Graham, qualidade/alocação, benchmark Berkshire, value trap, margem de segurança, qualidade financeira, concentração/risco, walk-forward, qualidade da decisão, padrões, evidência/confiança) — contratos propostos, não presumir funções existentes no código; Industry Decade Attribution bloqueada até haver dados.
7. STEP 6 ADVERSARIAL REVIEW: gerar contraevidências, cenários de falha e alternativas.
8. STEP 7 EVIDENCE CLASSIFICATION: usar os estados da etapa 23; não inventar score numérico enquanto a etapa 22 não estiver concluída; confiança = NOT_ASSESSED até lá.
9. STEP 8 DECISION RECORD: salvar hipótese ex ante e limites; revisão ex post cria evento separado, sem alterar o snapshot original.
10. STEP 9 OUTPUT: relatório com fontes, incerteza, contradições, status e próximas ações de pesquisa, no contrato de saída.
11. STEP 10 AUDIT: persistir trace_id, versões, hashes, custos e resultado de validações. Cada etapa pode falhar explicitamente sem fabricar resultado.

## Ferramentas/permissões
- Nenhuma ferramenta específica — conhecimento procedimental. Estrutura de implementação apenas sugerida no documento (skills/kairos-market-intelligence/ com SKILL.md, contratos input/output, references e tests), não criada.

## Limites e riscos
- Estado do documento: manual e contrato documentados; nenhum código implementado, CI, backtest ou deploy. Este documento não prova que o Kairos possui estas funcionalidades em produção.
- Exemplos de uso do documento (P01 descritivo, DATA_INCOMPLETE sem demonstrações point-in-time, HHI 0,265/N_eff ≈3,7736, lucro com processo violado, backtest com lookahead => REJECTED/LEAKAGE_DETECTED) são ilustrativos, não resultados reais.
- Não é agente de execução de ordens reais nem modelo financeiro treinado; objetivo é rastreabilidade e qualidade de decisão, não rentabilidade garantida.

## Critérios de aceite
- Testes de aceitação propostos T01–T25 (não executados), incluindo: tenant inválido => DENY; fonte sem licença bloqueia redistribuição; published_at posterior => LEAKAGE; ausência de published_at => política conservadora; cotação sem data válida => DATA_INCOMPLETE; preço vs. total return rejeita comparação; moeda divergente normaliza point-in-time ou rejeita; ranking inexistente não é inventado; histórico descritivo sem garantia preditiva; valuation sem fundamentos => INCONCLUSIVE; valor intrínseco <=0 invalida margem; HHI baixo com correlação alta alerta risco comum; lucro com violação => processo defeituoso; perda com processo adequado não é erro automático; sem maturação => PENDING_OUTCOME; backtest sem custos não valida líquido; holdout reutilizado rejeita confirmatório; sem delistings => SURVIVORSHIP; sem hash/manifesto => COMPUTED_UNVERIFIED; replay determinístico com mesmo snapshot/versão; alteração ex post bloqueada; confiança numérica sem etapa 22 => NOT_ASSESSED; ordem real bloqueada.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
