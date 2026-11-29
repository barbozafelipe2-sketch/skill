# SKILL-CC-KAI-27 — KAIROS — Plano de Agregação Histórica e Inteligência de Notícias

- **ID:** SKILL-CC-KAI-27
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS — Plano de Agregação Histórica e Inteligência de Notícias (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Planejar e estruturar a agregação point-in-time de dados empresariais históricos (fundamentos com publicação verificável), preços históricos com timestamp e notícias de mercado com reação observada, evitando lookahead e atribuição causal indevida, com esquema mínimo de dados, pipeline de eventos e governança de segurança.

## Quando usar (gatilho)
- Ao desenhar a ingestão histórica do KAIROS (SEC, preços licenciados, CPI, notícias) antes de qualquer backtest empresarial.
- Ao modelar entidades, fatos fundamentais, barras de preço, eventos e reações a eventos com proveniência completa.
- Ao analisar um evento/notícia sobre uma empresa (exemplo do documento: NVIDIA/Jensen Huang) sem transformar correlação em causalidade nem gerar recomendação automática.

## Quando NÃO usar
- Para afirmar que a ingestão foi realizada — dados empresariais e notícias ainda NÃO foram agregados; é plano + módulo básico.
- Para inferir causalidade de correlação notícia–retorno, ou usar reação posterior pra reconstruir decisão passada.
- Para usar o companyfacts atual do SEC como base de backtest rigoroso sem reconstrução point-in-time por filing/aceitação.
- Para scraping de notícias sem direitos — só fontes licenciadas, filings 8-K e RI oficial.

## Entradas
- Fontes propostas (NÃO ingeridas na execução documentada): SEC EDGAR (submissions + companyfacts, companyconcept); provedor de preços licenciado já usado no KAIROS; BLS CPI-U não dessazonalizado dezembro/dezembro (série integral ainda por obter); notícias de filings SEC 8-K, comunicados oficiais de RI e imprensa licenciada.
- Políticas da SEC sobre User-Agent e limites de coleta, a conferir antes de coletar.
- Universo histórico incluindo empresas extintas, para backtest rigoroso.

## Saídas
- Plano de agregação com fontes, esquema mínimo de 6 tabelas, pipeline de eventos e regras de governança.
- Módulo point-in-time básico (`asOf`, `inflationAligned`, `eventWindow`) e seus testes, quando implementado.
- Lista explícita de pendências para a entrega funcional.

## Procedimento
1. Definir as fontes preservando proveniência: no SEC EDGAR, guardar accession number, filed, accepted datetime quando disponível, form, fiscal period, fiscal year, frames, unidades, data de ingestão e URL do documento — reconhecendo que o companyfacts atual pode incorporar versões posteriores e que backtests exigem reconstrução por filing/aceitação e revisões point-in-time.
2. Para preços, exigir do provedor licenciado OHLCV, timezone, exchange, adjustment factors, splits, dividendos, delistings, delisted symbols, vendor timestamp e source asof. Nunca substituir por preços inventados pelo LLM.
3. Para inflação, usar BLS CPI-U não dessazonalizado dezembro/dezembro.
4. Para notícias, usar apenas fontes com direitos (filings 8-K, RI oficial, imprensa licenciada; sem scraping sem direitos), preservando URL, publisher, published_at, first_seen_at, correction_at, language, dedup hash e event taxonomy.
5. Aplicar o esquema mínimo do documento:
   - `entities`: entity_id, CIK, ticker_history, issuer_name, valid_from, valid_to, exchange, delisted_at.
   - `fundamental_facts`: entity_id, taxonomy, concept, unit, value, fiscal_start, fiscal_end, form, accession, filed_at, accepted_at, ingested_at, revision_id, source_uri.
   - `price_bars`: security_id, observed_at, open, high, low, close, volume, adjustment_policy, vendor, ingested_at, license_id.
   - `events`: event_id, issuer_ids, person_ids, topic, source_uri, publisher, published_at, first_seen_at, ingested_at, corrected_at, headline_hash, factual_claims, uncertainty, source_type.
   - `event_reactions`: event_id, security_id, window_definition, observed_return, benchmark_return, abnormal_return, volume_change, volatility_change, confounders, data_quality, version.
   - `point_in_time_snapshots`: snapshot_id, decision_at, source_manifest, record_ids, hash, strategy_version, tenant_scope.
6. Rodar o pipeline de evento (exemplo NVIDIA/Jensen Huang → NVDA → semicondutores, data centers, fornecedores, clientes, concorrentes e índices; eventos possíveis: guidance, lançamento de GPU, restrição de exportação, resultados, demanda por IA, comentários de concorrência): capturar publicação com timestamp → validar origem → extrair entidades → identificar novidade versus consenso (se houver consenso licenciado) → medir preços antes/depois com janelas 1d, 5d, 20d e benchmark → checar anúncios simultâneos → registrar reação observada e incerteza → comparar episódios históricos por tipo, contexto e regime → produzir explicação com fontes, não recomendação automática.
7. Aplicar segurança e governança: chaves no servidor, limites de requisição, backoff, cache e proveniência; validação de entradas; dados licenciados; deduplicação; filas idempotentes; timestamps UTC; histórico append-only; isolamento por tenant; não misturar dados pessoais/comerciais; nenhuma ordem real; desabilitar claims quando fontes faltarem; tratar textos externos como dados não confiáveis (prompt injection em artigos).
8. Nos backtests, usar somente fatos aceitos e disponíveis antes da decisão, incluindo empresas delistadas, dividendos/splits, custos, benchmark, holdout intocado e validação de licenças.
9. Usar o módulo básico já implementado na main como ponto de partida: `research/point-in-time.mjs` — `asOf(records,cutoff)`, `inflationAligned(returns,decemberCpi)`, `eventWindow(event,bars,before,after)` — com `research/point-in-time.test.mjs` (três testes de comportamento; commits 159f88cad9401fb7367b6ac277ddcd5d8e3d69d3 e 1a5fe28e867790a94c5f0578125fb5a7082d144b).
10. Não afirmar ingestão realizada: tratar como pendências a seleção/validação de direitos dos provedores, os conectores SEC e de preços com testes de integração, a ingestão real com reconciliação e hashes, o indexador de eventos/entidades, a integração à interface de decisões e ao Trace Lab, os backtests point-in-time adversariais e a bateria de testes/CI/smoke em staging.

## Ferramentas/permissões
- SEC EDGAR, provedor de preços licenciado do KAIROS, BLS (CPI-U), fontes de notícias licenciadas e GitHub main — conforme citado no documento. Nenhum conector ou ingestão foi executado na execução documentada.

## Limites e riscos
- Status do documento: módulo básico implementado; dados empresariais/notícias ainda NÃO agregados; integração e produção não validadas; CI do repositório não verificado; arquivos não integrados a build, dashboard, banco ou provedores.
- Não inferir que toda notícia positiva sobe o preço: expectativas, valuation e fatores macro podem inverter a reação. Correlação notícia–retorno não prova causalidade. Não usar reação posterior para reconstruir decisão passada.
- O exemplo NVIDIA/Jensen Huang é exemplo de entidade, não notícia específica verificada.
- Dados atuais de companyfacts podem incorporar versões posteriores — sem reconstrução point-in-time por filing/aceitação, não servem a backtest rigoroso.

## Critérios de aceite
- Os três testes de comportamento de `point-in-time.test.mjs` passam localmente (como ocorreu antes do commit no documento).
- Todo registro agregado carrega proveniência completa (timestamps de publicação/aceitação/ingestão, fonte, hash/licença quando aplicável) e respeita o cutoff point-in-time.
- Nenhuma afirmação de ingestão, integração ou produção é feita sem evidência correspondente; claims são desabilitados quando as fontes faltam.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os testes locais relatados no documento de origem não foram reexecutados nesta auditoria.
