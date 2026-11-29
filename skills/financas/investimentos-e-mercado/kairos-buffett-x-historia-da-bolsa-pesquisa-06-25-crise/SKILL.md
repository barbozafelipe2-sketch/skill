# SKILL-CC-KAI-05 — Auditoria de crises, drawdowns e recuperação (Drawdown & Recovery Audit) (KAIROS, Etapa 06/25)

- **ID:** SKILL-CC-KAI-05
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS Buffett x História da Bolsa — Pesquisa 06-25 Crises e Recuperações (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Medir crises pelo drawdown do patrimônio acumulado — perda desde o pico histórico — e pela recuperação até ultrapassar o pico anterior (não apenas até o primeiro ano positivo), identificando episódios pico/fundo/recuperação na série anual de retornos totais nominais do S&P 500 1928–2025.

## Quando usar (gatilho)
- Ao avaliar a gravidade de uma crise além do retorno de um único ano negativo.
- Ao responder qual foi a maior queda acumulada do S&P 500 e quanto tempo levou a recuperação (nesta base anual: ≈ −64,77% entre o pico de 1928 e o fundo de 1932, com recuperação no fechamento de 1936).
- Ao desenhar ou revisar a skill "Drawdown & Recovery Audit" especificada no documento (entradas, saídas, validações e testes).

## Quando NÃO usar
- Para medir quedas intradiárias ou dias até recuperação — as observações são anuais e a recuperação é o primeiro fechamento anual acima do pico.
- Para comparar diretamente com índices price-only ou gráficos de máximas intradiárias — a série é total-return sintética com dividendos reinvestidos.
- Para inferir previsibilidade de crashes de uma amostra selecionada retrospectivamente, ou testar sobrevivência de empresas e margem de segurança de Graham/Buffett apenas com a série agregada do S&P.

## Entradas
- Conforme a especificação do documento: `series_id, source_uri, currency, total_return_flag, years[], annual_returns[], as_of, tenant_scope, simulator_version`.
- Base usada: vetor de 98 retornos anuais transcritos da pesquisa 04/25, originário de Damodaran (NYU Stern), coluna "S&P 500 includes dividends", 1928–2025; patrimônio inicial wealth[1927] = 1.

## Saídas
- Lista de episódios de drawdown com pico, fundo, drawdown mínimo, ano de recuperação, duração e flag de censura.
- Max drawdown da série e metodologia registrada, com hash dos dados e status de verificação.
- Top 5 de episódios reproduzível a partir do vetor anual.

## Procedimento
1. Fixar as definições: drawdown é a perda desde o máximo histórico do patrimônio acumulado; recuperação só se encerra quando o patrimônio ultrapassa o pico anterior — um ano positivo isolado não encerra o episódio.
2. Para cada ano y, compor: wealth[y] = wealth[y−1] × (1 + annual_total_return[y]/100); peak[y] = max(wealth[1927], …, wealth[y]); drawdown[y] = wealth[y]/peak[y] − 1.
3. Executar o pseudocódigo do documento: wealth=1; peak=1; peak_year=1927; active_episode=null. Para cada retorno anual r em ordem cronológica: wealth = wealth × (1+r); se wealth ≥ peak, fechar o episódio ativo com recovery_year = ano corrente, atualizar peak e peak_year e limpar o episódio; senão, calcular dd = wealth/peak − 1, iniciar episódio em peak_year se não houver ativo e atualizar trough e min_dd quando dd for o menor do episódio.
4. Ordenar os episódios por profundidade e registrar o Top 5 do documento: 1928/1932 −64,7695% recuperação 1936 (8 anos pico→recuperação); 1999/2002 −37,4277% recuperação 2006 (7 anos); 2007/2008 −36,5500% recuperação 2012 (5 anos); 1972/1974 −36,5037% recuperação 1976 (4 anos); 1936/1941 −35,5791% recuperação 1944 (8 anos). Demais exemplos: 2021/2022 −18,04% recuperação 2023; 1956/1957 −10,46% recuperação 1958. O fator final de crescimento nominal foi ≈ 11.575,91× o patrimônio de fim de 1927 (valores arredondados) — não é valor ajustado por inflação nem projeção.
5. Emitir a saída especificada: `episodes[{peak_year, trough_year, min_drawdown, recovery_year, recovery_years, censored}], max_drawdown, methodology, data_hash, verification_status`. Classificar como `censored` o episódio ainda aberto no fim da série; não preencher com zero nem estimar data futura de recuperação.
6. Aplicar as validações da especificação: anos contínuos, valores > −100%, sem duplicados, licença da fonte, consentimento, ausência de informação futura em replays causais e isolamento por tenant.
7. Interpretar com os limites do documento: a maior queda por episódio não é necessariamente o pior ano isolado; após 2008 o patrimônio só retomou o pico anual de 2007 em 2012, apesar do retorno positivo de 2009; uma recuperação pode ser nominal sem recuperar o poder de compra.
8. Manter como pendências declaradas: conferir a transcrição contra o XLS oficial preservando hash/licença; repetir em série mensal/diária total-return com inflação alinhada; criar fixtures e integrar a skill ao Trace Lab em staging; comparar critérios dos três livros com dados de empresas evitando hindsight.

## Ferramentas/permissões
Nenhuma ferramenta específica — conhecimento procedimental, com pseudocódigo de reprodução fornecido pelo documento. A integração ao Kairos/Trace Lab consta como pendência, não como fato.

## Limites e riscos
- Cálculo exploratório sobre vetor anual previamente transcrito, sem validação independente da transcrição e sem integração Kairos.
- Resultado com observações anuais: não mede quedas intradiárias, dias até recuperação, risco real após inflação, impostos, custos ou fluxos de caixa do investidor; o ano de recuperação é apenas o primeiro fechamento anual acima do pico.
- O índice total-return com dividendos reinvestidos é uma série sintética de investimento, não um portfólio executado por Buffett; resultados não são comparáveis diretamente com índices price-only ou gráficos de máximas intradiárias.
- A escolha de 1927 como patrimônio inicial = 1 trunca episódios anteriores à amostra (truncamento à esquerda).
- Sobrevivência de empresas, valuation, crises de liquidez e margem de segurança de Graham/Buffett não podem ser testados apenas com a série agregada do S&P; não inferir previsibilidade de crashes de uma amostra selecionada retrospectivamente.
- Hipótese registrada (não evidência): penalizar recuperação prolongada e drawdowns no score de decisão pode melhorar a robustez do Kairos; exige avaliação fora da amostra.
- Testes de aceitação especificados, mas NÃO executados no runtime Kairos; também não testados: dados diários, reconciliação oficial do vetor, indicadores ajustados pela inflação, regressão, estratégia Buffett, CI e deploy.

## Critérios de aceite
Aplicar os testes especificados no documento (declarados não executados no runtime):
- (1) −50% exige +100% para recuperar; (2) ano positivo após queda não encerra o episódio se ainda abaixo do pico; (3) retorno total e price-only não se misturam; (4) sequência com último episódio aberto é censurada; (5) mesma série e versão geram resultado idêntico; (6) dado de outro tenant é bloqueado; (7) série com ano faltante é rejeitada; (8) valores ≤ −100% tratados explicitamente; (9) nenhuma ordem real é executada; (10) data de recuperação é observação de fim de ano.
- Episódios reproduzem o Top 5 do documento, com o maior drawdown ≈ −64,7695% (pico 1928, fundo 1932, recuperação 1936).

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Resultados e critérios reproduzem o documento de origem; testes de aceitação, CI e integração seguem não executados, conforme os Limites do item.
