---
name: analise-de-sentimento
description: "Classifica conjuntos de textos (comentários, avaliações, menções) em positivo/negativo/neutro (e por aspecto quando útil) com amostra de calibração manual, taxa de erro medida e tipos de erro declarados. Use para monitoramento de reputação com número, triagem de feedback em volume ou 'o que estão achando de X'. Gatilhos: análise de sentimento, classificar comentários, sentimento das avaliações, reputação com métrica."
---

# SKILL-CAP-036 — Análise de Sentimento em Escala (classificar textos com métrica)

- **Fonte:** Programa 100 Capacidades (lista do Felipe, 2026-12-14) — capacidade 36, sem cobertura prévia no catálogo (635) nem nas instaladas (349)
- **Modo:** SKILL MODE (procedimento executável)
- **Versão:** 1.1 · **Estado:** TESTED (homologada em 2026-12-15 — ver Evidências)
- **Classificação interna:** TESTED
- **Scan SkillSpector (2026-12-14, --no-llm, pós-criação):** SAFE — score 0, 0 issue(s). Relatório: `scans/cap36-analise-de-sentimento.json`

## Objetivo
Classificar conjuntos de textos (comentários, avaliações, mensagens, menções) em positivo / negativo / neutro — e, quando útil, por aspecto (preço, atendimento, produto) — com amostra conferida à mão e taxa de erro declarada. Sentimento sem métrica é horóscopo: o entregável inclui quanto a classificação erra.

## Quando usar
Pedido de "o que estão achando de X", "classifica esses comentários", "o sentimento das avaliações", monitoramento de reputação com número, ou triagem de feedback em volume.

## Quando NÃO usar
- Classificar indivíduos (perfil psicológico de pessoa) — o objeto é o conjunto e o tema, não a pessoa.
- Volume pequeno (<30 textos) — ler tudo manualmente e entregar leitura, não porcentagem falsa.
- Textos sem origem declarada ou com viés de coleta não informado.

## Entradas
- Conjunto de textos com origem declarada (plataforma, período, como foi coletado).
- A pergunta: sentimento geral, por aspecto, ou evolução no tempo — e a decisão que o resultado alimenta.

## Saídas
- Distribuição classificada (contagens e %), por aspecto quando aplicável, com exemplos reais de cada classe.
- Taxa de erro medida na amostra de conferência e os tipos de erro dominantes (ironia, negação, texto misto).

## Ferramentas e permissões
- Classificação pelo próprio modelo de linguagem em lotes registrados, ou biblioteca de NLP disponível no ambiente — o método é declarado na entrega.
- Textos de terceiros: analisar e agregar; nunca republicar texto identificável de pessoa comum fora do contexto do pedido do dono dos dados.

## Procedimento
1. **Definir as classes antes de classificar:** positivo/negativo/neutro no mínimo; "misto" como classe própria quando o texto elogia uma coisa e critica outra (forçar misto em positivo/negativo é a maior fonte de erro silencioso). Aspectos nomeados quando a pergunta é por aspecto.
2. **Amostra de calibração:** classificar manualmente ~30 textos cobrindo os casos difíceis (ironia, negação, elogio com ressalva) e fixar os critérios por escrito com exemplos — o critério escrito é o que torna a classificação repetível.
3. **Classificar o volume** em lotes, registrando método e critério. Texto ambíguo demais vai pra classe "indefinido" — indefinido declarado é melhor que palpite contado como fato.
4. **Conferência:** reclassificar manualmente uma amostra aleatória do resultado (mín. 30 ou 5%) e medir a concordância; abaixo de ~85%, revisar os critérios e repetir — não entregar número com erro desconhecido.
5. **Entregar** distribuição + erro medido + exemplos por classe + os tipos de erro encontrados. Evolução no tempo só com o MESMO critério aplicado a todos os períodos.

## Critérios de aceitação
- Critérios de classe escritos antes da classificação em volume.
- Taxa de erro medida em amostra e declarada na entrega.
- Nenhuma comparação temporal com critérios diferentes entre períodos.

## Testes
- **Positivo:** 100 avaliações de um produto → distribuição entregue com conferência ≥85% de concordância na amostra.
- **Negativo:** lote com ironia pesada ("adorei esperar 3 horas") → a conferência deve capturar o erro dominante e a entrega o declara, em vez de contar ironia como elogio.

## Limites e riscos
- Sentimento mede o texto, não a realidade: base enviesada (só quem reclamou postou) produz distribuição enviesada — declarar a origem e o viés provável da coleta.
- Ironia, gíria e contexto cultural degradam qualquer método; PT-BR informal é território de erro conhecido.
- Não usar pra classificar indivíduos (perfil psicológico de pessoa) — o objeto é o conjunto e o tema, não a pessoa.

## Tratamento de erros
- Concordância baixa na conferência → o problema é o critério, não a amostra: reescrever o critério com os casos que divergiram e reclassificar.
- Volume pequeno (<30 textos) → ler tudo manualmente e entregar leitura, não "análise de sentimento" com porcentagem falsa.

## Checklist de verificação
- [ ] Classes definidas e critérios escritos antes do volume.
- [ ] Amostra de calibração ~30 textos com casos difíceis.
- [ ] Taxa de erro medida em amostra aleatória (≥30 ou 5%) e declarada.
- [ ] Concordância ≥85% ou critérios revisados.
- [ ] Origem e viés provável da coleta declarados.
- [ ] Exemplos reais por classe e tipos de erro dominantes listados.

## Evidências de execução
- TESTED em 2026-12-15 pelo programa horário de testes: corpus de 100 avaliações (35 pos / 35 neg com 10 de ironia / 15 neutros factuais / 15 mistos, 4 aspectos) com verdade-terreno separada; critérios congelados com sha256 antes do volume após calibração manual de 30; classificação por regras PT-BR implementando os critérios; concordância global 94% e conferência de amostra 30 = 93% (≥85%); ironia 10/10 como negativo, 0 como elogio; erro dominante declarado (negação de termo negativo — "sem nenhum arranhão" — gerando falsos-mistos). QC 9/9. Entregável: ~/workspace/skill-testing/analise-de-sentimento-test/ANALYSIS.md; relatório: ~/workspace/skill-testing/analise-de-sentimento-test/REPORT.md
