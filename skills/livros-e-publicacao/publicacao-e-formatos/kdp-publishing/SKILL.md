# SKILL-SL-037 — KDP Publishing

- **ID:** SKILL-SL-037
- **Fonte:** Skills Library (Hermes) — manual local `KDP Publishing`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Publish a book through Kindle Direct Publishing as a rule-bound production system: rights, ISBN path, matching metadata/cover, spec-built files, calculator-based pricing, accurate AI-content disclosure, Bookshelf review, and a physical proof — with one production record as the source of truth per edition. Check live KDP documentation and the calculator at every launch.

## Quando usar (gatilho)
- Setting up, pricing, submitting or updating any KDP eBook, paperback or hardcover (Blue Blood novels; Olympus Adventures workbooks as a controlled test).
- Deciding ISBN path, format/trim, royalty option or list price for a KDP edition.
- Handling a review return to Draft, a post-publication change, or a new-edition vs. file-update decision.

## Quando NÃO usar

- Precificando assumindo 60% de royalty em todo paperback — royalty não é preço de capa; roda-se a calculadora oficial do KDP a cada lançamento, com insumos (data, marketplace, trim, páginas, tinta) logados.
- Aprovando pelo Previewer e pulando a prova física — tela não mostra show-through, aperto de encadernação nem cor verdadeira; achado em conteúdo contado, cor ou encadernação bloqueia o lançamento mesmo com status Live na Bookshelf.
- Sobrescrevendo o registro com livro materialmente mudado — ISBN nunca se reusa entre formatos nem numa edição materialmente nova; mudança material é edição nova, não update de arquivo.

## Entradas
- Rights file (manuscript, cover, illustrations, fonts, translations, trademarks).
- Production record per title/format: manuscript version, cover version, ISBN path, disclosure answers.
- Candidate specifications (format, trim, ink, page count, bleed) and marketplaces; live KDP calculator and current KDP Help documentation.

## Saídas
- A KDP title record per format with matching cover/metadata, calculator-logged pricing, disclosure answers from the production record, an inspected physical proof, and a launch decision log.

## Procedimento
1. Define KDP's role: primary storefront, discovery edition, or only the eBook channel.
2. Clear the rights file: confirm manuscript, cover, illustrations, fonts, translations and trademarks are owned or licensed.
3. Choose the ISBN path before setup: eBooks need no ISBN; each print format needs its own ISBN/record (except qualifying low-content books). KDP's free ISBN works only on KDP and shows "Independently published" as imprint; an owned ISBN supports Felipe's imprint and publication elsewhere. The choice is locked after publication.
4. Complete a metadata worksheet: title, subtitle, author, contributors, series, language, description, categories, and two-to-three-word keyword phrases — chosen for the shelf the buyer actually browses, with the reason recorded.
5. Lock specifications before final art: format, trim, ink, page count, bleed. A full-bleed interior file is 0.125 inch wider and 0.25 inch higher than trim; use the current margin chart.
6. Prepare a channel-specific file: print-ready PDF for a bleed paperback; fixed layout for a children's eBook only when placement must remain exact (KDP supports text pop-ups but warns this text does not reflow).
7. Run economics before pricing: enter marketplace, trim, page count, ink and candidate prices into the calculator. Paperback royalty = (royalty rate × list price) − printing cost (Amazon rate may be 50% or 60% by price/marketplace; Expanded Distribution 40%); test both eBook options (35%, and 70% in eligible territories minus delivery cost) at the real file size.
8. Upload and inspect in Previewer: page order, cut-off art, spine, barcode space, sharpness and metadata.
9. Answer the AI-content questions from the production record: AI-generated text, images and translations (including cover/interior artwork) are disclosed; author-created content merely edited/checked with AI is AI-assisted and does not require that disclosure. Later resizing/layout does not make generated art merely assisted.
10. Submit and follow the Bookshelf; if review returns the title to Draft, fix the named issue and resubmit.
11. Order and audit a physical proof (print cost + shipping + tax, no royalty): trim, binding, color, sequence, margins, show-through, finish, barcode; for Olympus Adventures, verify counted objects, patterns and answer keys in print.
12. Publish and maintain carefully: updates to description, keywords, categories, territories and price are permitted, but some details lock; title/author/ISBN problems may require a new edition. Log every post-publication change individually with reason and date.
13. Run a pre-submission consistency gate: compare cover title, metadata title, interior title page (print) and series record side by side — they must agree exactly, including subtitle and series numbering; any mismatch stops submission and the wrong artifact is fixed, never the others edited to match an error.
14. Log the calculator inputs, not just the result: marketplace, trim, page count, ink, list price tried, royalty returned, and date — reproducible by a second person from the log alone.
15. Plan the proof order at submission time: name who inspects the physical proof, against which checklist, and what findings block publication; for a color workbook, findings on counted content, color or binding block launch even if Bookshelf status is Live.

## Ferramentas/permissões
nenhuma ferramenta específica — conhecimento procedimental (usa a documentação e a calculadora oficiais do Amazon KDP, verificadas ao vivo a cada lançamento)

## Limites e riscos
- Royalty is not list price; never assume every paperback earns 60%.
- Screen (Previewer) approval is not a physical proof — it cannot show show-through, binding tightness or true color.
- One ISBN is never reused across formats or a materially new edition; a materially changed book belongs in a new edition, not an overwritten record.

## Critérios de aceite
- Rights, licenses, fonts and image permissions filed.
- Title, author, series and ISBN match cover and metadata; cover title, metadata title, interior title page and series record compared exactly before submission.
- Trim, bleed, margins, page count and cover meet the current specification; Previewer inspected at full-page size.
- Calculator run for every launch marketplace, with inputs logged (date, marketplace, trim, page count, ink) for each price tried; price leaves an approved contribution after printing cost.
- AI-generated content identified for disclosure; physical proof ordered and checked, with the inspector named in advance and blocking criteria agreed.
- Post-publication changes logged individually with reason and date.

> **Referência cruzada (2026-11-20):** o design do workbook em si é a skill `children-s-workbook-design` (SL-039), que carrega o anexo de fontes do Radar (ex-SKILL-RAD-11, erros clássicos de picture book). Esta skill (SL-037) é a camada de publicação e formatos.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
