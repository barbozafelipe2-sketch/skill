# SKILL-SL-013 — Color Grading

- **ID:** SKILL-SL-013
- **Fonte:** Skills Library (Hermes) — manual local `Color Grading`
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Grade assembled sequences from mixed sources (AI-generated clips, archival plates, workbook art, phone footage) into one continuous world: normalize first, apply one uniform recipe per sequence, protect the project's signature color, and verify with scopes and multi-screen QC.

## Quando usar (gatilho)
- Stitching clips generated in separate rounds into one film (Blue Blood).
- Preparing workbook page videos that must stay identical to the printed page (Olympus Adventures).
- Giving phone-shot training clips a consistent channel grade (Hercules Hub).
- Rebuilding a scene later from an archived recipe.

## Quando NÃO usar

- Misturando correção e look no mesmo passe — corrige-se primeiro (exposição e balanço de branco), o look vem depois, como receita única por sequência, nunca 'melhor look' por clipe.
- Usando o grade como substituto do QC — grade não conserta junção ruim, texto embutido nem artefato; isso se pega na inspeção de frames.
- Aplicando grão ou vinheta em arte educacional plana de workbook — o 'look' ali é fidelidade à página impressa.
- Esmagando cena noturna pro preto ou saturando até clipar a cor-assinatura — a cor-assinatura bate com o frame de referência em todo plano em que aparece, aberto ou fechado.

## Entradas
- A locked picture edit (grading starts only after the edit is locked).
- The approved reference for signature color and, for workbook material, the physical or approved digital page.
- Scopes (waveform/vectorscope in DaVinci Resolve or FFmpeg signalstats).
- Delivery target: SDR Rec. 709 for YouTube unless there is a deliberate HDR plan.

## Saídas
- A graded master plus a lighter view copy.
- An archived, named, versioned recipe card (contrast, saturation, grain, vignette, signature color reference frame, color space) and per-sequence grading log.

## Procedimento
1. Lock the picture edit first; grading an unlocked edit wastes passes on shots that will be cut.
2. Choose a reference frame per sequence before touching any controls: the shot that best represents the intended exposure, temperature and signature colour. Decision point: if no existing shot represents the intended look, grade one hero shot first, save it as the reference, and match the rest to it.
3. Normalize each clip: match exposure and white balance so all shots sit in the same range before any look is applied, using scopes (compare waveform levels for sky, skin, white/grey objects across adjacent shots). For mixed sources, normalize each source type separately first. Quality check: play the normalised sequence with the look disabled — adjacent shots should already feel like one scene, only plainer.
4. Apply the sequence-wide treatment — contrast, saturation, grain, vignette — as one recipe over the whole stitch, never per-clip "best looks." (Verified Blue Blood test recipe, FFmpeg, applied once over the stitched master: eq=contrast=1.04:saturation=1.06, noise=alls=6:allf=t, vignette.)
5. Shot-match the outliers (night shots, macros, clips from a warmer/cooler generation round): correct outliers toward the sequence/reference, never the sequence toward an outlier. Triage one variable at a time: exposure first, then white balance, then saturation (re-check the signature colour after saturation).
6. Check the signature color in every scene it appears, in wide shots as well as close-ups; it must match its reference frame exactly.
7. Check reference points — faces, sky, familiar objects, and printed page colours — against the physical or approved digital reference, not against memory. Check the brightest, darkest and most saturated frames for clipping.
8. QC the graded master frame by frame at the joins (scrub slowly across every dissolve), then on a second screen (phone) at viewing size.
9. Export one master and one lighter view copy; archive the exact recipe (filter string or node tree) named with project, sequence and version, together with the reference frame, source list and export settings, recording the color space (Rec. 709).

## Ferramentas/permissões
- DaVinci Resolve (Reference Manual and official color training materials) and/or FFmpeg (eq, noise, vignette, signalstats filters).
- ITU-R Recommendation BT.709 colorimetry.

## Limites e riscos
- Correct first, create the look second; never mix correction and styling in one pass.
- The grade is not a substitute for QC: it cannot repair a bad join, burned-in text or artifacts — those are caught in frame inspection.
- For flat educational/workbook art, default to no grain and no vignette; the "look" is fidelity to the printed page.
- Do not crush night scenes into black or push saturation until the signature color clips.
- Any HDR/wide-gamut experiment is a separate deliberate project, never an export checkbox on an SDR master.
- Risky transforms (e.g., day-for-night) must be applied at sequence level with a re-selected reference frame and full re-checks, never to a single shot.

## Critérios de aceite
- Picture edit locked before grading started
- Reference frame chosen per sequence before grading
- Every clip normalized for exposure and white balance
- Normalised sequence checked with the look disabled
- One uniform recipe applied across the whole sequence
- Signature color matched against its reference frame, in wides and close-ups
- Skin, sky, and familiar-object colours checked against reference
- Brightest, darkest, and most saturated frames checked for clipping
- Night and macro shots individually matched to the set
- Joins inspected frame by frame after grading
- Phone-size viewing check passed
- Recipe archived, named, and versioned with the project files

## Referências cruzadas

- Filtros FFmpeg citados (eq, noise, vignette, signalstats): skill `ffmpeg` (SKILL-CC-014).
- QC de frames e junções é pré-requisito do grade, não parte dele: `generated_video_checks` (e, no cânone Olympus Adventures, `olympus_adventures_animation`).
- Loudnorm e cama de áudio do master gradeado: `sound-design-mixing` (SKILL-SL-014).

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.

**Changelog — auditoria 2026-12-08 (v1.0.2):** adicionada a seção Referências cruzadas (ffmpeg CC-014, QC de frames, SL-014). Método preservado.
