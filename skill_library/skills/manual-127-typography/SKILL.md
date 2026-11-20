---
name: manual-127-typography
description: "Manual interno Olympus: Typography. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1YzlwPTWO6h5BNMfkJ6ivhODL4ln8n07j/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

# Typography

## Why it matters

Most of what Felipe sells is read: workbook pages a 5-year-old traces and a parent reads aloud, saga prose, captions, covers, sales pages. Typography is the difference between a page a child can actually work on and one that merely looks nice in a thumbnail — letterforms, size, spacing, and line length decide whether the reader's eye moves easily or fights the page. It is also half of brand identity: the same display lettering on every Olympus Adventures cover is what makes volume 7 recognizable as belonging with volume 1. This manual sets how Hermes chooses, sets, and checks type across Felipe's print and screen work.

Typography is invisible when it works, which is why it is so often under-budgeted. Nobody praises the line-height of a workbook page; a child simply finishes the activity instead of abandoning it, and a parent reads the answer key without squinting and trusts the product a little more. In Felipe's operation, where a parent's trust converts into a club subscription and a grandparent's confidence converts into a gift purchase, those invisible decisions are revenue decisions wearing a design costume.

## Core principles

- **Legibility before personality.** Display type may carry character; body type's only job is to be read without effort. When the two conflict, legibility wins.
- **Early readers need more room.** For ages 4–7: larger sizes, generous line-height, clear letterforms (single-story *a*, unambiguous *I/l/1*), short line lengths, and no condensed or decorative faces for instructional text.
- **Hierarchy is information.** Size, weight, and space tell the reader what is title, instruction, story, and answer before a word is read. If everything shouts, nothing is heard.
- **One system per brand.** A display face and a body face per brand, used consistently (see Brand Identity); novelty faces are for single words at most, never paragraphs.
- **Print and screen are different settings.** Print is fixed: what is set is what ships. Screen reflows: sizes must survive the smallest target device — for Felipe, Lorenzo's tablet and a parent's phone.
- **Real text, set late.** In generated artwork, lettering is unreliable; educational and cover text is set as real type in layout, never baked into a generated image.
- **Spacing is typography too.** Margins, paragraph gaps, and the white space around a text block are set with the same deliberateness as the letters themselves; a well-chosen face in a cramped block still fails. Space is what lets a child's finger, a parent's eye, and a pencil share the same page.
- **The reader's task outranks the designer's grid.** In a workbook, text must leave room for the work — tracing, circling, writing a name. A text block placed where a hand needs to be is a typography error, however beautiful the setting.
- **Consistency of small conventions is a trust signal.** Quote style, number style, capitalization habits, and punctuation conventions, repeated identically across 56 pages, read to a parent as professionalism. One inconsistency is a typo; five are a quality judgment.

## Step-by-step playbook

1. **Classify the text.** Display (cover titles, headings), instructional (activity instructions), narrative (story prose), functional (page numbers, answer keys, captions). Each class gets its own settings.
2. **Pick from the brand's locked pair.** Display face for titles; body face for everything read at length. Check the face includes the characters the language needs (PT accents, EN, ES) before committing.
   - Quality check: set one test paragraph containing the hardest characters the brand will meet — accented capitals, curly quotes, the child's name with its real letters — and inspect it before the face is adopted. A missing glyph discovered on page 40 is a production incident.
3. **Set sizes by reader, not by taste.** Early-reader instructional text starts large and is tested on the printed page at arm's length by an adult simulating the child's distance — the proof print is the judge, not the screen zoom.
4. **Set line-height and spacing deliberately.** Workbook body text runs a line-height around 1.8 in production — loose enough for tracing, circling, and a child's finger tracking the line. Adult prose sits tighter per standard practice. Letterspacing stays at default for body text; hand-lettered display may be tracked by eye.
   - Decision point: when an activity needs the child to write *inside* the text block (a name, a traced word), the line-height is set by the pencil, not the paragraph — measure against a real child's letter height on the proof.
5. **Cap the line length.** Short lines for children (a handful of words), comfortable measures for adult prose; justified text is avoided for early readers — ragged right keeps word spacing even and tracking easier.
6. **Compose the page grid.** Margins, binding side, and safe zones are set per the production geometry first; type blocks live inside them (see Design for Print practices in the workbook blueprint).
7. **Apply the small conventions.** Series quote style (double curly quotes), punctuation, capitalization, and number conventions are set once in the production template so every page inherits them instead of re-deciding them.
8. **Proof at final size, on paper.** Print the proof, check hierarchy at a glance, letterform clarity, and that no text sits where a child must write. Fix settings, not symptoms.
   - Quality check: the three-second test — glance at the proof for three seconds, look away, and state what the page asks the child to do. If the hierarchy did its job, the answer is instant; if not, the settings change, not the wording.

## Checklist

- Text classified (display / instructional / narrative / functional) before setting
- Only the brand's locked typefaces used; full PT/EN/ES character support verified with a worst-case test paragraph
- Early-reader text: large size, line-height ≈1.8, short lines, ragged right
- Text blocks leave room for the reader's hand and pencil where the activity requires it
- Display lettering set as real type in layout — never baked into generated art
- Hierarchy readable at a glance on the proof (title > instruction > body); three-second test passed
- Page proof printed at final size and checked before approval
- Quote style and punctuation conventions consistent (series style: double curly quotes), inherited from the production template

## Worked example

Olympus Adventures Book 01 is set in Fredoka across all 56 pages: a rounded geometric face whose letterforms stay friendly without becoming a novelty font, legible for the 5-year-old reader and consistent with the series' rounded visual language. Instructional and story text run at a line-height of about 1.8 in the production files, giving tracing and circling room inside the text blocks. The cover runs the opposite end of the system — display lettering as architecture: OLYMPUS in gold with the temple mark, ADVENTURES in silver, the title on an open-book plaque inside the navy Greek-key frame — set as typography in the design file, so the same system reproduces exactly on every volume. Hermes' HTML-to-PDF page pipeline exists precisely to honor the "real text, set late" rule: art is generated text-free, and every word a child reads is real, editable type.

The answer key pages show the system serving the other reader. The parent's text is functional class: smaller, tighter, and denser than anything the child sees — correctly, because the adult is scanning for one answer, not learning to read. The production audit's rewrite of the key in plain adult language only works because the typography already separates the two audiences: child text performs warmth and clarity, adult text performs efficiency, and neither borrows the other's settings. One book, two typographic contracts, both kept by the classification step.

A variation — the same discipline on screen. The club's digital pages and the channels' captions obey the print system's spirit under screen rules: sizes are checked on the smallest real device (a parent's phone, Lorenzo's tablet), line lengths shorten further because the screen is narrower than the page, and nothing essential rides on hover or fine print. The hierarchy ladder survives the move intact — title, instruction, body, functional — because the ladder is a reading contract, not a paper habit.

## Templates & cheat sheet

**Setting defaults (starting points, proof decides):** early-reader body — large size, LH 1.8, ragged right, ≤ ~6 words/line · adult prose — standard book sizes, LH ~1.4–1.5, justified or ragged per house style · display — set by eye, tracked manually, proofed at arm's length.

**Letterform watchlist for early readers:** single-story *a* and *g* preferred · distinct I / l / 1 · open apertures · no faux-handwriting for instructions.

**Hierarchy ladder:** cover title → page title → instruction → story/body → functional small print. Each step visibly smaller or lighter than the one above.

**Page-setting order, per page:** geometry and safe zones → activity workspace reserved → display title → instruction block → story/body block → functional elements (page ID, number, footer) → conventions pass (quotes, punctuation, numbers) → proof. Setting in this order prevents the classic failure of beautiful text with nowhere for the pencil to go.

**Type audit line, per asset:** face(s) used · classes present · line-height of body class · line length of longest block · conventions checked · proof size and date. One line per page in the production file; the audit that cannot be written in one line has not been done.

## Common mistakes

- Setting type on screen at 200% zoom and approving sizes no printed page will ever show.
- Decorative faces for instructions — the child decodes the font instead of the task.
- Tight line-height in workbooks, leaving no room for the pencil work the page exists for.
- Baking titles into generated cover art, then discovering the lettering is misspelled, uneditable, and unreproducible for volume 2.
- Mixing three or four faces on one page because each element was produced separately.
- Ignoring the binding side: type drifting into the gutter disappears in the bound book.
- Adopting a face before testing its accented capitals and punctuation — fix: the worst-case paragraph in step 2, set before any page is built.
- Filling the page's white space with text because it "looks empty" — fix: in a workbook the emptiness is the workspace; the child's pencil is the missing content.
- Re-deciding conventions page by page — fix: conventions live in the template and are inherited; a deliberate change is made once, globally, and recorded.

## Going deeper

- Optical sizing and weight: many modern faces ship multiple weights and optical sizes; the setting rule is to use weight for hierarchy before size (a bold instruction at body size can outrank a light title twice its height), and to prefer the face's text optical size for body work where available. Restraint — two weights per class at most — keeps the ladder readable.
- Multilingual setting is a typography problem, not a translation afterthought: Portuguese and Spanish run longer than English in the same setting, so a layout tuned tight in English overflows in PT. Series templates are proofed in the longest language the edition will ship, and the club's trilingual ambitions are a layout constraint from page one.
- Edge case — the home-printed digital edition: parents print at "fit to page" on unknown printers, shrinking type unpredictably. The defence is margin: early-reader sizes are set with headroom, and the download's printing guide tells the parent to choose "actual size" — typography defending itself through instructions.
- Edge case — display lettering across a 12-volume series: the cover system must reproduce exactly, which is why the lettering lives in the design file as type with recorded settings, not as artwork. Any future face substitution is a series-level decision, re-proofed across a mock set of spines, never a per-volume improvisation.
- Reading research, applied modestly: early readers track lines with a finger and lose their place at line returns; generous line-height and short lines are not aesthetic preferences but mechanical aids. As the series ages up (Year 2 readers are 6+), the settings tighten gradually — one variable per volume, proofed, so returning readers feel growth rather than a redesign.

## Sources

- Ellen Lupton, *Thinking with Type* (letter, text, and grid fundamentals)
- Josef Müller-Brockmann, *Grid Systems in Graphic Design* (page structure and hierarchy)
- Robert Bringhurst, *The Elements of Typographic Style* (the reference for book typography practice)
- Jan Tschichold, *The Form of the Book* (classical book composition)
- Fredoka typeface documentation (Google Fonts) — character set and design intent for the workbook's production face
- Olympus Adventures Production Blueprint (audited) — the governing print geometry and page rules for the series

## Tested vs hypothesis

**Tested (in Felipe's operation):** Fredoka with ~1.8 line-height across Book 01's production pages, produced through the text-free-art + real-type pipeline and verified page by page (correct dimensions, editable text); display lettering set in layout for the approved cover system; the series quote-style convention (double curly quotes) carried from the selected page into later pages.

**Hypothesis:** that the same settings scale unchanged to later volumes and older readers (Year 2 ages 6+) — line-height and size will likely tighten as the audience grows, but the adjustment schedule is untested until a Year 2 page is set and proofed.


---

## Adendo de auditoria e padronização — Athena — 2026-11-17

**Manual:** MANUAL_127 — Typography (Hermes)  
**Status:** DOCUMENTADO / AUDITADO — NÃO TESTADO / NÃO CERTIFICADO.  
**Origem:** parecer de auditoria individual de Athena nos comentários deste arquivo no Google Drive (2026-11-17). O parecer é uma revisão documental, não uma validação de execução.

### Ajustes operacionais exigidos

Especificar tipografia por idade, idioma, dispositivo e impressão: tamanho físico, entrelinha, comprimento de linha, fallback e licenças. Não afirmar legibilidade sem prova física.

- Separar claramente fatos comprovados, decisões históricas, cenários planejados e hipóteses ainda não verificadas.
- Registrar fonte oficial, data de consulta, versão do fornecedor e evidência reproduzível para afirmações que mudam com o tempo.
- Não criar contas, publicar ofertas, gastar, contratar ou alterar ativos públicos sem autorização explícita.
- Aplicar isolamento entre projetos, mínimo acesso necessário, tratamento seguro de dados e controle de custos.

### Contrato de ferramenta a implementar

**Entrada mínima:** `task_id`, `actor_id`, `project_id`, `source_artifacts`, `constraints`, `authorized_tools`, `approval_required`, `budget_limit`, `version`.

**Saída mínima:** `status`, `output_artifacts`, `evidence`, `validation`, `cost`, `limitations`, `next_action`.

**Estados possíveis:** `PLANNED`, `BLOCKED`, `READY_FOR_REVIEW`, `TESTED`, `FAILED`; nunca confundir documentação com capacidade instalada. Toda ação externa requer autorização verificável e trilha de auditoria.

### Teste de aceite pendente (não executado)

Texto de atividade deve ser legível no tamanho final; glifo ausente no espanhol reprova.

### Pendências para certificação

- Definir schemas de entrada e saída e adaptadores específicos das plataformas utilizadas.
- Validar fontes oficiais datadas, licenças, direitos, permissões e custos reais.
- Executar cenários positivos, negativos e de falha em sandbox, registrando resultados verificáveis.
- Submeter a revisão independente e aprovação humana antes de publicação, contratação ou compra.

**Integridade:** o texto anterior deste manual foi preservado integralmente, e este adendo incorpora o parecer individual. Nenhuma skill foi instalada ou certificada por esta edição.
