---
name: manual-130-illustration-direction
description: "Manual interno Olympus: Illustration Direction. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1lIeyVQTFyEsWuBpJ143-H9L6bLqhUmLv/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

# Illustration Direction

## Why it matters

Felipe's books live or die on whether a child recognizes the same character on page 40 as on page 4 — and whether a scene actually shows the world the story claims. Generated imagery drifts: emblems swap, hair changes, a futuristic port slides centuries into the past. Illustration direction is the discipline that prevents that drift across 56 pages of Olympus Adventures, twelve planned volumes, and the Blue Blood plate style. It matters to Hermes specifically because Hermes commissions, generates, and composites the art: direction is where his instructions either encode the canon or quietly violate it. The governing lesson from production is blunt — when a written brief and an approved reference disagree, the approved reference wins, every time, and the brief gets corrected.

Direction is also an economics discipline. Every rejected candidate costs generation time and, worse, review attention — Felipe's approval is the scarcest resource in the whole pipeline. A tight brief with anchors and a forbidden list raises the first-pass yield, which means Felipe sees candidates that are already canon-checked instead of a pile of near-misses he has to police himself. Direction is how Hermes protects Felipe's attention for the decisions only Felipe can make: story, taste, and final approval.

## Core principles

- **The approved sheet governs.** Character model sheets that Felipe approved are the canon. Prompts, bibles, and memory are subordinate to them.
- **Direct with references and constraints, not adjectives.** "Premium storybook style" drifts; an anchor image plus a list of fixed features does not.
- **Consistency is a production requirement, not polish.** Face, hair, emblem, palette, and head-to-body ratio are checked like facts, because readers treat them as facts.
- **Art is generated text-free.** No essential words, numbers, or educational content inside the image; all text is typeset later as editable layout, so it can be corrected, translated, and kept crisp in print.
- **Leave blanks where exactness lives.** Counting objects, answers, and writable spaces are composited as editable vector overlays on deliberately plain surfaces, so the count on the page is exactly the count in the answer key.
- **Style is a written spec.** Palette values, line quality, texture, and lighting are recorded per series, so a page made in November matches one made in March.
- **One subject, one action.** On children's pages each image does one narrative job; crowded scenes hide the thing the page teaches.
- **Nothing ships unexamined.** Every candidate is checked against the character's canon list before Felipe ever sees it.
- **Negative direction is half the brief.** What must NOT appear — wrong emblem, extra fingers of story the page doesn't tell, anachronistic objects, the spoiler the book is saving — is listed as explicitly as what must appear. Generators fill every silence with invention; the forbidden list is how direction closes the silences that matter.
- **Direction scales by reference sets, not by memory.** Each approved page enlarges the anchor library, and later briefs cite the growing set. The system gets stricter as the series grows because it has more truth to point at — the opposite of the drift that afflicts memory-based production.

## Step-by-step playbook

1. **Extract the de facto canon.** Before generating anything, read the approved sheets and list each character's fixed features: skin tone, hair form and color, emblem and its exact placement, outfit colors, proportions.
   - Quality check: the canon list is written into the brief itself, feature by feature. A brief that says "Zeus as usual" has failed this step — the list is the deliverable.
2. **Write the direction brief.** Scene, characters, action, composition, palette references, and an explicit forbidden list (wrong emblem forms, extra characters, text, watermarks).
3. **Generate with anchors.** Pass the approved reference images with the prompt; never generate a canon character from text alone when a sheet exists.
   - Decision point: if the tool cannot accept the anchor (or the anchor set conflicts — two sheets showing different details), stop and resolve the reference question first. Generating anyway converts a ten-minute reference fix into a page-level canon error.
4. **Select against the checklist.** Compare candidates feature by feature. A beautiful image with the wrong emblem is a failed image.
   - Quality check: inspect at full size, zoomed to the emblem, hands, and hair — the three places generators improvise most. Thumbnail approval is how canon errors reach Felipe.
5. **Composite the exact layer.** Add counts, overlays, and writable elements as editable vectors over the art's prepared blank surfaces.
6. **Deliver as a candidate, with the spec noted.** Felipe picks the winner; Hermes never declares his own version official.
7. **Archive approvals as canon.** The approved image joins the reference set and governs the next page.
8. **Log rejections by cause.** Each rejected candidate is tagged with the rejection shorthand (wrong emblem, ratio drift, baked text…). The log is reviewed when a new page type or volume starts: the most frequent cause gets a new line in the standard brief, so the same failure is paid for once, not per page.

## Checklist

- Canon features were extracted from the approved sheet, not from memory or the written brief
- The brief carries the written canon list and an explicit forbidden list
- Anchor reference images were supplied with the generation
- Emblem, hair, outfit colors, and proportions match the sheet feature by feature — checked zoomed, at full size
- Head-to-body ratio matches the approved references
- The image contains no essential text, numbers, or watermark
- Counting and writable surfaces are blank, ready for editable overlays
- Palette matches the recorded series values
- One clear subject and action per image
- Rejections logged by cause; recurring causes promoted into the standard brief
- The file is delivered as a candidate for Felipe's pick, not as a finished official

## Worked example

The Olympus Adventures cast shows why the sheet outranks the brief. The written visual bible described Athena with a golden laurel wreath; her approved sheet has two thick braids with purple ties and no wreath — the sheet governs, and Hermes' pages follow the braids. Zeus is the sharper case: his lightning-shaped forelock is brown hair only, while the golden bolt exists solely as his vest emblem; generations that put a golden bolt in his hair were rejected as canon errors, however attractive they looked. The same lesson arrived from the other direction in Blue Blood: an unguided generated port scene drifted into a colonial, centuries-old look instead of futuristic 2193 Santarém, and the fix was to anchor generation on the book's existing cover art. Direction, in both series, means the reference set leads and the model follows.

Look at the mechanics underneath the Zeus case, because it generalizes. The error — gold in the hair — was seductive precisely because it looked intentional: a golden bolt reads as "Zeus" to anyone pattern-matching mythology, including the model. The brief alone ("lightning forelock") could not prevent it, because the phrase itself invites the misreading. What prevented it, once the sheet governed, was the feature list with placement language: "forelock: brown hair only; golden bolt: vest emblem only, nowhere else." Direction language has to name where a feature lives and where it is forbidden to live — generators obey geography better than they obey emphasis.

A second example — directing a world, not a character. The Blue Blood port failure was not a feature error but an era error: every individual element was plausible, and the sum was five centuries wrong. The corrective brief therefore anchored on the cover art (a world reference, not a character sheet) and listed era markers explicitly — what 2193 Santarém contains and what it must never show. The lesson folded back into the playbook: direction briefs carry two anchor kinds, character anchors for who and world anchors for where/when, and a scene needs both.

## Templates & cheat sheet

**Direction brief fields:** scene and narrative job; characters present (by canon name); action in one sentence; composition (who is largest, eye path); anchor files attached; fixed features per character; forbidden list; blank surfaces to preserve; palette values.

**Series palette anchors (Olympus Adventures):** Zeus electric blue #287BEA; first light gold #F4C247; Athena lilac #A98CE5 with turquoise #48AEB9; Poseidon navy #176E98 with coral #ED8662; Hermes orange #F3A54E; cream background #FFF8E8; line color #26334C.

**Rejection shorthand:** wrong emblem, wrong hair, ratio drift, baked text, style break, off-palette. If a candidate earns any tag, it does not reach Felipe as a recommendation.

**Feature-list format, per character in the brief:** skin (tone, as sheet) · hair (form, color, what it must never become) · emblem (shape, color, exact placement, where forbidden) · outfit (pieces + palette codes) · proportions (head-to-body ratio vs sheet) · signature prop (present/absent this scene).

**Two-anchor rule:** every scene brief attaches (a) the character sheet for each character present and (b) one world anchor — an approved page, cover, or plate that fixes era, place, and rendering style. Missing either anchor, the generation waits.

## Common mistakes

- Prompting from memory of the brief instead of re-reading the approved sheet
- Accepting a near-miss because the image is pretty — readers notice the emblem, not the rendering quality
- Letting the generator write words, signs, or numbers into the scene
- Describing style with adjectives only, with no anchor image attached
- Approving one's own candidate as official instead of offering it for Felipe's pick
- Generating a full scene when the page needs one character and one action
- Naming a feature without its geography — fix: every fixed feature is written with where it lives and where it is forbidden, as the Zeus forelock case taught
- Checking candidates at thumbnail size — fix: the zoom pass over emblem, hands, and hair is part of selection, not extra care
- Treating each rejection as bad luck — fix: the rejection log converts repeats into brief amendments; an unlogged repeat is a process failure, not a model failure

## Going deeper

- Anchor quantity has diminishing returns and a failure mode: too many references can average into a blend that matches none of them. The working rule is the smallest set that fixes the features at risk in this scene — the character's sheet always, plus the one page or plate whose composition or world the scene most resembles.
- Ratio drift is the subtlest canon error because it accumulates invisibly: each generation a fraction taller, a fraction older, until the cast has aged a year across a volume meant to span a month. The defence is a periodic ratio audit — approved pages from the volume's start and end placed side by side — scheduled at volume milestones, not left to someone noticing.
- Edge case — a character's first appearance in a new medium (workbook character moving to channel animation): the sheet governs identity, but the medium adds motion and voice, which are new canon surfaces. Direction treats the first animated appearance as a new approval event with its own reference captures, so the moving version becomes an anchor rather than a reinterpretation.
- Edge case — crowd and background figures: background children and bystanders must be directed to be *nobody* — generic, emblem-free, and visually quieter than the cast — or readers will invent a tenth character and wait for her story. The forbidden list for crowd scenes names cast lookalikes explicitly.
- Style drift across tools: when generation tools or models change mid-series, the first job on the new tool is a calibration page — a known approved scene re-created — whose only purpose is measuring the tool against canon before it touches production. The calibration result joins the brief pack for that tool.

## Sources

- The approved Olympus Adventures character model sheets and Visual Bible — the primary, outranking source for all canon features
- Molly Bang, *Picture This* — how picture-book composition directs emotion and attention
- Scott McCloud, *Understanding Comics* — visual storytelling, clarity, and reader eye movement
- Frank Thomas and Ollie Johnston, *The Illusion of Life* — character consistency and appeal in production animation
- Vendor documentation for the image models in use — reference-image, seed, and variation controls as implemented

## Tested vs hypothesis

**Tested:** the sheet-governs rule carried the full nine-character cast to approval and through Book 01's pages; anchor-referenced generation corrected the Blue Blood port drift; and the print audit tested resolution honestly — the shipped interior JPGs measure only about 130–155 ppi at full page, below print standard, which is recorded as a fail to fix from editables, not explained away. **Hypothesis:** that a larger anchor set per character would cut candidate rejection rates further; plausible, but rejection counts were never logged formally enough to claim it.


---

## Adendo de auditoria e padronização — Athena — 2026-11-17

**Manual:** MANUAL_130 — Illustration Direction (Hermes)  
**Status:** DOCUMENTADO / AUDITADO — NÃO TESTADO / NÃO CERTIFICADO.  
**Origem:** parecer de auditoria individual de Athena nos comentários deste arquivo no Google Drive (2026-11-17). O parecer é uma revisão documental, não uma validação de execução.

### Ajustes operacionais exigidos

Registrar bíblia visual, referências/âncoras, identidade dos personagens, perspectiva, período, direitos, resolução e checklist de QA. Documentar ocorrência histórica de imagens interiores com 130–155 ppi, sem presumir correção.

- Separar claramente fatos comprovados, decisões históricas, cenários planejados e hipóteses ainda não verificadas.
- Registrar fonte oficial, data de consulta, versão do fornecedor e evidência reproduzível para afirmações que mudam com o tempo.
- Não criar contas, publicar ofertas, gastar, contratar ou alterar ativos públicos sem autorização explícita.
- Aplicar isolamento entre projetos, mínimo acesso necessário, tratamento seguro de dados e controle de custos.

### Contrato de ferramenta a implementar

**Entrada mínima:** `task_id`, `actor_id`, `project_id`, `source_artifacts`, `constraints`, `authorized_tools`, `approval_required`, `budget_limit`, `version`.

**Saída mínima:** `status`, `output_artifacts`, `evidence`, `validation`, `cost`, `limitations`, `next_action`.

**Estados possíveis:** `PLANNED`, `BLOCKED`, `READY_FOR_REVIEW`, `TESTED`, `FAILED`; nunca confundir documentação com capacidade instalada. Toda ação externa requer autorização verificável e trilha de auditoria.

### Teste de aceite pendente (não executado)

Imagem de página inteira abaixo da resolução mínima exigida pela gráfica permanece BLOCKED até regeneração em alta resolução.

### Pendências para certificação

- Definir schemas de entrada e saída e adaptadores específicos das plataformas utilizadas.
- Validar fontes oficiais datadas, licenças, direitos, permissões e custos reais.
- Executar cenários positivos, negativos e de falha em sandbox, registrando resultados verificáveis.
- Submeter a revisão independente e aprovação humana antes de publicação, contratação ou compra.

**Integridade:** o texto anterior deste manual foi preservado integralmente, e este adendo incorpora o parecer individual. Nenhuma skill foi instalada ou certificada por esta edição.
