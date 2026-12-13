---
name: design-for-print
description: Prepare print-ready production files (interior and wrap cover as separate PDFs matching the printer's current specification) audited for resolution at placed size, bleed, spine and fonts, and verified by an inspected physical proof before promotion. Use when preparing Olympus Adventures or any book for print-on-demand, building or rebuilding a wrap cover for a final page count, or auditing existing page art for print readiness. Triggers: design for print, print-ready PDF, wrap cover, bleed, spine width, physical proof, preflight, POD, KDP, IngramSpark.
---

# SKILL-SL-072 — Design for Print

- **ID:** SKILL-SL-072
- **Fonte:** Skills Library (Hermes) — manual local `Design for Print`
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Prepare print-ready production files — interior and wrap cover as separate PDFs matching the printer's current specification — audited for resolution at placed size, bleed, spine, and fonts, and verified by an inspected physical proof before promotion.

## Quando usar (gatilho)
- Preparing Olympus Adventures (or any book) for print-on-demand
- Building or rebuilding a wrap cover for a final page count
- Auditing existing page art for print readiness or fixing findings from a proof

## Quando NÃO usar

- Declarando um livro print-ready porque "parece certo na tela" — só contam conformidade com a spec + prova física inspecionada.
- Usando a prévia de cor da tela como referência — cores de tela imprimem mais apagadas; a prova física é a única prévia confiável de cor.
- Entregando só a capa frontal — impressão exige o arquivo wrap completo (verso, lombada e frente).
- Reutilizando spec salva de ciclo anterior — a especificação é datada; reler a documentação oficial atual da plataforma a cada ciclo de produção.

## Entradas
- Printer's current official specification (trim, bleed, margins, resolution targets, cover template for exact page count) with version/date
- Production blueprint geometry for the series
- Editable/layered source files for all pages and cover art (masters, not flattened exports)
- Final interior page count

## Saídas
- Interior PDF and single wrap-cover PDF matching the printer spec
- Per-image effective-ppi audit results
- Preflight report per PDF
- Written proof inspection findings record
- Frozen, archived production set (PDFs, editables, spec version, findings)

## Procedimento
1. Get the printer's specification first: trim size, bleed, margins, resolution targets, and the cover template for the exact page count — from the platform's official print documentation, before designing.
2. Set the document geometry. For the workbook: interior US Letter, no bleed, white border, safe margins of 0.75 in on the binding edge and 0.625 in elsewhere, binding side alternating by page parity.
3. Audit every image at placed size: effective ppi = image pixels ÷ placed inches. Anything below the printer's target gets rebuilt from editables or regenerated — not upscaled. Rebuilding from editables is the default remedy; regeneration only when no editable source exists; upscaling is never the remedy.
4. Build the wrap cover from the template: back, spine, and front as one file at 300 DPI with 0.125 in bleed; spine width computed from page count and stock; spine text only if the computed width can honestly carry it. The cover's page count input must match the final interior exactly.
5. Preflight the PDFs: fonts embedded, resolution report clean, bleed present where required and absent where forbidden, page count and parity correct, all text as real embedded text.
6. Order one physical proof — exactly one. Inspect margins, gutter loss, color, and image sharpness in hand, under ordinary light. Write up the inspection before any fix begins, each finding marked fix-in-source, acceptable, or monitor.
7. Fix from editables and re-proof only what changed: corrections happen in source files; exports are regenerated, never patched.
8. Freeze the production set: once the proof passes, archive together the exact PDFs, the editables, the spec version used, and the proof findings. Any later change reopens the cycle at step 5 for the affected component.

## Ferramentas/permissões
- Printer/POD platform official documentation and cover templates (e.g., Amazon KDP, IngramSpark per sources)
- Adobe Acrobat preflight tooling for font embedding and output inspection
- Editable source files as masters

## Limites e riscos
- A book is not print-ready when it looks right on screen; only spec match plus an inspected physical proof counts
- Screen colors print duller; the physical proof is the only trustworthy color preview
- A front cover alone is not a book cover — print requires the full wrap file
- Thin spines (e.g., ~0.25 in at 56 pages) cannot carry legible title text
- Specification is dated: re-read the platform's current docs at each production cycle, not a saved old PDF

## Critérios de aceite
- Printer's current official specification was consulted before design began, and its version/date recorded
- Interior geometry matches the blueprint (trim, margins, parity, no bleed)
- Every interior image meets the resolution target at its placed size — audited by the ppi formula, per image
- Cover is a single wrap PDF (back, spine, front) at 300 DPI with 0.125 in bleed, built for the final page count
- Spine width computed from page count and stock; spine text only if legible
- All fonts are embedded and all text is real text, not rasterized
- Preflight report shows no unresolved errors
- A physical proof was ordered and inspected, with findings written up before fixes
- Fixes made in editables; exports regenerated, never patched
- Passing production set frozen and archived: PDFs, editables, spec version, proof findings

## Verification checklist
- [ ] Current official printer specification (with version/date) consulted before design.
- [ ] Interior geometry matches blueprint; every image audited for effective ppi at placed size (no upscaling).
- [ ] Wrap cover is single PDF (back + spine + front) at 300 DPI with correct bleed and page-count match.
- [ ] Spine width computed; spine text only if legible.
- [ ] Preflight clean: fonts embedded, real text, no unresolved errors.
- [ ] Exactly one physical proof ordered; inspection findings written before any fixes.
- [ ] Fixes made in editables; exports regenerated; production set frozen and archived.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
