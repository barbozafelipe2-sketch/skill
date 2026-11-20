---
name: manual-129-layout-composition
description: "Manual interno Olympus: Layout & Composition. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1n8aruIYcplE2gnie3EwkxRS3IJWlM8I-/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

# Layout & Composition

## Why it matters

Layout is where Felipe's projects stop being a pile of good assets and become a product. The Olympus Adventures workbook is 56 interior pages at US Letter, and its geometry is not a matter of taste: an audited production blueprint fixes the trim size, the margins, and which edge binds on odd and even pages. A layout decision that ignores that blueprint does not produce an ugly page; it produces a page that cannot be printed, or a reprint bill. The same discipline applies at smaller scale to Hercules Hub post art and to every document Hermes delivers: the reader should feel the structure without ever noticing it. Because Hermes composes pages programmatically — HTML and CSS rendered through WeasyPrint — layout principles have to be expressed as explicit rules and measurements, not as eyeballing. A principle that cannot be written as a number or a rule will drift between page 3 and page 53.

There is a second, quieter reason layout matters in a workbook specifically: the page is a workspace, not a poster. A child writes, traces, circles, and points on it, often with a parent guiding a finger. Layout decides where the hand goes, in what order the eye travels, and whether the activity's answer can physically fit in the space provided. A beautiful page whose tracing path is too narrow has failed at its only job. Layout in Felipe's flagship product is therefore ergonomics before it is aesthetics.

## Core principles

- **Geometry before decoration.** Trim size, margins, and binding come first; every aesthetic choice happens inside them.
- **Margins are functional, not empty.** The binding edge needs more room because part of the page disappears into the spine; safe margins keep content out of the trim and gutter danger zones.
- **One primary element per page.** Each page has a single dominant image, question, or activity. Everything else is subordinate in size, weight, or position.
- **Alignment creates order.** Elements snap to a shared grid and to each other. Near-misses — edges almost aligned — read as errors, not as freedom.
- **Proximity groups meaning.** Related items sit close; unrelated items are separated by clear space. Readers group by distance before they read a single word.
- **White space is structure.** The border and the gaps are what let a five-year-old's eye find the one thing the page asks for.
- **Consistency is a feature.** Repeated elements — footer, page number position, header treatment — stay identical across the series so returning readers navigate by habit.
- **Compose spreads, not pages.** In a bound book the unit the reader sees is two facing pages, and the binding side alternates. Layout that ignores the spread breaks at the gutter.
- **The eye path is designed, not hoped for.** Every page has an intended order — where the eye lands first, where it goes second, where it rests last. Size, contrast, position, and the characters' own gaze direction are the steering tools; if the path is not chosen, it happens anyway, badly.
- **Rhythm across pages is part of the layout.** A 56-page book alternates density — a rich story page, then an open activity page — so the reader's effort rises and falls. Uniform density at any level exhausts: all-dense is homework, all-empty is filler.
- **Templates encode decisions so attention can go to content.** When the grid, furniture, and page types are fixed, the producer's judgment is spent on the one thing that differs per page — the activity itself. Layout freedom is spent where it earns, never on re-deciding margins.

## Step-by-step playbook

1. **Lock the geometry.** Take trim size, margins, and binding side from the governing production document before drawing anything. For the workbook: US Letter, 0.75 in on the binding edge, 0.625 in elsewhere, odd pages binding left and even pages binding right.
2. **Build the grid.** Derive columns and a spacing rhythm from the trim size. Keep the rhythm coarse enough that a program can apply it identically on every page.
   - Quality check: the grid is expressed as numbers in the production template, not as a visual habit. If a second producer cannot rebuild the same page from the template alone, the grid is not finished.
3. **Place the non-negotiables.** Footer, page number, and series furniture go in first, in the same position on every page, overlapping nothing.
4. **Assign page types.** Story page, activity page, coloring page, and answer page each get a template: where the art sits, where the instruction sits, where the child writes.
   - Decision point: a page that wants to be two types at once (story plus a full activity) is split or simplified. Hybrid pages are where instructions get missed and workspaces shrink.
5. **Compose inside the template.** Place the primary element, then supporting elements in descending order of importance, all snapped to the grid.
   - Quality check: the workspace test — trace the activity's physical action with a real pencil on the proof (circle the group, trace the path, write the name). If the hand collides with art, text, or the gutter, the composition fails regardless of how it looks.
6. **Check the spread.** View odd and even pages as pairs: gutters clear, margins mirrored correctly, no essential element crossing or hugging the binding.
   - Quality check: also check the spread's balance — two dense pages facing each other feel like a wall; the rhythm principle may require swapping page order or lightening one side.
7. **Proof at final size.** Export at production resolution and inspect at 100%. Layout flaws invisible in a thumbnail — a margin off by a few points, a wandering footer — are exactly the ones print exposes.
8. **Run the distance test.** View the proof at arm's length and then across the room: at distance, only the primary element and the page's structure should read. If two elements compete at distance, subordination failed and sizes or contrast change.

## Checklist

- Trim size and margins match the governing production document exactly
- Binding side is correct for the page's parity (odd left, even right)
- Every element sits inside the safe margins
- One clearly dominant element per page; eye path lands, travels, and rests as designed
- All edges align to the grid or to another element
- Footer, page ID, and page number are in the series-standard position
- Page type matches its template (story, activity, coloring, answer); no hybrid pages
- Workspace test passed with a real pencil: the activity's physical action fits the space
- The spread was checked as a pair, not as single pages, including density balance
- Export is at full production resolution and proofed at 100% and at distance

## Worked example

Book 01 of Olympus Adventures was composed under the audited blueprint: US Letter pages, no bleed on the interior, a deliberate white border, and mirrored margins so the binding edge always carries 0.75 in. Each page carries the series footer — the page ID, a gold rule with a Greek-key detail, and the page number — in a fixed position, giving all 56 pages a single navigational rhythm. The art was generated text-free and placed inside the grid; all words were typeset as real text in HTML/CSS and rendered via WeasyPrint to 2550×3300 masters. The practical payoff came later: when the print-resolution audit flagged the interior images, the layout itself did not have to be redone. The grid, margins, and text were resolution-independent, and only the art layer needed rebuilding from editables. Layout done as rules survives asset replacement; layout done as a flattened picture does not.

The spread discipline earned its keep in a subtler way. Because odd and even pages bind on opposite sides, a naive single-page template would have put every activity's working area at the same distance from the gutter — safe on odd pages, cramped on even ones. The mirrored-margin system meant the workspace test could be run identically on both parities and pass on both. It is the kind of correctness nobody praises and everybody benefits from: a child never discovers that left-hand pages are harder to write on than right-hand pages, because the geometry already answered the question.

A variation at small scale — Hercules Hub post art. A feed image is a one-page "book" with no binding, but the same principles compress into it: one primary element (the exercise or the dish), the logo and title in fixed positions, alignment doing the organizing, and white — here black — space giving the eye its path. The posts approved fastest were the ones composed from the template; the ones that wandered were the ones composed freehand. Layout as rules is faster than layout as taste, at every scale Felipe produces.

## Templates & cheat sheet

**Page-type templates (workbook).** Story page: full-width art zone above, text block below, footer fixed. Activity page: instruction line at the top in the text zone, working area in the middle, nothing print-critical inside the binding margin. Coloring page: line art centered, with the widest white border of any type.

**Measurements that recur.** Trim 8.5 × 11 in; binding margin 0.75 in; other margins 0.625 in; masters 2550 × 3300 px.

**Reading-order rule.** Primary element largest and highest-contrast; instruction before workspace; the reward element (star, character reaction, completion cue) last in the eye path.

**Spread check card, per pair:** parity and binding side correct on both pages · gutters clear on both · density balanced across the pair (one page may rest) · no element's meaning depends on the facing page unless designed as a spread · footers aligned as a pair.

**Composition triage, when a page feels wrong:** (1) Is there one primary element? (2) Does anything sit outside safe margins? (3) Are edges aligned or clearly unaligned — never almost? (4) Is the workspace big enough for the hand? Fix in this order; most "wrong" pages fail at step 1.

## Common mistakes

- Designing single pages and discovering at proof stage that the gutter eats the art on even pages
- Letting a generated image dictate the layout, so every page has a different structure
- Baking words into the artwork, which makes text uneditable and untranslatable
- Treating the white border as wasted space and pushing content toward the trim
- Placing the footer or page number freehand, so it wanders across the series
- Approving layout from thumbnails, where a few points of misalignment are invisible
- Composing for the eye and forgetting the hand — fix: the pencil workspace test in step 5 is a gate, not a suggestion
- Two facing pages at maximum density — fix: the spread check includes rhythm; swap or lighten before proof
- Almost-aligned edges — fix: snap to the grid or separate decisively; the reader reads a near-miss as a mistake because it is one

## Going deeper

- The grid's real power in a programmatic pipeline is regression safety: because every page is generated from the same template code, a fix to the footer or the margins propagates to all 56 pages at once — and so does a bug. Template changes are therefore versioned and re-proofed on a sample of page types (one story, one activity, one coloring, one answer page) before the full book is re-rendered.
- Eye-path steering with characters: a character's gaze and pointing hand are layout elements. A character looking toward the activity pulls the child's eye with it; a character looking out at the reader is a pause point, best used at the instruction. Direction briefs for art therefore specify gaze direction as composition, not as expression trivia.
- Edge case — the full-bleed temptation: covers and special pages may bleed, but the workbook interior's white border is a deliberate system (margin safety, home-print friendliness, visual calm). Mixing bleed interior pages into the system for variety breaks the rhythm and the print geometry; variety belongs inside the frame, not in the frame's rules.
- Edge case — answer pages and adult-facing layouts: the answer key's reader is an adult scanning, so its template inverts the child rules (denser, smaller, list-driven). The system holds both templates because page types were assigned per reader task, not per book section — the governing variable is always who uses the page and how.
- Accessibility in layout: sufficient size and contrast (see Typography and Color Theory), targets big enough for developing motor control, and no essential instruction carried by position alone across the gutter. Layout accessibility is mostly the workspace and eye-path principles taken seriously.

## Sources

- Josef Müller-Brockmann, *Grid Systems in Graphic Design* — the standard reference for grid construction
- Timothy Samara, *Making and Breaking the Grid* — grid application and deliberate deviation
- Robin Williams, *The Non-Designer's Design Book* — contrast, repetition, alignment, and proximity for non-specialists
- Jan Tschichold, *The New Typography* — asymmetric layout and clarity principles
- Adobe InDesign product documentation — master pages, margins, and grid mechanics in professional tooling
- Amazon KDP Help, print formatting guides — trim, margin, and gutter requirements for print-on-demand

## Tested vs hypothesis

**Tested:** the workbook geometry, mirrored binding margins, fixed series footer, and the HTML/CSS-to-WeasyPrint composition pipeline produced the complete 56-page Book 01 interior, and the layout layer survived an asset-level audit unchanged. **Hypothesis:** that stricter grid discipline measurably improves how reliably young children complete activity pages in order — plausible from the design literature, but Hermes has no completion data from real readers yet, so it remains a design preference, not a claim.


---

## Adendo de auditoria e padronização — Athena — 2026-11-17

**Manual:** MANUAL_129 — Layout & Composition (Hermes)  
**Status:** DOCUMENTADO / AUDITADO — NÃO TESTADO / NÃO CERTIFICADO.  
**Origem:** parecer de auditoria individual de Athena nos comentários deste arquivo no Google Drive (2026-11-17). O parecer é uma revisão documental, não uma validação de execução.

### Ajustes operacionais exigidos

Definir trim, bleed, gutter espelhado, safe area, hierarquia, paginação, fontes e preflight de PDF. Vincular geometria ao blueprint versionado.

- Separar claramente fatos comprovados, decisões históricas, cenários planejados e hipóteses ainda não verificadas.
- Registrar fonte oficial, data de consulta, versão do fornecedor e evidência reproduzível para afirmações que mudam com o tempo.
- Não criar contas, publicar ofertas, gastar, contratar ou alterar ativos públicos sem autorização explícita.
- Aplicar isolamento entre projetos, mínimo acesso necessário, tratamento seguro de dados e controle de custos.

### Contrato de ferramenta a implementar

**Entrada mínima:** `task_id`, `actor_id`, `project_id`, `source_artifacts`, `constraints`, `authorized_tools`, `approval_required`, `budget_limit`, `version`.

**Saída mínima:** `status`, `output_artifacts`, `evidence`, `validation`, `cost`, `limitations`, `next_action`.

**Estados possíveis:** `PLANNED`, `BLOCKED`, `READY_FOR_REVIEW`, `TESTED`, `FAILED`; nunca confundir documentação com capacidade instalada. Toda ação externa requer autorização verificável e trilha de auditoria.

### Teste de aceite pendente (não executado)

Páginas pares e ímpares devem manter gutter correto; imagem de baixa resolução reprova.

### Pendências para certificação

- Definir schemas de entrada e saída e adaptadores específicos das plataformas utilizadas.
- Validar fontes oficiais datadas, licenças, direitos, permissões e custos reais.
- Executar cenários positivos, negativos e de falha em sandbox, registrando resultados verificáveis.
- Submeter a revisão independente e aprovação humana antes de publicação, contratação ou compra.

**Integridade:** o texto anterior deste manual foi preservado integralmente, e este adendo incorpora o parecer individual. Nenhuma skill foi instalada ou certificada por esta edição.
