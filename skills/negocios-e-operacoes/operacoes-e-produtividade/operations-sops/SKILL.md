# SKILL-SL-050 — Operations & SOPs

- **ID:** SKILL-SL-050
- **Fonte:** Skills Library (Hermes) — manual local `Operations & SOPs`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a transformar trabalho recorrente em procedimentos operacionais padrão (SOPs) repetíveis e verificáveis: inventariar processos, mapear como realmente acontecem, escrever o SOP com gatilho, entradas, passos, saída, verificação, exceções e gates de aprovação, pilotar, verificar saídas em cadência, revisar a partir do log de exceções, aposentar procedimentos encerrados e manter um índice único de procedimentos vivos.

## Quando usar (gatilho)
- Uma tarefa se repete diária, semanalmente ou por release e precisa ser delegada, repetida ou auditada.
- Um processo vive só na cabeça de alguém e degrada ao ser delegado.
- É preciso padronizar um processo do portfólio — relatório noturno, sync de Drive, produção de páginas, publicação de canal, registro de decisões.
- Um SOP existente divergiu da prática, acumulou exceções ou precisa ser aposentado.

## Quando NÃO usar

- Escrevendo o SOP a partir do processo idealizado — mapeia-se o processo real, com os workarounds, ou ele falha no primeiro contato.
- Declarando SOP pronto sem piloto supervisionado e sem verificação contra a realidade — conclusão autorrelatada não é evidência.
- Espalhando gates de aprovação por todo passo — gate fica onde a reversão é cara (irreversível e público); processos de dinheiro e publicação mantêm gate humano permanente.

## Entradas
- Inventário do trabalho recorrente, ranqueado por custo de falha.
- Descrição honesta do processo atual, incluindo workarounds.
- Dono nomeado do processo, cadência conhecida e fonte de verdade para verificação.
- Para cada entrada: barra de qualidade/completude e comportamento na ausência.

## Saídas
- SOP escrito com header completo, checklist de execução e especificação de saída.
- Log de exceções e registro de verificação.
- Índice único de procedimentos vivos/atualizado, com procedimentos encerrados marcados como aposentados.

## Procedimento
1. **Inventory recurring work.** List every task that repeats daily, weekly or per-release. Rank by cost of failure: money movement and public publishing first, internal reporting next, convenience tasks last.
2. **Map the current process honestly.** Write what actually happens today, including the workarounds. An SOP written from the idealised version fails on first contact.
3. **Write the SOP.** Header (name, owner, version, date, scope), trigger, inputs, numbered steps, output specification, verification step, exception path, approval gates where the process touches anything irreversible.
4. **Attach the checklist.** Distil the SOP's critical steps into a run-time checklist the executor ticks through (plain list, no decoration).
5. **Pilot it once, supervised.** Run the procedure end to end on a real case, note every point where the executor had to guess, and revise those steps before declaring the SOP live. Quality bar: the executor may not ask the author a single clarifying question — every question asked is a defect in the document, fixed before the SOP goes live.
6. **Verify outputs on a schedule.** The executor verifies each run; the owner spot-checks on a cadence (e.g. weekly re-read of reports, monthly process audit). Record verification, don't just perform it.
7. **Revise from the exception log.** At each revision, fold recurring exceptions into the procedure, remove dead steps, bump the version and date.
8. **Retire procedures explicitly.** When a process ends, mark the SOP retired with date and reason rather than letting it linger. Retired SOPs stay readable, but nothing retired may still trigger work.
9. **Keep a single index of live procedures.** One list: process name, SOP location, owner, version, next revision date, last verification. If it isn't on the index, it isn't an operation.

## Ferramentas/permissões
nenhuma ferramenta específica — conhecimento procedimental. O manual cita como prática do projeto documentos como Google Docs (relatório noturno) e a estrutura de SOP/checklist/exception log/index dos templates.

## Limites e riscos
- Gates de aprovação ficam onde a reversão fica cara (irreversível e público — publicar, pagar, upload em pasta compartilhada), não em todo passo.
- Um SOP nunca é "done" sem verificação contra a realidade; conclusão autorrelatada não é evidência.
- Processos de uma classe pequena (mover dinheiro, publicar em nome do dono, escrever em pastas compartilhadas de colaboração) mantêm gate humano permanente, por desenho.
- Hipótese do manual: cobertura formal de SOP para todo processo recorrente sem que a carga de documentação desacelere a execução não está medida; o compromisso de trabalho é SOP completo para processos de alto custo de falha e checklist apenas para os demais.

## Critérios de aceite
- Process repeats on a known cadence and has a named owner
- SOP header complete: name, owner, version, date, scope (and exclusions)
- Trigger, inputs, steps and output specification written concretely
- Verification step defined: what is re-checked, against what source, by whom
- Approval gates marked at every irreversible step
- Exception path defined: where surprises are logged and who decides
- SOP piloted once and revised before going live
- Revision scheduled; exception log reviewed at revision
- Input quality bars written (completeness check and absence behaviour per input)
- Rationale note kept beside sections whose steps look deletable
- Approval gates placed at irreversible/public steps only
- Pilot passed with zero clarifying questions asked of the author
- Retirement rule known: ended processes are marked retired, dated, and stop triggering work
- SOP appears on the single index of live procedures

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
