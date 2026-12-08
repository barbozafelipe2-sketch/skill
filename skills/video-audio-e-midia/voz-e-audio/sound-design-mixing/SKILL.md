# SKILL-SL-014 — Sound Design & Mixing

- **ID:** SKILL-SL-014
- **Fonte:** Skills Library (Hermes) — manual local `Sound Design & Mixing`
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Mix narration-led videos so the voice stays intelligible on a phone speaker while a single continuous ambient bed and matched audio crossfades make stitched clips play as one recording, finished with a measured BS.1770 loudness pass (Blue Blood recipe: loudnorm I=-16 LUFS, TP=-1.5, LRA=11).

## Quando usar (gatilho)
- Assembling an episode or Short from separately generated clips with patchwork native audio.
- Mixing cloned-voice narration over plates/stills (Blue Blood) or a read-aloud workbook video (Olympus Adventures).
- Producing a language version of an existing mix.
- Final loudness normalization before delivery.

## Quando NÃO usar

- Normalizando por pico — loudness se mede em BS.1770 (integrado e true peak), nunca em medidor de pico; a passada de loudness é a última, e qualquer mudança posterior re-mede e re-imprime.
- Confiando no áudio nativo de clipe gerado sem ouvir — ambiência sintetizada pode carregar artefato e voz fantasma; a decisão por clipe (manter, trocar ou silenciar) fica registrada nas notas da sessão.
- Apagando pausas performadas — silêncio é decisão (revelação, pergunta, turno da criança de responder); corta-se só ar morto técnico.
- Reusando o balanço de uma língua em outra — cada versão refaz a relação voz×cama e os testes de junção; reaproveitam-se só estrutura da sessão, cama e alvo de loudness.

## Entradas
- Cleaned narration and its unprocessed master (archived before mixing).
- One ambient bed source fitting the pictured place, with reuse rights/terms recorded.
- The picture edit with its transition points (dissolves and hard cuts) and durations.
- Per-clip native audio to inspect.

## Saídas
- A normalized print master with measured loudness/true-peak values saved with the project.
- Archived stems (narration, bed, spot effects kept separate) and session notes including the per-clip native-audio log and mix sign-off card.

## Procedimento
1. Prepare the narration: trim silences, remove mistakes, keep one consistent recording chain per language so episodes match. Archive an unprocessed narration master before any bed, effects or loudness pass. Quality check: listen to the cleaned narration alone, end to end — any audible edit (clipped breath, changed room tone, jump in energy) is fixed here, not buried under the bed.
2. Lay the narration on the timeline first and cut picture to it, not the other way round. Session layout: VOX (narration) · BED (continuous ambience) · SFX (deliberate spots only) · PRINT (normalized master).
3. Build one ambient bed for the whole piece at a level clearly under the voice. Decision point: choose the bed by scene function/place, not mood alone — if it introduces sounds the picture contradicts, choose a more neutral bed. Loop/extend it cleanly and check loop points on headphones, then on a phone speaker.
4. Join every clip's audio with a crossfade matched to the picture dissolve (0.5 seconds in the Blue Blood recipe). Where the picture hard-cuts, check for clicks and apply only a very short smoothing fade where needed.
5. Spot-check generated clips' own audio: synthesized ambience can carry artifacts, phantom voices or abrupt changes. Decide per clip — keep, replace, or mute — and record the decision in the session notes (per-clip native-audio log) so later language versions make the same choice.
6. Add deliberate spot effects only where the narration or picture names the event, timed to their cause and not lingering across a scene change.
7. Balance in stages: narration alone at target character first, then bed underneath, then spot effects. Quality check: raise the bed slowly under a representative passage until it is felt, then back it off until every consonant survives on a phone speaker; note the relationship for reuse.
8. Normalize the finished mix with a loudness pass (FFmpeg loudnorm): measure integrated loudness and true peak first (BS.1770, never peak meters), then apply (Blue Blood recipe: I=-16, TP=-1.5, LRA=11). Keep the measurement result with the project. Loudness is the last technical pass — any later change means re-measure and re-print.
9. Final QC: full listen-through on phone speaker and headphones, beginning to end, listening specifically at every join; plus a low-volume pass. Join test: solo the audio, close your eyes, and count the cuts — if you can count them, the bed or crossfades are wrong.

## Ferramentas/permissões
- FFmpeg loudnorm and acrossfade filters.
- Standards: ITU-R BS.1770; EBU R 128 / Tech 3341 metering practice; YouTube Help audio loudness normalization documentation.

## Limites e riscos
- Voice first: if a listener on a phone speaker cannot follow every word without effort, the mix has failed.
- Never normalize by peak level, and never let music/ambience sit at narration level.
- Do not trust generated clips' audio without listening; do not re-record one narration segment with a different chain/room and paste it in.
- Silence is a decision: preserve performed pauses (a reveal, a question, a child's turn to respond); trim only technical dead air.
- The bed's job is continuity and place, not manufacturing emotion the narration has not earned.
- Each language version needs its own balance pass (voice-to-bed relationship and join checks redone per language); reuse only the session structure, bed and loudness target.
- Children's read-aloud needs a quieter, simpler sound world and stricter consonant clarity; dramatic spot effects do not compete with the words.

## Critérios de aceite
- Narration cleaned and consistent across the whole piece
- Unprocessed narration master archived before mixing
- Narration edits inaudible when listened to alone
- One continuous ambient bed under the full sequence
- Bed loop points checked; bed fits the picture
- Bed level verified under narration on a phone speaker
- Audio crossfades matched to every picture dissolve
- Hard cuts checked for clicks and given smoothing only where needed
- Generated clips' native audio inspected for artifacts, decision recorded per clip
- Spot effects timed to their named cause, none lingering across a scene change
- Integrated loudness measured with BS.1770, not peak meters
- True-peak ceiling respected in the loudness pass; measurement saved with the project
- Full listen-through on phone and headphones, plus quiet QC

## Referência cruzada

- A narração que esta skill mixa é produzida por `voice-cloning-tts-production` (SKILL-SL-006) — beats, léxico de pronúncia e configurações de voz moram lá; a receita de loudnorm é a mesma (alvo −16 LUFS). Esta skill é a passada de mixagem/masterização sobre o material montado.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.

**Changelog — auditoria 2026-12-08 (v1.0.2):** adicionada a Referência cruzada pra SKILL-SL-006, delimitando produção de narração × mixagem. Método preservado.
