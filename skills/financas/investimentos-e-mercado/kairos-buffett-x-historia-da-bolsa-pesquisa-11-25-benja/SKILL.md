# SKILL-CC-KAI-10 — Graham Fundamental Discipline (Princípios Verificáveis de Benjamin Graham)

- **ID:** SKILL-CC-KAI-10
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS Buffett x História da Bolsa — Pesquisa 11-25 Benjamin Graham (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Aplicar a disciplina fundamentalista de Benjamin Graham em *The Intelligent Investor* (edição revisada, comentários de Jason Zweig) a uma análise no KAIROS: distinguir investimento de especulação, separar investidor defensivo de empreendedor, tratar cotação como oferta do Mr. Market e calcular margem de segurança contra um valor conservador estimado por cenários — distinguindo sempre texto original de Graham, prefácio de Buffett, comentários de Zweig e adaptação de engenharia do KAIROS.

## Quando usar (gatilho)
- Ao avaliar um ativo com tese de valor e exigir análise, segurança do principal e retorno adequado.
- Ao classificar uma conclusão como investimento ou especulação.
- Ao reagir a uma queda de preço: verificar se houve mudança de fundamentos antes de falar em barganha.

## Quando NÃO usar
- Para atribuir as fórmulas F01–F07 a Graham literalmente — são interpretação de engenharia do KAIROS, não texto original.
- Para atestar leitura integral de edição licenciada — a etapa usa prévias e trechos disponíveis; a auditoria textual com referências de página continua pendente.
- Para tratar as hipóteses H1–H3 como testadas — nenhum backtest foi executado; faltam dados point-in-time, delistadas, licenças e controle de survivorship bias.

## Entradas
- `security_id`, `decision_at`, `price_snapshot`, `financial_statements_asof`, `share_count`, `intrinsic_value_scenarios`, `debt_metrics`, `quality_flags`, `data_license`, `tenant_scope` (contrato da skill no item).
- Referências de capítulos da edição revisada: 1 (Investment versus Speculation), 4 (Defensive Investor), 8 (Market Fluctuations / Mr. Market), 14–15 (seleção defensiva/empreendedora), 20 (Margin of Safety).

## Saídas
`evidence_summary`, `margin_of_safety_range`, `fundamentals_quality`, `investment_speculation_label`, `uncertainty`, `counterarguments`, `missing_inputs`, `trace_id`, `source_refs`, `status` (INCONCLUSIVE quando a informação for insuficiente; não converter incerteza em recomendação).

## Procedimento
1. Aplicar os princípios com lastro na obra: P1 investimento pressupõe análise, segurança do principal e retorno adequado — risco não desaparece por se chamar "investimento"; exigir tese, dados e riscos e marcar conclusão predominantemente especulativa. P2 defensivo prioriza evitar erros graves e trabalho excessivo; empreendedor aceita diligência aprofundada — sem tratar empreendedor como tolerância irresponsável ao risco. P3 Mr. Market: oscilação de cotação é informação de preço, não prova automática de alteração do valor do negócio. P4 margem de segurança amortece erros de estimativa, mas não elimina falência, fraude, diluição ou mudanças estruturais. P5 analisar capacidade de lucro, balanço, qualidade e preço pago; reinterpretar regras históricas quando a estrutura contábil/setorial muda.
2. Calcular (adaptação operacional KAIROS, não texto literal de Graham) `margin_of_safety = (intrinsic_value_estimate - market_price) / intrinsic_value_estimate`, só com valor estimado > 0, usando intervalos pessimista/base/otimista — nunca um valor único como verdade. Exemplo do item: preço 70, valor 100 ⇒ margem de 30%, o que não comprova subavaliação.
3. Separar `price_change` de `fundamentals_change`: sem fundamentos atualizados, reportar "sem nova evidência fundamental", não "valor intrínseco inalterado".
4. Aplicar o `quality_gate`: lucros normalizados, fluxo de caixa, alavancagem, vencimentos, cobertura de juros, diluição, consistência das demonstrações e governança; sem dados suficientes, UNKNOWN. Normalizar lucro para itens extraordinários com rastreabilidade, sem inventar ajustes.
5. Caracterizar o perfil: defensivo (diversificação, liquidez, perdas máximas toleráveis, necessidade de monitoramento — sem percentuais universais sem contexto) ou empreendedor (checklist de diligência, comparação setorial, hipóteses refutáveis, revisão adversarial — elevar rigor, não risco por padrão).
6. Rotular a conclusão `investment_speculation_label`: EVIDENCE_BASED, SPECULATIVE, MIXED ou INCONCLUSIVE, sempre com justificativa e dados, incluindo contra-argumentos, incerteza e cenário de falha.
7. Registrar o `decision_snapshot` point-in-time: dados disponíveis em `decision_at`, data de publicação, versão do valuation, moeda, ações diluídas, premissas e origem — revisões posteriores não entram no replay.
8. Respeitar as regras de validação: sem margem positiva se valor ≤ 0 ou desconhecido; queda de preço não é desconto sem valuation; P/L baixo não prova qualidade nem barganha; valuation e fundamentos point-in-time.

## Ferramentas/permissões
Fontes consultadas no item: prévias editoriais de *The Intelligent Investor* Rev. Ed. (Google Books, Everand) e notas secundárias (grahammann.net) que não substituem o original. Implementação prevista como módulo de análise isolado do motor de execução, com revisão adversarial e snapshots imutáveis. Sem ordem real — paper/tracked apenas.

## Limites e riscos
- A etapa usa prévias e trechos disponíveis; não atesta leitura integral de edição física/digital licenciada. Auditoria textual com edição licenciada e referências de página continua pendente.
- Fórmulas F01–F07 são interpretação de engenharia do KAIROS, não texto literal de Graham.
- Nenhum backtest executado: hipóteses H1 (desconto + qualidade vs. só múltiplo baixo, após custos), H2 (quality gate + margem reduz drawdown) e H3 (rótulo de especulação melhora calibração — medir em UX, não inferir retorno) seguem não testadas; faltam dados point-in-time, delistadas, licenças, treino/holdout temporal pré-registrado e controle de survivorship bias.

## Critérios de aceite
Testes de aceitação propostos no item (não executados) T01–T18, incluindo: T01 preço 70/valor 100 ⇒ margem 30%; T02 preço 120/valor 100 ⇒ -20%; T03 valor zero/negativo ⇒ erro tipado/INCONCLUSIVE; T04 valor ausente ⇒ UNKNOWN; T05 queda de 40% sem novos fundamentos ⇒ não concluir barganha; T06 dados publicados após `decision_at` ⇒ LEAKAGE; T07 moedas distintas ⇒ rejeitar sem conversão válida; T08 FCF negativo persistente ⇒ qualidade requer revisão; T09 histórico contábil insuficiente ⇒ cobertura insuficiente; T10 reprodutibilidade com mesmo snapshot; T11 tenant alheio ⇒ DENY; T12 fonte sem licença comercial ⇒ bloquear redistribuição; T13 restatement não altera replay antigo; T14 comentário de Zweig não atribuído a Graham; T15 sem preço ⇒ sem margem; T16 cenários contraditórios ⇒ validar ordenação; T17 evidência insuficiente ⇒ não classificar como INVESTMENT; T18 nenhuma ordem real.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Resultados e critérios reproduzem o documento de origem; testes de aceitação, CI e integração seguem não executados, conforme os Limites do item.
