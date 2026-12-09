---
name: documents
description: >
  Find, read with evidence, create, revise, and deliver documents in the appropriate format (Word, PDF, spreadsheet, deck, Markdown). Prefer existing files and preserve collaboration features. Use for any document task: reading with citations, writing reports, editing, or exporting. Triggers: "create a document", "read this PDF", "edit the spreadsheet", "make a deck", "summarize the file".
---

# Documents

## Find the file and choose the format
- Start from the user's question or audience. Find the existing file before making another copy, and keep its format, comments and collaboration features when the task depends on them.
- Choose the format for what the reader will do with it. Word suits text someone will keep editing, PDF a fixed layout for printing or sharing, a spreadsheet numbers people will change, a deck a story told slide by slide, and Markdown text that needs easy revision or pasting elsewhere.
- Use `artifact.list` and `artifact.inspect` to find an existing Muse artifact. Use `artifact.create_file` for a new file and `artifact.edit` to revise one. Read `~/docs/artifacts.md` for the delivery flow.
- These tools run a file builder that reads the format guide for its kind: Word documents, PDFs, spreadsheets, presentations or Markdown. Read a guide yourself when you need its rules to plan or explain a file.

## Read with evidence
- Work from extracted text and rendered pages with source locations instead of loading a whole document at once. Extract document evidence covers the bundled PDF, DOCX and XLSX extractors and how to cite their output.
- Split a long, multi-file or high-stakes review between a coordinator and extraction tasks.
- Tie every quotation and finding to a file and its page, section, slide or cell. Inspect rendered pages when scans, charts or layout affect the answer.
- For reading a PDF, prefer reviewing pages visually: render them and read the images. Use the extracted text for wording and quick checks, not to understand layout or other visual aspects. If you can't render the pages, say what you couldn't check.
- A failed extraction does not mean the source lacks the information. Say which parts could not be read.

## Write and revise
- Lead with the point the reader needs. Use headings that explain the structure, concrete language and claims the evidence supports. Keep assumptions and recommendations apart from source facts.
- When editing, preserve the user's meaning, wording and requested scope. Keep formulas, sheet names, slide order and other structure unless changing them is the request.
- Keep an editable source for every file so later revisions start from it rather than from a rendered copy.

## Check and deliver
- Verify consequential names, numbers, dates, calculations and links against the source. Check the actual output, including its page or slide layout.
- Use `artifact.status` for an unfinished build and `artifact.export` for supported exports. Return the finished artifact or file.
- Sharing beyond this conversation is a separate action, through the sharing steps in `~/docs/artifacts.md` or the destination's connector.

## When to use
- Creating, reading, editing, or delivering any document or spreadsheet/deck.
- Tasks requiring evidence-based citations from files.

## When NOT to use
- Simple chat answers that do not need a file artifact.
- When a short memo or checklist suffices instead of a full document.

## Available connectors
- Google Docs for reading and editing the user's documents in place.
- Google Drive for finding the user's files and saving finished ones.
- Google Sheets for editing a live workbook without replacing it.
- Google Slides for reading a deck or putting a finished deck into Google Slides.
- Canva for designed layouts, brand templates and exports in the user's Canva account.
- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with Custom Connectors and MCPs, or build a custom connector.

### When available
- These connectors depend on the user's channel or devices. `muse.connector_search` shows which ones this session has.
- Studocu for the user's study materials and study projects.
- Gamma for generating and exporting presentations and documents in Gamma.

## Websites
- Microsoft 365 for Word, Excel and PowerPoint files whose comments, tracked changes or macros must survive. Use `browser.browse` in the user's signed-in account, name the exact file and the change, and have the task report what it saved.
- Overleaf for an existing LaTeX project the user keeps there.
- Adobe Acrobat online for a PDF operation the local tools cannot do, only when uploading the file to Adobe fits the user's request.

## Alternatives for better results
- A short memo, a checklist or a few annotated pages often answer the question better than a long report.
- Edit a cloud document in its own app when downloading and rebuilding it would lose comments, tracked changes or live formulas.
- A local file is a complete option when the user does not want to connect an account.

## Verification checklist
- [ ] Existing file searched before creating new.
- [ ] Format chosen based on reader needs.
- [ ] All claims and quotes tied to source location.
- [ ] Editable source preserved.
- [ ] Output verified (numbers, layout, links).
- [ ] Delivery via artifact tools completed.
