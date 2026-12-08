# SKILL-SL-012 — Ken Burns & Photo Animation

- **ID:** SKILL-SL-012
- **Fonte:** Skills Library (Hermes) — manual local `Ken Burns & Photo Animation`
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Turn finished stills (workbook pages, engraved story plates) into narrated video using slow, eased pan-and-zoom moves driven by the narration — preserving the exact approved art, at zero generation cost, with moves that read as camera work rather than a slideshow.

## Quando usar (gatilho)
- Building a narrated archive-style piece from plates (e.g., the Blue Blood chapter-one Short format).
- Producing a workbook page demo Reel from existing page art.
- Making a stills version of a scene sequence as fallback or comparison to generated clips.

## Quando NÃO usar

- Definindo movimentos antes de a narração existir — a narração comanda e a imagem obedece; a voz nunca é forçada a caber nas figuras.
- Aprofundando crop além do que a resolução da fonte sustenta, ou ampliando JPG pequeno em tela cheia — resolução é o orçamento do movimento; fonte pequena vai emoldurada ou em movimento raso.
- Com zoom pro centro da imagem ou pra fundo vazio por padrão — todo movimento precisa do alvo focal que a frase nomeia; zoom sem alvo nomeado é defeito.

## Entradas
- A locked narration track (recorded or generated voice) with phrase boundaries.
- The highest-resolution masters of the stills (e.g., 2550×3300 masters vs. small ~1102×1427 JPGs).
- An ambient bed track and subtitle text matched to the phrases.

## Saídas
- A rendered video built from stills with phrase-timed moves, ambient bed and subtitles.
- An archived shot list (phrase, source still/crop, focal point in words, move, duration), masters used, and render settings for identical rebuilds.

## Procedimento
1. Lock the narration first: record or generate the voice track and mark phrase boundaries with timestamps. Quality check: write out a phrase list with start times and durations before opening the picture edit; if a phrase has no clear visual subject, rewrite or split the phrase rather than inventing a move for it.
2. Assign one still per phrase. If two phrases compete for one image, split the image into two different crops rather than repeating the same frame. Decision point: reuse is acceptable only when the second crop is visibly different in framing and focal point.
3. For each shot, mark the focal point the current phrase names (record it in words on the shot list, not only as coordinates) and set start and end frames around it — end frame tighter for push-ins.
4. Choose move type per shot, alternating direction against the previous shot; set duration to the phrase length (a full move runs 4–8 seconds). Push-in for discovery/emphasis/named detail; pull-out for context/scale/reveal; lateral pan for a journey, list, or several points named in sequence; static hold for the most important line. Quality check: list move types in order — if any three in a row match, change the middle one or insert a hold.
5. Set speed and easing per shot: use the phrase duration as the move duration, apply ease-in-out, end the move before the phrase ends so the frame settles before the cut, and check slow moves are still perceptible on a small screen (deepen within the resolution budget if needed).
6. Render from the highest-resolution master available; for vertical Reels, frame the art rather than filling the screen when the source is not tall enough. Decision point: choose framed presentation whenever full-bleed would require upscaling or crop away designed margins; never upscale small JPGs full-bleed (they belong in 1080×1350 carousel crops or shallow moves).
7. Add the ambient bed at low level under narration (around −25 dB relative to voice as a starting point, then judge by ear) so cuts between stills don't feel like silence gaps.
8. Burn subtitles in phrases matched to the cuts; check them at phone size.
9. Export, then review the whole piece muted (does the visual sequence make sense?), again audio-only (do the cuts land on phrases?), and a third pass at phone size with sound on.

## Ferramentas/permissões
- FFmpeg official documentation — zoompan and xfade filters (the deterministic render path used for the tested Short).
- Start/end-frame model per Apple Final Cut Pro/iMovie Ken Burns documentation; easing model per Adobe Premiere Pro motion/easing documentation.
- YouTube Help Shorts technical specifications (9:16, length, captions) for the target surface.

## Limites e riscos
- Narration commands, image obeys: never set moves before the narration exists and force the voice to fit the pictures.
- Resolution is the budget for movement: no crop deeper than the source resolution supports.
- Respect the artwork's composition: if a crop would cut a character, label or meaningful edge, reframe or use a shallower move.
- A zoom into empty background or to image center by default is a defect; every move needs the focal target the sentence names.
- Through crossfades, outgoing and incoming moves must not travel in opposing directions at speed.

## Critérios de aceite
- Narration locked and phrases timestamped before any move is set
- Phrase list written, visual subject named per phrase
- One still (or one distinct crop) per phrase
- Focal point marked, in words, for every shot
- No crop deeper than the source resolution supports
- Framed vs. full-bleed decision recorded for low-resolution sources
- Move directions alternate; no three same-direction moves in a row
- At least one deliberate static hold on a key line
- Ease-in-out on all moves; each move settles before its cut
- Ambient bed continuous under narration
- Subtitles phrase-matched and legible at phone size
- Muted review, audio-only review, and phone-size review all passed

## Referências cruzadas

- O animatic de stills dentro do fluxo de episódio: `animation-production-workflows` (SKILL-SL-018, passo 4).
- Uso deste movimento em cortes curtos verticais: `short-form-video-editing` (SKILL-SL-011, passo 6).
- Render determinístico via FFmpeg (zoompan/xfade): skill `ffmpeg` (SKILL-CC-014).

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.

**Changelog — auditoria 2026-12-08 (v1.0.2):** adicionada a seção Referências cruzadas (SL-018, SL-011, ffmpeg CC-014). Método preservado.
