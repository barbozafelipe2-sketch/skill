# SKILL-CC-KAI-28 — KAIROS — Reconciliação 01 Fontes S&P e CPI

- **ID:** SKILL-CC-KAI-28
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS — Reconciliação 01 Fontes S&P e CPI — Athena`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Reconciliar a fonte primária de retornos anuais do S&P 500 (NYU Stern/Damodaran, 1928–2025, com dividendos) e a série de inflação CPI (FRED/BLS CPIAUCNS) contra o vetor operacional transcrito, quantificando diferenças de arredondamento, bloqueios de acesso e gates de aprovação — antes de qualquer cálculo de retorno real ou backtest comercial.

## Quando usar (gatilho)
- Antes de aprovar o dataset de retornos do S&P para uso em backtests do KAIROS.
- Quando for preciso validar se a transcrição de 98 retornos anuais corresponde ao XLS original da NYU Stern.
- Quando for necessário construir a inflação dezembro/dezembro e o retorno real a partir do CPIAUCNS.

## Quando NÃO usar
- Para aprovar o dataset pra backtest comercial sem licença, proveniência e reconciliação completa (regra R9).
- Para tratar a compatibilidade do acumulado (diferença de US$ 8,11) como prova de que cada ano individual está correto — é evidência de arredondamento, não de exatidão linha a linha.
- Para calcular retorno real antes de extrair o CPI dezembro 1927–2025 — os gates de CPI e de CAGR real estão BLOCKED no documento.

## Entradas
- Página NYU Stern/Damodaran: https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html (98 anos, 1928–2025; atualização de 5 de janeiro de 2026; coluna S&P 500 includes dividends) e o Excel original indicado: https://www.stern.nyu.edu/~adamodar/pc/datasets/histretSP.xls.
- FRED/BLS: https://fred.stlouisfed.org/series/CPIAUCNS (CPI-U All Items U.S. City Average, índice 1982–1984=100, mensal, não dessazonalizado).
- Vetor operacional transcrito e arredondado das etapas internas 03, 04 e 05 do KAIROS (documentos reabertos na sequência).

## Saídas
- Relatório de reconciliação com verificações executadas, itens não confirmados, política R1–R9 e status de gates por item.

## Procedimento
1. Abrir efetivamente as fontes e registrar o que foi e o que não foi possível obter — no documento: a página NYU Stern foi aberta; o download do XLS retornou HTTP 403 via acesso web e falhou por DNS na execução local; o CSV do FRED também falhou por DNS na execução local.
2. Executar as verificações possíveis sobre a página e o vetor transcrito:
   - Confirmar que a fonte publica 1928–2025, apesar de o título mencionar 1928–2024.
   - Confirmar que o S&P 500 inclui dividendos — não somar dividend yield novamente.
   - Comparar o acumulado publicado de US$ 100 em 2025 (US$ 1.157.598,95) com a composição dos 98 retornos transcritos e arredondados (US$ 1.157.590,84): diferença de US$ 8,11 (~0,00070%), compatível com arredondamento, sem provar ausência de erros de transcrição em anos individuais.
   - Fazer spot checks de retornos publicados: 1928 +43,81%; 1931 −43,84%; 2008 −36,55%; 2022 −18,04%; 2025 +17,78%.
   - Confirmar que o CPIAUCNS é mensal e não dessazonalizado, adequado como fonte de CPI dezembro/dezembro, mas com o vetor histórico ainda não obtido.
3. Registrar como NÃO confirmado: correspondência de cada uma das 98 observações com o XLS original; diferenças exatas ano a ano sem arredondamento; hash, licença comercial e versão imutável dos datasets; CPI dezembro de 1927 a dezembro de 2025 completo com auditoria de revisões; CAGR real, janelas móveis reais e testes automatizados.
4. Aplicar a política de reconciliação proposta (R1–R9) quando os datasets originais estiverem disponíveis:
   - R1: baixar o arquivo original por canal autorizado e preservar bytes, SHA-256, data e licença.
   - R2: extrair ano, retorno S&P total e riqueza acumulada em precisão original.
   - R3: fazer join por ano com o vetor operacional 1928–2025.
   - R4: classificar o delta absoluto em pontos percentuais — arredondamento esperado ≤ 0,005 pp por retorno com duas casas; qualquer delta maior exige investigação (tolerância só válida quando a fonte original tem precisão suficiente).
   - R5: recalcular a riqueza ano a ano e comparar com a coluna acumulada publicada, levando em conta os arredondamentos da fonte.
   - R6: obter o CPIAUCNS mensal, filtrar dezembro 1927–2025, registrar versões e datas, e construir CPI_y/CPI_(y-1) − 1.
   - R7: calcular retorno real_t = (1+nominal_t)/(1+inflacao_t) − 1 e a riqueza real usando CPI final/inicial.
   - R8: gerar relatório automatizado com n=98, missing years, mismatches, tolerâncias, hashes e gates.
   - R9: não aprovar dataset para backtest comercial sem licença, proveniência e reconciliação completa.
5. Fechar com o status de gates — no documento: S&P_SOURCE_PAGE_CONFIRMED=PASS; S&P_2025_CUMULATIVE_CONFIRMED=PASS; S&P_SPOT_CHECKS=PARTIAL; S&P_98_ROW_XLS_RECONCILIATION=BLOCKED; CPI_SOURCE_IDENTIFIED=PASS; CPI_1927_2025_EXTRACTED=BLOCKED; REAL_CAGR_VALIDATED=BLOCKED; COMMERCIAL_LICENSE=NOT_ASSESSED; CI_AND_INTEGRATION=NOT_TESTED. Próxima ação registrada: obter os datasets originais e executar o diff anual e o CPI alinhado.

## Ferramentas/permissões
- Acesso web às páginas da NYU Stern e do FRED/BLS citadas no documento; nenhuma ferramenta específica além disso — conhecimento procedimental. Downloads do XLS e do CSV falharam na execução documentada (403/DNS).

## Limites e riscos
- Estado do documento: verificação PARCIAL — reconciliação linha a linha e CPI completo pendentes; o relatório não implica backtest, CI, integração ou deploy.
- A compatibilidade do acumulado (diferença de US$ 8,11) é evidência de arredondamento, não prova de que cada ano individual esteja correto.
- Sem hash, licença comercial ou versão imutável dos datasets, o dataset não pode ser aprovado para backtest comercial (regra R9).

## Critérios de aceite
- Cada gate recebe status explícito (PASS/PARTIAL/BLOCKED/NOT_ASSESSED/NOT_TESTED) sustentado por verificação executada, não por suposição.
- Reconciliação completa só é declarada quando: diff das 98 linhas contra o XLS original dentro da tolerância de R4 (ou investigado), riqueza recalculada conferindo com a acumulada publicada, e CPI dezembro 1927–2025 extraído e alinhado (R6–R7).
- Relatório automatizado de R8 gerado com n, missing years, mismatches, tolerâncias e hashes.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
