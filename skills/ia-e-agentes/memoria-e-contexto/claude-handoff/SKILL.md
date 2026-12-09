---
name: claude-handoff
description: Hand the current conversation off to a fresh background agent that picks up the work immediately.
argument-hint: "What will the next session be used for?"
disable-model-invocation: true
---

Write a handoff summary of the current conversation so a fresh agent can continue the work. Save it to the temporary directory of the user's OS, then launch a background agent seeded with it as its prompt: `claude --bg --name "<descriptive name>" -- "$(cat <summary file>)"`. Passing the file keeps the shell from running backticks or expanding `$` in the summary. It starts in the current working directory and returns immediately; the user manages it with `claude agents`.

Always pass `-n`/`--name` with a descriptive name (e.g. `--name "Fix login bug"`); it sets the display name shown in the job list, session picker, and terminal title.

Include a "suggested skills" section in the summary, naming which skills the next agent should call the Skill tool for.

Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information, since the summary becomes the agent's prompt.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the summary accordingly.

---

## SKILL MODE — camada Olympus (expansão 2026-11-20, auditoria de skills)

**Status:** TESTED (2026-12-08).

**Evidência:** TESTED em 2026-12-08 pelo programa horário — handoff sandbox 'Atlas Billing' pelas 6 seções Olympus: bug reproduzido (17.00≠16.99), agente frio semeado só com o handoff executou o próximo passo sem perguntas e sem re-decidir (ROUND_DOWN→ROUND_HALF_UP, testes ALL PASS verificados independentemente), segredo plantado ausente, fixture negativa sem evidência rejeitada pelo QC 10/10; ressalva: binário `claude --bg` ausente nesta VM (exit 127) — semeadura via agente de fundo equivalente da plataforma. Relatório: ~/workspace/skill-testing/claude-handoff-test/REPORT.md

### A prática do Olympus (o que um handoff precisa conter aqui)
No Olympus, handoff não é resumo de conversa: é o instrumento de continuidade entre sessões e entre IAs (Hermes, Athena, Artemis, Apollo, Poseidon, Hades). Um handoff completo contém:
1. **Estado verificado** — o que está feito COM evidência (arquivo, commit, link, releitura), separado do que foi só tentado.
2. **Decisões vigentes do Felipe** que afetam a tarefa (com a data) — decisão antiga não se re-litiga.
3. **Bloqueios nomeados** — o impedimento concreto e o que o destrava (decisão dele, acesso, arquivo).
4. **Próximo passo único e acionável** — não uma lista de desejos.
5. **Ponteiros, não cópias** — caminhos e IDs (Intercom: STATUS_ATUAL e HISTORY_LOG; pastas do projeto), para o próximo agente reler a fonte.
6. **Skills sugeridas** para a próxima sessão (a seção que o corpo original desta skill já exige).

### Onde grava (conforme o destino)
- Continuidade entre IAs do Olympus → Intercom (STATUS_ATUAL do projeto + evento no HISTORY_LOG), com releitura após gravar para confirmar.
- Continuidade de sessão local → arquivo de handoff no diretório do projeto + agente de fundo semeado com ele (mecanismo do corpo original).
- Memória durável do usuário → sistema de memória da plataforma (nunca duplicar o mesmo fato em três lugares sem ponteiro).

### Entradas
- A conversa/tarefa a transferir e o foco declarado da próxima sessão (argumentos do usuário).
- Os artefatos já existentes (specs, planos, ADRs, commits) — referenciar, não duplicar.

### Saídas
- O documento de handoff gravado e relido, + o próximo agente/sessão iniciado quando pedido.

### Limites
- Redigir segredos e PII: o handoff vira prompt de outro agente — nada de credenciais, valores financeiros pessoais ou identificadores.
- Handoff não é relatório de vitória: pendência e falha entram com o mesmo destaque que o sucesso.

### Critérios / Testes (critério de pronto)
- Positivo: um agente frio, só com o handoff, continua a tarefa sem perguntar o que já foi decidido.
- Negativo: handoff que afirma "feito" sem evidência apontável → reescrever antes de transferir.

---

## Auditoria Olympus — adendo SKILL MODE (Auto-auditoria 2026-12-03)

- **ID:** claude-handoff · **Versão:** 1.0.1 · **Status:** TESTED (2026-12-08 pelo programa horário; ver evidência na camada Olympus acima).
- **Quando NÃO usar:** para transferir segredos, credenciais ou PII (o handoff vira prompt de outro agente — sempre redigir), nem como substituto de atualizar o artefato canônico (spec, ADR, STATUS) quando é ele que está desatualizado.
- **Ferramentas/permissões:** o corpo original grava o resumo em arquivo temporário e lança `claude --bg` semeado com ele — lançar agente em background e gravar no Intercom/memória só com pedido do usuário para aquele handoff; nesta auditoria nenhum agente foi lançado e nada foi gravado fora do arquivo da skill.

### Changelog
- 2026-12-03 — Auto-auditoria lote 3: adicionados Quando NÃO usar, Ferramentas/permissões e Versão; a camada Olympus pré-existente já trazia Entradas, Saídas, Limites, Critérios e Status, conferidos e preservados. Versão registrada 1.0.1.

- 2026-12-08 — Homologação TESTED pelo programa horário de testes: TESTED em 2026-12-08 pelo programa horário — handoff sandbox 'Atlas Billing' pelas 6 seções Olympus: bug reproduzido (17.00≠16.99), agente frio semeado só com o handoff executou o próximo passo sem perguntas e sem re-decidir (ROUND_DOWN→ROUND_HALF_UP, testes ALL PASS verificados independentemente), segredo plantado ausente, fixture negativa sem evidência rejeitada pelo QC 10/10; ressalva: binário `claude --bg` ausente nesta VM (exit 127) — semeadura via agente de fundo equivalente da plataforma. Relatório: ~/workspace/skill-testing/claude-handoff-test/REPORT.md
