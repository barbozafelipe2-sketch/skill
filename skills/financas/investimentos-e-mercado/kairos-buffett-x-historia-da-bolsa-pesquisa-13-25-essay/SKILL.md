# SKILL-CC-KAI-12 — Owner-Oriented Capital Allocation Audit (Essays de Buffett: Governança e Alocação de Capital)

- **ID:** SKILL-CC-KAI-12
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS Buffett x História da Bolsa — Pesquisa 13-25 Essays e Governança (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Auditar governança e alocação de capital com mentalidade de sócio-proprietário, a partir de *The Essays of Warren Buffett: Lessons for Corporate America* — ensaios de Warren E. Buffett extraídos de cartas aos acionistas, selecionados e organizados por Lawrence A. Cunningham (organizador/editor, não autor das cartas) — ancorando os princípios na carta da Berkshire Hathaway de 1983 e no *Owner's Manual* de 1996, e medindo criação de valor por ação, não tamanho absoluto da empresa.

## Quando usar (gatilho)
- Ao avaliar aquisições, recompras, dividendos e reinvestimento de uma empresa.
- Ao auditar consistência entre discurso da gestão (cartas, guidance) e resultados/entregas.
- Ao reconciliar lucro contábil com economia do negócio (caixa, manutenção, não recorrentes).

## Quando NÃO usar
- Para atribuir as regras A01–A10 a Buffett como regras textuais — são adaptação proposta para o KAIROS.
- Para atribuir paráfrase a página específica sem conferência textual — edições têm organizações e paginações diferentes e devem ser versionadas.
- Para tratar Cunningham como autor das cartas — ele é organizador/editor dos ensaios; e as hipóteses H1–H5 seguem não executadas (sem backtest).

## Entradas
- `company_id`, `decision_at`, `filings_published_asof`, `management_letters`, `capital_actions`, `shares_diluted`, `acquisition_terms`, `buyback_prices`, `dividend_history`, `cash_flow`, `valuation_scenarios`, `currency`, `sector`, `source_license`, `tenant_scope` (contrato da skill no item).

## Saídas
`ownership_alignment`, `per_share_value_bridge`, `capital_allocation_assessment`, `disclosure_consistency`, `accounting_quality`, `counterarguments`, `missing_inputs`, `uncertainty`, status SUPPORTED | MIXED | CONTRADICTED | INCONCLUSIVE, `evidence_refs`, `trace_id`, `provenance_hash`.

## Procedimento
1. Partir dos princípios ancorados nas fontes primárias (sínteses conceituais, não citações literais): P01 atitude de parceria — acionistas são sócios-proprietários e a administração gere o capital deles; P02 objetivo de longo prazo é progresso do valor intrínseco por ação, não tamanho absoluto; P03 alocação prefere negócios com geração de caixa e retornos acima da média, escolhendo entre controladas e participações conforme preços e disponibilidade; P04 lucro consolidado reportado pode não revelar a economia dos negócios — analisar componentes e qualidade de earnings; P05 consequências contábeis não ditam decisões operacionais/de alocação; P06 comunicação útil para avaliar negócio, estratégia e limites, não marketing de curto prazo; P07 ação é participação em negócio, não papel para giro incessante; P08 turnover impõe fricção e pode reduzir retorno líquido; P09 incentivos e participação econômica da gestão devem ser analisados — participação alta isolada não garante boa governança; P10 em aquisições, avaliar preço, moeda de pagamento e efeitos por ação — expansão não equivale a criação de valor.
2. Construir a `per_share_value_bridge` (adaptação KAIROS A01): comparar valor econômico por ação em dois snapshots documentando premissas, ações diluídas, aquisições, dividendos e recompras; valor intrínseco estimado é faixa, não dado observado.
3. Manter o `capital_allocation_ledger` (A02): para cada decisão, registrar montante, alternativa plausível, preço, data, fonte e retorno posterior; não julgar decisões ex ante com dados ex post.
4. Auditar `disclosure_consistency` (A03) comparando promessas, guidance, relatórios e resultados, separando erro de previsão de falsidade intencional; e `communication_audit` (A09) concluindo com evidências, contraprovas e incertezas, sem inventar motivos da gestão.
5. Aplicar disciplina de aquisições (A04: preço, goodwill, sinergias divulgadas, capital comprometido, emissão de ações, retorno incremental) e de recompras (A05: recompra não ganha nota positiva automática; comparar preço pago com faixa conservadora de valor e custo de oportunidade; sem valuation confiável, INCONCLUSIVE).
6. Reconciliar contabilidade e economia (A06): lucro contábil × fluxo de caixa × investimento de manutenção × itens não recorrentes; manutenção desconhecida ⇒ UNKNOWN; não contar lucro de controlada duas vezes.
7. Avaliar alinhamento do proprietário (A07: remuneração, incentivos, diluição, estrutura de voto e conflitos) e risco de governança (A10: concentração de controle e partes relacionadas exigem revisão, não condenação automática); simular `friction_cost` (A08: turnover, spreads, comissões, tributos) quando houver dados, nunca presumindo custo zero.
8. Confrontar a matriz de evidência/contraprovas do item: valor por ação cresce ou só o total (diluição/ineficiência)? Aquisição gera ROIC acima do custo de capital em janela suficiente? Lucro cresce sem conversão em caixa (accruals, capex, working capital)? Reinvestimento elevado com retorno incremental baixo versus alternativas? Não inferir causalidade de correlação simples nem do sucesso histórico da Berkshire. Nunca declarar "Buffett aprovaria" ou "Graham compraria" como resultado factual.

## Ferramentas/permissões
Fontes citadas no item: cartas oficiais da Berkshire Hathaway (carta de 1983, *Owner's Manual* 1996 e índice oficial de cartas), catálogo bibliográfico da Sacred Heart University (edição revisada de 2001) e sumário secundário de edição posterior (BooksWagon). Arquitetura: análise isolada da execução de ordens, snapshots imutáveis, point-in-time, acesso por tenant, revisão adversarial. A skill não envia ordens financeiras reais.

## Limites e riscos
- A obra integral de Cunningham não foi consultada em edição licenciada nesta execução; a análise temática ancora-se em sumários e, principalmente, nas duas fontes primárias de Buffett. Não atribuir paráfrase a página específica sem conferência textual; edições têm organizações/paginações diferentes e devem ser versionadas.
- Regras A01–A10 são adaptação proposta para o KAIROS, não regras textuais de Buffett.
- Sem backtest ou integração: hipóteses H1–H5 (valor por ação com disciplina de capital; recompras com desconto vs. indiscriminadas; disclosure consistente e menos surpresas; aquisições com emissão excessiva destroem valor por ação; turnover alto reduz retorno líquido) não executadas; faltam dados point-in-time, delistings, dataset histórico de governança/aquisições/recompras, custos e holdout.

## Critérios de aceite
Testes de aceitação propostos no item (não executados) T01–T20, incluindo: T01 total sobe mas ações diluídas sobem mais ⇒ valor por ação cai; T02 aquisição sem preço ⇒ INCONCLUSIVE; T03 recompra sem valuation confiável ⇒ sem classificação automática de boa; T04 carta publicada após `decision_at` ⇒ LEAKAGE; T05 moedas distintas ⇒ rejeitar sem conversão; T06 lucro positivo e FCF negativo ⇒ divergência sinalizada; T07 lucro de controlada sem dupla contagem; T08 custo de transação positivo reduz retorno líquido vs. bruto; T09 remuneração elevada não implica fraude/má-fé automaticamente; T10 controlador não implica alinhamento perfeito; T11 tenant incorreto ⇒ DENY; T12 licenciamento insuficiente bloqueia redistribuição; T13 determinismo com mesmo snapshot/versão; T14 restatement não altera replay original; T15 dado essencial ausente ⇒ INCONCLUSIVE; T16 aquisição considera diluição; T17 comunicação sem evidência de resultado ⇒ sem selo definitivo; T18 atribuição separada de fontes editoriais e cartas primárias; T19 valuation incerto ⇒ faixa e contraprovas; T20 nenhuma ordem real.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Resultados e critérios reproduzem o documento de origem; testes de aceitação, CI e integração seguem não executados, conforme os Limites do item.
