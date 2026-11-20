---
name: manual-065-ai-image-direction-character-consistency
description: "Manual interno Olympus: AI Image Direction & Character Consistency. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1dQdx-FOW4PRD-bsq0I-1wCE7VCus0fVV/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

# AI Image Direction & Character Consistency

## Why it matters
For Felipe's projects, images are not decoration — they are canon. Olympus Adventures has nine approved child characters whose appearance is fixed down to small details: Zeus's lightning-shaped forelock is brown hair, and the golden bolt exists only as his vest emblem; Athena wears two thick braids and no laurel wreath. One wrong detail makes a page unusable. Blue Blood's Santarém in 2193 must read as a futuristic Amazonian city, not a colonial port. Image direction is the discipline of specifying, anchoring, and auditing generated images so a cast and a world stay identical across dozens of generations, different tools, and different sessions — because Felipe approves assets one by one, and every rejected generation costs time and quota.

Consistency is also an economic discipline. A series multiplies everything: a small ambiguity in a character description becomes rework and mismatched pages when paid across a full book. Model sheets, canon lists, anchors, and line-by-line QC exist to pay the specification cost once and collect the benefit on every subsequent generation.

## Core principles
1. **The approved sheet governs over the written brief.** When a text description and an approved character model sheet disagree, the sheet wins. Briefs drift; approved art is the record of a decision Felipe already made.
2. **Anchor every generation.** A reference image (character sheet, cover art, a previously approved scene) constrains the model far more than adjectives do. Unanchored generation fills gaps with the most common visual stereotype.
3. **Specify positively and negatively.** Say what must be present and what is banned. The failure modes you have already seen belong in the prompt as explicit exclusions.
4. **Lock the world markers in every prompt.** Era, technology level, and palette must be restated per scene, not assumed from project context the generator cannot see.
5. **One visual system per project.** A fixed palette, line weight, and texture treatment unifies images generated weeks apart and hides small per-image variance.
6. **Generate text-free.** Essential words, numbers, and educational content are added later as editable layout. Generators garble text, and garbled text in a children's workbook or a book cover is a defect, not a style.
7. **Audit against the sheet, not against taste.** "Looks good" is not a check. Each canon detail is a pass/fail line item.
8. **Separate identity from situation.** A character's identity details (face, hair, outfit, emblem) are invariant; situation details (pose, expression, action, setting, lighting) are what the scene is allowed to change. Prompts that blur the two invite the model to redesign the character in order to stage the scene. Write the two groups in separate blocks so a reviewer can check each against a different standard: identity against the sheet, situation against the brief.
9. **Consistency is a property of the set, not the single image.** An image can match the sheet in isolation and still break the series — a different rendering style, a shifted palette. Review candidates in two passes: alone against the canon list, then side by side with the most recent approved images. The second pass is where slow drift becomes visible while it is still cheap to correct.
10. **Keep the canon list short enough to actually use.** Every line is checked on every image, so the list must contain only true pass/fail details. Decorative preferences belong in the style guidance. A canon list that grows without discipline gets skimmed — and a skimmed checklist protects nothing.

## Step-by-step playbook
1. **Establish the model sheets.** Before series production, generate and get approval for a clean reference sheet per character: front view, neutral background, the full outfit, the emblem. No scene work starts before the cast is locked.
   - *Quality check:* The sheet must show every canon detail legibly at review size — if an emblem, braid, or footwear detail cannot be seen clearly on the sheet, it cannot be audited later. Regenerate the sheet rather than working around an unclear reference.
2. **Extract the de facto canon list.** From each approved sheet, write the measurable details: skin tone, hair style and color, outfit pieces and colors, emblem, footwear, signature accessory. This list — not memory — travels with every future prompt.
   - Phrase each detail so it can be judged pass/fail without interpretation ("two thick braids," not "braided hair"). If a detail cannot be phrased measurably, decide what observable form it takes before production, not during QC.
3. **Write the scene brief from the canon list.** Compose the scene (action, setting, framing), then paste in the relevant canon details verbatim for every character in frame.
   - *Decision point:* For multi-character scenes, paste the canon block per character under that character's name. A merged paragraph of details invites the model to swap attributes between characters — a failure mode that grows more likely with every additional figure in frame.
4. **Attach the anchors.** Include the character sheet and, for recurring locations, the approved establishing image (for Blue Blood's port, the book's existing cover art).
   - *Parameter guidance:* When a tool offers reference-strength or similarity controls, use the values that passed on the last approved scene of the same type, and record them with the winning prompt. Changing reference strength and prompt wording in the same round makes failures unattributable.
5. **Add the negative specification.** Ban the known failure modes for this project: wrong-era props, readable text, watermarks, franchise likenesses, the specific detail errors from previous rounds.
   - Order the negative list with the most recently observed failures first. The list is a living record of what this project, with these tools, actually gets wrong — not a generic boilerplate copied from another production.
6. **Generate candidates, plural.** Produce more than one option per scene; selection between near-misses is cheaper than repeated single generations.
   - *Quality check:* Before detailed QC, do a fast cull at thumbnail size for composition and era read, then spend line-by-line audit time only on the survivors. Auditing every candidate in full depth wastes the review budget on images that would never ship.
7. **Run the QC pass.** Compare each candidate against the canon list line by line. Reject on any hard-detail failure, however good the image looks overall.
   - Then run the set pass: place the surviving candidate beside the most recent approved images in the series and check style, palette, and rendering treatment. An image must pass both passes to be approved.
8. **Archive with discipline.** Winners get a systematic name (project, subject, APPROVED, version). Rejected near-misses are archived as alternates, never mixed into the approved folder.
   - Record, alongside each winner, the prompt version and anchor set that produced it. An approved image whose recipe is lost cannot be extended when the series needs a matching new scene months later.
9. **Feed failures back into the prompt.** Every rejection reason becomes a new line in the negative specification or the canon list, so the same error is not paid for twice.
   - *Decision point:* A failure seen once goes into the scene's notes; a failure seen twice goes into the standing negative specification. Promoting every one-off glitch immediately bloats the prompt; waiting for a third occurrence pays for the same error again.

## Checklist
- Approved model sheet exists for every character in the scene, with all canon details legible
- Canon detail list pasted into the brief verbatim, per character, not paraphrased from memory
- Canon details phrased measurably, so each can be judged pass/fail
- Identity block and situation block written separately in the brief
- Anchor images attached (character sheet and location reference)
- Era and technology level stated explicitly in the scene text
- Negative specification includes all previously seen failure modes, most recent first
- Reference-strength settings (where offered) match the last approved scene of this type
- No essential text or numbers requested inside the generated image
- Candidates generated in plural, culled fast, then audited in depth
- QC performed line by line against the canon list, plus a side-by-side set pass
- Winner archived with the standard name, its prompt version, and its anchor set
- Rejects kept out of the approved set
- New failure modes recorded back into the prompt template

## Worked example
A generated Blue Blood video of the Port of Santarém — requested as a busy port in 2193 — came back as a colonial scene of 1599: wooden boats, tarp market stalls, a crowd that read as an exodus. Nothing in the prompt was false; it was simply unanchored, so the model filled "Amazon port" with the strongest stereotype in its training data. Felipe's verdict was that the port on the book's existing cover art was far better. The fix was procedural, not a better model: the cover art became the mandatory anchor image for the location, the prompt gained a positive specification (glass ferries, cargo drones, domed citadel above the river, technology integrated with the forest) and a negative one (no wooden sailing boats, no colonial architecture, no readable signage). The same anchor-plus-specification pattern was then used for the engraved black-and-white plates of the Chapter 1 Short, where a single unified style carried seven scenes generated at different times.

Two features of this example generalize. First, the diagnosis was about absence, not error: the prompt contained nothing wrong, it merely lacked the things that would have constrained the model — an anchor, era markers restated in the scene, exclusions for the known stereotype. Asking "what was missing?" rather than "what was wrong?" produces fixes that transfer to other scenes. Second, the anchor was existing approved art — the cover — promoted into a governing reference. The discipline is to promote the best approved assets into anchors deliberately, so each approved scene makes the next one easier to keep consistent.

### Variation — locking a cast detail under pressure: the Zeus forelock
The Olympus Adventures cast shows the same method at the scale of a single detail. Zeus's lightning-shaped forelock is brown hair; the golden bolt exists only as his vest emblem. The distinction is small, easy to paraphrase away ("lightning bolt motif"), and exactly the kind a generator will collapse — rendering the hair itself as a golden bolt is the visually obvious interpretation. The fix followed the playbook: the detail was written measurably on the canon list (hair: brown, lightning-shaped forelock; emblem: golden bolt, on the vest only), the error was named in the negative specification, and QC treats it as a hard fail regardless of the image's other qualities. Athena's two thick braids and absent laurel wreath are governed the same way. The variation's lesson: the details most at risk are not the obscure ones but the ones where the model's default interpretation is plausible, attractive, and wrong — those belong at the top of both the canon list and the negative specification.

## Templates & cheat sheet
**Character lock card (one per character)**
```
NAME: <character>
SOURCE OF TRUTH: <approved sheet file>
SKIN / HAIR: <tone, style, color — exact>
OUTFIT: <pieces + colors>
EMBLEM: <what, where, color>
NEVER: <the detail errors already seen, e.g. "no golden hair bolt">
```
**Scene prompt skeleton**
```
<scene action and framing>. Characters: <canon details verbatim>.
Setting anchors: <location reference + era + technology level>.
Style: <project visual system, palette>.
Do not include: <negative specification>.
```
**QC shorthand** — Sheet beside candidate; one line per canon detail; any ✗ on a hard detail = reject, no exceptions for beauty.

**Series drift check — run every few approved images**

| Compare | Question | If it fails |
|---|---|---|
| Newest approval vs. model sheet | Does every canon detail still pass line by line? | Reject; feed the drifted detail into the negative spec |
| Newest approval vs. previous approval | Same palette, line weight, texture treatment? | Adjust the style block before the next scene |
| Location vs. its establishing anchor | Same era markers and technology level? | Re-anchor; restate era in the scene text |
| Cast together in one frame | Any attributes swapped between characters? | Split canon blocks per character in the brief |

**Anchor register — one line per governing reference**
```
LOCATION / CHARACTER: ___ · ANCHOR FILE: ___ · APPROVED: <date/context>
GOVERNS: <what this anchor is the source of truth for>
KNOWN LIMITS: <angles/details this anchor does not show well>
```

## Common mistakes
- **Trusting the brief over the sheet** — rewriting a character description from memory and silently changing a locked detail.
- **Adjective direction** — "epic, beautiful, detailed" instead of naming the objects, era, and exclusions that define the scene.
- **Accepting the near-miss** — approving an image with one wrong detail because the rest is strong; in a series, that detail becomes next round's drift.
- **Asking the generator for text** — titles, signs, and workbook exercises rendered inside the image arrive garbled and uneditable.
- **Copying a franchise's look** — "in the style of" a known property imports someone else's identity into an original IP.
- **No archive discipline** — candidates and approved files mixed in one folder, so an unapproved version ships by accident.
- **Merging multi-character canon into one paragraph** — details migrate between figures, and QC cannot tell which character a detail belonged to. *Fix:* one canon block per character, under the character's name, pasted verbatim.
- **Auditing only in isolation** — each image passes alone while the set slowly drifts in palette and rendering style. *Fix:* add the side-by-side set pass against the most recent approvals before any image is marked approved.
- **Changing two variables at once** — editing the prompt wording and the reference settings in the same round, then being unable to say which change fixed or caused a failure. *Fix:* change one variable per round and record the winning combination with the archived image.

## Going deeper
**Reference types do different jobs.** Vendor tools distinguish, in their own vocabularies, between references that carry identity (who or what the subject is), references that carry structure (composition, pose, layout), and references that carry style (palette, texture, rendering treatment). Using one strong image for all three jobs overloads it: the model may copy the reference's composition when only its style was wanted. Where a tool allows separate references per job, assign them deliberately — character sheet for identity, a sketch or prior scene for structure, a style plate for treatment — and note the assignment in the anchor register.

**Hard details vs. soft details.** Not every canon item deserves equal enforcement energy. Hard details are identity-bearing and audience-visible: hair, emblem, outfit colors, era markers. Soft details — minor props, background dressing, small texture choices — can vary within the visual system without breaking canon. Classify the canon list into the two tiers explicitly. QC rejects on hard failures automatically; soft failures are judgment calls, weighed against regeneration cost. The classification also protects reviewer attention for the details that actually carry the series.

**Edge cases.** Group scenes with many characters are the stress test: attribute swapping and detail loss rise with each added figure, and the practical remedy is often compositional — fewer characters per frame, with coverage across more images — rather than a longer prompt. Extreme angles and heavy action poses degrade identity fidelity even with good anchors; when a scene demands one, budget extra candidates and expect the QC pass to be the bottleneck, not the generation. Cross-tool consistency is the hardest case: the same anchors constrain different generators differently, so a series that switches tools mid-production should re-run a calibration scene — one previously approved scene regenerated on the new tool and audited — before committing the new tool to production scenes.

**Repair vs. regenerate.** A candidate with a single localized defect is a repair candidate where editing tools allow targeted fixes; a candidate with a wrong era read, swapped attributes, or global style drift is a regeneration. Decide by defect scope, not by attachment to the image: localized defects repair well; diffuse, whole-image defects almost never do.

## Sources
- Midjourney official documentation — character reference and style reference features
- OpenAI image generation documentation — image inputs and editing
- Google Gemini image generation documentation — reference-image generation and editing
- Adobe Firefly documentation — structure and style references
- Runway documentation — image-to-video inputs and references
- Project-internal primary source: the approved character model sheets and cover art, which outrank all vendor guidance for canon questions

## Tested vs hypothesis
**Tested in production:** the approved sheet governing over written briefs (enforced across the full Olympus Adventures cast of nine); anchor images preventing era drift (the 1599 port failure and its cover-art fix); text-free generation with text added in layout (the workbook page pipeline); a single unified style making separately generated plates read as one set (the Chapter 1 Short). **Hypothesis:** that the same anchors hold consistency equally well across different vendors' generators, and that audiences perceive a unified engraved style as intentional art direction rather than a budget constraint — plausible, not yet measured.


---

## Adendo de auditoria e padronização — Athena — 2026-11-17

**Manual:** MANUAL_065 — AI Image Direction & Character Consistency (Hermes)  
**Status:** DOCUMENTADO / AUDITADO — NÃO TESTADO / NÃO CERTIFICADO.  
**Origem:** parecer de auditoria individual registrado nos comentários do arquivo no Google Drive.  
**Escopo:** complemento documental; não instala skills, não altera runtime e não certifica testes.

### Contrato operacional e ajustes necessários

Manter ficha versionada de personagem (rosto, cabelo, roupa, proporções, idade aparente, era, paleta, acessórios) e âncoras aprovadas. Registrar prompt, modelo, versão, seed e referência quando suportados, sem presumir determinismo. Comparar resultado visual inspecionado com a intenção; verificar composição, direitos de imagem e autorização de uso.

**Contrato mínimo de entrada:** `task_id`, `actor_id`, `project_id`, `input_artifacts`, `constraints`, `authorized_tools`, `approval_required`, `budget_limit`, `version`. Validar presença, tipos e permissões no host real; campos não aplicáveis devem ser explicitamente documentados.

**Contrato mínimo de saída:** `status`, `output_artifacts`, `evidence`, `validation`, `cost`, `limitations`, `next_action`. Usar estados `DOCUMENTED`, `BLOCKED`, `FAILED`, `TESTED` e `APPROVED` somente quando sustentados por evidência; jamais confundir planejamento com execução.

### Testes de aceite a executar (não executados)

Gerar três cenas de um mesmo personagem e revisar checklist de atributos por cena. Divergência crítica de identidade, roupa ou época exige revisão e bloqueia aprovação.

Registrar para cada teste: ambiente/host, versão, entrada, resultado esperado, resultado observado, data, artefato/log e responsável. Sem execução verificável, manter o status de **não testado**.

### Pendências para certificação

- Definir schema de entradas e saídas e adaptador específico do host/provedor.
- Revisar fontes, datas, licenças e autorizações relevantes.
- Executar testes em sandbox com evidências reproduzíveis e sem exposição de segredos.
- Obter revisão independente e aprovação antes de uso operacional sensível ou publicação.

**Rastreabilidade:** conteúdo original mantido integralmente; adendo derivado do parecer de 2026-11-17.
