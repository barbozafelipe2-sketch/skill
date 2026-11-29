# SKILL-CC-KAI-14 — Auditoria de Value Traps e Falhas de Tese (Value Trap & Thesis Failure Audit)

- **ID:** SKILL-CC-KAI-14
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS Buffett x História da Bolsa — Pesquisa 15-25 Falhas e Armadilhas de Valor (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Mapear e auditar as circunstâncias em que princípios de valuation, qualidade e concentração produzem perdas ou conclusões falsas — value traps, margem de segurança ilusória, erosão de moat, alavancagem, entre outros — separando falha econômica do negócio, erro de estimação, risco de financiamento, risco de execução, viés de pesquisa, risco de regime e erro de atribuição causal, sem afirmar que um princípio "falhou" sem causa identificada.

## Quando usar (gatilho)
- Ao avaliar uma ação barata por múltiplo/preço que pode ser uma armadilha de valor.
- Ao revisar uma tese de investimento diante de queda de preço, aumento de dívida ou deterioração competitiva.
- Ao desenhar alertas e controles contra falsas margens de segurança em pesquisa ou backtest.

## Quando NÃO usar
- Para afirmar que um princípio "falhou" sem causa identificada entre os sete tipos — queda de preço isolada não invalida tese nem prova value trap.
- Para usar exemplos históricos como prova causal de qual princípio falhou — atribuição exige documentos contemporâneos, exposição de carteira e desenho independente.
- Como backtest ou inferência causal — é auditoria conceitual e especificação; hipóteses H1–H6 não testadas.
- Para tratar NOT_EVIDENCED como risco zero.

## Entradas
- Contrato da skill proposta no documento: `security_id`, `thesis_id`, `decision_at`, `price_history`, `fundamentals_published_asof`, `debt_maturity_schedule`, `sector_cycle`, `valuation_scenarios`, `competitive_evidence`, `management_actions`, `position_size`, `portfolio_exposure`, `source_license`, `tenant_scope`.
- Base documental: Pesquisas 11/25 (Graham/margem de segurança), 12/25 (Hagstrom/qualidade) e 14/25 (Berkshire vs S&P 500).

## Saídas
`failure_modes[15]{status, evidence, counterevidence, severity, uncertainty}`, `thesis_invalidation_triggers`, `valuation_sensitivity`, `liquidity_risk`, `concentration_risk`, `missing_data`, `data_provenance`, `adversarial_review`, `overall_status`.

## Procedimento
1. Reabrir a base documental (pesquisas 11, 12 e 14) e registrar que a taxonomia é hipótese operacional de engenharia, não atribuição literal a Graham, Buffett ou Hagstrom.
2. Classificar a tese nos sete tipos de causa: (a) falha econômica do negócio; (b) erro de estimação; (c) risco de financiamento; (d) risco de execução; (e) viés de pesquisa; (f) risco de regime; (g) erro de atribuição causal.
3. Testar os 15 modos de falha F01–F15: F01 value trap; F02 false margin of safety; F03 moat erosion; F04 leverage/refinancing; F05 concentration; F06 quality at any price; F07 survivorship/lookahead; F08 accounting mirage; F09 capital allocation failure; F10 cyclical peak earnings; F11 liquidity/execution; F12 regime shift; F13 governance/incentives; F14 model overfitting; F15 benchmark mismatch — cada um com status EVIDENCED | POSSIBLE | NOT_EVIDENCED | INCONCLUSIVE (NOT_EVIDENCED não significa risco zero).
4. Recalcular a margem com valor revisado, não com cotação passada: MOS = (V_revisado − P) / V_revisado. Exemplo do documento: preço 100→60 (-40%), valor intrínseco revisado 45 => MOS = (45−60)/45 = -33,3333% — desconto contra cotação passada não implica desconto contra valor revisado.
5. Aplicar as regras de evidência R01–R12: queda de preço não gera selo de barganha sem valuation atualizado (R01); versionar e testar por sensibilidade premissas de crescimento, margem, reinvestimento e desconto (R02); aumento de dívida/queda de liquidez exigem revisão de sobrevivência (R03); ROE alto com patrimônio reduzido/alavancagem sem bônus automático (R04); P/L cíclico comparado a lucros normalizados (R05); moat com indicadores falsificáveis (R06); registrar antes do resultado os eventos que invalidariam a tese (R07); não inferir fraude/intenção/causalidade sem evidência (R08); falta de dados => INCONCLUSIVE (R09); replay só com dados conhecidos em `decision_at` (R10); respeitar moeda, calendário, dividendos, custos e benchmark (R11); nenhuma classificação isolada autoriza ordem real (R12).
6. Não usar exemplos históricos (ex.: underperformance da Berkshire em 1999, 2009, 2020; perdas de -48,7% em 1974 e -31,8% em 2008) como prova causal de qual princípio falhou — atribuição exige documentos contemporâneos, exposição de carteira e desenho independente.
7. Emitir o estado da tese: INTACT | REVIEW_REQUIRED | INVALIDATED | INCONCLUSIVE — INVALIDATED requer gatilho explícito e evidência contemporânea, não queda de preço isolada.

## Ferramentas/permissões
Nenhuma ferramenta específica — conhecimento procedimental. Proteções do documento: snapshots imutáveis, segregação por tenant, controle de licenças, controle de lookahead e sem execução real de ordens.

## Limites e riscos
- Auditoria conceitual e especificação: sem backtest, inferência causal ou integração no documento.
- Hipóteses H1–H6 (filtros de dívida/liquidez, valuation point-in-time, deterioração competitiva, diversificação, qualidade+preço, controles de delisting) não foram testadas; exigem pré-registro, universo investível, custos e holdout.
- Pendentes no documento: dataset histórico point-in-time com delistings, casos documentados com fontes primárias, estudos de caso e implementação no Trace Lab.

## Critérios de aceite
Testes propostos T01–T25 do documento, incluindo: T01 preço 100→60 com valor revisado 45 => margem -33,3333%; T02 preço cai e fundamentos ausentes => INCONCLUSIVE, não bargain; T03 valuation zero/negativo => margem indefinida e erro tipado; T05 vencimento de dívida sem liquidez => alerta de refinancing; T06 ROE por alavancagem => alerta; T07 lucros cíclicos no pico => normalização exigida; T11 delistada permanece no universo histórico; T12 relatório após `decision_at` => LEAKAGE; T17 hipótese escolhida após holdout => EXPLORATORY; T22 NOT_EVIDENCED não exibido como risco zero; T23 queda isolada não invalida tese automaticamente; T25 skill não executa ordens reais.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
