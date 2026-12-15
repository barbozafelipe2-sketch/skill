---
name: to-spec
description: "Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed."
disable-model-invocation: true
---

This skill takes the current conversation context and codebase understanding and produces a spec. Do NOT interview the user; just synthesize what you already know.

The issue tracker and triage label vocabulary should have been provided to you. If not, use the Olympus project context (repo + Intercom) as the tracker of record and say so.

## Process

1. Explore the repo to understand the current state of the codebase, if you haven't already. Use the project's domain glossary vocabulary throughout the spec, and respect any ADRs in the area you're touching.

2. Sketch out the seams at which you're going to test the feature. Existing seams should be preferred to new ones. Use the highest seam possible. If new seams are needed, propose them at the highest point you can. The fewer seams across the codebase, the better - the ideal number is one.

Check with the user that these seams match their expectations.

3. Write the spec using the template below, then publish it to the project issue tracker. Apply the `ready-for-agent` triage label - no need for additional triage.

<spec-template>

## Problem Statement

The problem that the user is facing, from the user's perspective.

## Solution

The solution to the problem, from the user's perspective.

## User Stories

A LONG, numbered list of user stories. Each user story should be in the format of:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

This list of user stories should be extremely extensive and cover all aspects of the feature.

## Implementation Decisions

A list of implementation decisions that were made. This can include:

- The modules that will be built/modified
- The interfaces of those modules that will be modified
- Technical clarifications from the developer
- Architectural decisions
- Schema changes
- API contracts
- Specific interactions

Do NOT include specific file paths or code snippets. They may end up being outdated very quickly.

Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it within the relevant decision and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.

## Testing Decisions

A list of testing decisions that were made. Include:

- A description of what makes a good test (only test external behavior, not implementation details)
- Which modules will be tested
- Prior art for the tests (i.e. similar types of tests in the codebase)

## Out of Scope

A description of the things that are out of scope for this spec.

## Further Notes

Any further notes about the feature.

</spec-template>

---

## SKILL MODE — camada Olympus (expansão 2026-11-20, auditoria de skills)

**Status:** TESTED (2026-12-09, programa horário de testes — ver evidência abaixo). Substitui os aliases removidos da coleção; o fluxo completo é conversa → esta skill → `implement-spec`.

**Evidência de homologação (2026-12-09):** spec real sintetizada sem entrevista da conversa do flip da raiz do Zeus Proxy (Fase C), com repo explorado, Etapa 0 em 3 linhas, seam único mais alto proposto, template completo com 14 user stories no formato, gate respeitado (spec local, NÃO publicada — seams/publicação aguardam confirmação do Felipe), QC por script 20/20 e leitura fria listando 5 módulos a tocar com 0 perguntas de escopo. Entregável: ~/workspace/skill-testing/to-spec-test/SPEC.md; relatório: ~/workspace/skill-testing/to-spec-test/REPORT.md. Sem espelho em skill-repo (verificado).

### Entradas
- A conversa corrente já contendo o pedido e as decisões tomadas (esta skill NÃO entrevista — sintetiza).
- Acesso ao repo/projeto alvo para explorar o estado atual.
- O glossário de domínio e os ADRs da área tocada, quando existirem.

### Etapa 0 — Repetir o pedido em 3 linhas (regra do Felipe)
Antes de sintetizar, declarar em 3 linhas: (1) o problema como o usuário o vive; (2) o que a spec vai cobrir; (3) o que está fora. Se a linha 1 divergir do que o usuário quis dizer, a spec inteira diverge — corrigir aqui.

### Saídas
- A spec no template acima, publicada no tracker do projeto (no Olympus: arquivo do projeto + registro no Intercom/STATUS quando for decisão entre IAs).
- A lista de seams de teste acordada com o usuário ANTES da escrita (passo 2 do processo original).

### Ferramentas/permissões
- Leitura do repo/projeto e do Intercom; publicação da spec no tracker do projeto é escrita externa — só após a lista de seams ser confirmada com o usuário (passo 2), que é o gate desta skill. Nenhuma outra escrita (código, ADRs, labels além da `ready-for-agent` do corpo) sai desta skill.

### Limites
- Sem caminhos de arquivo nem trechos de código na spec (decisão do template original) — exceto o snippet de protótipo que codifica uma decisão melhor que a prosa.
- Não inventar user stories para encher a lista: cada story precisa rastrear para algo discutido ou para um ator real do projeto.
- Publicar ≠ aprovar: decisões irreversíveis dentro da spec continuam exigindo o ok do Felipe.

### Critérios
- Histórias cobrem ator, ação e benefício; decisões de implementação são verificáveis por quem for implementar.
- "Out of Scope" nomeia explicitamente o que foi considerado e excluído — silêncio não é exclusão.

### Testes (critério de pronto)
- Positivo: um implementador frio lê a spec e lista os módulos a tocar sem fazer perguntas de escopo.
- Negativo: spec cuja Etapa 0 diverge do pedido original → reescrever antes de publicar.

## Changelog da auditoria (2026-12-03)
- 2026-12-03 — Auto-auditoria lote 11: a camada SKILL MODE de 2026-11-20 já trazia Entradas, Saídas, Limites, Critérios e Testes; adicionada a única seção que faltava (Ferramentas/permissões, com o gate de publicação) e conferido que a referência cruzada `implement-spec` está instalada localmente. Corpo importado (mattpocock/skills) preservado. Nenhuma promoção a TESTED.
