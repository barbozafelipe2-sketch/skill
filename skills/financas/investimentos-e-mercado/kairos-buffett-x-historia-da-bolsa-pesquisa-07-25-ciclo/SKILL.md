# SKILL-CC-KAI-06 — Ciclos de mercado: sequências anuais e classificador multidimensional de regimes (KAIROS, Etapa 07/25)

- **ID:** SKILL-CC-KAI-06
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS Buffett x História da Bolsa — Pesquisa 07-25 Ciclos de Mercado (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Medir a duração dos ciclos pela contagem de sequências de anos positivos e negativos e seus ganhos compostos na série anual do S&P 500 1928–2025, separando três conceitos que não se confundem — sequência anual, drawdown/recuperação e bull/bear market convencional — e especificar um classificador de regimes multidimensional (tendência, valuation, risco, macro) que retorna UNKNOWN quando falta evidência, em vez de um único rótulo.

## Quando usar (gatilho)
- Ao responder qual foi a maior sequência de anos de alta ou de perdas do S&P 500 e seu retorno acumulado.
- Ao revisar uma alegação de "bull/bear market" feita a partir de dados anuais (esta série não sustenta essa contagem).
- Ao desenhar ou revisar o classificador de regimes especificado no documento para o Kairos.

## Quando NÃO usar
- Para equiparar sequências anuais a ciclos bull/bear convencionais medidos por preço diário e limiares de 20% — são conceitos distintos.
- Para classificação preditiva ou inferência de causalidade — é cálculo descritivo sobre série anual transcrita, sem validação independente do dataset.
- Para rotular regime quando falta evidência — o classificador multidimensional especificado retorna UNKNOWN.

## Entradas
- Para as sequências: vetor de 98 retornos anuais nominais do S&P 500 com dividendos, 1928–2025 (Damodaran/NYU Stern, via vetor reaberto da pesquisa 04/25; método de drawdown da pesquisa 06/25 como referência).
- Para o classificador de regimes, conforme a especificação do documento: `point_in_time_market_data, decision_at, instrument, valuation_indicators, trend_features, realized_volatility, drawdown, rates, inflation, data_license, tenant_scope`.

## Saídas
- Contagem, duração e ganho composto das sequências positivas e negativas, com as mais longas datadas.
- Declaração explícita do que a série anual sustenta e do que não sustenta (sem contagem de bull/bear convencionais).
- Para o classificador: vetor de regime por dimensão com incerteza, insumos faltantes e referências de evidência.

## Procedimento
1. Aplicar a definição operacional: sequência positiva = intervalo máximo de anos contíguos com retorno anual ≥ 0; sequência negativa = intervalo máximo de anos com retorno anual < 0 (nenhum retorno exatamente zero foi observado nesta série; a convenção para zeros deve ficar documentada).
2. Calcular o ganho acumulado de cada sequência como produto de (1 + r_ano) − 1; nunca somar os percentuais anuais.
3. Contar e registrar os resultados do documento: 19 sequências positivas e 18 negativas em 98 anos. Positivas mais longas: 1991–1999, 9 anos, +442,1878% acumulado; 2009–2017, 9 anos, +253,7035%; 1982–1989, 8 anos, +294,2725%; 1947–1952, 6 anos, +151,4488%; 2003–2007, 5 anos, +81,7127%; 1942–1945, 4 anos, +140,9381%. Negativas mais longas: 1929–1932, 4 anos, −64,7695%; 1939–1941, 3 anos, −22,9346%; 2000–2002, 3 anos, −37,4277%; 1973–1974, 2 anos, −36,5037%. Registrar que duração não é sinônimo de severidade (um único ano negativo pode superar em perda uma sequência de vários anos) e que a sequência mais longa não precisa ter o maior retorno anualizado.
4. Separar explicitamente os três conceitos: (a) sequência de anos positivos/negativos — calculável com retornos anuais; (b) drawdown pico-fundo e recuperação — calculável com patrimônio composto, mas a resolução anual subestima perdas intraperíodo (ver pesquisa 06/25); (c) bull/bear market convencional — frequentemente definido por variação de preço ≥ 20% entre máximas e mínimas, exige dados de frequência mais alta e definição explícita de índice, dividendos, preço e metodologia. NÃO declarar número de bull/bear markets históricos com esta série anual.
5. Marcar a censura da amostra: ciclos podem começar antes de 1928 ou continuar após 2025 (truncamento nas duas extremidades).
6. Ao classificar regimes, produzir o vetor multidimensional da especificação — saída: `regime_vector {trend, valuation, risk, macro}, uncertainty, missing_inputs, evidence_refs, as_of, model_version, no_trade_reason` — onde: tendência usa somente preços disponíveis até `decision_at`; valuation usa múltiplos e fluxos disponíveis até a data; risco usa volatilidade, concentração e drawdown; macro usa inflação, juros e crescimento conhecidos até a data. Cada dimensão pode retornar UNKNOWN; não preencher dados faltantes por imaginação.
7. Não inferir o regime apenas pelo resultado do ano completo que ainda não aconteceu; não atribuir estratégia de market timing a Buffett sem evidência; não confundir qualidade de empresa com desempenho do índice.
8. Manter como pendências declaradas: validar a transcrição com o XLS original e os direitos de uso; incorporar dados diários ou mensais para bull/bear convencional; definir limiares de regime e calibrar somente no conjunto de treino; executar testes em staging, holdout e revisão independente; integrar ao Trace Lab com flag e rollback.

## Ferramentas/permissões
Nenhuma ferramenta específica — conhecimento procedimental. Fontes citadas: Damodaran/NYU Stern e documentos internos KAIROS 04/25 e 06/25.

## Limites e riscos
- Cálculo descritivo sobre série anual transcrita; sem validação independente do dataset e sem integração Kairos.
- As sequências NÃO equivalem a ciclos bull/bear convencionais medidos por preço diário e limiares de 20%.
- Resultados não controlam inflação, custos, impostos ou mudanças na composição do índice; amostra truncada nas extremidades.
- Não testado no documento: classificações preditivas, inferência de causalidade, modelos de regimes, testes de software, desempenho de estratégia e deploy.
- Hipótese registrada (não evidência): um classificador multidimensional com UNKNOWN explícito pode reduzir o excesso de confiança do Kairos; necessita medição fora da amostra.
- Testes de aceitação propostos, mas NÃO executados.

## Critérios de aceite
Aplicar os testes de aceitação propostos no documento (declarados não executados):
- T01 sequência de 3 anos positivos + 1 negativo ⇒ uma sequência positiva de 3. T02 composição +20% e −20% ⇒ −4%, não 0%. T03 série terminando em alta ⇒ última sequência censurada à direita para duração futura. T04 1928 no começo da amostra ⇒ censura à esquerda. T05 retornos iguais a zero seguem a convenção documentada.
- T06 dados macro publicados depois de `decision_at` ⇒ excluídos. T07 valuation faltante ⇒ UNKNOWN, não NEUTRAL. T08 série de preço e retorno total não misturadas. T09 tenant incorreto ⇒ DENY. T10 dataset e modelo idênticos ⇒ resultado determinístico. T11 índice com composição histórica alterada ⇒ registrar metodologia e viés. T12 nenhuma recomendação de ordem real gerada pela skill.
- Contagens reproduzem o documento: 19 sequências positivas, 18 negativas; maiores altas de 9 anos (1991–1999 e 2009–2017); maior sequência de perdas de 4 anos (1929–1932).

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Resultados e critérios reproduzem o documento de origem; testes de aceitação, CI e integração seguem não executados, conforme os Limites do item.
