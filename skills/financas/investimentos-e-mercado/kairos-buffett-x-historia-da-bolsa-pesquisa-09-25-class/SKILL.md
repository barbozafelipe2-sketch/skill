# SKILL-CC-KAI-08 — Cross-Asset Regime Comparison (Ações, Títulos, Ouro e Caixa)

- **ID:** SKILL-CC-KAI-08
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS Buffett x História da Bolsa — Pesquisa 09-25 Classes de Ativos (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Comparar classes de ativos — S&P 500 com dividendos, Treasury Bond 10 anos, Treasury Bills 3 meses, ouro (e small-cap bottom decile) — por regime e horizonte na série NYU Stern 1928–2025, em vez de atribuir a qualquer classe um rótulo fixo de "porto seguro", usando CAGRs nominais derivados dos valores acumulados publicados por Damodaran.

## Quando usar (gatilho)
- Ao comparar retorno de longo prazo entre ações, títulos, ouro e caixa em horizontes comparáveis.
- Ao analisar comportamento em crises (ex.: 2008 e 2022) ou em uma década específica (ex.: 1970–1979, liderada pelo ouro).
- Antes de afirmar que bonds longos equivalem a caixa ou que ouro é hedge garantido contra inflação.

## Quando NÃO usar
- Para atribuir a qualquer classe de ativo um rótulo fixo de "porto seguro" — a comparação é por regime e horizonte.
- Para inferir causas de retornos ou calcular hedge intradiário a partir de séries agregadas anuais.
- Para tratar os números como retorno real ou líquido — são retornos nominais em USD, sem inflação, custos, impostos ou tracking error.

## Entradas
- `asset_series[year, nominal_total_return]`, `instrument_type`, `duration`, `dividend_flag`, `inflation_series`, `source_uri`, `source_asof`, `license`, `decision_at`, `tenant_scope`, `benchmark` (contrato da skill no item).
- Tabela primária: Aswath Damodaran, NYU Stern, Historical Returns on Stocks, Bonds and Bills, 1928–2025 (atualizada em 05/01/2026), com retornos anuais e valores acumulados de US$ 100 no início de 1928; coluna S&P inclui dividendos; T.Bill é taxa média durante o ano.

## Saídas
`horizon_return`, `nominal_cagr`, `real_cagr` (apenas com CPI alinhado), `annual_volatility`, `max_drawdown`, `correlation_matrix`, `crisis_slices`, `coverage`, `uncertainty`, `verification_status`.

## Procedimento
1. Reabrir a tabela NYU Stern e verificar colunas e valores (o cabeçalho ainda menciona 1928–2024, mas há linha de 2025).
2. Calcular o CAGR de longo prazo a partir do wealth final: `CAGR = (wealth_final/100)^(1/98)-1`, preservando US$ 100 inicial para todos os ativos. Valores conferidos no item: S&P 500 US$ 1.157.598,95 → 10,02% a.a.; Gold US$ 21.025,41 → 5,61%; Treasury 10y US$ 7.752,88 → 4,54%; T.Bills US$ 2.578,30 → 3,37%; small-cap bottom decile US$ 6.462.598,52 → ~11,97% (com atenção a investibilidade, turnover, liquidez e custos).
3. Para uma década, calcular `retorno_acumulado = wealth_final/wealth_inicial - 1`. Exemplo verificado (1969→1979): S&P +77,68%; T.Bills +83,85%; Treasury 10y +69,40%; Gold +1.140,31%.
4. Fazer slices de crise conferindo os sinais na fonte: 2008 — S&P -36,55%, Treasury 10y +20,10%, T.Bills +1,40%, ouro +4,32%; 2022 — S&P -18,04%, Treasury 10y -17,83%, T.Bills +2,09%, ouro +0,55%. Concluir apenas observacionalmente: a correlação ações×títulos muda; bonds longos não equivalem a caixa; ouro não garante hedge em cada ano.
5. Aplicar as convenções e ressalvas: retorno do Treasury 10y é retorno total da estratégia da fonte, não rendimento de um título individual mantido por 98 anos; não confundir yield com retorno total; T.Bills são reinvestimento de curto prazo remunerado, não dinheiro físico sem rendimento; ouro pré-liberalização tem paridades oficiais/controles, logo a série completa não equivale a ativo livremente investível sob regras estáveis — não generalizar a excepcional década de 1970.
6. Bloquear dupla contagem de dividendos (S&P já os inclui), manter UNKNOWN para informação faltante, registrar convenções de ouro/bonds/bills, evitar inferência causal e lookahead, e não converter histórico em promessa de retorno. Retorno real só se houver CPI temporalmente alinhado; sem CPI, `real_cagr = UNKNOWN`.

## Ferramentas/permissões
Fonte primária citada no item: tabela Historical Returns de Damodaran (NYU Stern). Nenhuma operação financeira real é executada (teste T15 do item).

## Limites e riscos
- Números são retornos nominais em USD, não ajustados pela inflação, nem líquidos de custos, impostos ou tracking error; valores acumulados podem refletir arredondamentos e revisões.
- Séries agregadas anuais não permitem calcular hedge intradiário nem inferir causas de retornos.
- Pendente no item: dataset integral versionado com SHA-256 e licença comercial, retorno real com CPI sincronizado e janelas móveis, volatilidade/correlações/drawdown por classe, fixtures e integração ao Trace Lab. Sem backtest nem integração executados.
- Hipótese (não resultado): seleção contextual de classes por inflação/juros pode melhorar análise de risco; exige estudo fora da amostra.

## Critérios de aceite
Testes de aceitação propostos no item (não executados) T01–T15, incluindo: T01 CAGR usa 98 períodos, não 97; T02 US$ 100 inicial para todos; T03 wealth de 2025 reconciliado com a fonte; T04 1970–1979 = wealth_1979/wealth_1969 - 1; T05 yield não confundido com retorno total; T06 T.Bill não rotulado como caixa sem rendimento; T07 gold pré-1971 com caveat; T08 2008/2022 preservam sinais dos bonds; T09 dividendos do S&P não somados de novo; T10 CPI ausente ⇒ real_cagr UNKNOWN; T11 dados posteriores a `decision_at` excluídos; T12 tenant isolado e licenciamento validado; T13 séries com lacunas sem CAGR definitivo; T14 mesma moeda e calendário; T15 nenhuma operação real.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Resultados e critérios reproduzem o documento de origem; testes de aceitação, CI e integração seguem não executados, conforme os Limites do item.
