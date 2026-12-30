---
name: documents
description: "Find, read with evidence, create, revise and deliver documents in the appropriate format (Word, PDF, spreadsheet, deck, Markdown). Prefer existing files and preserve collaboration features. Use for any document task: reading with citations, writing reports, editing or exporting. Triggers: 'create a document', 'read this PDF', 'edit the spreadsheet', 'make a deck', 'summarize the file'."
type: workflow
lifecycle: active
---

# Documents

Find existing files first. Choose the format the reader will actually use. Tie every claim to a source location. Deliver an editable artifact.

## When to use
- Creating, reading, editing or delivering any document, spreadsheet or deck.
- Tasks that require evidence-based citations from files.

## When NOT to use
- Simple chat answers that do not need a file artifact.
- When a short memo or checklist is sufficient.

## Find the file and choose the format
- Start from the user's question and audience. Search for an existing file before creating a copy. Preserve its format, comments and collaboration features when the task depends on them.
- Choose format by what the reader will do: Word for continued editing, PDF for fixed layout, spreadsheet for numbers people will change, deck for a slide-by-slide story, Markdown for easy revision or pasting.
- Use `artifact.list` and `artifact.inspect` to locate Muse artifacts. Use `artifact.create_file` for new files and `artifact.edit` to revise. Read `~/docs/artifacts.md` for the delivery flow.

## Read with evidence
- Work from extracted text and rendered pages with source locations. Do not load an entire long document at once.
- Tie every quotation and finding to file + page/section/slide/cell. Inspect rendered pages when scans, charts or layout matter.
- For PDFs, prefer visual review of rendered pages. Use extracted text for wording checks only. If rendering fails, state what could not be checked.
- A failed extraction does not mean the information is absent. Report which parts could not be read.

## Write and revise
- Lead with the point the reader needs. Use explanatory headings, concrete language and claims the evidence supports. Keep assumptions and recommendations separate from source facts.
- When editing, preserve the user's meaning, wording and requested scope. Keep formulas, sheet names, slide order and structure unless changing them is the request.
- Always keep an editable source so later revisions start from it, not from a rendered copy.

## Check and deliver
- Verify consequential names, numbers, dates, calculations and links against the source. Check the actual output layout.
- Use `artifact.status` for unfinished builds and `artifact.export` for supported exports. Return the finished artifact.
- Sharing outside this conversation is a separate action via the steps in `~/docs/artifacts.md` or the destination connector.

## Available connectors
- Google Docs, Drive, Sheets, Slides and Canva for in-place work.
- Use `muse.connector_search` to discover others.

## Verification checklist
- [ ] Existing file searched before creating new
- [ ] Format chosen based on reader needs
- [ ] All claims and quotes tied to source location
- [ ] Editable source preserved
- [ ] Output verified (numbers, layout, links)
- [ ] Delivery via artifact tools completed

## Common pitfalls
- Creating a new file when an existing one should be edited.
- Losing comments, track changes or collaboration features by converting formats unnecessarily.
- Making claims without tying them to specific source locations (page, cell, slide).
- Delivering only a rendered PDF when the user needs an editable source.
- Ignoring layout or visual issues in rendered documents.

## Changelog
- 1.1 (2026-12-30): Added Common pitfalls section. Poseidon daily audit.
