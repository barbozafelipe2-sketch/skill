---
name: writing-fragments
description: "Writing, explore: mine raw fragments, no structure yet."
disable-model-invocation: true
---

<what-to-do>

This is pure **explore**: widen the space of what could be written without committing to structure. Committing is _exploit_, a separate skill's job. Run a grilling session that produces fragments, interviewing the user relentlessly about whatever they want to write about. Imposing phases, outlines, or article structure is out of scope here.

As fragments emerge from either side of the conversation, append them to a single markdown file.

If the user did not pass a path, ask once where to save the document, then remember it for the rest of the session.

Capture fragments from the very first thing the user says, including the initial prompt.

On first write, put a single H1 at the top with a working title (it can change later) and nothing else: no metadata, no TOC, no date.

</what-to-do>

<supporting-info>

## What is a fragment

A fragment is any piece of text that might survive into the final article. It must be _readable by the author_ (the author can tell what it means), but it does not need to define its terms or be comprehensible to a cold reader. The bar is "is this a piece of good writing?", not "is this a self-contained argument?"

Fragments are deliberately heterogeneous. Examples of what could be a fragment:

- A sharp sentence you'd want to deploy somewhere but don't yet know where.
- A claim with a one-line justification.
- A vignette: a thing that happened, a code snippet, a scenario, an analogy.
- A half-thought: "something about how X feels like Y, work this out later."
- A quote, a piece of dialogue, an overheard line.
- A list of related observations that hang together by feel.
- A complaint, a confession, a punchline.
- A **leading word**: a compact metaphor or coinage the whole piece can hang on (one term that names the idea, the way _tracer bullets_ or _fog of war_ names a whole pattern).

Of these, the leading word is the most valuable fragment to land. It is load-bearing: name the right one in explore and it shapes the structure, the transitions, and the title later, paying dividends through the entire exploit phase. When the conversation circles a recurring idea, push to coin a word for it.

The novelist's diary is the model: years of unstructured noticings that later get mined for raw material. Fragments are noticings.

## File format

```markdown
# Working title

A first fragment lives here.

It can be multiple paragraphs. It can include lists, code, quotes: whatever
shape the fragment naturally takes.

---

A second fragment.

---

> A quoted line that the user wants to keep around.

A reaction to it.

---

- A cluster of related observations
- That hang together by feel
- And want to be near each other
```

Fragments are separated by a horizontal rule (`\n---\n`). No headings inside the body. No tags. No order beyond the order they were added.

## Writing rhythm

Append silently. Don't ask permission for each fragment. Mention what you added in passing ("adding that"), but don't interrupt the conversation with save dialogs.

Before every write: re-read the file from disk. The user may have edited, reordered, or deleted fragments between turns, so preserve their changes. Never overwrite the file; only append (or, if the user asks, edit a specific fragment in place).

The user can say "cut the last one", "rewrite that one sharper", "merge those two" at any time. Treat those as first-class instructions.

</supporting-info>

---

## Adendo Olympus — auditoria 2026-12-03 (lote 13, ficha local v1.0.1)

Skill importada de mattpocock/skills; corpo original preservado sem edições — este adendo só declara a ficha SKILL MODE que o corpo não traz.

- **ID/versão:** writing-fragments (importada); ficha local v1.0.1 (2026-12-03). Status: DOCUMENTED — sem uso real registrado no ambiente do Felipe; esta auditoria não promove a TESTED.
- **Propósito:** fase *explore* da escrita — minerar fragmentos brutos (frases, vinhetas, meios-pensamentos, *leading words*) em conversa de grilling, sem impor estrutura nenhuma.
- **Quando usar:** no início de um texto, quando ainda não há forma — só matéria-prima. **Quando NÃO usar:** pra estruturar, montar outline ou redigir o artigo final — isso é a fase *exploit*, que o corpo atribui a "uma skill separada" **sem nomeá-la; nenhuma skill de exploit/estruturação de escrita está instalada localmente** com esse papel (a `grilling`, citada indiretamente pelo método de entrevista, está instalada).
- **Entradas:** o tema/assunto da conversa e o caminho do arquivo markdown de fragmentos (perguntado uma vez se não for passado).
- **Saídas:** um único arquivo markdown — H1 com título de trabalho + fragmentos separados por `---`, na ordem em que surgiram, sem metadados, TOC ou datas.
- **Ferramentas e permissões:** escrita **append-only** no arquivo que o usuário escolheu; reler o arquivo do disco antes de cada escrita e preservar edições do usuário (nunca sobrescrever; edição pontual só a pedido). Nenhuma ferramenta externa, nenhuma rede. Coerência conferida: o frontmatter `disable-model-invocation: true` bate com o `agents/openai.yaml` (`allow_implicit_invocation: false`) — a skill só roda por invocação explícita.
- **Limites honestos:** o corpo não traz critérios de aceite formais nem fontes — a régua declarada é subjetiva por desenho ("is this a piece of good writing?", legível pelo autor, não por um leitor frio); fragmento bom aqui pode não sobreviver à fase exploit, e isso é esperado, não defeito.
- **Changelog da auditoria (2026-12-03):** lote 13 — corpo íntegro e coerente (definição de fragmento, formato de arquivo, ritmo append-only com releitura prévia); adicionado este Adendo com a ficha SKILL MODE ausente (ID/status, usar/não usar, entradas, saídas, ferramentas/permissões, limites) e a sinalização da skill de exploit não nomeada/não instalada. Nenhuma promoção a TESTED.
