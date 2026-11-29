---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
---

- **Nome:** grilling
- **Fonte:** GitHub import — mattpocock/skills (registrado em `skill.yaml` da pasta)
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)


Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself. Don't block on it: a running exploration is an unsettled prerequisite, so only the questions downstream of it wait for the sub-agent to report; ask the rest of the frontier now. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.

---

## SKILL MODE — camada Olympus (expansão 2026-11-20, auditoria de skills)

**Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada). Esta é a skill canônica de entrevista da coleção: absorve os antigos dispatchers `grill-me` e `grill-with-docs` (removidos na auditoria de 2026-11-20 por serem aliases de 1 linha, um deles apontando para uma skill inexistente). Quem pedia "grill me" ou "grill with docs" usa ESTA skill; a variante "com docs" significa apenas: ao final, gravar as decisões como ADR/documento do projeto (ver Saídas).

### Propósito
Estressa um plano, decisão ou ideia por entrevista implacável até o entendimento compartilhado, mapeando as decisões como uma árvore em que cada decisão se ramifica nas que dependem dela — nenhum ramo termina em suposição silenciosa.

### Quando usar
- Quando o usuário quer estressar o próprio pensamento sobre um plano, decisão ou ideia.
- Quando o usuário usa qualquer frase-gatilho de "grill" (inclui os antigos pedidos "grill me" e "grill with docs", absorvidos por esta skill).

### Quando NÃO usar
- Para perguntar ao usuário fatos verificáveis do ambiente — fato é trabalho do agente (buscar com subagente), decisão é do usuário.
- Para executar o plano ao final sem a confirmação explícita de entendimento compartilhado.
- Para prolongar a entrevista além da fronteira vazia: fronteira vazia = sessão encerrada, mesmo que restem curiosidades.

### Procedimento
O corpo desta skill (acima): trabalhar a árvore em rodadas sobre a fronteira atual, numerando cada pergunta com a resposta recomendada, aguardar as respostas, recomputar a fronteira e repetir até ela esvaziar.

### Entradas
- O plano, decisão ou ideia a estressar, declarado em 1–3 frases.
- Fatos do ambiente que a árvore de decisão pode exigir (arquivos, custos, restrições) — buscar com subagente, nunca perguntar ao usuário o que é verificável.

### Saídas
- A árvore de decisões resolvida: cada decisão com a resposta do usuário e a recomendação aceita ou rejeitada.
- Quando "com docs": ADR ou seção de decisões no documento do projeto, com data e alternativas descartadas.
- NENHUMA ação executada ao final sem a confirmação explícita de entendimento compartilhado.

### Limites
- Uma rodada pergunta só a fronteira atual; pergunta dependente de resposta aberta espera a rodada seguinte.
- Fatos são trabalho do agente; decisões são do usuário — não inverter.
- Não transformar a entrevista em interrogatório infinito: fronteira vazia = fim, mesmo que restem curiosidades.

### Critérios
- Cada pergunta formulada para "sim" aceitar a recomendação dada junto.
- Nenhum ramo da árvore termina em suposição silenciosa: ou decidido, ou listado como pendente explícito.

### Testes (critério de pronto)
- Positivo: ao final, o agente repete o plano inteiro e o usuário confirma sem correções de substância.
- Negativo: pergunta cuja resposta o agente podia ter buscado sozinho → falha de método; buscar e repetir a rodada.


### Evidências e testes
- Os testes acima são os critérios de pronto da skill; nenhum teste foi executado nesta auditoria — o status permanece DOCUMENTED.
- A evidência de uma sessão bem-feita é a árvore de decisões resolvida (ver Saídas), com cada decisão registrada como aceita, rejeitada ou pendente explícita.
