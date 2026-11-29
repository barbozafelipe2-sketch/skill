# SKILL-CC-KAI-09 — Temporal Pattern Stability Audit (Estabilidade Temporal de Padrões Estatísticos)

- **ID:** SKILL-CC-KAI-09
- **Fonte:** Conhecimento Compartilhado (Drive) — `15_FINANCAS — KAIROS Buffett x História da Bolsa — Pesquisa 10-25 Estabilidade Temporal (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Auditar se padrões estatísticos em retornos históricos são estáveis no tempo antes de virarem regras preditivas, calculando estatísticas descritivas por janelas temporais, frequências condicionais de transição e autocorrelação de primeira ordem — como no item, sobre os 98 retornos anuais do S&P 500 (com dividendos, NYU Stern/Damodaran) de 1928–2025, divididos em duas metades iguais.

## Quando usar (gatilho)
- Ao avaliar uma alegação de padrão/preditibilidade baseada em retorno passado.
- Ao comparar comportamento entre regimes ou metades de uma série longa.
- Antes de promover qualquer padrão descoberto retrospectivamente a regra de estratégia no KAIROS.

## Quando NÃO usar
- Para transformar padrão estatístico em regra preditiva sem auditar a estabilidade temporal — dividir o período retrospectivamente não constitui holdout genuíno pré-registrado.
- Para inferência causal ou backtest de estratégia a partir desta análise exploratória.
- Como certificação dos dados — a transcrição dos 98 retornos ainda não foi reconciliada automaticamente com o arquivo oficial original.

## Entradas
- `series_id`, `observation_frequency`, `returns[]`, `timestamps[]`, `training_window`, `validation_window`, `holdout_window`, `decision_at`, `data_asof`, `source_uri`, `source_version`, `license`, `tenant_scope`, `hypothesis_id` (contrato da skill no item).
- No item: vetor de 98 retornos anuais transcrito na Pesquisa 04/25, reaberto e recalculado; fonte original Damodaran, NYU Stern, 1928–2025.

## Saídas
`descriptive_stats`, `effect_size`, `uncertainty_interval`, `multiple_testing_adjustment`, `stability_by_window`, `leakage_flags`, status (EXPLORATORY | VALIDATED | UNSTABLE | INCONCLUSIVE), `evidence_refs`, `reproducibility_hash`.

## Procedimento
1. Registrar a hipótese antes de testar e fixar a divisão temporal (no item: 1928–1976, n=49, versus 1977–2025, n=49).
2. Para a série total e para cada metade, calcular: média aritmética, `CAGR = product(1+r)^(1/n)-1`, desvio-padrão amostral e frequência de retornos positivos.
3. Calcular transições condicionais P(ano seguinte positivo | ano atual positivo) e P(ano seguinte positivo | ano atual negativo), contando apenas pares dentro de cada metade — a transição de fronteira 1976→1977 não entra nas estatísticas das metades (mas entra na série completa; não confundir a soma das metades com a amostra completa).
4. Calcular a autocorrelação lag-1 como correlação de Pearson entre os vetores de retornos em t e t+1, sem tratá-la como teste de previsibilidade economicamente rentável.
5. Interpretar com os resultados do item como referência descritiva: série total n=98, 72 anos positivos, média +11,8553%, CAGR +10,0183%, desvio 19,4039 p.p., autocorrelação lag-1 -0,01984; metades com frequência de positivos de 65,3% (1928–1976) versus 81,6% (1977–2025) e autocorrelações +0,00850 e -0,07163. Autocorrelação próxima de zero é evidência descritiva contra previsibilidade linear forte só pelo retorno anual anterior — não prova eficiência de mercado nem ausência de padrões não lineares ou em outros horizontes.
6. Sinalizar amostras pequenas (transições após ano negativo: apenas 17 e 9 nas metades) exigindo intervalos de confiança e cautela; sem testes de significância e amostras pré-registradas, não chamar diferenças entre metades de efeito estrutural (podem decorrer de regime, composição do índice, inflação, política monetária, revisão de dados ou acaso).
7. Aplicar as regras do contrato: não usar dado posterior a `decision_at`; controlar data snooping e seleção de janelas; não promover padrão com base em uma única divisão retrospectiva; amostra insuficiente ⇒ INCONCLUSIVE. Emitir status EXPLORATORY | VALIDATED | UNSTABLE | INCONCLUSIVE.

## Ferramentas/permissões
Fontes citadas no item: série Historical Returns de Damodaran (NYU Stern) e documentos internos KAIROS Pesquisas 04/25 (vetor processado) e 07/25 (contexto de regimes). Nenhuma ordem real.

## Limites e riscos
- Análise exploratória: dividir o período retrospectivamente não constitui holdout genuíno pré-registrado; sem inferência causal e sem backtest de estratégia.
- A transcrição dos 98 retornos ainda não foi reconciliada automaticamente com o arquivo oficial original, o que limita o grau de certificação.
- Pendente no item: reconciliação com XLS oficial e hash, intervalos de confiança robustos e testes de significância, hipóteses ex ante com walk-forward e holdout intocado, custos/turnover/impostos e dados point-in-time, integração ao KAIROS/Trace Lab.
- Hipótese (não resultado): filtro de estabilidade temporal pode reduzir padrões espúrios; requer validação em dados não usados na descoberta.

## Critérios de aceite
Testes de aceitação propostos no item (não executados) T01–T15, incluindo: T01 n=98 e divisão 49/49; T02 nenhuma transição cruza a fronteira do split nas metades; T03 série constante ⇒ correlação indefinida, não zero; T04 data futura em features ⇒ LEAKAGE; T05 hipótese formulada após examinar holdout ⇒ EXPLORATORY, não VALIDATED; T06 múltiplas hipóteses exigem correção/limite de testes; T07 menos de N_min transições ⇒ INCONCLUSIVE; T08 CAGR geométrico; T09 retornos negativos válidos acima de -100%; T10 retorno anterior não vira sinal de trading automaticamente; T11 dados ausentes não substituídos por zero; T12 determinismo com mesmo dataset/parâmetros; T13 tenant isolado e licenciamento verificado; T14 resultado out-of-sample incorpora custos e turnover; T15 evidência insuficiente bloqueia VALIDATED.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Resultados e critérios reproduzem o documento de origem; testes de aceitação, CI e integração seguem não executados, conforme os Limites do item.
