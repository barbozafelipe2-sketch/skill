# SKILL-CC-KAI-29 — Skill de Replay Causal e Auditoria Antivazamento

- **ID:** SKILL-CC-KAI-29
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — Skill de Replay Causal e Auditoria Antivazamento (Athena) — v1.0`
- **Versão:** 1.1.0 (2026-12-08 — revisão Athena; histórico anterior preservado nos commits)
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Avaliar uma decisão financeira simulada sem usar informação do futuro, produzindo um dossiê reproduzível com o que estava disponível no instante da decisão, qual decisão foi congelada, qual resultado posterior ocorreu e o que pode ou não ser aprendido, distinguindo evidência de hipótese e impedindo que acertos retrospectivos sejam apresentados como capacidade preditiva comprovada.

## Quando usar (gatilho)
Ativar quando o usuário pedir: "o que o agente teria decidido naquele dia?", "compare previsão e realidade", "aprenda com erros do Trace Lab", "audite backtest" ou "explique divergências de sinais". Recusar conclusão causal quando faltarem timestamps de publicação/disponibilidade, preço executável, fonte/licença, versão de estratégia ou registro prévio da decisão — nesse caso produzir apenas análise retrospectiva rotulada HINDSIGHT, sem simular previsão genuína.

## Quando NÃO usar
- Para executar ordens reais ou recomendar compra personalizada — nunca executa negociação.
- Para simular previsão genuína sem timestamps de publicação/disponibilidade, preço executável, fonte/licença, versão de estratégia e registro prévio da decisão — nesse caso, só análise retrospectiva rotulada HINDSIGHT.
- Para declarar a skill operacional ou certificada sem teste reproduzível e aprovação de Zeus — o documento a declara NÃO CERTIFICADA NO RUNTIME, com as 15 fixtures não executadas.
- Para substituir ausência de dado por zero — usa-se null com motivo.

## Entradas
Obrigatórios: tenant_id autenticado no servidor; replay_id; instrumento e venue; decision_at UTC; cutoff_at UTC; strategy_id e strategy_hash; versão do modelo/prompt; benchmark e horizonte; política de custos; manifesto de dados com source_id, license_scope, event_time, published_at, ingested_at e revision_id; referência ao snapshot congelado da decisão ou indicação explícita de que não existe. Opcionais: calendário de mercado, corporate actions, spread, volume/liquidez, halt status, moeda, taxas e versão do simulador. Invariante temporal: para cada dado usado, published_at <= cutoff_at E ingested_at <= cutoff_at; para séries revisáveis, usar somente a revisão conhecida até cutoff_at; event_time sozinho não comprova disponibilidade.

## Saídas
Relatório/dossiê com: replay_id, strategy_hash, decision_at, cutoff_at, dataset_hash, decision_origin (ORIGINAL/RECONSTRUCTED), action, confidence, evidence_status, fill_assumptions, benchmark, net_result, error_tags, proposed_fix, holdout_status, reviewer, verified_receipt_refs. Status possíveis: VERIFIED somente quando o recibo autoritativo verifica a afirmação específica; INCONCLUSIVE quando faltam provas; REJECTED para evidência inconsistente; HYPOTHESIS para melhoria não testada. Nunca substituir ausência de dado por zero; usar null e motivo (ex.: custo estimado sem fatura => actual_cost=null).

## Procedimento
1. Autenticar usuário e verificar escopo do tenant, consentimento e direitos de uso da fonte.
2. Fixar período, fuso, bolsa, calendário, benchmark, horizonte e metodologia ANTES de revelar resultados.
3. Criar manifesto com versão do dataset, hashes dos arquivos e horários de disponibilidade.
4. Construir snapshot point-in-time: excluir notícias posteriores, revisões macroeconômicas posteriores e dados de fechamento ainda não publicados.
5. Congelar decisão paper (BUY/SELL/HOLD/ABSTAIN), tamanho, risco, racional, confiança e hash de inputs. Se não existia decisão no momento original, registrar reconstructed=true e rotular a decisão como RECONSTRUCTED, separada da original — nunca fabricar decisão histórica.
6. Separar execução: simular preço negociável, spread, taxas, slippage, horário, liquidez e halts. Preço de fechamento de índice não é automaticamente um fill negociável.
7. Depois de congelar a decisão, abrir o período de avaliação e calcular resultado líquido, drawdown, exposição, turnover e comparação com buy-and-hold, no-trade e benchmark de risco compatível.
8. Classificar erro com a taxonomia: future_leakage, stale_data, revised_data, source_license, inference, calibration, concentration, execution, regime_shift, insufficient_evidence.
9. Propor correção versionada, mantendo histórico imutável. Testar em período posterior de holdout intocado, sem escolher hiperparâmetros pelo resultado do holdout.
10. Emitir relatório com provas, lacunas, custos estimados versus cobrados, limites e status de validação.

## Ferramentas/permissões
Nenhuma ferramenta específica — conhecimento procedimental. O item cita reutilização em Kairos, sistemas de pesquisa quantitativa e agentes de análise, sem depender de infraestrutura proprietária. Exige autenticação do tenant, verificação de consentimento e de licença da fonte, persistência append-only, chave lógica (tenant_id, replay_id, strategy_hash, dataset_hash, simulator_version), event_id único, transações/unique constraints, fencing token para tarefas longas e rollback por feature flag sem apagar evidências autorizadas. Não gravar tokens, prompts brutos, PII ou dados de mercado sem licença.

## Limites e riscos
Nunca executa ordens reais. Não recomendar compra personalizada, executar negociação, usar dados privados de outros usuários ou publicar dados licenciados. Licença que não autoriza redistribuição permite somente referência/metadados autorizados; acesso de tenant A a dado de tenant B deve ser negado. Consentimento revogado impede novas ingestões pertinentes. O documento original declara STATUS: MANUAL EXECUTÁVEL COMO PROCEDIMENTO; NÃO CERTIFICADO NO RUNTIME, com testes de integração Kairos pendentes. Não testado: execução de fixtures, acesso a dados de mercado, backtest real, integração com Kairos, migração de banco, autenticação, custos, CI, deploy, performance e resultado financeiro. Não declarar a skill operacional, certificada ou aprovada sem teste reproduzível e aprovação de Zeus. Um recibo de persistência não prova rentabilidade.

## Critérios de aceite
Checklist de uso completo: escopo/consentimento/licença verificados; cutoff e timezone congelados; timestamps de publicação e ingestão presentes; revisões históricas controladas; decisão original versus reconstruída rotulada; custos de execução simulados explicitados; benchmark e horizonte definidos antes do resultado; histórico preservado, holdout intocado; evidência primária e status individual registrados. Rodar e anexar as 15 fixtures antes de chamar VERIFIED, registrando em cada uma entrada, saída esperada, saída observada, versão de código, data, ambiente e hash (sem execução registrada, resultado é NOT RUN): F01 notícia 15:05 não influencia decisão 15:00 => EXCLUDE; F02 dado macro de janeiro revisado em março, decisão em fevereiro => usar versão de fevereiro; F03 candle 16:00 indisponível em decisão 15:59 => EXCLUDE; F04 preço sem timestamp de ingestão => INCONCLUSIVE; F05 decisão sem snapshot prévio => RECONSTRUCTED, nunca ORIGINAL; F06 duas requisições com mesmo replay_id => uma execução lógica, sem dupla cobrança; F07 dois eventos diferentes com hash igual => ambos preservados; F08 ordem paper em halt => ABSTAIN ou fill impossível; F09 dado de tenant B acessado por tenant A => DENY; F10 licença sem redistribuição => somente referência/metadados; F11 estratégia alterada após avaliação => decisão original e hash preservados; F12 proposta ajustada no holdout => INVALID HOLDOUT, criar novo período selado; F13 receipt falsificado => REJECTED, ausência de receipt => INCONCLUSIVE; F14 custo estimado sem fatura => actual_cost=null; F15 falha após persistir mas antes de notificar => retry consulta resultado persistido, sem repetir operação cara.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
## Revisão Athena — 2026-12-08
Status da revisão: DOCUMENTED. Procedimento ampliado; nenhum teste de runtime ou homologação independente executado nesta revisão. Preservar o conteúdo anterior e aplicar este adendo como refinamento de critérios, sem ampliar permissões.

### Fortalecimento de validade causal e estatística v1.1
- Pré-registrar universo elegível, benchmark, critérios, estratégia e splits temporais antes dos resultados; controlar survivorship bias, delistings, corporate actions point-in-time, fusos/DST e calendário. Exigir lineage por observação e congelar versões e hashes.
- Usar walk-forward com separação temporal; purgar sobreposição de rótulos e aplicar embargo quando pertinente. Registrar todas as tentativas, inclusive falhas, ajustes múltiplos e seleção de modelo; apresentar incerteza e sensibilidade a custos/latência/liquidez. Holdout contaminado perde validade e não pode ser reutilizado como independente.
- Comparar retorno líquido e risco em condições equivalentes; resultado histórico não prova causalidade ou capacidade futura. Se timestamps, custos ou execução faltarem, classificar a métrica afetada INCONCLUSIVE; não preencher com zero. Preservar dados licenciados e isolamento do tenant.
- Fixtures adicionais NOT_RUN: empresa delistada excluída indevidamente; split ajustado com dado futuro; janelas de treino/teste sobrepostas; estratégia vencedora selecionada entre múltiplas tentativas sem registro; DST deslocando cutoff; falta de custo ou liquidez. Anexar manifesto, saída esperada/observada e recibos; nenhuma ordem real.
