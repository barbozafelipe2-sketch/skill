# SKILL-SL-018 — Animation Production Workflows

- **ID:** SKILL-SL-018
- **Fonte:** Skills Library (Hermes) — manual local `Animation Production Workflows`
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Produce animated/narrated video within a generation budget: decide in stills with a beat map and an approved animatic, generate motion only where movement carries story, QC every generated frame at gates between small rounds, and always keep a shippable stills fallback.

## Quando usar (gatilho)
- Planning an episode or Short that mixes existing art, new plates and generated clips (Blue Blood).
- Producing a workbook page demo from finished art (Olympus Adventures).
- Reviewing a generation round before spending on the next one.

## Quando NÃO usar

- Para gerar clipe de linha de narração ainda não travada — nenhum clipe nasce de script destravado.
- Quando o movimento é só "pra parecer mais vivo" — sem trabalho narrativo, use movimento de câmera sobre a placa.
- Para re-temporizar a narração e salvar um clipe — o timing da voz manda na edição, nunca o contrário.
- Para publicar sem a aprovação do Felipe — todo master passa por aprovação antes de publicar.

## Entradas
- A locked narration script (no clip is generated for an unlocked line).
- Approved anchor/reference stills for every recurring character, place and signature object.
- A generation budget/allowance for the episode and a cost ledger.
- Real narration durations (the real recording where available).

## Saídas
- A finished master plus a stills fallback version.
- The beat map, per-episode cost ledger (clips budgeted/generated, regenerations, stills beats, finished seconds), gate decision records, and an archive of scripts, prompts and stitch settings so any scene can be rebuilt exactly.

## Procedimento
1. Lock the narration script and split it into beats, one visual idea per beat (one beat per narration thought, not per sentence). Quality check: read the beat list without the script — the story should still be followable from the visual ideas alone.
2. Assign each beat a source in the beat map — existing art, new still plate, or generated clip — with the cost written next to it, plus anchor reference, move and duration. Decision point (motion test): generated clip only if movement itself carries story (approach, reveal, transformation, danger arriving, time passing); plate with a camera move if emphasis/reveal is enough; existing art if the beat is informational. Quality check: total the cost column before anything is made; if over budget, demote beats on paper.
3. Produce or select the anchor stills and get them approved before any motion work. Every recurring character, place and signature object gets an anchor; generation is always from the approved reference, never from text alone.
4. Build the animatic: stills with Ken Burns moves, temp narration, real durations. Approve the animatic itself (watched at full length without pausing), not the idea; mark every beat where attention dips — those are the only candidates for extra motion spend beyond the map. The animatic is also the shippable stills fallback.
5. Generate motion clips in small rounds for the beats that earned them (tested pattern: rounds of six), chaining continuation clips from the approved previous clip's snapshot. Never open a new round while the previous round has unreviewed clips. Gate decision at each QC, in cost order: accept, cut around the flaw, demote the beat to a still, or regenerate (last resort).
6. Extract frames from every generated clip and QC against the card: no readable text anywhere, hands and faces correct, wardrobe and props match the anchor, motion goes the intended direction, signature elements match canon color and shape. Check the joins too: last frame of each accepted clip beside the first frame of the next (light, palette, prop position, signature elements).
7. Stitch with one uniform grade and a continuous audio bed; master, caption, and route for approval before anything publishes. Final check: watch the master once at full speed (pacing/audio) and once muted (visual continuity).

## Ferramentas/permissões
- FFmpeg official documentation (xfade, acrossfade, zoompan, frame extraction).
- References named in the manual: Richard Williams, "The Animator's Survival Kit"; Winder & Dowlatabadi, "Producing Animation"; YouTube Creator Academy production resources.
- Felipe's approval before anything publishes.

## Limites e riscos
- Motion must have a narrative job; if the answer is only "it looks more alive," use a camera move instead.
- Beauty is not a gate criterion: a beautiful but off-canon clip is demoted or rejected, and the failure mode is recorded in the prompt notes.
- Narration timing drives the edit: fit picture to the locked voice track, never re-time narration to rescue one clip.
- Cap any single beat's generations in the ledger before the round opens; if the cap is reached, the beat ships as a still.
- Decide the master frame first and crop generated material to it rather than stretching; check crops at frame-QC.
- For workbook demos, the demo stops before the payoff/answer — the page itself is the product — and no effect may alter character design, colors or counts on the page.
- A render alone is not an archive: script version, anchors, exact prompts, generation settings and stitch recipe must survive together.

## Critérios de aceite
- Narration script locked before generation started
- Beat map assigns every beat a source and a cost
- Beat map totalled and within budget before production
- Anchor stills approved for characters, places, signature objects
- Animatic approved at real durations
- Motion generated in small rounds with QC gates between rounds
- Continuation clips chained from approved snapshots
- Every generated clip frame-checked for text and artifacts
- Joins checked: last frame vs. next first frame
- Gate decisions recorded (accept / cut around / demote / regenerate)
- Master watched full-speed and muted before approval routing
- Prompts, recipes, and stitch settings archived with the project

## Referências cruzadas

- Movimento de câmera sobre placas e o animatic (passo 4): `ken-burns-photo-animation` (SKILL-SL-012).
- Direção de clipes gerados (âncoras, um movimento por clipe): `ai-video-generation-direction` (SKILL-SL-004); neste workspace, a direção operacional é `video-cinematografico` (SKILL-HERMES-VID-001).
- QC de frames dos clipes gerados (passo 6): `generated_video_checks`; dentro do cânone Olympus Adventures, `olympus_adventures_animation`.
- Grade uniforme da costura (passo 7): `color-grading` (SKILL-SL-013); cama de áudio e loudnorm: `sound-design-mixing` (SKILL-SL-014).

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.

**Changelog — auditoria 2026-12-08 (v1.0.2):** adicionada a seção Referências cruzadas ligando os passos 4, 6 e 7 às skills donas de cada método (SL-012, SL-004/VID-001, `generated_video_checks`, SL-013, SL-014). Método preservado.
