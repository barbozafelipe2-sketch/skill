# SKILL-CC-KAI-02 — Auditoria de inflação, dividendos e juros: retorno nominal vs. real (KAIROS, Etapa 03/25)

- **ID:** SKILL-CC-KAI-02
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS Buffett x História da Bolsa — Pesquisa 03-25 (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Auditar retornos históricos separando retorno nominal, retorno real, dividendos e juros, de modo que o Kairos guarde cada conceito com sua metodologia e proveniência e nunca some dividendos duas vezes, confunda bills com bonds de 10 anos ou apresente um retorno real sem medida de inflação identificada.

## Quando usar (gatilho)
- Ao converter (ou avaliar a conversão de) retornos nominais em retornos reais.
- Ao montar ou validar um dataset de retornos que inclua inflação, T.Bills e Treasury 10-year.
- Ao revisar cálculos que somam dividend yield a uma série que já inclui dividendos, ou que usam yield inicial de bond como retorno realizado.

## Quando NÃO usar
- Para somar dividendos duas vezes ou confundir bills com bonds de 10 anos.
- Para apresentar retorno real sem medida de inflação identificada — exemplos com CPI de média anual não são retornos reais perfeitamente sincronizados com retornos de ano-calendário.
- Como backtest — pesquisa documental com cálculo ilustrativo.
- Para comparar sem moeda, duração, período e custos consistentes.

## Entradas
- Série de retornos de Damodaran (NYU Stern), 1928–2025, com a confirmação de que "S&P 500 (includes dividends)" é retorno total nominal.
- CPI-U (BLS): médias anuais e variações anuais, com a convenção de medida identificada (média anual ou dezembro/dezembro).
- Metodologia de Damodaran (Equity Risk Premiums, appendix): dividendos incluídos no retorno das ações; retorno do Treasury 10-year inclui variação de preço e cupom.
- Resultados da etapa 02/25 (base histórica e extremos) como pesquisa anterior interna.

## Saídas
- Fórmulas de retorno real, excesso contra bills e retorno total, com as convenções explicitadas.
- Dois exemplos ilustrativos calculados (2022 e 2025) rotulados como aproximados/não sincronizados.
- Contrato de dados reutilizável com regras de bloqueio e rejeição.
- Lista de testes propostos T01–T10 (não executados).

## Procedimento
1. Partir do princípio de que retorno nominal não equivale a retorno real; guardar separadamente retorno nominal, retorno real, metodologia do índice de inflação e proveniência.
2. Confirmar na fonte se os dividendos já estão incluídos; se estiverem, bloquear qualquer soma adicional de dividend yield (erro de dupla contagem).
3. Calcular o retorno real pela fórmula: retorno real = (1 + retorno nominal) / (1 + inflação correspondente) − 1, usando datas equivalentes.
4. Calcular o excesso nominal contra bills como diferença simples: retorno nominal da estratégia − retorno de T.Bills no mesmo intervalo (não é prêmio causal comprovado).
5. Tratar retorno total como valorização de preço + proventos, respeitando reinvestimento, corporate actions e a convenção do dataset.
6. Distinguir os instrumentos de juros: T.Bills aproximam a referência de caixa de curto prazo (convenção de taxa média do período na fonte); Treasury 10-year tem risco de preço e seu retorno total inclui preço + cupom — nunca usar o yield inicial como retorno total realizado, nem equiparar bond de 10 anos a caixa livre de risco para horizonte de 1 ano. Registrar que em 2022 o Treasury 10-year teve retorno total negativo na série de Damodaran.
7. Ao usar os exemplos ilustrativos, manter a ressalva de sincronização: 2022 — S&P 500 −18,04%, CPI-U média anual +8,0%, real aproximado (0,8196/1,08)−1 = −24,11%; 2025 — S&P 500 +17,78%, CPI-U média anual 321,943 (2025) vs. 313,689 (2024), ≈ +2,63%, real aproximado (1,1778/1,0263)−1 = +14,76%. O retorno do S&P é de ano-calendário (fim de ano) e a inflação por média anual compara médias de 12 meses, logo os exemplos não são retornos reais perfeitamente sincronizados; para cálculo formal entre fechamentos de dezembro, usar CPI dezembro/dezembro e registrar a convenção. Registrar também a ressalva do CPI de 2025: ausência de coleta de outubro de 2025.
8. Aplicar o contrato de dados reutilizável: `year; asset; nominal_total_return; dividends_included:boolean; inflation_index; inflation_measure:annual_average_yoy|december_yoy; inflation_value; real_return; bill_return; bond_total_return; source_uri; source_asof; revision; currency; caveats; validation_status`. Bloquear soma dupla de dividendos; rejeitar retorno real sem medida de inflação identificada; manter `null` quando indisponível.
9. Manter como pendências declaradas: baixar a série anual completa e calcular o retorno real com CPI dezembro/dezembro alinhado; validar metodologia e séries de dividendos, bonds e bills por década; produzir testes automatizados contra dupla contagem, indexação temporal e revisões; medir CAGR real e drawdowns (nenhuma simulação realizada nesta etapa).

## Ferramentas/permissões
Nenhuma ferramenta específica — conhecimento procedimental. Fontes citadas: páginas públicas de Damodaran/NYU Stern e do BLS (CPI-U).

## Limites e riscos
- Pesquisa documental com cálculo ilustrativo; não é backtest.
- Exemplos com CPI de média anual não são retornos reais perfeitamente sincronizados com retornos de ano-calendário.
- Não testado no documento: importação integral, código Kairos, fixtures, CI, testes de regressão, estratégia de investimento, performance e integração ao Trace Lab.
- Hipótese registrada (não evidência): medidas de retorno real e de excesso temporalmente alinhadas ajudam a detectar conclusões enganosas no Kairos; requer validação independente.
- Comparações exigem moeda, duração, período e custos consistentes.

## Critérios de aceite
Aplicar os testes propostos no documento (declarados não executados):
- T01 retorno 10% e inflação 10% ⇒ real 0%. T02 retorno −20% e inflação +10% ⇒ real ≈ −27,27%.
- T03 `dividends_included=true` com tentativa de somar dividend yield ⇒ REJECT. T04 inflação sem convenção (média anual/dezembro) ⇒ INCONCLUSIVE. T05 yield inicial de bond usado como retorno total anual ⇒ REJECT.
- T06 dados de inflação publicados após `decision_at` em replay causal ⇒ EXCLUDE. T07 CPI ausente ⇒ `real_return=null`, não zero.
- T08 arredondamento de CPI documentado e tolerância numérica registrada. T09 índices de preço sem dividendos não rotulados como total return. T10 dados de 2025 carregam a nota de limitação de coleta do CPI.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Resultados e critérios reproduzem o documento de origem; testes de aceitação, CI e integração seguem não executados, conforme os Limites do item.
