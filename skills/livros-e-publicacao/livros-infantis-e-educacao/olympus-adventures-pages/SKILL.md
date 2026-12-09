# Olympus Adventures Pages

- **Versão:** 1.0.1 (2026-12-03)
- **Status:** TESTED (homologated on 2026-12-03 — evidence: used to produce real Olympus Adventures workbook pages under the approved canon, with the pre-delivery QC check applied)

## Start from the approved pages

- Read the approved pages and the model sheets before you draft a new page.

- Extract the de facto canon from the approved pages and write it down before you generate art.

- Treat the approved pages as the governing reference when the brief and an approved page disagree.

- Report any brief conflict in your delivery and name the approved page you followed.

- Draw Zeus with a brown forelock and keep gold only on the vest emblem.

- The lightning emblem sits ONLY on the front of Zeus's vest. In any back view, the vest back is plain blue with no emblem, no symbol and no bolt (Felipe's correction, 2026-11-16).

- Draw Athena with two braids and no laurel.

- Give Apolo a sun emblem and no envelope emblem.

- Keep the same expression trio and the same poses across pages.

- Dress each child in a white sock with a coloured stripe and velcro sneakers.

- Keep emblems large and iconic, keep skin warm and lighter than the brief suggests, keep accessories simple and visible, and keep hair full.

- Leave ground props out of the scene.

## Build exact counts as editable vectors

- Build every counted element as an editable vector or grid instead of trusting generated raster art for the count.

- Build the lantern with exactly 12 compartments in a 3 by 4 grid.

- Keep an editable text source and an editable vector source beside the finished PDF.

- Regenerate any scene art that returns the wrong count instead of patching the count in words.

## Check the page before delivery

- Verify the page size is Letter at 612 by 792 points and the raster is 2550 by 3300 pixels.

- Verify the binding margin is 0.75 inches on the binding side and 0.625 inches elsewhere.

- Verify every word in the PDF text layer character by character against the official wording.

- Check punctuation as carefully as spelling, since a comma can replace a period inside embedded art.

- State the true resolution of the scene art in your report when it falls below the page raster.

- Add the page identifier and the page number in the footer.

## Deliver locally and register the verdict

- Deliver each page as a local file and upload nothing to the Drive Workbook folder without explicit authorisation from the user.

- Keep approved files, candidates, and superseded versions in separate places with clear names.

- Record whether the user selected the page, acknowledged it, or left it undecided.

- Name the exact deviations in any audit instead of giving a general verdict.

- When two blueprint versions disagree on page count, say so and follow the latest audited version until the user decides.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer the user a side by side comparison of candidates and let the user pick a winner instead of iterating one version alone.

- Audit a candidate against the approved pages and name each concrete deviation before you revise it.

- Ask the user to settle a canon conflict before you build the next page when the approved pages disagree with each other.

---

## Ficha SKILL MODE — auditoria 2026-12-03 (v1.0.1)

- **ID:** olympus_adventures_pages
- **Entradas:** páginas aprovadas e model sheets (cânone de fato), brief da página nova e wording oficial.
- **Saídas:** página local (PDF + fontes editáveis de texto e vetor ao lado), relatório de QC com desvios nomeados e o veredito do Felipe registrado (selecionada/ciente/indefinida).
- **Ferramentas/permissões:** geração/edição de arte e PDF no workspace; entrega local — nada sobe para a pasta Workbook do Drive sem autorização explícita do Felipe.
- **Limites:** o cânone aprovado governa sobre o brief em conflito; contagem nunca é corrigida "em palavras" — arte com contagem errada é regenerada.
- **Critérios de aceite:** a conferência do corpo (Letter 612×792 pt, raster 2550×3300, margens, texto caractere a caractere, rodapé com identificador e número) passada antes da entrega.
- **Status:** TESTED pré-existente (homologação de 2026-12-03 registrada no topo) — preservado, não promovido por esta auditoria.

**Changelog — auditoria 2026-12-03 (v1.0.1):** adicionados versão e esta ficha SKILL MODE (Entradas, Saídas, Ferramentas/permissões, Limites e Critérios); cânone e método preservados sem alteração.

## Evidência de homologação — programa horário 2026-12-09

- **Status:** TESTED (revalidado em 2026-12-09 pelo programa horário de testes).
- **Teste:** página nova P-TEST-01 "COUNT THE LANTERN LIGHTS" produzida pelo método da skill — cânone aplicado (Zeus topete marrom, raio dourado só na frente do colete; Athena duas tranças sem louro; Apolo emblema de sol; criança meia branca com listra e velcro; sem props no chão), Grande Lanterna como vetor editável 3×4=12 com 5 acesas, fontes editáveis de texto e SVG ao lado do PDF, entrega só local.
- **QC:** 11/11 por script (Letter 612×792 pt, raster 2550×3300, margens 0,75"/0,625", texto caractere a caractere contra a fonte, rodapé com identificador+número, contagens 12/5 medidas nos vetores do PDF e do SVG) + inspeção visual PASS. Veredito do Felipe sobre a página de teste: indefinido.
- **Relatório:** ~/workspace/skill-testing/olympus-adventures-pages-test/REPORT.md
