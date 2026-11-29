# SKILL-CC-KAI-01 — Base histórica e extremos anuais do S&P 500 (KAIROS, Etapa 02/25)

- **ID:** SKILL-CC-KAI-01
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS Buffett x História da Bolsa — Pesquisa 02-25 (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Estabelecer um universo comparável de retornos anuais dos EUA a partir da fonte primária de Damodaran (NYU Stern) e extrair os extremos anuais (melhores e piores anos) do S&P 500 sem confundir retorno histórico com capacidade preditiva.

## Quando usar (gatilho)
- Ao iniciar uma análise histórica de retornos anuais dos EUA que precise de base comparável e proveniência documentada.
- Ao citar os melhores/piores anos do S&P 500 e precisar garantir que a métrica é retorno total nominal com dividendos.
- Antes de qualquer etapa posterior do plano KAIROS (distribuição, retorno real, drawdowns, backtests), como base de escopo e fonte.

## Quando NÃO usar
- Para simular entradas intradiárias, a carteira de Buffett, seleção de ações ou causalidade — dados agregados anuais não são suficientes.
- Para tratar retorno histórico como capacidade preditiva.
- Como backtest — é pesquisa documental; pipeline de importação, cálculos automáticos da série inteira, CI e deploy não foram testados no documento.

## Entradas
- Fonte primária: Aswath Damodaran, NYU Stern, *Historical Returns on Stocks, Bonds and Bills: 1928–2025* (atualização de 5 de janeiro de 2026), coluna "S&P 500 (includes dividends)".
- Período: 98 anos completos, 1928 a 2025 inclusive.
- Decisão de métrica: retornos totais NOMINAIS anuais (não reais, não variações de preço sem dividendos).

## Saídas
- Escopo e métrica documentados (1928–2025, retorno total nominal com dividendos).
- Listas Top 5 de melhores e piores anos do S&P 500.
- Observações documentadas de contraste entre ativos (2008, 2022, 2025) sem alegação preditiva.
- Checklist com pendências explícitas: ingestão da série integral em dataset versionado com validação e hash, estatísticas dos 98 anos com script reproduzível, confronto com fontes alternativas e auditoria de licença.

## Procedimento
1. Abrir a fonte primária e conferir a data de atualização e a linha final da tabela; usar as linhas verificadas como escopo, não apenas o cabeçalho (o título HTML ainda indica 1928–2024, mas a tabela contém a linha de 2025).
2. Definir o escopo: 98 anos completos, 1928–2025, coluna "S&P 500 (includes dividends)".
3. Fixar a métrica dos extremos como retorno total nominal anual; registrar explicitamente que não são retornos reais ajustados pela inflação nem variações de preço sem dividendos.
4. Extrair e registrar os extremos: Top 5 melhores — 1954 +52,56%; 1933 +49,98%; 1935 +46,74%; 1928 +43,81%; 1958 +43,72%. Top 5 piores — 1931 −43,84%; 2008 −36,55%; 1937 −35,34%; 1974 −25,90%; 1930 −25,12%.
5. Registrar observações documentadas sem inferir causalidade: 1933 +49,98% mas 1937 −35,34% (forte alta não comprova ausência de perdas futuras); 2008 S&P 500 −36,55% e Treasury Bond 10-year +20,10%; 2022 S&P 500 −18,04% e Treasury Bond 10-year −17,83%; 2025 S&P 500 +17,78% na tabela.
6. Ao comparar com T.Bills, US T.Bond 10-year, Baa corporate bonds, real estate, gold e US small cap, respeitar as metodologias e limitações próprias de cada série; tratar a comparação como observacional — ela não prova que uma regra de timing ou diversificação teria previsto os resultados.
7. Preservar a licença/atribuição original e não redistribuir a tabela completa sem verificar permissões.
8. Encaminhar como questões para as etapas seguintes: distribuição completa (mediana, média aritmética, CAGR), frequência de anos positivos/negativos e probabilidade condicional após quedas com intervalos de confiança, retorno real com CPI documentado, sequências de drawdown/recuperação e correlação por regimes, contraste com princípios de Graham/Hagstrom/Buffett formalizados, e backtests point-in-time com custos e holdout.

## Ferramentas/permissões
Nenhuma ferramenta específica — conhecimento procedimental. A fonte é a página pública de dados de Damodaran (NYU Stern); a redistribuição da tabela completa depende de verificação de licença/permissões.

## Limites e riscos
- Pesquisa documental, sem backtest (estado declarado no documento).
- Dados agregados anuais não são suficientes para simular entradas intradiárias, a carteira de Buffett, seleção de ações ou causalidade.
- Não testado no documento: pipeline de importação, cálculos automáticos da série inteira, integrações Kairos, backtests, estratégia Buffett, CI e deploy.
- Hipótese registrada (não evidência): segmentar por regime e documentar disponibilidade temporal pode melhorar a qualidade da análise do Kairos.

## Critérios de aceite
- Fonte primária aberta e atualização/linha final conferidas contra as linhas da tabela (não só o cabeçalho).
- Métrica dos extremos declarada como retorno total nominal com dividendos.
- Top 5 melhores e piores anos registrados com os valores da fonte.
- Nenhuma conclusão preditiva, de timing ou de causalidade derivada dos extremos.
- Pendências (dataset versionado, estatísticas completas, licença) marcadas como pendentes, não como concluídas.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Resultados e critérios reproduzem o documento de origem; testes de aceitação, CI e integração seguem não executados, conforme os Limites do item.
