# SKILL-CC-KAI-03 — Distribuição estatística dos retornos anuais do S&P 500 (KAIROS, Etapa 04/25)

- **ID:** SKILL-CC-KAI-03
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS Buffett x História da Bolsa — Pesquisa 04-25 (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Calcular e interpretar a distribuição estatística completa dos retornos anuais do S&P 500 com dividendos (1928–2025) — frequência de sinais, média aritmética, mediana, desvio-padrão, CAGR, percentis, faixas e transições após anos negativos/positivos — distinguindo média aritmética de crescimento composto e sem transformar frequência histórica em previsão.

## Quando usar (gatilho)
- Ao precisar das estatísticas descritivas da série histórica completa, e não apenas dos extremos.
- Ao responder quanto o S&P 500 rendeu "em média" e precisar separar média aritmética (≈11,86%) de CAGR (≈10,02%).
- Ao avaliar alegações do tipo "depois de um ano negativo o mercado costuma subir", com os números de transição e suas ressalvas.

## Quando NÃO usar
- Para transformar frequência histórica em previsão ou probabilidade condicional confiável de regime futuro sem validação fora da amostra.
- Para afirmar que value investing superaria o mercado — os resultados não provam isso.
- Como backtest ou teste de estratégia Buffett — é análise estatística exploratória calculada sobre a série agregada.
- Sem distinguir média aritmética de crescimento composto.

## Entradas
- Fonte primária: Damodaran, NYU Stern, *Historical Returns on Stocks, Bonds and Bills: 1928–2025* (atualizado 05/01/2026), coluna "S&P 500 (includes dividends)".
- Vetor de 98 retornos anuais percentuais, 1928–2025, sem lacunas, arredondados a 0,01 ponto percentual (transcrição operacional registrada no documento de origem, na ordem 1928→2025).

## Saídas
- Estatísticas descritivas completas dos 98 anos (N, sinais, média, mediana, desvio, CAGR, percentis, faixas, mínimo/máximo).
- Frequências de transição após anos negativos e positivos, com ressalvas.
- Vetor anual transcrito registrado para reprodutibilidade.
- Interpretação documentada da diferença entre média aritmética e CAGR.

## Procedimento
1. Ordenar os anos 1928..2025 sem lacunas, garantir exatamente 98 linhas e parsear o retorno total nominal como decimal r = porcentagem/100.
2. Calcular: mean = sum(r)/N; median = mediana(r); desvio-padrão amostral = sqrt(sum((r−mean)²)/(N−1)); CAGR = exp(sum(log(1+r))/N)−1 (válido para todo r > −1); frequency_positive = count(r > 0)/N.
3. Contar sinais e montar as faixas sem sobreposição: (−∞, −20%), [−20, 0), [0, 10), [10, 20), [20, 30), [30, +∞), com valores em percentuais.
4. Calcular os percentis amostrais 10 e 90 com interpolação linear (numpy).
5. Calcular as transições condicionais apenas sobre anos com sucessor observado: após ano negativo = count(r[t] < 0 e r[t+1] > 0) / count(r[t] < 0); após ano positivo, a fração de transições que terminaram negativas (o ano de 2025 não entra no denominador de transições).
6. Conferir extremos e CAGR contra a coluna de valor acumulado do provedor, preservando as diferenças de arredondamento.
7. Resultados de referência calculados no documento: N=98; positivos 72 (73,4694%), negativos 26 (26,5306%), zeros 0; média aritmética +11,8553% a.a.; mediana +15,215% a.a.; desvio-padrão amostral 19,4039 p.p.; CAGR geométrico nominal +10,0183% a.a.; percentis 10/90 = −11,024% / +32,285%; mínimo 1931 −43,84%, máximo 1954 +52,56%; faixas: r < −20%: 6 anos; −20% ≤ r < 0%: 20; 0% ≤ r < 10%: 15; 10% ≤ r < 20%: 21; 20% ≤ r < 30%: 18; r ≥ 30%: 18; após ano negativo, 18 de 26 anos seguintes positivos (69,23%); após ano positivo, 18 de 71 transições terminaram negativas (25,35%); Top 5 e Bottom 5 idênticos aos da etapa 02/25.
8. Interpretar com os limites do documento: a diferença média vs. CAGR reflete composição e volatilidade (ex.: queda de 40% exige +66,67% para voltar ao valor inicial); a frequência após ano negativo não implica reversão estatisticamente demonstrada (há dependência temporal e regimes variados); a frequência de alta não autoriza previsão do ano seguinte.
9. Manter como pendências declaradas: comparar a transcrição com o XLS original por verificação programática independente; registrar hash, revisão e licença do dataset; construir intervalos de confiança robustos e análise por subperíodos; implementar fixtures no Kairos e validar CI; cruzar com os critérios dos três livros nas etapas 11–15.

## Ferramentas/permissões
Cálculo em Python local (execução registrada no documento, com percentis por interpolação linear numpy). A transcrição é operacional e não substitui a fonte; antes de integração comercial, auditar direitos de uso da série de Damodaran.

## Limites e riscos
- Análise estatística exploratória calculada; sem backtest e sem teste de estratégia Buffett.
- Série nominal em dólares: não desconta inflação, taxas de gestão, impostos, custos de negociação nem custos de implementação.
- Cálculos usam valores publicados arredondados a 0,01 p.p. e podem divergir marginalmente dos valores internos não arredondados.
- O S&P 500 antes de sua configuração moderna exige cuidado na interpretação de reconstruções históricas; sobrevivência de índice e viés de seleção devem ser discutidos nos backtests de ações individuais.
- Frequências históricas não são probabilidades condicionais confiáveis de um regime futuro sem validação fora da amostra; os resultados não provam que value investing superaria o mercado.
- Não testado no documento: importação automática do XLS original, precisão da transcrição por dupla entrada, integração com Kairos, backtest, capacidade preditiva e deploy.

## Critérios de aceite
- Série com exatamente 98 linhas contínuas (1928–2025), sem lacunas nem duplicados.
- Estatísticas reproduzem os valores de referência do documento (média ≈ +11,8553%, CAGR ≈ +10,0183%, desvio ≈ 19,4039 p.p., 72 positivos / 26 negativos).
- Extremos e CAGR conferidos contra a coluna de valor acumulado do provedor, com diferenças de arredondamento preservadas e explicadas.
- Nenhuma frequência apresentada como previsão ou probabilidade de regime futuro sem validação fora da amostra.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Resultados e critérios reproduzem o documento de origem; testes de aceitação, CI e integração seguem não executados, conforme os Limites do item.
