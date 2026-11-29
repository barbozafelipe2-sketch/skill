# SKILL-CC-KAI-15 — Seleção de Ações Point-in-Time Sem Hindsight (Point-in-Time Equity Selection Gate)

- **ID:** SKILL-CC-KAI-15
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS Buffett x História da Bolsa — Pesquisa 16-25 Seleção Point-in-Time Sem Hindsight (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Construir, para cada data histórica t, um universo de ações elegíveis e selecioná-las por valuation/qualidade usando apenas dados que um investidor poderia conhecer e negociar em t, preservando empresas que depois faliram ou foram deslistadas, com pipeline determinístico, regras pré-registradas e registro completo de aceitos e rejeitados.

## Quando usar (gatilho)
- Ao desenhar ou auditar uma seleção histórica de ações sem survivorship bias nem lookahead.
- Ao definir universo, elegibilidade e fatores para um backtest point-in-time.
- Quando uma seleção depender de filings, preços ou membership de índice numa data passada específica.

## Quando NÃO usar
- Para afirmar que o Kairos seleciona ações com essa lógica em produção — nenhuma seleção histórica foi executada no documento.
- Sem dataset empresarial licenciado com cobertura de delistings — nesse caso o status é DATA_INCOMPLETE, não backtest confirmatório.
- Para usar componentes atuais de índice como universo histórico, ou restatements posteriores no lugar da versão publicada em t.
- Como transcrição literal de Graham, Buffett ou Hagstrom — é adaptação de engenharia proposta.

## Entradas
- Contrato da skill proposta no documento: `run_id`, `tenant_id`, `decision_at`, `market_calendar`, `universe_policy_version`, `security_master_snapshot`, `listing_history`, `delisting_events`, `fundamentals_as_published`, `corporate_actions`, `price_volume_history`, `fx_asof`, `cost_model`, `sector_rules`, `selection_policy_version`, `benchmark`, `source_license`.
- Documentos de apoio reabertos no documento: Pesquisa 17/25 (valuation/MOS, braços comparativos) e Pesquisa 25/25 (auditoria final/gates).

## Saídas
`eligible_universe`, `excluded_universe_with_reasons`, `factor_snapshot`, `selected_candidates`, `rejected_candidates`, `position_constraints`, `source_lineage`, `leakage_flags`, `coverage_report`, `reproducibility_manifest`, `trace_id`, `status`.

## Procedimento
1. Aplicar os princípios não negociáveis P01–P12: `decision_at` é o instante de decisão, não a data fiscal; exigir `published_at <= decision_at` observando timezone, horário de mercado e lag; registrar separadamente `ingested_at`, `effective_at`, `revised_at` e `snapshot_version`; não usar componentes atuais de índice como universo histórico; preservar delistadas, falidas, adquiridas, suspensas e mudanças de ticker; mapear identificador permanente por security master (ticker não é ID estável); reconciliar corporate actions sem dupla contagem; restatements posteriores não substituem a versão publicada em t; distinguir preço de decisão de preço executável; registrar todas as rejeições e dados ausentes; nenhuma seleção pode depender de retorno, falência ou sucesso futuros; pré-registrar regras e thresholds antes do holdout.
2. Construir o universo histórico (U1–U8): definir mercado/instrumento elegível; reconstruir listagem ativa em t com dados de listagem/delisting; exigir preços, shares outstanding e volumes disponíveis em t (tratar suspensões e zero-volume); registrar filtros de preço mínimo, capitalização, volume e liquidez calibrados só em treino/validação; manter falências, delisting returns e históricos incompletos com política explícita; classificar ADR, REIT, banco, seguradora e outras estruturas separadamente; benchmark e universo com moeda, calendário e corporate actions compatíveis; sem cobertura de delistings, retornar DATA_INCOMPLETE sem declarar backtest confirmatório.
3. Executar o pipeline determinístico em 10 passos: (1) fixar `decision_at` e universo elegível; (2) recuperar dados publicados/negociáveis até `decision_at` preservando versões; (3) reconciliar identificadores, corporate actions, moeda e unidade; (4) aplicar filtros de cobertura, elegibilidade e liquidez; (5) calcular fatores com fórmulas versionadas e validação de denominadores; (6) aplicar regras de seleção congeladas; (7) aplicar limites de risco/concentração da Pesquisa 19; (8) construir ordens paper hipotéticas para o próximo ponto executável segundo política pré-registrada; (9) registrar snapshot de aceitos e rejeitados, fontes e hashes; (10) encaminhar ao backtest walk-forward da Pesquisa 20, nunca ajustando a regra com o holdout final.
4. Comparar os braços: A — valuation simples (earnings yield, book-to-price, FCF yield quando aplicável, sem denominadores inválidos); B — margem de segurança com MOS=(V_conservative−P)/V_conservative, V_conservative>0; C — qualidade + MOS (rentabilidade, conversão em caixa, dívida, estabilidade, governança por setor); D — benchmark total return com custos/execução. A/B/C são hipóteses, não estratégias validadas.
5. Verificar o exemplo de calibração do documento: P=$70, V central=$100, haircut 25% => V_conservative=$75, MOS=6,6667% — rejeitado pelo braço B se o limiar pré-registrado for 20%; com haircut 40% => V_conservative=$60, MOS=-16,6667%. Margem aparente de 30% sobre o valor central não implica aprovação conservadora.
6. Emitir status: DESIGN_ONLY, DATA_INCOMPLETE, LEAKAGE_DETECTED, COMPUTED_UNVERIFIED, VALIDATED ou REJECTED.

## Ferramentas/permissões
Nenhuma ferramenta específica — conhecimento procedimental. Segurança do documento: isolamento por tenant, licença, limites de recurso, entradas tipadas e proibição de ordens reais.

## Limites e riscos
- Metodologia, contratos e testes propostos: nenhuma seleção histórica foi executada no documento; sem dataset empresarial licenciado, código, CI ou deploy.
- Hipóteses H1–H7 (efeito de delistings, lag de publicação, MOS conservadora, qualidade+MOS, liquidez, thresholds estáveis, diferenças setoriais) não testadas.
- É adaptação de engenharia proposta, não transcrição literal de Graham, Buffett ou Hagstrom. Não afirmar que o Kairos seleciona ações com essa lógica em produção.

## Critérios de aceite
Testes propostos T01–T25 do documento, incluindo: T01 relatório fiscal de 2019 publicado em 2020 não elegível em decisão de 2019; T03 restatement de 2022 não altera snapshot de 2020; T04 ticker reutilizado não funde empresas; T05 delistada após t permanece elegível em t; T06 falência futura não exclui candidato em t; T09 split não altera valuation artificialmente; T13 preço da decisão não usado como fill impossível; T15 MOS com V_conservative<=0 inválida; T16/T17 P70/V75 => MOS 6,6667% que não passa limiar de 20%; T18 banco usa métricas adequadas; T21 holdout não ajusta thresholds; T24 mesmo snapshot+versão => seleção determinística; T25 ordens reais bloqueadas.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
