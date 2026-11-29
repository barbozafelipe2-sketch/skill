# SKILL-CC-KAI-17 — Auditoria de Qualidade Financeira e Solvência (Financial Quality & Solvency Audit)

- **ID:** SKILL-CC-KAI-17
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS Buffett x História da Bolsa — Pesquisa 18-25 Qualidade Financeira e Solvência (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Avaliar se uma companhia é lucrativa, converte lucro em caixa, cumpre suas obrigações e sustenta a rentabilidade sem riscos financeiros ocultos, em seis dimensões (rentabilidade, geração de caixa, endividamento, liquidez, eficiência e qualidade dos lucros), separando qualidade do negócio de preço da ação — uma companhia sólida pode estar sobrevalorizada e uma barata pode ter alto risco de insolvência.

## Quando usar (gatilho)
- Ao auditar a qualidade financeira e a solvência de uma empresa antes de qualquer juízo de preço.
- Ao combinar filtros de qualidade com margem de segurança (braço C das pesquisas 16/17).
- Ao investigar sinais de risco: ROE inflado por alavancagem, lucro sem conversão em caixa, vencimentos de dívida sem liquidez.

## Quando NÃO usar
- Para juízo de preço — qualidade do negócio e preço da ação são avaliações separadas; companhia sólida pode estar sobrevalorizada.
- Para aplicar métricas industriais a bancos, seguradoras e REITs — cada setor tem métricas próprias (nunca dívida líquida/EBITDA industrial cegamente).
- Para converter sinais em score opaco ou threshold universal — thresholds são por setor, período e regime, calibrados em treino com holdout isolado.
- Para atribuir fórmulas modernas ou thresholds literalmente a Hagstrom ou Buffett.

## Entradas
- Contrato da skill proposta no documento: `company_id`, `decision_at`, `sector_classification_asof`, `statements_published_asof`, `income_statement`, `balance_sheet`, `cash_flow_statement`, `debt_schedule`, `covenant_disclosures`, `shares_diluted`, `peer_set`, `currency`, `source_license`, `tenant_scope`.
- Documentos consultados no documento: Pesquisa 12/25 (Hagstrom) e Pesquisa 17/25 (valuation/MOS).

## Saídas
`profitability`, `cash_conversion`, `leverage`, `liquidity`, `margins`, `earnings_quality`, `solvency_flags`, `accounting_anomalies`, `missing_data`, `confidence`, `counterarguments`, `source_refs`, `trace_id`, `reproducibility_hash`, `overall_status`.

## Procedimento
1. Calcular a dimensão D1 — Rentabilidade: ROE = lucro líquido atribuível aos ordinários / patrimônio líquido médio atribuível (denominador positivo e comparável); ROA = lucro líquido / ativos médios; ROIC = NOPAT / capital investido médio, com definição de NOPAT, caixa excedente e goodwill versionada, comparando ROIC ao custo de capital com ressalvas; retorno incremental = variação de lucro operacional econômico / variação de capital investido em janela plurianual (instável com denominadores pequenos).
2. Calcular D2 — Geração de caixa: CFO conforme demonstração, com política de classificação registrada; FCF simplificado = CFO − capex total (não confundir com owner earnings quando o capex de manutenção não é identificável); cash conversion = CFO / lucro líquido quando o lucro é positivo e comparável (com prejuízo, registrar não interpretável).
3. Calcular D3 — Endividamento: dívida bruta; dívida líquida = dívida financeira − caixa elegível; dívida líquida/EBITDA quando EBITDA positivo e comparável; dívida/patrimônio com cautela para patrimônio baixo/negativo; cobertura de juros = EBIT / despesa de juros quando despesa > 0; mapear vencimentos, covenants, taxa fixa/variável, refinanciamento e caixa comprometido.
4. Calcular D4 — Liquidez: current ratio = ativos circulantes / passivos circulantes (denominador positivo); quick ratio conforme estoques e ativos de baixa liquidez; caixa disponível versus vencimentos e burn rate.
5. Calcular D5 — Eficiência: margens bruta, operacional e líquida em séries por ciclo, com mudança de mix, reconhecimento de receita e comparáveis setoriais.
6. Avaliar D6 — Qualidade dos lucros: accruals, itens não recorrentes, diferenças CFO/lucro, capitalização de despesas, diluição, ajustes e revisões de demonstrações — sinais de risco não equivalem a prova de fraude.
7. Aplicar as proteções L01–L12: bancos, seguradoras e REITs com métricas próprias (nunca dívida líquida/EBITDA industrial cegamente); ROE alto com patrimônio pequeno/negativo não é qualidade automática; CFO positivo pode coexistir com risco de solvência — analisar série e contexto; FCF negativo pode ser investimento produtivo — distinguir crescimento de manutenção; cíclicas avaliadas em janelas de ciclo; moeda, unidade, período, publicação e revisão acompanham cada métrica; dado ausente ou denominador inválido => INCONCLUSIVE/NOT_APPLICABLE, nunca zero silencioso; não usar dados após `decision_at`; resultado não autoriza ordem real.
8. Classificar cada dimensão como SUPPORTED, MIXED, CONTRADICTED ou INCONCLUSIVE, com evidência e contraprova; risco de insolvência ou ausência de dados essenciais impede selo de "qualidade alta"; thresholds calibrados por setor, período e regime em treino, com holdout isolado — nenhum número universal; não converter sinais em score opaco, preservando cada métrica e alerta.
9. Conferir o exemplo do documento: lucro 20 mi e patrimônio 100 mi => ROE simplificado 20%; dívida 200 mi / patrimônio 100 mi => 2,0x; se o patrimônio cair a 50 mi com lucro constante, o ROE sobe a 40% sem melhora operacional — em análise real, usar patrimônio médio e reconciliar recompras.

## Ferramentas/permissões
Nenhuma ferramenta específica — conhecimento procedimental. Arquitetura proposta no documento: motor de cálculo determinístico, módulo de interpretação separado, revisão adversarial, snapshots point-in-time, isolamento por tenant e sem execução de ordens reais.

## Limites e riscos
- Metodologia, fórmulas e contrato especificados; sem dados empresariais históricos, backtest ou integração no documento.
- Hipóteses H1–H5 (qualidade reduz perdas permanentes; ROIC/conversão > ROE isolado; alavancagem + baixa cobertura aumenta vulnerabilidade; deterioração conjunta precede insolvência; qualidade+MOS melhora retorno ajustado) não executadas — exigem dados point-in-time com delistings, regras pré-registradas, controle de múltiplos testes e holdout temporal.
- Não atribuir fórmulas modernas ou thresholds universais literalmente a Hagstrom ou Buffett; nenhuma métrica individual prova vantagem competitiva durável.

## Critérios de aceite
Testes propostos T01–T25 do documento, incluindo: T01 lucro 20/patrimônio 100 => ROE 20%; T02 dívida 200/patrimônio 100 => 2x; T03 patrimônio 50 => ROE 40% sem qualidade automática; T04 patrimônio médio zero/negativo => ROE não interpretável; T05 EBITDA zero/negativo => dívida líquida/EBITDA não interpretável; T06 despesa de juros zero => cobertura não calculada; T08 CFO/lucro com lucro zero => INCONCLUSIVE; T09–T11 banco/seguradora/REIT com regras setoriais (FFO/AFFO para REIT); T12 capex de manutenção desconhecido => owner earnings UNKNOWN; T14 filing posterior => LEAKAGE; T15 vencimento próximo sem caixa => alerta de liquidez; T16 covenants ausentes => UNKNOWN; T20 dados incompletos não geram nota alta; T22 determinístico; T23 tenant divergente => DENY; T25 nenhuma ordem real.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
