# SKILL-CC-KAI-22 — KAIROS Buffett x História da Bolsa — Biblioteca de Padrões e Limitações

- **ID:** SKILL-CC-KAI-22
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS Buffett x História da Bolsa — Pesquisa 23-25 Biblioteca de Padrões e Limitações (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Organizar padrões históricos, hipóteses fundamentalistas e controles de processo em uma biblioteca reutilizável com status categórico auditável e limitações explícitas por Pattern Card, sem transformar regularidade retrospectiva em sinal preditivo automaticamente.

## Quando usar (gatilho)
- Ao cadastrar, consultar, promover ou rebaixar um padrão histórico/fundamentalista.
- Ao responder a partir de um padrão (P01–P12) exibindo seu status e suas ressalvas.
- Ao bloquear linguagem de certeza preditiva para padrões apenas descritivos, conceituais ou exploratórios.

## Quando NÃO usar
- Para transformar regularidade retrospectiva em sinal preditivo — padrões DESCRIPTIVE_HISTORICAL, CONCEPTUAL e EXPLORATORY_HYPOTHESIS têm linguagem de certeza preditiva bloqueada.
- Para promover padrão sem os requisitos do status — VALIDATED_OUT_OF_SAMPLE exige holdout intocado, dados point-in-time, custos e revisão independente.
- Para inventar dados faltantes — faltante é INCONCLUSIVE/DATA_INCOMPLETE (ex.: P11 sem rankings calculados).
- Para executar ordens reais ou autorizar paper trade a partir da biblioteca.

## Entradas
- pattern_card, source_snapshots, validation_manifest, decision_at, use_case, license, tenant_scope
- Referências: Pesquisa 10/25 (estabilidade temporal) e 21/25 (taxonomia de erros e acertos)

## Saídas
- status, evidence_summary, limitations, contraindications, data_coverage
- next_required_test, reproducibility_hash, reviewer_notes, trace_id

## Procedimento
1. Ingerir o padrão e validar o schema do Pattern Card: pattern_id, title, version, status, domain, description, testable_hypothesis, economic_mechanism, asset_universe, time_range, observation_frequency, currency, return_type, sample_size, data_source_refs, source_hashes, license, decision_at_policy, computed_metrics, methodology, caveats, counterexamples, known_failures, competing_explanations, reproducibility, validation_runs, holdout_status, uncertainty, owner, created_at, reviewed_at, supersedes, tenant_scope. Nunca usar confidence numérico arbitrário sem o protocolo da etapa 22.
2. Classificar o status entre DESCRIPTIVE_HISTORICAL, CONCEPTUAL, EXPLORATORY_HYPOTHESIS, BACKTESTED_UNVERIFIED, VALIDATED_OUT_OF_SAMPLE, REFUTED e INCONCLUSIVE. VALIDATED_OUT_OF_SAMPLE exige teste genuíno, dados point-in-time, custos, documentação e revisão independente — nenhuma entrada do catálogo inicial recebe esse status.
3. Consultar o catálogo inicial com seus limites: P01 anos positivos predominam no S&P 500 1928–2025 (72/98, 73,47%; média 11,8553%, CAGR 10,0183%; DESCRIPTIVE_HISTORICAL, não prevê próximo ano); P02 estabilidade temporal limitada (1928–1976 65,31% vs. 1977–2025 81,63%; autocorrelação lag-1 ≈ -0,01984; splits retrospectivos, sem significância); P03 crises/recuperações variam (1928–1932 -64,7695%, recuperação anual em 1936; 1999–2002 -37,4277%, recuperação em 2006; base anual, não intradiária, sem inflação); P04 sequências por sinal anual (1991–1999 e 2009–2017 com 9 anos positivos; 1929–1932 com 4 negativos; não é definição convencional bull/bear); P05 classes de ativos respondem distinto a choques (2008 e 2022; não garante correlação futura); P06 margem de segurança pode limitar erros de valuation (EXPLORATORY_HYPOTHESIS, sem backtest point-in-time); P07 qualidade financeira pode distinguir value traps (EXPLORATORY_HYPOTHESIS, sem validação empírica); P08 concentração ≠ diversificação econômica (HHI/N_eff; exemplo 40/25/15/10/10 => HHI 0,265, N_eff 3,7736; HHI não mede correlação/cauda/liquidez); P09 qualidade de decisão ≠ resultado (CONCEPTUAL); P10 Berkshire superou S&P no período completo mas teve anos inferiores (CAGR oficial 1965–2025 19,7% vs. 10,5%; market value per share vs. total return, não replicável automaticamente); P11 indústrias líderes por década (método French 49 definido, rankings NÃO calculados => DATA_INCOMPLETE, proibir vencedores fictícios); P12 estratégias valuation/qualidade por walk-forward (protocolo definido, sem resultados => DESIGN_ONLY).
4. Verificar integridade temporal (nenhuma decisão histórica usa fonte publicada depois de decision_at) e anexar caveats, counterexamples e explicações concorrentes junto ao resultado.
5. Aplicar as regras de promoção/rebaixamento R01–R10: descritivo não vira previsão sem estudo independente; Hypothesis -> Backtested só com dataset, código, custos e métricas reproduzíveis; Backtested -> Validated só com holdout intocado, integridade temporal e revisão independente; evidência contraditória rebaixa ou marca REFUTED preservando versões; dados faltantes => INCONCLUSIVE/DATA_INCOMPLETE, nunca inventar; mudança de fonte/método/threshold cria nova versão; licença/tenant impedem compartilhamento indevido; biblioteca não executa ordens reais nem autoriza paper trade; trilha append-only.
6. Expor o padrão com status, resumo de evidência, limitações, contraindicações, cobertura e próximo teste requerido, bloqueando linguagem de certeza preditiva para DESCRIPTIVE_HISTORICAL, CONCEPTUAL e EXPLORATORY_HYPOTHESIS.

## Ferramentas/permissões
- Nenhuma ferramenta específica — conhecimento procedimental. Fluxo documental: ingest -> validate schema -> classify evidence -> check temporal integrity -> attach caveats -> approve/reject version -> expose with status.

## Limites e riscos
- Estado do documento: catálogo documental e contrato de biblioteca; sem implementação, validação de novos backtests ou deploy. Etapas 05/25, 16/25 e 22/25 pendentes na data do documento.
- Números citados são os já publicados nas pesquisas anteriores da série, não novo cálculo histórico. Hipóteses H1–H6 não testadas.

## Critérios de aceite
- Testes de aceitação propostos T01–T25 (não executados), incluindo: P01 descritivo não é probabilidade preditiva; splits de P02 não são holdout pré-registrado; autocorrelação não vira sinal de compra; drawdown anual não é intradiário; ciclos por sinal não são bull/bear de 20%; classes podem cair juntas; valuation sem estimativa válida => INCONCLUSIVE; HHI não mede correlação; lucro não prova boa decisão; Berkshire não garante replicabilidade; P11 sem ranking => DATA_INCOMPLETE; P12 sem backtest => DESIGN_ONLY; fonte ausente => INCONCLUSIVE; VALIDATED sem holdout => REJECTED; resultado negativo em holdout preservado; revisão não sobrescreve versão; counterexample gera revisão/rebaixamento; delistings não excluídos; mesmo snapshot/versão => determinístico; tenant divergente => DENY; nenhuma ordem real.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
