# SKILL-SL-011 — Short-Form Video Editing

- **ID:** SKILL-SL-011
- **Fonte:** Skills Library (Hermes) — manual local `Short-Form Video Editing`
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Edit vertical short-form videos (Shorts/Reels) that deliver one complete beat — hook in the first 1–2 seconds, captions proofread against the approved script, safe zones respected, and a loop or door at the end — for discovery across Blue Blood, Olympus Adventures and Hercules Hub.

## Quando usar (gatilho)
- Cutting Shorts from a long episode (Blue Blood plans 2 Shorts per 8.5-minute episode).
- Producing mini-animation Reels from workbook pages (Olympus Adventures).
- Cutting fitness Reels from the project's own exercise/food bank (Hercules Hub).
- Reposting a vertical cut to a second surface with different UI overlays.

## Quando NÃO usar

- Com mais de uma ideia no corte — um short entrega um beat completo; se a frase-resumo precisa de 'e depois', são dois beats.
- Revelando o final/a solução que o produto vende, ou abrindo com marca, logo, saudação ou fade-in lento — demo de workbook para antes da resposta e o hook ocupa os primeiros 1–2 segundos.
- Publicando o mesmo arquivo em toda superfície sem conferir as zonas seguras de cada uma, ou reordenando/inventando alegações pra corrigir retenção ao custo do cânone e da confiança.
- Sem a aprovação do Felipe sobre o arquivo exato — nada publica não aprovado.

## Entradas
- Source material (long episode, plates, workbook page, or footage) and its transcript where available.
- The approved script (captions are proofread against it, not against speech recognition).
- The primary surface decision (Shorts, Reels, or another vertical surface).
- Project canon facts (names, years, terms) for the canon check.

## Saídas
- A finished vertical MP4 (1080×1920, H.264) with hook, one beat, captions, sound bed and loop/door ending.
- Exceção de projeto — Blue Blood Shorts: o formato travado é o da `video-cinematografico` (SKILL-HERMES-VID-001): ~30 s, 720×1280, SEM áudio embutido (a narração é a voz clonada do Felipe, gerada e adicionada por ele). O padrão 1080×1920 acima vale pras demais frentes.
- A batch log entry for series work (source timecodes, hook, payoff, door).

## Procedimento
1. Pick the beat: choose the single strongest, self-contained moment (the anomaly, transformation, or punchline); from a long episode, scan the transcript for the most self-contained 20–50 seconds. Decision point: if the beat needs prior episodes to make sense, add one orienting phrase or choose a different beat. Quality check: summarise the beat in one sentence — if it needs "and then," it is probably two beats.
2. Write the hook line first, before touching the timeline; it must work as text on a silent screen. Draft at least three variants (question, statement of anomaly, direct instruction/challenge) and choose the most specific, not merely the loudest. Quality check: hook + final line together should promise and close the same idea.
3. Format for the platform: vertical 9:16, 1080×1920; keep faces, captions and key objects inside the central safe area, away from the right-side action buttons and bottom caption zone. Decide the primary surface first, then check other surfaces against it; keep essential text away from edges.
4. Assemble the rough cut in the order: hook → context in one breath → payoff → loop/door. Target whatever the beat needs; most strong Shorts land between 20 and 60 seconds. Reordering is normal provided canon facts, chronology claims and cause-and-effect are not distorted.
5. Tighten in passes: first remove mistakes and dead air (no pause longer than a natural breath), then shorten phrases that repeat what the picture or captions already show, then fine-tune frames. Cut on natural breaths and sentence boundaries. Quality check: play at normal speed without watching the timeline and mark every attention dip — each mark is a cut, a visual change, or a deliberate pause that must justify itself. No two consecutive seconds visually identical unless deliberate.
6. Add motion to stills: for image-based shorts, apply slow zooms/pans aimed at the focal point the current phrase names; alternate directions so consecutive scenes don't feel mechanical (see the Ken Burns & Photo Animation manual for duration, easing and resolution limits).
7. Caption it: burn in captions synced to phrases (not whole paragraphs), high contrast, large enough to read on a phone at arm's length. Proofread against the approved script, with a separate pass for names, invented terms, numbers and years. (For long-form, keep timed text files instead of burning one language into the master.)
8. Sound bed: one continuous music/ambience layer under the whole cut at low volume, ducked under narration, present from the first second (no slow fade-in under the hook); normalize loudness. Quality check: listen on a phone speaker — if consonants disappear under the bed, lower the bed before raising the voice.
9. Add on-screen reinforcement sparingly: only one reinforcement competes with the captions at a time; if the viewer must choose between two text layers, one is redundant.
10. Export and QC: export H.264 MP4, 1080×1920. Watch once muted, once with sound, once on a small preview. Final checks: first frame, last frame, caption spelling, safe zones, loudness relative to a known-good published short, and file naming (project, beat, version, language). Hand to Felipe for approval — nothing publishes unapproved.

## Ferramentas/permissões
- Editing/export tooling referenced by the manual: Adobe Premiere Pro and DaVinci Resolve documentation for editing, loudness and export standards; ITU-R BS.1770 as the loudness measurement basis.
- Felipe's approval is required before publishing.

## Limites e riscos
- One idea per short; a Short must deliver one complete beat, not tease like a trailer.
- Never reveal the ending/solution the product sells (no solving the mystery or showing the final page; workbook demos stop before the answer).
- Never open with branding, a logo, a greeting or a slow fade-in.
- Do not post the same file everywhere without checking each surface's safe zones.
- Do not reorder or invent claims to fix retention dips at the cost of canon/trust.
- Do not cut so tightly that comprehension breaks for younger or second-language viewers.

## Critérios de aceite
- First frame readable as a thumbnail; hook visible without sound
- Beat summarised in one sentence; no second idea competing for the cut
- At least three hook variants drafted; most specific variant chosen
- 1080×1920, 9:16, nothing important under bottom caption zone or right rail
- Safe zones checked for the primary surface and for any repost surface
- Captions synced to phrases, contrast checked on a bright frame
- Captions proofread against the approved script, including names and numbers
- No dead air > 0.5s that isn't a deliberate beat
- Visual change or deliberate hold justified in every segment
- Sound bed continuous, ducked under narration, clear on a phone speaker
- Last 2 seconds: loop-back line or explicit next step
- Canon check: names, years, and facts match the source document
- Muted pass, sound-on pass, and small-preview pass all completed
- Felipe approved the exact file

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.

**Changelog — auditoria 2026-12-08 (v1.0.2):** adicionada a exceção de formato dos Blue Blood Shorts (720×1280, sem áudio — SKILL-HERMES-VID-001) nas Saídas, resolvendo a divergência aparente com o padrão 1080×1920. Método preservado.
