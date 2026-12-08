# SKILL-SL-042 — Audiobook Production

- **ID:** SKILL-SL-042
- **Fonte:** Skills Library (Hermes) — manual local "Audiobook Production"
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Produce a retail audiobook edition from a frozen manuscript in Felipe's own cloned voice — rights confirmed, narration script and pronunciation bible prepared, chapters generated/edited/mastered to the platform's published technical spec, fully QC'd against the text, and submitted — keeping the retail audiobook strictly separate from the YouTube channel's teaser episodes.

## Quando usar (gatilho)
- The final PT manuscript of a Blue Blood book has closed and the audiobook edition is to be produced
- Planning distribution (ACX/Audible, Findaway) or checking synthetic-narration terms
- A post-release audio error is reported and a retake/correction is needed

## Quando NÃO usar

- Antes de o manuscrito PT final fechar — regra permanente do Felipe: sem trabalho de audiobook com texto aberto, e episódio de canal nunca narra capítulo inteiro.
- Publicando capítulos do audiobook como conteúdo de canal — o canal é teaser na mesma voz; o audiobook é o texto completo, vendido; os registros de produção ficam separados.
- Escolhendo a amostra de varejo de um clímax — a amostra fisga, não entrega spoiler.
- Trocando a versão do modelo de voz no meio do livro — mudança de voz só em fronteira de livro; e a aceitação da narração sintética nos termos vigentes de cada plataforma é hipótese, não fato provado.

## Entradas
- The final, frozen, proofed manuscript (narration source)
- Rights record: text and voice both Felipe's; cloned voice used with his consent
- Target platforms and their current submission requirements and synthetic-narration terms
- The book cover (to adapt into the square audiobook cover)

## Saídas
- One mastered audio file per chapter, all inside the platform's published loudness/peak/noise-floor window
- A retail package: opening/closing credits, retail sample, square audiobook cover
- A pronunciation bible with reference audio, a session lock, and per-file QC records
- A recorded distribution decision (exclusive vs. wide, territories, review date) and a retake log

## Procedimento
1. Confirm rights and edition: record that the audiobook derives from the final PT manuscript, and note target platforms (ACX/Audible, plus an aggregator such as Findaway for wide distribution).
2. Freeze the text and prepare a narration script: mark chapter files, front/back matter to include or exclude, and anything visual in print (maps, tables) needing a spoken adaptation or omission.
3. Build the pronunciation bible: record the locked reading of every proper name and invented term, with a short reference audio for each; also write down the reading conventions (numbers, dates, abbreviations, chapter epigraphs, foreign words) before session one.
4. Check current platform terms for synthetic narration on each target platform and record what is allowed and what must be disclosed — before production, not at upload.
5. Produce a pilot chapter first: run one representative chapter — dialogue and narration both — through generation, editing, mastering, and QC end to end; measure the real time and cost per finished hour, which decides whether the full book is viable now and sets the per-book budget.
6. Record (or generate) chapter by chapter in the cloned voice, one file per chapter, with session and voice settings identical across sessions. Quality check at every chapter boundary: compare the first minute of the new chapter against the last minute of the previous one.
7. Edit against the text: a proof-listener follows the manuscript and logs every deviation with timestamps; fix by patching only the affected passage with matched settings.
8. Master every file into the published window (loudness, peak, noise floor per ACX's current requirements), one format and sample rate throughout.
9. Assemble the retail package: opening and closing credits, a retail sample (an excerpt chosen to hook, not spoil), plus a square audiobook cover adapted from the book cover.
10. Run full QC: complete listen against the manuscript, level report per file, final check of naming and order.
11. Submit and respond to platform QC: fix flagged files at passage level, re-master the replacement to match, resubmit.
12. Keep channel and audiobook separate in production records: channel episodes are teasers in the same voice; the audiobook is the complete text, sold. Never publish audiobook chapters as channel content.
13. Archive masters and project files (unedited chapter audio, pronunciation bible, settings) so the next book starts from a known state.
14. Decide distribution terms with the numbers in front of you: exclusive vs. wide distribution, territory, and royalty structure, decided at submission using the pilot's real cost per finished hour and the channel's actual audience data; record the decision and its review date.
15. Keep a standing retake protocol: log any post-release error report, verify against the text, patch the passage with the locked session settings, re-master, and replace the file through the distributor's correction process.

## Ferramentas/permissões
- ElevenLabs voice cloning (Felipe's own voice, with his consent)
- Distribution platforms: ACX/Audible and Findaway (Spotify) — verify current terms and technical requirements before production and again before submission

## Referência cruzada

- A bíblia de pronúncia deste audiobook e o léxico de pronúncia do canal (`voice-cloning-tts-production`, SKILL-SL-006) cobrem o mesmo universo (Blue Blood): manter as formas aprovadas consistentes entre os dois artefatos — divergência de pronúncia entre canal e audiobook é defeito de cânone.

## Limites e riscos
- No audiobook work before the PT manuscript closes (Felipe's standing rule), and channel episodes never narrate whole chapters
- Files outside the published spec are rejected, not fixed — check current requirements before recording a single chapter
- Platform policies on synthetic narration change repeatedly and differ by distributor; acceptance of this cloned-voice production under the terms in force at submission is a hypothesis, not proven
- The retail sample must hook, not spoil — never choose it from a climax
- Voice-model version changes at the vendor across a multi-year saga are a known risk; accept any voice change only at a book boundary, never mid-book

## Critérios de aceite
- Final, frozen PT manuscript confirmed as the narration source
- Rights recorded: text and voice both Felipe's, cloned voice used with his consent
- Pronunciation bible built (names, invented terms, places) with reference audio
- Current synthetic-narration terms checked for every target platform; disclosure duties recorded
- One chapter per file; voice and session settings identical across all files
- Proof-listen completed against the manuscript; deviation log cleared
- Every file inside the platform's published loudness, peak, and noise-floor window
- Opening credits, closing credits, retail sample, and square cover produced
- Full end-to-end QC listen passed; file names and order verified
- Pilot chapter produced end to end; real cost and time per finished hour measured and recorded
- Reading conventions (numbers, dates, abbreviations, foreign words) written down before session one
- Chapter-boundary drift check passed for every chapter join
- Distribution decision (exclusive vs. wide, territories) recorded with a review date
- Retake/correction protocol documented for post-release errors

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.

**Changelog — auditoria 2026-12-08 (v1.0.2):** adicionada a Referência cruzada pra SKILL-SL-006 exigindo consistência entre a bíblia de pronúncia do audiobook e o léxico do canal. Método preservado.
