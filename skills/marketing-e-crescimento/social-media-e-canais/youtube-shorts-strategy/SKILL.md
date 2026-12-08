# SKILL-SL-021 — YouTube Shorts Strategy

- **ID:** SKILL-SL-021
- **Fonte:** Skills Library (Hermes) — manual local `YouTube Shorts Strategy`
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Use YouTube Shorts as the discovery layer for long episodes: recut two self-contained beats per weekly episode into six trilingual vertical files that stand alone in a stranger's feed and lead viewers back to the full episode on one channel.

## Quando usar (gatilho)
- At episode script stage, to mark Short beats; after narration is recorded, to recut them; and weekly, to schedule, mirror, and review Shorts against onward traffic to the episode.
- When a Short underperforms: judge it by retention and onward movement to the episode, not by raw views.

## Quando NÃO usar
- Para cortar a revelação do episódio em um Short — Shorts serve the episode.
- Para voltar à ferramenta de voz para narração de Shorts em vez de recortar a sessão do episódio.
- Para lançar canais separados em PT, EN e ES, ou para postar os seis Shorts no dia em que o episódio sai.
- Para julgar Shorts apenas pela contagem de views — retenção e movimento onward vêm primeiro.

## Entradas
- The episode script and its recorded narration in PT, EN, and ES; episode art/plates; the one trilingual YouTube channel (multi-language audio and subtitles, not separate language channels).
- YouTube Analytics access for traffic sources and retention curves.

## Saídas
- Six scheduled Shorts per episode (2 beats × 3 languages, 1080×1920, captions burned per language), mirrored to Reels and TikTok, plus episode notes recording onward traffic per Short and language.
- Fallback for a procedural episode with no two clean beats: one strong beat, with the remaining slot filled by a deliberate repost of the season's best-performing Short, captioned toward the new episode.

## Procedimento
1. At episode script stage, mark the two beats with Short potential: a self-contained anomaly and a question that opens the next file. A beat qualifies only if it passes three tests — understandable with no prior episode knowledge, built on a concrete image or event (not a theme), and explained later in the episode, not inside the beat. If the explanation is inside the beat, it is a summary, not a Short. Quality check: if the anomaly cannot be written in one sentence without explaining the saga's world, it will not survive a cold feed.
2. When the episode's narration is recorded, confirm those beats exist as clean, separately usable audio in all three languages, with clean in-points and out-points (no sentence starting mid-thought, no pronoun whose referent sits outside the Short). Keep a small audio margin around each beat.
3. Recut each beat vertically (1080×1920), reusing episode art with pans and zooms; burn captions in the matching language. Reframe deliberately — the vertical crop is a new composition, not a squeezed episode frame; check that each plate's subject survives the crop and captions never cover the element being described. Quality check: watch once with the sound off — captions plus images alone should still communicate the anomaly.
4. Open on the anomaly in the first seconds — no logo, no greeting, no context a stranger has not earned yet. The opening frame and opening line must be the same beat; if the beat's strongest line sits in its middle, move it to the front.
5. Close each Short on the unanswered question and the pointer: the full archive is the episode, on this channel. The closing line must name what the episode holds without summarising it. Quality check: read the first and last lines back to back — together they should form a complete promise; if the last line could end any video on any channel, it is too generic.
6. Schedule the six files across the week, alternating languages; mirror each to Instagram Reels and TikTok with the bio route to YouTube. Rotate the language order week to week so no language permanently gets the weakest slot. Before scheduling, verify each file as the viewer will see it — audio language, caption language, episode pointer.
7. Review the episode's traffic sources in YouTube Analytics and record which Short, in which language, sent the most viewers onward. Read the result at the level of the beat (anomaly type, opening line, plate subject), not just the language. Modest views with a strong onward rate is a success to repeat; high views with no onward movement is a hook to retire.

## Ferramentas/permissões
- YouTube Analytics and YouTube's multi-language audio/subtitle features; episode narration and art assets. Partner Program eligibility (per channel, as officially published): 1,000 subscribers plus either 4,000 valid public watch hours in 12 months or 10 million valid public Shorts views in 90 days.

## Limites e riscos
- Shorts serve the episode; never cut the episode's revelation into a Short, and never return to the voice tool for Shorts narration instead of recutting the episode session.
- Do not launch separate PT, EN, and ES channels (that splits the monetization threshold three ways), and do not post all six Shorts the day the episode drops.
- Judging Shorts by their own view counts alone is a mistake; retention and onward movement come first. When a Short outperforms its episode, do not re-cut the episode to chase it.
- The two-beats-per-episode rule, the alternating-language schedule, and the assumption that Shorts viewers convert into episode viewers are unproven until the pilot's first episodes publish and their analytics can be read.
- Não confundir com a produção de Blue Blood Shorts como teasers (caps. 1–11, ~30 s, 720×1280, sem áudio embutido, narração = voz clonada do Felipe): essa é governada por `video-cinematografico` (SKILL-HERMES-VID-001) e está PARADA por ordem do Felipe (2026-12-03). Esta skill (SL-021) cobre a camada de Shorts recortados de episódios longos do piloto trilíngue — formato planejado, ainda não em produção.

## Critérios de aceite
- Two Short beats marked in the episode script; beats available as clean narration in PT, EN, and ES; vertical 1080×1920 recuts built only from episode assets; captions burned in each Short's language.
- Anomaly opens the Short; explanation never given; closing line points to the full episode.
- Six files scheduled across the week, languages alternating; mirrors posted to Reels and TikTok with the route home.
- Each beat passed the three tests (standalone, concrete, explanation withheld); sound-off check passed for every recut; first and last lines read together form a complete promise; final per-file check done (audio, caption language, pointer all match); onward traffic per Short and language recorded in the episode notes.

> **Referência cruzada (2026-11-20):** a operação completa de canal faceless é a skill `faceless-channel-operations` (SL-017), que carrega o anexo de fontes do Radar (ex-SKILL-RAD-04). Esta skill (SL-021) cobre a camada de Shorts.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.

**Changelog — auditoria 2026-12-08 (v1.0.2):** adicionada a distinção entre esta camada (recortes do piloto trilíngue) e os Blue Blood Shorts-teaser da SKILL-HERMES-VID-001, com o registro da parada de produção. Método preservado.
