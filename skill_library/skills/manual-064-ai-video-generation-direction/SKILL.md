---
name: manual-064-ai-video-generation-direction
description: "Manual interno Olympus: AI Video Generation Direction. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1fv3FLs91rGvnjS5d_xUq0kWqYJdltLFF/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

# AI Video Generation Direction

## Why it matters

Hermes directs generated video for two productions: the Blue Blood episode pipeline (about 30 short clips per 8.5-minute episode) and Olympus Adventures material. Generation is the expensive, failure-prone stage of both: in the November 2026 tests, twelve clips consumed almost half of a free weekly quota, and an undirected Meta generation produced a port scene that read as the year 1599 for a story set in a futuristic 2193 Brazil — plus a Portuguese gender error baked into its end card.

Direction is what separates a usable clip from quota burned. The approved orb work proved the standard: a realistic 5-second loop that preserves the orb's exact design — same spiral, texture, and colors — with the surrounding ring 100% static and only the core moving. This manual turns that standard into a repeatable directing method for every scene.

There is also a compounding reason: a series is a promise that scene thirty looks like scene one. Each undirected clip is a small re-invention of the world, and small re-inventions accumulate. Direction — anchors, invariants, frozen patterns — is how a one-person pipeline holds a single visual authorship across hundreds of generations.

## Core principles

- Anchor, don't describe from zero. Every canon scene starts from an approved still (a cover, a plate, a character sheet) used as the image-to-video reference. Unguided text-to-video drifts toward the model's stereotype of the subject, not your canon.
- State invariants explicitly. Name what must NOT change — design, colors, costume, era markers — in every prompt, every time. The model does not remember your last clip.
- One motion per clip. A clip does one thing: a slow push-in, water moving, a head turning. Compound motions (camera move + subject move + scene change) are where anatomy and design break.
- Static stays static. Frame elements that must not move (rings, frames, UI, text) are either masked out of the generation or composited afterward from the still. Never ask the model to 'keep it still' and hope.
- Text is never generated. Titles, signs, and captions are added in post-production. Generated text produces misspellings and wrong-language errors that survive casual review.
- Approve one, then batch. The first clip of a scene type is a test: direct it, review it against the checklist, name its defects. Only an approved pattern gets multiplied into a batch.
- Budget in approved seconds, not clips. Log the cost of every generation, including rejects; the metric that matters is quota (or money) per approved second of footage.
- Direction is subtraction. A good prompt spends as much of its length on what must not happen — no extra characters, no era drift, no camera flourish — as on what must. The model's default is maximal invention; the director's job is to fence it.
- Sound is directed separately. Generated audio is reviewed on its own pass, because a visually perfect clip with wrong-era sound fails the scene just as completely. When in doubt, generate silent and build the sound bed in the edit.

## Step-by-step playbook

1. Write the shot list from the narration first: one line per clip with the sentence it illustrates, its duration (5–15s), and its single motion. *Quality check:* if a narration sentence needs two motions, it is two clips — split it on paper, where splitting is free.
2. Pick or produce the anchor still for each scene. If no approved still exists, generate and approve a still first — stills are far cheaper than video rejects. *Decision point:* the anchor is approved as canon, not as "good enough for now" — every clip in the batch inherits its errors.
3. Write the prompt in three blocks: (1) invariants — design, palette, era, what stays identical to the anchor; (2) the one permitted motion, described physically; (3) exclusions — no text, no extra characters, no era drift. *Parameter discipline:* describe motion in physical terms with magnitude ("camera pushes in slowly, about ten percent over the clip") rather than adjectives ("dramatic zoom"), because magnitude is checkable in review and adjectives are not.
4. Generate exactly one test clip per scene type. Watch it at full size and at phone size. *Quality check:* watch it three ways — full play for motion, paused frames for design drift and baked-in text, and muted for whether the motion alone reads correctly.
5. Review against the checklist below. If it fails, name the defect in one sentence (era drift, design change, motion too much, baked-in text) and fix the prompt block responsible — do not just re-roll. *Decision point:* two consecutive failures with the same defect mean the block is wrong, not the luck; rewrite the block. A third failure on the same scene type means the scene changes form — different anchor, simpler motion, or a still with a camera move.
6. When a clip passes, freeze its prompt as the scene's pattern and batch the remaining shots of that type. *Quality check:* spot-review the first batch output against the approved test before generating the rest; patterns drift too, especially across sessions.
7. Composite static elements (frames, rings, titles) in the editor from the original stills, never from generated frames.
8. Log per scene: generations spent, approvals, cost per approved second. Review the log before planning the next episode's shot list.
9. Keep a reject gallery with the defect named. It is the training set for better prompts — and evidence in cross-audits of what was actually shipped versus claimed.

## Checklist

- [ ] Shot list written from locked narration, one motion per clip
- [ ] Anchor still attached and approved before generating
- [ ] Invariants listed in the prompt (design, colors, era, costume)
- [ ] Exactly one motion described, in physical terms with magnitude
- [ ] Exclusions listed (no text, no extra characters, no era drift)
- [ ] No text requested inside the frame
- [ ] Static elements masked or planned for post compositing
- [ ] Test clip reviewed at full size and phone size before batching
- [ ] Defect named in one sentence for every reject
- [ ] Pattern frozen and spot-checked before the full batch runs
- [ ] Cost per approved second logged

## Worked example

The orb set is the method in miniature. The brief for each orb loop was a design-preservation problem, not an invention problem: a realistic 5-second loop that keeps the orb's exact spiral, texture, and colors, with the surrounding ring 100% static and only the inner matter moving. Directing followed the playbook exactly — the approved orb art was the anchor, the invariants named the design elements that could not change, the single permitted motion was the inner flow, and the ring was treated as a static element rather than entrusted to the model. The approved result (the Oceano orb v3 loop, 5.0s) met the standard precisely because the prompt spent most of its length on what must not change. The counter-example arrived undirected: a Meta generation for Blue Blood, given no anchor discipline, rendered the Santarém port as a colonial-era scene — the model's stereotype of "Brazilian port" overrode the story's futuristic 2193 setting — and baked a Portuguese gender error into its end card, the two signature failures (era drift, generated text) in a single clip.

**Variation — directing the Blue Blood intro.** The channel intro needed the opposite emphasis: not design preservation of a single object, but a mood with one protected element. The brief named the invariants (underwater river-bottom world, Amazon palette, the blue presence kept *discreet* — luminous veins and particles, never eliminated), one motion (a slow forward swim along the riverbed), and the exclusions (no text, no surface world, no horror imagery). The lesson: degree words in a brief ("more discreet") are invariants too — they set a level, not an on/off switch — and review must check the level, not just the presence of the element.

## Templates & cheat sheet

**Prompt block template**
```
ANCHOR: <approved still / reference>
INVARIANTS: <design, palette, era markers, costume — what stays identical>
MOTION (one only): <physical description + magnitude + duration>
EXCLUSIONS: no text · no extra characters · no <era/style drift> · no <project-specific>
STATIC (post, not generated): <rings, frames, titles to composite later>
```

**Shot-list row**
```
# · narration line · duration · anchor · one motion · scene type · status (test/batch/approved)
```

**Defect vocabulary (name rejects in one sentence, using these terms)**
- Era drift — the scene's century or setting moved (the 1599 port).
- Design change — a canon object's shape, colors, or texture differ from the anchor.
- Motion excess — more movement than the one permitted motion, or movement in a static element.
- Baked-in text — any lettering rendered by the model, right or wrong.
- Anatomy break — hands, faces, or bodies deforming during motion.
- Stereotype pull — the model's generic version of the subject replacing the project's specific one.

## Common mistakes

- Directing by adjective ('cinematic, epic, futuristic') instead of by invariant and motion — adjectives are where stereotypes enter.
- Text-to-video for canon scenes that already have approved art.
- Generating a whole episode before reviewing clip one; the quota math (30 clips ≈ more than a free week) makes this a budget failure, not just a quality one.
- Rotating or zooming a still and calling it animation — rejected on sight in Felipe's reviews.
- Accepting 'close enough' design drift in clip 3 of 30; drift compounds across an episode until the character is unrecognizable.
- Letting a generator render end cards or signage, then shipping its language errors.
- **Re-rolling instead of revising** — regenerating the same prompt hoping for luck, which spends quota to learn nothing. *Fix:* every reject gets a named defect and a changed prompt block; a generation with no hypothesis is a lottery ticket.
- **Approving at phone size only** — small screens hide design drift and fine text artifacts that the full-size frame shows immediately. *Fix:* the review pass is full size first (defects), phone size second (readability) — both, in that order.
- **Forgetting the exclusions in batch prompts** — the test prompt was careful, the batch prompts were pasted from memory and lost the "no text" line. *Fix:* batches run from the frozen pattern text, copied verbatim, never retyped.

## Going deeper

- **Motion magnitude as a series parameter.** Once a production finds its motion vocabulary (how fast push-ins run, how much water movement reads as calm), record the magnitudes in the pattern library. Consistent motion speed across episodes is an invisible continuity cue.
- **Anchor hierarchies.** Not all anchors are equal: a master anchor (the approved character sheet) governs identity; scene anchors govern a location; frame anchors (a previous clip's last frame) govern continuation. When anchors conflict, the higher one wins and the conflict is logged.
- **Designing shots the model can actually do.** Some motions are reliably generatable (slow push-ins, flowing water, drifting particles, gentle turns) and some are chronic failure sources (precise hand-object interaction, multi-character choreography, readable screens). A mature shot list routes around the weak set by design — the interaction happens off-screen, in a cutaway, or as a still.
- **Quota-aware scheduling.** When generation runs on a capped allowance, generate the riskiest scene types early in the allowance cycle, when a failed experiment can still be retried — not in the final batch, where a failure has no budget left.

## Sources

- Runway — Gen-4 image-to-video prompting documentation (official vendor documentation) — primary reference for image-to-video anchoring and motion description.
- Google DeepMind — Veo prompt guide (official vendor documentation) — subject / context / action / style prompt structure for generated video.
- Kling AI — official user guides (official vendor documentation) — element-consistency and reference-image features for character work.
- ElevenLabs — official documentation on voice and audio production (official vendor documentation) — for the narration that shot lists are built from.
- YouTube Help — AI content disclosure requirements (platform policy, official) — altered/synthetic content must be disclosed; a production constraint, not an afterthought.

## Tested vs hypothesis

Tested in production, November 2026: the anchor-and-invariant method produced the approved Oceano orb v3 loop (5.0s, ring static, core-only motion), and its absence produced the rejected Meta port generation (era drift to a colonial-looking port, gender error in the end card). Hypothesis: the cost-per-approved-second ceiling measured on orb and plate work generalizes to full episode scenes — to be confirmed on the first complete episode. The "Going deeper" practices (anchor hierarchies, motion-magnitude libraries, quota-aware scheduling) are direction discipline generalized from the tested orb and intro work plus the cited vendor guidance — presented as guidance, not as measured results on a full episode.


---

## Adendo de auditoria e padronização — Athena — 2026-11-17

**Manual:** MANUAL_064 — AI Video Generation Direction (Hermes)  
**Status:** DOCUMENTADO / AUDITADO — NÃO TESTADO / NÃO CERTIFICADO.  
**Origem:** parecer de auditoria individual registrado nos comentários do arquivo no Google Drive.  
**Escopo:** complemento documental; não instala skills, não altera runtime e não certifica testes.

### Contrato operacional e ajustes necessários

Criar shot list com shot_id, duração, fps, aspecto, referência visual, câmera, movimento, prompt, negativos, versão do gerador e fonte/licença dos assets. Verificar endpoint e capacidade do gerador antes de reservar custo. Inspecionar frames-chave, continuidade, canon, trilha e export; registrar custo real e artefatos renderizados.

**Contrato mínimo de entrada:** `task_id`, `actor_id`, `project_id`, `input_artifacts`, `constraints`, `authorized_tools`, `approval_required`, `budget_limit`, `version`. Validar presença, tipos e permissões no host real; campos não aplicáveis devem ser explicitamente documentados.

**Contrato mínimo de saída:** `status`, `output_artifacts`, `evidence`, `validation`, `cost`, `limitations`, `next_action`. Usar estados `DOCUMENTED`, `BLOCKED`, `FAILED`, `TESTED` e `APPROVED` somente quando sustentados por evidência; jamais confundir planejamento com execução.

### Testes de aceite a executar (não executados)

Cenas devem preservar canon e continuidade; arquivo exportado deve passar duração/aspecto especificados. Gerador indisponível ou sem licença válida resulta em BLOCKED, nunca em sucesso fictício.

Registrar para cada teste: ambiente/host, versão, entrada, resultado esperado, resultado observado, data, artefato/log e responsável. Sem execução verificável, manter o status de **não testado**.

### Pendências para certificação

- Definir schema de entradas e saídas e adaptador específico do host/provedor.
- Revisar fontes, datas, licenças e autorizações relevantes.
- Executar testes em sandbox com evidências reproduzíveis e sem exposição de segredos.
- Obter revisão independente e aprovação antes de uso operacional sensível ou publicação.

**Rastreabilidade:** conteúdo original mantido integralmente; adendo derivado do parecer de 2026-11-17.
