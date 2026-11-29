# SKILL-SL-040 — Book Cover Design

- **ID:** SKILL-SL-040
- **Fonte:** Skills Library (Hermes) — manual local "Book Cover Design"
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Turn an approved front cover into a complete, printable book wrap (front + spine + back) that reads at thumbnail size, preserves the series design system, and passes the printer's mechanical requirements — extending one approved system across a series without breaking recognition.

## Quando usar (gatilho)
- A front cover is approved and the book needs a printable wrap for POD/retail
- A new volume of a series needs a cover consistent with the existing system
- Cover legibility, spine width, or back-cover copy is in question before a print run
- A format decision (page count, paper, trim) changes and the cover must be re-checked

## Quando NÃO usar

- Tratando a frente aprovada como a capa — o entregável-mestre é o wrap completo (verso + lombada + frente) no template da gráfica; imagem de anúncio/listing deriva dele, nunca o inverso.
- Encolhendo a fonte pra caber numa lombada estreita — largura de lombada é decisão de formato (páginas/papel) acoplada ao interior, não problema de tipografia.
- Estampando elogio, citação de review ou selo que o livro não ganhou — na capa, só afirmação literalmente verdadeira da edição.
- Projetando contando com acabamento especial (foil, relevo, spot) em rota POD — a capa POD padrão precisa estar completa sem efeitos.

## Entradas
- The approved front cover and its series spec (frame, corner treatment, title typography and colors, ribbon/badge artwork and positions, trim size)
- The interior's final format data: page count, paper type, trim size
- Back-cover copy inputs: what's inside, age range, series promise, barcode/ISBN
- Font and image licenses with commercial print-use rights

## Saídas
- A printable wrap PDF (back + spine + front) built on the printer's template for the exact format, with bleed and a clear barcode zone
- A front that passes thumbnail and grayscale legibility tests
- Back-cover copy written for the buyer, with only claims literally true of the book inside
- An archived production set: layered layout file, spec version, font/image license record, print PDF

## Procedimento
1. Extract the system before designing: record the exact spec (frame, corner treatment, title typography and colors, ribbon/badge artwork and positions, trim size) from the approved cover; produce new volumes from the spec, not re-imagined from the picture.
2. Design the front at final size: compose at true trim dimensions with the series frame locked; only the central illustration and volume title vary.
3. Run thumbnail and grayscale tests immediately: shrink to listing size (~10–15% of full) and desaturate; if the title doesn't survive both, fix type size/contrast now, before the wrap is built.
4. Set all type as layout, never inside generated art: titles, badges with words, and back-cover copy are typeset over the art in the layout file, keeping them editable and vector-crisp (AI image generators garble lettering).
5. Build the full wrap from the printer's template: download the template for the chosen trim/page count/paper (KDP and POD printers each generate their own) and place front, spine, and back into it — bleed included, barcode zone on the back kept clear.
6. Make the spine decision deliberately: measure the spine the format yields; if it can't carry a legible title, run a symbol-only spine or revisit the interior format (page count/paper) — do not squeeze type into a spine that can't hold it.
7. Write the back for the buyer: for children's titles, parent-facing copy — what's inside, the age badge repeated, the series promise, space for the barcode and (later) review quotes; keep it out of bleed and trim danger zones.
8. Proof physically: print the front at 100% and fold a paper dummy of the wrap to check spine alignment and margins before any file is called final.
9. Run a retailer-context test: place the thumbnail inside a mock row of comparable titles at listing size; genre, age signal, and title must be identifiable in a one-second glance against real competition — if the cover only works alone, revise the hierarchy before finalizing the wrap.
10. Verify the wrap against the final interior, not the planned one: re-check page count, paper, and trim from the finished interior file before generating the printer template; confirm the barcode zone, bleed, and spine measurement against that template. Any interior change after this point reopens the cover job.
11. Archive the cover as a production asset: save the layered layout file, the series spec version used, the font and license record, and the exported print PDF together, named by volume and version.

## Ferramentas/permissões
- Printer cover template (KDP, BookVault, Lulu — generated per trim size, page count, and paper type)
- Layout software for typesetting and wrap assembly; no other specific tool named by the manual

## Limites e riscos
- A front image alone is not a cover; the wrap is the master deliverable and listing/social images are derived from it, never the reverse
- The spine width is decided by page count and paper — cover and interior format decisions are coupled, never sequential; a narrow spine cannot be fixed by shrinking type
- Special finishes (foil, embossing, spot) are largely offset-print tools; most POD routes offer only a limited set of finishes — design the standard POD cover to be complete without effects
- Only claims literally true of the edition may appear on the cover; never typeset praise, review quotes, or an endorsement badge the book has not earned
- Thumbnail legibility as the single largest cover-driven sales lever is hypothesis, not A/B tested on Felipe's own listings (not yet launched)

## Critérios de aceite
- Series spec sheet used (frame, typography, colors, badge positions) — no freehand redesign
- Title legible at thumbnail size and in grayscale
- All lettering typeset in layout; zero text baked into generated art
- Full wrap built from the printer's own template for the exact format; bleed included; no critical content in trim/bleed danger zones
- Spine width measured; spine-text decision made deliberately
- Back cover written for the buyer (parent), age badge repeated; barcode zone kept clear
- Physical print proof checked (front at 100%, folded dummy for the wrap)
- Cover checked in a mock row of comparable titles at listing size, not only in isolation
- Wrap template generated from the final interior's actual page count, paper, and trim
- Font and image licenses for commercial print use recorded in the production file
- Layered layout file, spec version, and print PDF archived together by volume and version

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
