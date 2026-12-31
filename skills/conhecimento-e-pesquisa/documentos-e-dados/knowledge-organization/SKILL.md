---
name: knowledge-organization
description: "Find, update, create and organize the user's notes across Notion, Evernote, Google Docs, Drive, Dropbox, Box or local files. Use when the user mentions a notebook, note, document or asks to organize, search or add to their knowledge base. Triggers: 'find my note', 'add to the notebook', 'organize these notes', 'search my knowledge base', 'update the note'."
type: workflow
lifecycle: active
version: 1.2
---

# Knowledge Organization / Notes

Search existing locations first. Update the note the user named. Never create a second copy when the original should be edited. Confirm permanent deletion.

## When to use
- User mentions a notebook, note or document and needs retrieval or update.
- Creating a new note worth keeping or organizing a collection of notes.
- Searching across connected note services before answering or creating.

## When NOT to use
- Task tracking only — use the Task Management skill.
- Creating a second copy of an existing note when the original should be updated.
- Permanent deletion or notebook deletion without explicit user confirmation (especially in Evernote).

## Find the user's notes first
- When the user mentions a notebook, note or document, look where they keep notes before answering or creating anything. Possible locations: Notion, Evernote, Google Docs, Drive, Dropbox, Box, or local files. Ask one short clarifying question when several places are plausible.
- Search by title and likely words, then try variants and other locations if the first search misses.
- If the note still cannot be found, state where you looked before offering to create one.

## Add to existing notes
- Read the current note before changing it and follow its structure (dated entries, headings, running list).
- Add to the record the user named. A new local file does not fulfill a request to update an existing notebook.
- Preserve IDs, links and sharing where the app allows. Avoid creating a second copy of the same note.

## Write a note worth keeping
- Give it a clear title, the date, a short summary and links to its sources. Keep quoted text separate from the user's own words. Place action items where the user tracks tasks.
- When the user does not want to connect an app, save a Markdown file under `~/workspace/notes/` and tell them the path.

## Organize a collection
- Organize around how the notes will be used (project, topic, decision). Keep current guidance separate from history and unresolved ideas.
- Examine a few representative notes before reorganizing. Preserve a structure that already works. Show the proposed structure first for large changes.
- Keep moving, copying, trashing and permanent deletion distinct. After an interrupted change, verify what was saved before repeating it.

## Verification checklist
- [ ] Searched existing locations before creating new note
- [ ] Existing note read and structure preserved on update
- [ ] New note has title, date, summary and source links
- [ ] No unintended second copies or broken links/sharing
- [ ] Organization proposal shown for large changes; deletions confirmed

## Armadilhas comuns
- Criar nota nova em vez de atualizar a existente nomeada pelo usuário.
- Não buscar em múltiplos locais antes de declarar que não existe.
- Reorganizar coleção grande sem mostrar proposta primeiro.
- Confundir mover/copiar/lixo com exclusão permanente.
- Misturar citações com palavras do usuário sem separação clara.

## Changelog
- 1.2 (2026-12-31): Adicionada seção Armadilhas comuns; version e triggers expandidos. Procedimento e checklist preservados.
- 1.1: Estrutura inicial sólida com when/when not e regras de não-duplicação.
