---
name: analise-de-sentimento
description: "Classifica conjuntos de textos (comentários, avaliações, menções) em positivo/negativo/neutro (e por aspecto quando útil) com amostra de calibração manual, taxa de erro medida e tipos de erro declarados. Use para monitoramento de reputação com número, triagem de feedback em volume ou 'o que estão achando de X'. Gatilhos: análise de sentimento, classificar comentários, sentimento das avaliações, reputação com métrica."
type: workflow
lifecycle: active
---

# SKILL-CAP-036 — Análise de Sentimento em Escala

- **Fonte:** Programa 100 Capacidades (lista do Felipe, 2026-12-14) — capacidade 36
- **Versão:** 1.3 · **Estado:** TESTED (homologada em 2026-12-15)
- **Scan SkillSpector (2026-12-14):** SAFE — score 0

## Objetivo
Classificar conjuntos de textos (comentários, avaliações, mensagens, menções) em positivo / negativo / neutro — e, quando útil, por aspecto — com amostra conferida à mão e taxa de erro declarada. Sentimento sem métrica é horóscopo.

## Quando usar
Pedido de "o que estão achando de X", "classifica esses comentários", "o sentimento das avaliações", monitoramento de reputação com número ou triagem de feedback em volume.

## Quando NÃO usar
- Classificar indivíduos (perfil psicológico de pessoa). O objeto é o conjunto e o tema.
- Volume pequeno (<30 textos) — ler tudo manualmente e entregar leitura, não porcentagem falsa.
- Textos sem origem declarada ou com viés de coleta não informado.

## Entradas
- Conjunto de textos com origem declarada (plataforma, período, como foi coletado).
- A pergunta: sentimento geral, por aspecto ou evolução no tempo — e a decisão que o resultado alimenta.

## Saídas
- Distribuição classificada (contagens e %), por aspecto quando aplicável, com exemplos reais de cada classe.
- Taxa de erro medida na amostra de conferência e os tipos de erro dominantes (ironia, negação, texto misto).

## Ferramentas e permissões
Classificação pelo modelo de linguagem em lotes registrados ou biblioteca de NLP disponível. Textos de terceiros: analisar e agregar; nunca republicar texto identificável de pessoa comum fora do contexto do pedido.

## Procedimento
1. **Definir as classes antes de classificar.** Positivo/negativo/neutro no mínimo. "Misto" como classe própria quando o texto elogia uma coisa e critica outra. Aspectos nomeados quando a pergunta é por aspecto.
2. **Amostra de calibração.** Classificar manualmente ~30 textos cobrindo casos difíceis (ironia, negação, elogio com ressalva) e fixar os critérios por escrito com exemplos.
3. **Classificar o volume** em lotes, registrando método e critério. Texto ambíguo demais vai para classe "indefinido".
4. **Conferência.** Reclassificar manualmente uma amostra aleatória do resultado (mín. 30 ou 5%) e medir a concordância. Abaixo de ~85%, revisar os critérios e repetir.
5. **Entregar** distribuição + erro medido + exemplos por classe + tipos de erro encontrados. Evolução no tempo somente com o MESMO critério aplicado a todos os períodos.

## Critérios de aceitação
- Critérios de classe escritos antes da classificação em volume.
- Taxa de erro medida em amostra e declarada na entrega.
- Nenhuma comparação temporal com critérios diferentes entre períodos.

## Limites e riscos
- Sentimento mede o texto, não a realidade: base enviesada produz distribuição enviesada — declarar origem e viés provável da coleta.
- Ironia, gíria e contexto cultural degradam qualquer método. PT-BR informal é território de erro conhecido.
- Não usar para classificar indivíduos.

## Tratamento de erros
- Concordância baixa na conferência → problema é o critério: reescrever com os casos que divergiram e reclassificar.
- Volume pequeno (<30) → leitura manual, não "análise de sentimento" com porcentagem falsa.

## Armadilhas comuns
- Calibrar só em casos fáceis e falhar em ironia/negação no volume.
- Usar critérios diferentes entre períodos e chamar de "evolução".
- Entregar porcentagem sem taxa de erro medida.
- Ignorar viés de coleta e tratar a distribuição como verdade da base.

## Checklist de verificação
- [ ] Classes definidas e critérios escritos antes do volume.
- [ ] Amostra de calibração ~30 textos com casos difíceis.
- [ ] Taxa de erro medida em amostra aleatória (≥30 ou 5%) e declarada.
- [ ] Concordância ≥85% ou critérios revisados.
- [ ] Origem e viés provável da coleta declarados.
- [ ] Exemplos reais por classe e tipos de erro dominantes listados.

## Evidências de execução
- TESTED em 2026-12-15: corpus de 100 avaliações com verdade-terreno. Critérios congelados com sha256. Concordância global 94%, conferência de amostra 93%. Ironia 10/10 classificada como negativo. QC 9/9. Entregáveis em ~/workspace/skill-testing/analise-de-sentimento-test/.

## Changelog
- v1.1 (2026-12-15): TESTED com evidências.
- v1.2 (2026-12-25): densificação do corpo, reforço de travas e checklist. Poseidon daily audit.
- v1.3 (2026-12-29): seção Armadilhas comuns adicionada; versão bump. Poseidon daily audit.
