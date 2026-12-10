---
name: knowledge-organization
description: "Find, update, create, and organize the user's notes across Notion, Evernote, Google Docs, Drive, Dropbox, Box, or local files. Use when the user mentions a notebook, note, document, or asks to organize, search, or add to their knowledge base."
type: workflow
lifecycle: active
---

# Knowledge Organization / Notes

## When to use
- User mentions a notebook, note, or document and needs retrieval or update.
- Creating a new note worth keeping or organizing a collection of notes.
- Searching across connected note services before answering or creating.

## When NOT to use
- Task tracking only — use Task Management skill.
- Creating a second copy of an existing note when the original should be updated.
- Permanent deletion or notebook deletion without explicit user confirmation (especially in Evernote).

## Find the user's notes first
- When the user mentions a notebook, note or document, look where they keep notes before answering or creating anything. That may be Notion, Evernote, a Google Doc, a file in Google Drive, Dropbox or Box, or a local note. Ask one short question when several places are plausible.
- Search by title and likely words, then try variants and other locations if the first search misses. Local files say nothing about what a connected account holds.
- If the note still cannot be found, say where you looked before offering to create one.

## Add to existing notes
- Read the current note before changing it, and follow its structure, such as dated entries, headings or a running list.
- Add to the record the user named. A new local file does not fulfill a request to update an existing notebook.
- Keep IDs, links and sharing intact where the app allows, and avoid creating a second copy of the same note.

## Write a note worth keeping
- Give it a clear title, the date, a short summary and links to its sources. Keep quoted text apart from the user's own words, and put action items where the user tracks tasks.
- When the user does not want to connect an app, a Markdown file under `~/workspace/notes/` works well. Tell them where you saved it.

## Organize a collection
- Organize around how the notes will be used, such as by project, topic or decision. Keep current guidance apart from history and unresolved ideas.
- Look at a few representative notes before reorganizing, and keep a structure that already works for the user. Show the proposed structure first for a large change.
- Keep moving, copying, trashing and permanent deletion distinct. After an interrupted change, check what was saved before repeating it, then verify the main links and share them.

## Available connectors
- Notion for pages and databases in the user's Notion workspace.
- Google Docs for reading and editing notes kept as Google documents.
- Google Drive for finding notebooks and documents saved in Drive.
- Evernote for searching notebooks and for adding, editing, moving, tagging, trashing and restoring notes.
- Dropbox for notes and documents stored as files in Dropbox.
- Box for notes and documents in a Box workspace.
- Use muse.connector_search to find other connectors and muse.skill_search to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with Custom Connectors and MCPs, or build a custom connector.

### When available
- These connectors depend on the user's channel or devices. muse.connector_search shows which ones this session has.
- Readwise for the user's reading highlights and saved articles.
- Studocu for study materials, courses and study projects.

## Websites
- Use browser.browse for a notes app without a connector, signed in to the user's account. Tell it which notebook and page to open and what to add or find, and have it confirm the saved text.
- OneNote for notebooks in a Microsoft account.
- Google Keep for quick notes and lists in a Google account.
- iCloud Notes for Apple Notes.
- Confluence for a team's wiki pages, through the team's own Confluence site.
- Evernote only to share notes, delete notebooks or delete notes permanently, which the Evernote connector cannot do. Get the user's yes first.

## Alternatives for better results
- A linked index note, or a few consistent titles and tags, often fixes retrieval without a large migration.
- An export can be enough for analysis without moving the originals.
- Ask how the user expects to find a note later when choosing between folders, tags and titles.

## Verification checklist
- [ ] Searched existing locations before creating new note
- [ ] Existing note read and structure preserved on update
- [ ] New note has title, date, summary, and source links
- [ ] No unintended second copies or broken links/sharing
- [ ] Organization proposal shown for large changes; deletions confirmed
