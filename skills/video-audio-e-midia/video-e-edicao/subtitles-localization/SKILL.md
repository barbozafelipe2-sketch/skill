# SKILL-SL-015 — Subtitles & Localization

- **ID:** SKILL-SL-015
- **Fonte:** Skills Library (Hermes) — manual local `Subtitles & Localization`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Produce subtitle tracks and localized packages from one master script — PT source of truth, EN/ES translated from the timed track with locked canon glossary — so all three tracks describe identical cuts, stay readable at speech speed, and survive a per-track QC sign-off.

## Quando usar (gatilho)
- Subtitling a Blue Blood episode in PT/EN/ES for the single trilingual channel (multi-audio + paired subtitles).
- Re-timing episode subtitles for Shorts cut from the episode.
- Localizing titles/descriptions for a release.
- Producing subtitles for Olympus Adventures children's material (stricter reader rules).
- Correcting an error in a published track.

## Quando NÃO usar

- Entregando legenda automática como produto — auto-caption é rascunho; toda faixa passa por revisão humana antes de publicar.
- Traduzindo, 'corrigindo' ou aproximando termo de cânone — o glossário travado é a lei, incluindo as formas erradas proibidas.
- Queimando um idioma no master de longa duração — burn-in é só de entregável por superfície (Shorts/Reels); o longa guarda os arquivos de texto temporizados.
- Truncando o arquivo de legendas do episódio pra legendar um Short — as cues se re-temporizam nos pontos de corte do Short.

## Entradas
- The approved PT narration script — identical to the text actually recorded.
- The recorded narration (timing is done against the recording, not estimated length).
- A project glossary: proper names, invented terms and fixed phrases with approved form per language, including forbidden near-miss forms.
- The picture edit (translation and QC are done against the picture, cue by cue).

## Saídas
- Timed subtitle files (SRT/WebVTT) per language, named and versioned, archived with the master.
- Localized titles/descriptions per language.
- A completed per-track QC log (full-speed watch, glossary search, numbers search, cue-over-scene-change check, reviewer).

## Procedimento
1. Lock the glossary first, before translating anything: list proper names, invented terms and fixed phrases with their approved form in each language, plus the wrong forms auto-captions/translators most often produce, marked forbidden. Decision point per term: keep original, translate always, or translate only when the narration does — record the decision. (Blue Blood starter: Blue Matter kept in all languages; Instituto Aruanã; Santarém/Longmen unchanged.)
2. Finalize the source script: subtitle work starts only from the approved PT narration script, the same text Felipe records.
3. Time the source-language track against the recorded narration: break narration into cues at phrase boundaries, one thought per cue, max two lines. Check each cue's duration against its character count; split long sentences rather than letting cues linger or flash. Quality check: play the timed track muted with the picture — each cue appears with its phrase, survives long enough to read once comfortably, and leaves before the next thought.
4. Translate from the timed track, cue by cue against the picture: EN and ES keep the same cue structure, condensing where the target language runs longer (Spanish typically expands vs. Portuguese) using the condensation ladder — cut (1) filler and hedges, (2) repetition of what the picture shows, (3) adjectives carrying no fact, (4) rephrase the cue shorter. Never cut names, numbers, negations, or the fact the hook promised.
5. Adapt the register: Blue Blood keeps the archive tone (formal, restrained) in every language; Olympus Adventures uses short sentences and concrete words in every language, and any word a page is teaching appears exactly as on the page.
6. Localize the package: translate titles and descriptions natively (not word-for-word), keep the hook first, preserve names and the call to action; present numbers, dates and units in each language's convention without changing their values.
7. QC pass per track: watch each track once at full speed (names match glossary, numbers match script, no cue covers a scene change awkwardly, no line exceeds two lines, no orphaned punctuation), then run a second targeted pass hunting only glossary terms and numbers. For Shorts: re-time cues to the Short's edit points — never merely truncate the episode file.
8. Deliver in standard formats: SRT or WebVTT uploads for YouTube long-form; burned-in captions only for per-surface deliverables like Shorts/Reels. Name files by project, episode, language and version, and archive the timed text files with the master.
9. Post-publication corrections: fix the timed text file first, then every derivative (long-form track, Shorts re-cuts, burned-in versions to re-render); log the correction with episode, cue and languages affected.

## Ferramentas/permissões
- YouTube subtitle/caption uploads and multi-language audio features (YouTube Help documentation).
- Professional references named in the manual: Netflix Timed Text Style Guide, W3C WebVTT specification and WCAG caption guidance, BBC Subtitle Guidelines.

## Limites e riscos
- Auto-captions are a draft, never a deliverable; every auto-generated track is human-reviewed before publication.
- Canon terms are never translated, "corrected," or auto-transcribed into near-misses; the glossary is the law.
- Cue rules: ≤2 lines per cue; break at phrase/clause boundaries; lines preferably under ~42 characters; minimum cue ~1 second, maximum ~7 seconds; never split a name+surname or a number+unit across cues; never let a cue straddle a scene change.
- Subtitles translate meaning, not words; a faithful-but-unreadable subtitle is a failed subtitle — rewrite shorter, never speed up the viewer.
- Never burn one language into the long-form master; burn only per-surface deliverables.
- Children's subtitles are stricter: shorter cues, concrete vocabulary, generous durations, no condensation that removes the word being taught.
- When a release carries multiple audio tracks, spot-check the cross-pairings viewers actually choose (one language's audio with another's subtitles); one timing file does not automatically serve every audio version.

## Critérios de aceite
- Glossary locked before translation, including forbidden near-miss forms
- Source script approved and identical to the recorded narration
- Glossary terms spelled identically in all tracks
- Numbers, years (2193), and quantities match the script
- No cue longer than 2 lines; no cue under 1s
- Each cue timed against the recording and checked muted, with picture
- EN/ES condensed by cutting filler, never facts, names, or numbers
- Register checked per project (archive tone / children's concrete language)
- Titles/descriptions localized, hook intact
- Numbers and dates presented in each language's convention, values unchanged
- Watched once at full speed per language
- Dedicated glossary-and-numbers search pass completed per track
- Shorts cues re-timed to the Short's edit, not truncated from the episode file
- Timed text files named, versioned, and archived with the master

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
