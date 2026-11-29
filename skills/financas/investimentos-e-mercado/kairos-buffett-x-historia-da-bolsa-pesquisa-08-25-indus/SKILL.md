# SKILL-CC-KAI-07 — Industry Decade Attribution (Indústrias Vencedoras por Década)

- **ID:** SKILL-CC-KAI-07
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS Buffett x História da Bolsa — Pesquisa 08-25 Indústrias por Década (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Investigar quais indústrias americanas apresentaram melhores retornos compostos por década, quanto superaram o mercado e se os resultados persistiram, diferenciando desempenho de indústria, qualidade de empresa, valuation e habilidade de previsão, sem chamar hipótese narrativa de resultado quantitativo e sem inferência retrospectiva (hindsight).

## Quando usar (gatilho)
- Ao analisar liderança setorial/industrial histórica por década no KAIROS.
- Ao confrontar hipóteses narrativas por período (ex.: 1970 energia/inflação, 1990 software/telecom, 2010 plataformas/semicondutores, 2020–2025 IA/semicondutores) com dados observados.
- Antes de relacionar retorno setorial com Graham/Hagstrom/Buffett.

## Quando NÃO usar
- Para declarar setor vencedor por década — esta etapa é pesquisa de fontes e especificação; os rankings ainda não foram calculados.
- Para tratar as linhas de investigação por período (1930–2025) como rankings validados — são hipóteses, não resultado quantitativo.
- Para negociação real ou recomendações personalizadas — vedadas na segurança declarada do item.

## Entradas
- `industry_returns_monthly`, `taxonomy_version`, `value_weighted_flag`, `benchmark_returns`, `calendar`, `period_start/end`, `data_asof`, `licensing`, `tenant_scope` (contrato da skill proposta no item).
- ZIP oficial dos 49 Industry Portfolios da Kenneth R. French Data Library, com URL, SHA-256, data, versão CRSP/French e licença registrados.

## Saídas
`decade_rankings`, `cumulative_return`, CAGR, `excess_return`, `max_drawdown`, `coverage`, `uncertainty`, `methodology`, `provenance`, `missingness`, `verification_status`.

## Procedimento
1. Selecionar uma taxonomia estável para comparabilidade de longo prazo — as 49 indústrias French (SIC de 4 dígitos, composição em junho, retornos de julho a junho) — e reportar análises GICS modernas separadamente; nunca misturar rankings das duas taxonomias (GICS foi criado em 1999, Real Estate separado em 2016, Communication Services reorganizado em 2018; não existe equivalência automática).
2. Obter o ZIP oficial dos 49 Industry Portfolios registrando URL, SHA-256, data, versão CRSP/French, licença e estrutura; preservar versão e hashes, pois dados históricos podem ser revisados (mudança CRSP FIZ→CIZ desde jan/2025 alterou convenções de reinvestimento de dividendos).
3. Parsear retornos mensais value-weighted e equal-weighted em tabelas separadas; nunca misturar ambas.
4. Tratar sentinelas -99.99/-999 como missing (não são retornos reais); validar meses e nomes das 49 carteiras.
5. Para décadas civis completas (1930–1939, 1940–1949, …, 2010–2019), calcular `compounded_return = product(1+r_month)-1`, preferindo série mensal ou retornos anuais de calendário documentados, sem confundir formação em junho com ano de calendário. Para 2020–2025, usar o rótulo "parcial, seis anos", sem comparar o acumulado diretamente ao de uma década completa; comparar CAGR apenas com ressalvas.
6. Para cada indústria, calcular: CAGR, excesso composto contra benchmark de mercado compatível, volatilidade anualizada, drawdown máximo mensal, pior ano, fração de anos positivos, ranking e tamanho da amostra.
7. Gerar ranking das 5 melhores e 5 piores por década com dados observados e critérios fixos, incluindo todas as indústrias elegíveis (não apenas sobreviventes) e reportando cobertura e dados faltantes.
8. Testar persistência: rank de uma década versus retorno na década seguinte, usando apenas ranking conhecido no encerramento da primeira década; aplicar custos, turnover e testes out-of-sample, controlando a data real de publicação da informação.
9. Relacionar com Graham/Hagstrom/Buffett somente depois de definir proxies observáveis de qualidade e valuation point-in-time — retorno alto de setor não prova margem de segurança.
10. Verificar direitos de uso comercial e redistribuição antes de ingestão no KAIROS. Emitir resultado com um dos estados: DATA_UNAVAILABLE, PARTIAL, COMPUTED_UNVERIFIED, VERIFIED; sem dados integrais, não emitir ranking numérico.

## Ferramentas/permissões
Fontes citadas no item: Kenneth R. French Data Library (49 Industry Portfolios e página metodológica) e documentos oficiais S&P Dow Jones Indices sobre GICS. Nenhuma negociação real; sem redistribuição não licenciada.

## Limites e riscos
- Etapa 08/25 é pesquisa de fontes e especificação de análise: rankings ainda não calculados; download integral do ZIP, ingestão, cálculo de líderes, teste de persistência, integração Trace Lab e CI não foram executados (tentativa local sem conectividade de rede). Nenhum setor foi declarado vencedor por década.
- As linhas de investigação por período (1930–2025) são hipóteses, não rankings validados.
- Segurança declarada no item: sem negociação real, sem recomendações personalizadas, sem vazamento de informações futuras, sem acesso entre tenants, sem redistribuição não licenciada.

## Critérios de aceite
Testes de aceitação propostos no item (não executados) T01–T15, incluindo: T01 década 1930 = 1930–1939 (não 1931–1940); T02 2020–2025 marcado como parcial; T03 -99.99/-999 como missing; T04 +20% e -20% compõem -4%, não 0%; T05 equal/value-weighted não misturados; T06 GICS e French SIC não comparados sem mapeamento versionado; T07 cobertura incompleta não recebe ranking definitivo; T08 ranking histórico sem revisão futura em replay causal; T09 top 5/bottom 5 determinístico com tie-break definido; T10 benchmark com mesmo intervalo e convenção; T11 licenciamento não autorizado bloqueia redistribuição; T12 tenant incorreto bloqueado; T13 vencedora não aplicada retroativamente como estratégia preditiva; T14 revisão preserva versão anterior e hashes; T15 ausência de dataset integral ⇒ ranking INCONCLUSIVE.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Resultados e critérios reproduzem o documento de origem; testes de aceitação, CI e integração seguem não executados, conforme os Limites do item.
