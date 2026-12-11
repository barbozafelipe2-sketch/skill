---
name: pesquisa-rapida
description: >
  Answer a factual question in minutes with primary-source backing. Response comes from the opened and read source, not snippets or AI summaries. Use for quick factual checks that feed immediate decisions. Triggers: "quick check", "what is the official price", "does this exist", "verify this claim", "pesquisa rápida".
---

# SKILL-HERMES-PESQ-002 — Pesquisa Rápida (pergunta → resposta verificada em minutos)

- **ID:** SKILL-HERMES-PESQ-002
- **Versão:** 1.1 (2026-12-11)
- **Status:** DOCUMENTED (aguarda primeiras perguntas reais de homologação)

## Ideia central
Responder pergunta factual em minutos com lastro: resposta da fonte primária lida, não de snippet ou resumo de IA. Honestidade de dizer NÃO CONFIRMADO quando não fecha.

## Quando usar
- Pergunta factual pontual que alimenta decisão imediata.
- Checagem de claim específico antes de repetir ou agir.
- Sub-perguntas rápidas dentro de trabalho maior.

## Quando NÃO usar
- Exige mapa do campo ou múltiplas fontes em conflito → pesquisa-profunda.
- Científica/acadêmica → mesa-de-pesquisa-cientifica.
- Preço, horário ou disponibilidade de memória.

## Entradas
Pergunta + decisão que alimenta (se houver) + restrições relevantes.

## Método
1. Reformular como claim checável.
2. Fonte primária primeiro (página oficial, doc, registro).
3. Corroboração se o fato é estrutural.
4. Responder no formato curto.
5. Rotular o que não fechou como NÃO CONFIRMADO.

## Saídas (contrato)
```
**Resposta:** <veredito direto, 1–2 linhas>
**Base:** <1–3 fatos com fonte e data de acesso>
**Ressalva:** <NÃO CONFIRMADO / divergência / validade — ou "nenhuma">
```

## Regras
- Snippet de busca não é evidência.
- Preço/horário/estoque só da página viva da fonte.
- Data de acesso sempre.
- Timebox: se não resolve rápido, escalar para pesquisa-profunda.
- Uma pergunta por rodada.
- Identificadores copiados da fonte lida.

## Limites honestos
Fonte primária também erra/desatualiza. Fatos atrás de login/paywall = NÃO CONFIRMADO. Corroboração nem sempre existe.

## Relação com outras
Escala para pesquisa-profunda. Ciência → mesa-de-pesquisa-cientifica. Material de criador → captura-do-radar.

## Critérios de homologação
3 perguntas rápidas reais com fonte primária lida no contrato; pelo menos 1 NÃO CONFIRMADO ou escalação.

## Checklist
- [ ] Claim reformulado como checável
- [ ] Fonte primária aberta e lida
- [ ] Data de acesso registrada
- [ ] Formato de saída seguido
- [ ] NÃO CONFIRMADO declarado onde cabia
- [ ] Timebox respeitado (ou escalado)

## Evidências
(vazia — aguardando primeiras perguntas reais de homologação)
