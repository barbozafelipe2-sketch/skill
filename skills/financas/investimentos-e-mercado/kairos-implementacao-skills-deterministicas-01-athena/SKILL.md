# SKILL-CC-KAI-26 — KAIROS — Implementação Skills Determinísticas 01

- **ID:** SKILL-CC-KAI-26
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS — Implementação Skills Determinísticas 01 (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Implementar, como módulo de pesquisa isolado no KAIROS, um conjunto de skills determinísticas de análise de mercado — retorno histórico, margem de segurança, qualidade financeira, concentração de portfólio, gate de evidência, evento de notícia e auditoria de decisão — com roteador com tenant check, gate temporal anti-lookahead e proteções contra ordens reais e status autoconcedido.

## Quando usar (gatilho)
- Quando uma análise do KAIROS precisar de cálculos determinísticos e auditáveis (não inferência livre de LLM) sobre retorno, valuation, solvência/qualidade, concentração ou eventos.
- Quando for preciso bloquear o uso de dados futuros, faltantes ou revisados após a data da decisão.
- Como base para ampliar skills futuras (indústrias, Graham, qualidade de gestão, valuation point-in-time, walk-forward, padrões e erro de tese), conforme as pendências do documento.

## Quando NÃO usar
- Para expor o módulo diretamente à rede — `runSkill` exige `authorizedTenantId` de chamador confiável, o que NÃO é autenticação por si só.
- Para tratar event returns como sinais de trade — são diferenças de preços observados, sem controle de fatores, sobreposição de eventos ou mercado fechado.
- Para afirmar integração ou produção — módulo de pesquisa isolado, sem endpoints, banco, Trace Lab ou interface; CI, build completo e deploy não verificados.
- Sem feeds reais — o documento não fornece notícias, preços empresariais históricos ou dados SEC.

## Entradas
- Fontes reabertas citadas no documento: Manual etapa 24 e o Plano de agregação e notícias do KAIROS.
- Leitura do GitHub main: `package.json`, `README.md` e `netlify.toml`.
- Contexto com `authorizedTenantId` informado por um chamador confiável, para o roteador `runSkill`.
- Dados de entrada de cada skill (séries de retorno, dados de valuation/qualidade, pesos de portfólio, evidências, eventos) — o documento não fornece feeds reais de notícias, preços empresariais históricos ou SEC.

## Saídas
- Módulo `research/market-skills.mjs` com 7 skills determinísticas, `temporalGate` e roteador `runSkill`.
- Suíte `research/market-skills.test.mjs` com 9 casos declarados.
- Registro de estado: implementado na main, não integrado e não validado para produção, com a lista de pendências.

## Procedimento
1. Criar `research/market-skills.mjs` com as 7 funções determinísticas: `historical-return`, `margin-of-safety`, `financial-quality`, `portfolio-concentration`, `evidence-gate`, `news-event` e `decision-audit`.
2. Adicionar a função temporal `temporalGate`, que bloqueia dados futuros, faltantes ou revisados após a decisão.
3. Implementar o roteador `runSkill` com tenant check explícito e decisão temporal, retornando status de dados insuficientes quando aplicável.
4. Aplicar as proteções documentadas: sem ordens reais, sem inferência causal automática e sem status VALIDATED autoconcedido.
5. Criar `research/market-skills.test.mjs` com 9 casos declarados, cobrindo tenant, compounding, valuation, solvência, HHI, lookahead, evidência, evento e decisão.
6. Validar localmente (no documento: 8 testes locais passaram em versão preparada em Node 22; a versão enviada ao GitHub tem 9 casos, não reexecutados neste ambiente após o upload) e registrar os commits (8848895a51f569e42a3e2cb98e2c44b0fc3e6fdb e eed77d5d461d209cfecd82146b93baa75f8a7ced).
7. Registrar o estado com honestidade: implementação parcial confirmada no GitHub, módulo de pesquisa isolado, não integrado a endpoints, banco, Trace Lab ou interface; CI, build completo e deploy não verificados.
8. Tratar como pendências, sem executá-las como se estivessem prontas: ampliar skills (indústrias, Graham, gestão, valuation point-in-time, walk-forward, padrões, erro de tese); criar schemas e testes de integração no fluxo real; conectar dados licenciados SEC, preços, CPI e notícias; revisar segurança de tenant, rate limits, idempotência e persistência append-only; executar `npm run verify` e CI, smoke test em staging e auditoria de licença; registrar STATUS_ATUAL/HISTORY_LOG do Intercom após releitura e verificação de escrita, se houver mudança relevante e acesso.

## Ferramentas/permissões
- GitHub (main do KAIROS), Node 22 para os testes locais, leitura de `package.json`/`README.md`/`netlify.toml` — conforme citado no documento.

## Limites e riscos
- ATENÇÃO do documento: `runSkill` exige `authorizedTenantId` de chamador confiável; isso NÃO é autenticação por si só. Expor o módulo diretamente à rede sem middleware de autenticação/autorização seria inseguro.
- ATENÇÃO do documento: event returns são diferenças de preços observados e benchmark, sem controlar fatores, sobreposição de eventos ou mercado fechado — não são sinais de trade.
- Sem feeds de notícias, preços empresariais históricos ou dados SEC reais; CI, build completo e deploy não verificados.
- Natureza do item: registro de implementação parcial (18/11/2026, Athena), não uma especificação completa das funções — o documento não detalha assinaturas nem fórmulas internas de cada skill além dos temas de teste citados.

## Critérios de aceite
- Os 9 casos de teste declarados cobrem tenant, compounding, valuation, solvência, HHI, lookahead, evidência, evento e decisão.
- `temporalGate` bloqueia dado futuro, faltante ou revisado após a decisão, e o roteador recusa tenant não autorizado.
- Nenhuma skill emite ordem real, inferência causal automática ou status VALIDATED autoconcedido.
- Estado reportado apenas como implementação parcial no GitHub até haver CI, integração e smoke test verificados.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os testes locais relatados no documento de origem não foram reexecutados nesta auditoria.
