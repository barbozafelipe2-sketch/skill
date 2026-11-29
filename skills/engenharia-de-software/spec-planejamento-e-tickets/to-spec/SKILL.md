---
name: to-spec
description: "Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed."
disable-model-invocation: true
---

# To Spec

- **ID:** SKILL-HERMES-to-spec
- **Fonte:** github:mattpocock/skills (catalogo.json deste repo)
- **Versão:** 1.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada; ver também a camada Olympus "SKILL MODE" ao final)

## Propósito
Transformar a conversa corrente — sem entrevistar o usuário — numa spec sintetizada do que já foi discutido, publicada no issue tracker do projeto com o label de triagem `ready-for-agent`.

## Quando usar
Quando a conversa já contém o pedido e as decisões e falta apenas sintetizá-los numa spec publicável (fluxo Olympus da camada ao final: conversa → esta skill → `implement-spec`, skill que existe neste repo).

## Quando NÃO usar
- Quando a intenção ainda não está clara e precisa ser extraída antes: esta skill NÃO entrevista — nesse caso, esclarecer primeiro (neste repo, `interview-me`).
- Sem contexto de conversa suficiente para sintetizar: nada aqui substitui a discussão que a spec deveria resumir.

## Entradas
Ver "Entradas" na camada Olympus (SKILL MODE) ao final: a conversa corrente com pedido e decisões, acesso ao repo/projeto alvo, glossário de domínio e ADRs da área, quando existirem.

## Saídas
Ver "Saídas" na camada Olympus ao final: a spec no template abaixo, publicada no tracker do projeto, e a lista de seams de teste acordada com o usuário antes da escrita.

## Procedimento
Seguir o "Process" abaixo (passos 1–3), precedido da Etapa 0 da camada Olympus (repetir o pedido em 3 linhas antes de sintetizar).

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

**Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada). Substitui os aliases removidos da coleção; o fluxo completo é conversa → esta skill → `implement-spec`.

### Entradas
- A conversa corrente já contendo o pedido e as decisões tomadas (esta skill NÃO entrevista — sintetiza).
- Acesso ao repo/projeto alvo para explorar o estado atual.
- O glossário de domínio e os ADRs da área tocada, quando existirem.

### Etapa 0 — Repetir o pedido em 3 linhas (regra do Felipe)
Antes de sintetizar, declarar em 3 linhas: (1) o problema como o usuário o vive; (2) o que a spec vai cobrir; (3) o que está fora. Se a linha 1 divergir do que o usuário quis dizer, a spec inteira diverge — corrigir aqui.

### Saídas
- A spec no template acima, publicada no tracker do projeto (no Olympus: arquivo do projeto + registro no Intercom/STATUS quando for decisão entre IAs).
- A lista de seams de teste acordada com o usuário ANTES da escrita (passo 2 do processo original).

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

## Limites e riscos
- Ver "Limites" na camada Olympus (SKILL MODE) ao final: sem caminhos de arquivo nem trechos de código na spec (exceto o snippet de protótipo que codifica uma decisão melhor que a prosa); não inventar user stories para encher a lista; publicar ≠ aprovar — decisões irreversíveis dentro da spec continuam exigindo o ok do Felipe.
- Skill de invocação apenas explícita (`disable-model-invocation: true` no frontmatter): não disparar automaticamente.
- Esta skill NÃO entrevista: sem contexto de conversa suficiente, a spec sintetizaria suposições em vez de decisões (ver "Quando NÃO usar").
- Status DOCUMENTED: método documentado, não testado nem certificado nesta auditoria.

## Critérios de aceite
- Ver "Critérios" e "Testes (critério de pronto)" na camada Olympus ao final: histórias com ator, ação e benefício; decisões de implementação verificáveis por quem for implementar; "Out of Scope" nomeando explicitamente o que foi considerado e excluído; Etapa 0 (pedido em 3 linhas) sem divergência do pedido original.

## Evidências e testes
- Os critérios de pronto e os casos positivo/negativo estão em "Testes (critério de pronto)" na camada Olympus acima — são casos propostos, não executados.
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
