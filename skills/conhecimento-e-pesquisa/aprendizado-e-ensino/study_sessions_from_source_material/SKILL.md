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

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to read or paste the next lesson section when a course surface shows only titles, so the session can proceed from the real text.

- Split a long lesson across sessions at its own numbered boundaries rather than compressing it into an improvised summary.

---

## Ficha SKILL MODE — Adendo Olympus (auditoria 2026-12-03, lote 10)

- **Ficha local:** v1.0.1 · **Status:** DOCUMENTED (skill aprendida/gerenciada — bloco `skill_improvement` do skill.yaml preservado sem alteração; a medição dele é o caminho de homologação, e auditar o texto não promove a skill a TESTED).
- **Propósito:** conduzir as sessões de estudo do Felipe ao vivo e somente a partir do material real do curso que ele fornece — nunca de esboço, títulos ou conhecimento geral do tema.
- **Quando usar:** em toda sessão de estudo dos cursos dele (a rotina das 19h e sessões avulsas), quando ele lê, cola ou dita o material da lição.
- **Quando NÃO usar:** para preparar material de aula com antecedência a pedido dele (isso é produção de conteúdo, não a sessão ao vivo); quando não há sessão em curso; ou para substituir a leitura do material — sem o texto real da lição, a conduta é parar e pedir, como manda o corpo.
- **Entradas:** o texto real da lição (lido, colado, ditado ou documento efetivamente aberto) + o ponto de parada da sessão anterior.
- **Saídas:** a sessão ensinada item a item ao vivo + o fechamento do corpo (itens cobertos, checks feitos, ponto de retomada) — progresso registrado só pelo que foi efetivamente ensinado.
- **Ferramentas/permissões:** nenhuma ferramenta nem conector é necessário à sessão; a seção "Available connectors" do corpo é boilerplate genérico e não é pré-requisito — não buscar conector para ensinar. Gerar arquivo de áudio/narração como substituto da aula ao vivo é proibido pelo corpo, salvo pedido explícito dele.
- **Limites:** títulos, sumários e listagens de Space são mapa, não lição; exemplo acrescentado pelo professor é rotulado como ilustração própria; quiz improvisado não substitui os checks que a própria lição traz.
- **Critérios de aceite:** zero correções do Felipe por improviso, ensino a partir de esboço ou entrega em formato rejeitado; checks oficiais da lição aplicados na ordem e redação dela; retomada registrada no ponto exato de parada.

## Changelog da auditoria (2026-12-03)
- 2026-12-03 — Auto-auditoria lote 10: adicionada esta ficha SKILL MODE (o arquivo não tinha nenhuma seção formal: Propósito, Quando usar/NÃO usar, Entradas, Saídas, Ferramentas/permissões, Limites e Critérios) e registrado que a seção de conectores é boilerplate sem papel na sessão. Corpo e bloco `skill_improvement` do skill.yaml preservados. Nenhuma promoção a TESTED.
