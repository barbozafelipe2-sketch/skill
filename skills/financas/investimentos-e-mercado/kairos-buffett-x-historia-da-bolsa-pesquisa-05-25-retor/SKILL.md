# SKILL-CC-KAI-04 — Auditoria de retornos reais e compostos (Real Return & Compounding Audit) (KAIROS, Etapa 05/25)

- **ID:** SKILL-CC-KAI-04
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS Buffett x História da Bolsa — Pesquisa 05-25 Retornos Reais e Compostos (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Auditar retornos reais e compostos distinguindo retorno nominal total, inflação, retorno real, composição geométrica e média aritmética: reproduzir a composição nominal e as janelas móveis da série 1928–2025 e só emitir retorno real quando houver série de CPI temporalmente alinhada e reconciliada — caso contrário, retornar nulo/DATA_INCOMPLETE em vez de um número inventado.

## Quando usar (gatilho)
- Ao calcular CAGR nominal ou real, riqueza acumulada ou janelas móveis (1, 5, 10, 20, 30 anos) de uma série de retornos.
- Ao responder se existe um CAGR real histórico validado de 1928–2025 (nesta pesquisa: não — a série completa de inflação alinhada não foi obtida).
- Ao desenhar ou revisar a skill "Real Return & Compounding Audit" proposta no documento (entradas, saídas, regras e testes T01–T25).

## Quando NÃO usar
- Para emitir CAGR real histórico de 1928–2025 — a série completa de inflação alinhada NÃO foi obtida; sem CPI temporalmente alinhado e reconciliado, o correto é retornar nulo/DATA_INCOMPLETE, não um número inventado.
- Para declarar validado o que não foi executado (suíte de testes, CI, backtest de estratégia, deploy) — etapa DOCUMENTADA não significa validação científica.
- Para aplicar custos, impostos ou inflação à composição nominal reproduzida — ela não os inclui.

## Entradas
- Conforme a skill proposta no documento: `asset_id, currency, start_date, end_date, return_type, dividends_included, annual_total_returns, CPI_series, CPI_measure, CPI_base_date, inflation_revision, source_manifest, fees, taxes_policy`.
- Base operacional usada: vetor de 98 retornos anuais do S&P 500 1928–2025 da pesquisa 04/25, fórmulas e exemplos da pesquisa 03/25, e fontes subjacentes Damodaran (NYU Stern) e BLS CPI-U identificadas nesses documentos (não houve nova obtenção independente dos datasets originais nesta execução).
- Para o cálculo real completo (ainda não obtido): CPI-U All Items U.S. City Average, índice mensal não dessazonalizado (ex.: série BLS CUUR0000SA0 / FRED CPIAUCNS), dezembro de cada ano, incluindo CPI de dezembro de 1927 como base para 1928–2025.

## Saídas
- Wealth index e CAGR nominais reproduzidos (US$100 → US$1.157.590,84; CAGR ≈ 10,018279%).
- Janelas móveis nominais de 1, 5, 10, 20 e 30 anos com contagens, mínimos e máximos datados.
- Retornos reais apenas como exemplos ilustrativos rotulados (2022 e 2025) ou `null` quando faltar CPI alinhado.
- Lista de dados de inflação faltantes, warnings, evidence_status e gates A–E pendentes.

## Procedimento
1. Fixar as definições: retorno total nominal inclui dividendos reinvestidos (nunca somar dividend yield novamente); retorno real por período r_real,t = (1 + r_nominal,t)/(1 + inflação_t) − 1; wealth nominal W_T = W_0 × produto de (1 + r_nominal,t); wealth real = wealth nominal × (CPI_base/CPI_final), com índices e datas alinhados; CAGR nominal = (W_T/W_0)^(1/N) − 1; CAGR real = (W_T_real/W_0)^(1/N) − 1, ou equivalente (1 + CAGR nominal)/(1 + CAGR inflação) − 1 quando ambos usam o mesmo horizonte e a mesma convenção. Média aritmética não é CAGR, e inflação média aritmética não deve ser simplesmente subtraída do CAGR nominal para apresentar um CAGR real exato.
2. Reproduzir a composição nominal via soma de logaritmos — CAGR = exp(sum(log(1+r))/N) − 1 — para reduzir erro numérico. Referência do documento: N=98, CAGR nominal = 10,0182791802% a.a.; US$100 iniciais → US$1.157.590,84 com os retornos arredondados (divergências marginais, ex.: US$8,11 frente a valores de pesquisas anteriores, vêm do arredondamento; reconciliar com o XLS original antes de uso comercial). Sem custos, impostos, inflação ou restrições de execução.
3. Calcular as janelas móveis nominais: para cada janela k, CAGR_k(i) = exp(sum_{t=i}^{i+k−1} log(1+r_t)/k) − 1. Referências: 1 ano — 98 observações, mín. −43,84% (1931), máx. +52,56% (1954); 5 anos — 94 obs., mín. −12,7146% a.a. (início 1928, fim 1932), máx. +28,2956% a.a. (início 1995, fim 1999); 10 anos — 89 obs., mín. −1,6704% a.a. (início 1929), máx. +20,1090% a.a. (início 1949); 20 anos — 79 obs., mín. +2,3700% a.a. (início 1929), máx. +17,6963% a.a. (início 1980, fim 1999); 30 anos — 69 obs., mín. +7,9710% a.a. (início 1929), máx. +13,6311% a.a. (início 1970, fim 1999). Registrar que janelas sobrepostas não são amostras independentes e que máximos/mínimos ex post não são retornos previsíveis nem demonstram proteção contra inflação.
4. Tratar os exemplos reais da etapa 03 como ilustrativos, não como série histórica: 2022 nominal −18,04% com CPI-U média anual +8,0% ⇒ real aproximado −24,1111%; 2025 nominal +17,78% com inflação por média anual de 2,6319% ⇒ real aproximado +14,7603%. Não misturar CPI médio anual com CPI dezembro/dezembro sem rotular; para retornos reais de calendário, preferir CPI-U de dezembro do ano anterior e do ano corrente e explicitar a defasagem.
5. Verificar a completude da inflação antes de qualquer número real: sem o vetor CPI-U dezembro/dezembro 1927–2025 reconciliado (com disponibilidade histórica, base, revisões, lacunas, fontes, timestamps, licença e alinhamento documentados), NÃO calcular CAGR real histórico completo nem ranking de janelas reais; quando o CPI não estiver disponível, retornar DATA_INCOMPLETE e não imputar inflação sem metodologia aprovada.
6. Comparar com juros e ativos preservando as convenções: T-Bills são referência de retorno de curto prazo (não dinheiro físico, não inflação); Treasury 10 anos exige retorno total com preço + cupom (yield não é retorno realizado); comparações com ouro e ações preservam moeda, período, reinvestimento, impostos e custos; excesso sobre T-Bills só com períodos e convenções idênticas, sem inferir causalidade.
7. Registrar o risco de composição: perda de 40% exige ganho de 66,6667% para recuperar; +50% seguido de −50% resulta em riqueza 0,75 (perda composta de 25% apesar da média aritmética 0%). O efeito de volatilidade não prova que uma regra específica superará o benchmark.
8. Emitir a saída no formato da skill proposta: `nominal_wealth_index, nominal_CAGR, real_wealth_index|null, real_CAGR|null, rolling_nominal_windows, rolling_real_windows|null, missing_periods, warnings, evidence_status, trace_id`, validando N, datas, r > −100%, inflação > −100%, unidade, moeda, dividendos, CPI temporalmente alinhado, corporate actions, revisões e licenças. Não emitir retorno real quando faltarem CPI ou alinhamento.
9. Respeitar os gates seguintes sem fechá-los por documentação: A) reconciliar o S&P original com XLS, hash e licença; B) obter CPI dezembro/dezembro completo, verificar alinhamento e calcular retornos e janelas reais; C) completar dados empresariais point-in-time e delistings; D) executar walk-forward, custos e holdout final; E) implementar a skill e os testes, auditar runtime e preparar staging.

## Ferramentas/permissões
Nenhuma ferramenta específica — conhecimento procedimental. Fontes citadas: Damodaran/NYU Stern, BLS CPI-U e, como requisito futuro, série BLS CUUR0000SA0 / FRED CPIAUCNS. Nenhum gate é fechado por mera documentação.

## Limites e riscos
- Status do documento: cálculo nominal reproduzido e metodologia real documentada; a série completa de inflação alinhada NÃO foi obtida, portanto NÃO há CAGR real histórico de 1928–2025 validado.
- Não foram aplicados custos, impostos, inflação ou restrições de execução na composição nominal.
- Os exemplos reais usam CPI de média anual, que não corresponde exatamente ao poder de compra entre fechamentos de dezembro.
- Não executado no documento: suíte de testes, CI, integração ao Kairos, backtest de estratégia e deploy. A etapa está DOCUMENTADA — isso não significa validação científica ou implementação completa.
- Nenhum dado real ou backtest não executado pode ser declarado validado.

## Critérios de aceite
Aplicar os testes de aceitação propostos no documento (declarados não executados como suíte):
- T01 98 anos 1928–2025; T02 100 × produto dos retornos arredondados ≈ 1.157.590,84; T03 CAGR nominal ≈ 10,018279%; T04–T07 janelas de 5/10/20/30 anos com 94/89/79/69 observações; T08 pior janela de 5 anos começa em 1928; T09 pior de 10 anos começa em 1929; T10 melhor de 20 anos começa em 1980.
- T11 dividendos incluídos não somados novamente; T12 CPI médio anual e CPI dezembro/dezembro tratados separadamente; T13 CPI de dezembro de 1927 ausente ⇒ não calcular real 1928–2025; T14 inflação ausente ⇒ real_CAGR = null; T15 exemplo 2022 ≈ −24,1111%; T16 exemplo 2025 ≈ +14,7603%.
- T17 −40% exige +66,6667% de recuperação; T18 +50% e −50% ⇒ −25% composto; T19 retorno ≤ −100% ⇒ erro/controle de extinção do patrimônio; T20 taxas e impostos não assumidos zero em análise líquida; T21 comparar nominal com nominal e real com real; T22 janelas sobrepostas não são independentes; T23 yield 10y não é total return 10y; T24 reconciliação com o XLS original exigida antes de produção; T25 nenhum dado real ou backtest não executado declarado validado.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Resultados e critérios reproduzem o documento de origem; testes de aceitação, CI e integração seguem não executados, conforme os Limites do item.
