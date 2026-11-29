# SKILL-CC-KAI-11 — Business Quality & Capital Allocation Audit (Hagstrom, os 12 Princípios)

- **ID:** SKILL-CC-KAI-11
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS Buffett x História da Bolsa — Pesquisa 12-25 Hagstrom Qualidade Empresarial (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Auditar a qualidade empresarial e a alocação de capital de uma empresa pelos 12 princípios (tenets) de Robert G. Hagstrom em *The Warren Buffett Way* (30th Anniversary Edition, Wiley, 2024) — interpretação organizada por Hagstrom dos princípios de Buffett, não autoria de Buffett — avaliando cada princípio com evidência, contraprovas e dados faltantes, sem score agregado opaco e sem transformar qualitativos em thresholds universais.

## Quando usar (gatilho)
- Ao avaliar qualidade de negócio, gestão, finanças e valuation de uma empresa candidata no KAIROS.
- Ao investigar ROE alto, lucros contábeis sem caixa, crescimento dilutivo ou recompra cara.
- Antes de concluir que uma empresa excelente a qualquer preço é boa compra.

## Quando NÃO usar
- Para atribuir os 12 princípios a Buffett como autoria — são interpretação organizada por Hagstrom em *The Warren Buffett Way*, não autoria de Buffett.
- Para transformar os princípios em thresholds numéricos universais ou em score agregado opaco.
- Para tratar as hipóteses H1–H5 como testadas — sem backtest executado; a edição integral licenciada não foi lida nesta execução.

## Entradas
- `company_id`, `decision_at`, `statements_published_asof`, `segment_reports`, `management_disclosures`, `capital_allocation_events`, `share_count`, `valuation_scenarios`, `market_price`, `currency`, `sector`, `peer_set`, `source_version`, `license`, `tenant_scope` (contrato da skill no item).

## Saídas
`principle_assessments[12]{status, evidence, contradictions, missing_data}`, `financial_quality`, `capital_allocation_quality`, `valuation_range`, `margin_of_safety_range`, `confidence_calibration`, `counterarguments`, `trace_id`, `data_provenance`, `review_status`.

## Procedimento
1. Avaliar os 3 princípios de Business: B01 negócio simples e compreensível — relatório de fontes de receita, segmentos e drivers; campo `circle_of_competence` JUSTIFIED|UNKNOWN, nunca autodeclarar entendimento completo. B02 histórico operacional consistente — séries de receita, margem operacional, lucro e FCF com datas de divulgação e mudanças contábeis. B03 perspectivas favoráveis de longo prazo — evidências de poder de precificação, custos de troca, vantagens de escala e ameaças competitivas, cada tese com hipótese refutável.
2. Avaliar os 3 de Management: M01 alocação racional de capital — histórico de reinvestimento, M&A, recompras, dividendos, dívida e retorno incremental sobre capital. M02 franqueza com acionistas — comparar orientação da gestão com resultados divulgados, ressalvando linguagem ambígua e ausência de prova de intenção. M03 resistência ao institutional imperative — decisões comparadas com racional econômico e pares, sem atribuir motivos psicológicos sem evidência.
3. Avaliar os 4 Financial (adaptação operacional, não citação literal): F01 `ROE = lucro líquido / patrimônio líquido médio`, com ajustes para alavancagem, recompras e patrimônio próximo de zero/negativo (ROIC é métrica adicional de engenharia, não substituto literal); foco na qualidade do capital empregado, não só no crescimento do EPS. F02 owner earnings aproximado = lucro líquido + despesas não caixa relevantes − capex de manutenção − necessidade incremental de capital de giro; se a separação manutenção/crescimento for desconhecida, reportar intervalo/incerteza ou UNKNOWN, nunca número exato fictício. F03 margens bruta, operacional, líquida e de FCF por ciclo, comparadas a pares e à política contábil. F04 verificar se lucros retidos criaram valor por ação em janela suficiente; preço de mercado isolado é proxy ruidosa.
4. Avaliar os 2 de Value: V01 valor intrínseco por cenários de fluxo de caixa, crescimento, reinvestimento, taxa de desconto e valor terminal, impedindo dupla contagem. V02 `margin_of_safety = (valor_conservador − preço)/valor_conservador`, só com valor conservador > 0, preço e valuation na mesma moeda e data compatível; comprar apenas com desconto significativo ao valor estimado.
5. Aplicar os alertas/contraexemplos do item: ROE alto por alavancagem ou patrimônio pequeno não prova vantagem competitiva; lucro alto com caixa fraco exige investigação; crescimento financiado por capital dilutivo pode destruir valor por ação; recompra acima do valor intrínseco pode ser má alocação; empresa excelente a preço excessivo pode gerar retorno ruim; financeiras/seguradoras exigem métricas próprias (não aplicar capex industrial cegamente); mudanças contábeis, de setor e de ciclo podem tornar séries incomparáveis.
6. Emitir avaliação por princípio com status SUPPORTED | CONTRADICTED | MIXED | INCONCLUSIVE — sem evidência, INCONCLUSIVE — com proteções point-in-time, isolamento por tenant, licença de dados, revisões imutáveis e revisão adversarial.

## Ferramentas/permissões
Fontes consultadas no item: página editorial e sumário da Wiley da edição citada (ISBN 9781394239849), edição anterior via O'Reilly e síntese secundária (fluidself.org) apenas para conferência. Sem live trading.

## Limites e riscos
- A edição integral licenciada não foi lida nesta execução; as descrições são paráfrases conceituais apoiadas em fonte editorial, sumário e material secundário — revisar o capítulo original antes de fixar regras editoriais definitivas.
- Os 12 princípios não são thresholds numéricos universais; proxies da seção 3 são adaptação proposta, não citação literal de Hagstrom.
- Sem backtest ou integração: hipóteses H1–H5 (qualidade + preço vs. só P/L baixo; ROE sem alavancagem mais estável; disciplina de alocação e persistência; owner earnings conservador detecta lucro de baixa qualidade; valuation excessivo neutraliza qualidade) não testadas; faltam universo com delistings, dados point-in-time, custos/impostos e holdout temporal.

## Critérios de aceite
Testes de aceitação propostos no item (não executados) T01–T20, incluindo: T01 exatamente 12 princípios em categorias 3+3+4+2; T02 patrimônio médio ≤ 0 ⇒ aviso, sem nota positiva automática; T03 ROE alto por dívida ⇒ sinal de alavancagem; T04 owner earnings sem capex de manutenção estimável ⇒ intervalo/UNKNOWN; T05 capex de crescimento não deduzido como manutenção sem justificativa; T06 gestão sem histórico ⇒ INCONCLUSIVE; T07 disclosure após `decision_at` ⇒ LEAKAGE; T08 recompra cara sem bônus automático; T09 EPS maior por menos ações não implica crescimento operacional; T10 margens só contra pares comparáveis; T11 setor financeiro com modelo apropriado ou INCONCLUSIVE; T12 valuation sem moeda/denominador coerentes ⇒ rejeição; T13 empresa excelente e cara ⇒ sem recomendação automática; T14 moat sem evidência ⇒ INCONCLUSIVE; T15 tenant incorreto ⇒ DENY; T16 fonte sem licença ⇒ bloquear redistribuição; T17 determinismo com mesmo snapshot/versão; T18 dados essenciais ausentes impedem score definitivo; T19 eventos corporativos/restatements preservam replay; T20 nenhuma operação real.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Resultados e critérios reproduzem o documento de origem; testes de aceitação, CI e integração seguem não executados, conforme os Limites do item.
