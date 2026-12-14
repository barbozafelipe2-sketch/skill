---
name: layout-composition
description: Compose pages and assets as explicit rules and measurements — geometry and binding first, a numeric grid, fixed series furniture, one template per page type, one dominant element per page, a designed eye path, and spreads checked as pairs. Use when laying out workbook pages, covers, post art, or any delivered document; when building or changing a page template. Triggers: "layout page", "compose workbook", "grid composition", "spread check", "layout composition".
---

# SKILL-SL-069 — Layout & Composition

- **ID:** SKILL-SL-069
- **Fonte:** Skills Library (Hermes) — manual local `Layout & Composition`
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Compose pages and assets as explicit rules and measurements — geometry and binding first, a numeric grid, fixed series furniture, one template per page type, one dominant element per page, a designed eye path, and spreads checked as pairs — so a programmatically produced book (HTML/CSS rendered through WeasyPrint) stays printable, consistent across all 56 pages, and usable as a child's physical workspace, not just a picture.

## Quando usar (gatilho)
When laying out workbook pages, covers, post art, or any delivered document; when building or changing a page template; or when a composed page "feels wrong" and needs triage before proof.

## Quando NÃO usar
- Decorando antes de travar a geometria do documento de produção — decisão que ignora o blueprint gera página não imprimível ou conta de reimpressão.
- Com páginas internas full-bleed "para variar" — a borda branca do workbook é sistema deliberado; a variedade mora dentro da moldura.
- Tratando layout como imagem achatada ou com palavras embutidas na arte — layout como regras sobrevive à troca de assets; palavras nunca entram na arte.
- Afirmando que a disciplina de grid melhora a conclusão das atividades por crianças — é hipótese plausível da literatura, sem dados de leitores reais ainda.

## Entradas
- The governing production document for the product (trim size, margins, binding rules — for the workbook, the audited production blueprint)
- The page's content and its page type (story, activity, coloring, answer)
- Text-free artwork and real type to be set in layout (words are never baked into artwork)

## Saídas
- Composed pages/assets inside the locked geometry, each matching its page-type template
- A production template expressing the grid, furniture positions, and page types as numbers/rules a second producer (or the pipeline) can apply identically
- Proofs verified at 100%, at distance, and as spreads, with the pencil workspace test passed

## Procedimento
1. Lock the geometry from the governing production document before drawing anything. For the workbook: US Letter (8.5 × 11 in), 0.75 in on the binding edge, 0.625 in elsewhere, odd pages binding left and even pages binding right.
2. Build the grid: derive columns and a spacing rhythm from the trim size, coarse enough that a program can apply it identically on every page. The grid must be expressed as numbers in the production template — if a second producer cannot rebuild the same page from the template alone, the grid is not finished.
3. Place the non-negotiables first: footer, page number, and series furniture, in the same position on every page, overlapping nothing.
4. Assign page types: story page, activity page, coloring page, and answer page each get a template (where the art sits, where the instruction sits, where the child writes). A page that wants to be two types at once is split or simplified — hybrid pages are where instructions get missed and workspaces shrink.
5. Compose inside the template: place the primary element, then supporting elements in descending order of importance, all snapped to the grid — edges aligned or clearly unaligned, never almost. Run the workspace test: trace the activity's physical action with a real pencil on the proof (circle the group, trace the path, write the name); if the hand collides with art, text, or the gutter, the composition fails regardless of how it looks.
6. Check the spread, not single pages: view odd and even pages as pairs — gutters clear, margins mirrored correctly, no essential element crossing or hugging the binding, and density balanced across the pair (two dense pages facing each other feel like a wall; swap page order or lighten one side).
7. Proof at final size: export at production resolution (workbook masters 2550 × 3300 px) and inspect at 100% — layout flaws invisible in a thumbnail are exactly the ones print exposes.
8. Run the distance test: view the proof at arm's length and then across the room; at distance, only the primary element and the page's structure should read. If two elements compete at distance, subordination failed — change sizes or contrast.
9. When a page feels wrong, triage in order: (1) Is there one primary element? (2) Does anything sit outside safe margins? (3) Are edges aligned or clearly unaligned — never almost? (4) Is the workspace big enough for the hand? Fix in this order.

## Ferramentas/permissões
The programmatic composition pipeline (for the workbook: HTML/CSS rendered through WeasyPrint to 2550×3300 masters) and the governing production blueprint; template changes are versioned and re-proofed on a sample of page types (one story, one activity, one coloring, one answer page) before the full book is re-rendered.

## Limites e riscos
- Geometry before decoration: a layout decision that ignores the production blueprint produces a page that cannot be printed, or a reprint bill.
- The workbook interior's white border is a deliberate system (margin safety, home-print friendliness, visual calm) — no full-bleed interior pages for variety; variety belongs inside the frame.
- Layout done as rules survives asset replacement; layout done as a flattened picture does not — never bake words into artwork.
- Answer pages invert the child rules (denser, smaller, list-driven) because page types are assigned per reader task, not per book section.
- That stricter grid discipline measurably improves how reliably young children complete activity pages in order is a hypothesis — plausible from the design literature, but there is no completion data from real readers yet.

## Critérios de aceite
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

## Checklist de verificação
- [ ] Geometria travada antes de qualquer desenho
- [ ] Grid expresso em números no template
- [ ] Furniture na posição padrão
- [ ] Teste de lápis/workspace passado
- [ ] Spread verificado como par
- [ ] Proof a 100% e à distância

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
