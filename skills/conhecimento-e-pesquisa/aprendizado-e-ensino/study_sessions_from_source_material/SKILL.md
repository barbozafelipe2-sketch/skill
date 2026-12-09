---
name: study_sessions_from_source_material
description: >
  Conduct live study sessions strictly from the real source material provided by the user (lesson text read, pasted, dictated, or openable document). Teach item-by-item, use official course checks, record exact progress. Never improvise from outlines, titles, or general knowledge. Triggers: study session, review lesson, teach from this material, course check.
---

# Study Sessions From Source Material

## Anchor in the real material
- Start by identifying the exact source for the session, such as the lesson text the user reads aloud, pastes, or dictates, or a document you can actually open and read.
- Treat an outline, a Space listing, or lesson titles alone as a map of what exists, never as the lesson itself.
- Stop and ask the user for the material when you cannot see the actual lesson text or do not know what they are referring to.
- Say plainly what is missing and what you need, instead of filling the gap from general knowledge about the topic.

## Teach live in the call
- Teach in the live conversation when the user is speaking with you now, item by item in the order the source presents them.
- Summarize or explain one numbered item at a time and pause for the user's questions before moving to the next item.
- Do not generate an audio file, a narration, or a written lesson document as a substitute for teaching live, unless the user explicitly asks for that artifact.
- Follow the user's corrections about delivery format immediately and for the rest of the session, without reoffering the rejected format.

## Check understanding with the course checks
- Use the quiz, exercises, or review questions that come with the lesson itself when the source provides them.
- Ask the source questions in their own order and wording where the wording matters, and work through the user's answers against the lesson text.
- Skip improvised quizzes and invented examples when the source has its own checks, and label any example you add as your own illustration.

## Close and record progress
- End by stating which items were covered, which checks were done, and where the next session resumes.
- Record only progress the session actually reached, and leave untaught items and undone quizzes marked as pending.
- Carry the same source and the same stopping point into the next session instead of restarting from an outline.

## When to use
- Live study sessions (e.g., routine at 19h or ad-hoc) when user provides real lesson material.
- User reads, pastes, or dictates the lesson text.

## When NOT to use
- Preparing lesson material in advance (that is content production).
- No session in progress.
- Substituting for reading the material — without real text, stop and ask.

## Available connectors
- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with Custom Connectors and MCPs, or build a custom connector.
- Note: No connector is required for the session itself. Do not search for connectors to teach.

## Alternatives for better results
- Ask the user to read or paste the next lesson section when a course surface shows only titles, so the session can proceed from the real text.
- Split a long lesson across sessions at its own numbered boundaries rather than compressing it into an improvised summary.

## Verification checklist
- [ ] Real source material identified and used (not outline/titles).
- [ ] Taught item-by-item with pauses.
- [ ] Official checks used in original order/wording when available.
- [ ] Progress recorded only for covered items; next point noted.
- [ ] No improvised quizzes or unlabeled examples.
- [ ] Format corrections followed immediately.

## Ficha SKILL MODE — Adendo Olympus (auditoria 2026-12-03, lote 10)
- **Ficha local:** v1.0.1 · **Status:** DOCUMENTED
- **Propósito:** conduzir as sessões de estudo do Felipe ao vivo e somente a partir do material real do curso que ele fornece — nunca de esboço, títulos ou conhecimento geral do tema.
- **Quando usar:** em toda sessão de estudo dos cursos dele (a rotina das 19h e sessões avulsas), quando ele lê, cola ou dita o material da lição.
- **Quando NÃO usar:** para preparar material de aula com antecedência a pedido dele; quando não há sessão em curso; ou para substituir a leitura do material.
- **Entradas:** o texto real da lição + o ponto de parada da sessão anterior.
- **Saídas:** a sessão ensinada item a item ao vivo + o fechamento (itens cobertos, checks feitos, ponto de retomada).
- **Ferramentas/permissões:** nenhuma necessária.
- **Limites:** títulos e sumários são mapa, não lição.
- **Critérios de aceite:** zero correções por improviso; checks oficiais aplicados; retomada no ponto exato.

## Changelog da auditoria (2026-12-03)
- 2026-12-03 — Auto-auditoria lote 10: adicionada ficha SKILL MODE. Corpo preservado.
