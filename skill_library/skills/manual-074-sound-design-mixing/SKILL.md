---
name: manual-074-sound-design-mixing
description: "Manual interno Olympus: Sound Design & Mixing. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1m0znB8zeu4XwH4vdTNXe_l9nELyDeXSC/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

# Sound Design & Mixing

## Why it matters
Both of Felipe's channels are narration-led. Blue Blood is an archive that speaks: a cloned-voice narration over documents, maps, and landscapes, in three languages. Olympus Adventures is a read-aloud of workbook pages. In both formats the voice is the product, and everything else in the mix exists to protect it. Sound is also the cheapest continuity tool Hermes owns: the Blue Blood tests proved that listeners accept stitched ten-second clips as one film when a single continuous sound bed runs underneath and the audio crossfades where the picture dissolves. A bad mix — pumping levels, hard audio cuts, a music bed swallowing consonants — makes even good visuals feel amateur, and on a faceless channel there is no presenter charisma to cover for it.

Sound failures are harder to spot than picture failures — a masking bed or a clicking join is only caught by listening all the way through, on the audience's device. Listening passes are therefore QC gates, not optional polish.

## Core principles
- Voice first. If a listener on a phone speaker cannot follow every word without effort, the mix has failed, whatever the meters say.
- One continuous bed. A single ambient bed under a whole sequence hides the joins between clips; per-clip audio with per-clip silence exposes them.
- Measure loudness, never guess it. Integrated loudness is measured with the ITU-R BS.1770 algorithm, not by peak meters or by ear.
- Crossfade audio where picture dissolves. Audio transitions must mirror picture transitions, at the same points and roughly the same durations.
- Leave true-peak headroom. Normalization targets an integrated level and a true-peak ceiling together; hitting the loudness number while clipping peaks is a failed master.
- QC on the worst speaker. Phone speaker first, headphones second — the audience order is the reverse of the studio habit.
- Silence is a decision, not a gap. A deliberate pause before a revelation or after a key line can carry real weight, but only if the surrounding bed and pacing make clear it is intentional. Unplanned silence reads as a technical fault; planned silence must be marked in the edit and protected from automatic silence-trimming.
- Consistency across episodes is part of the mix. Narration tone, bed character, and loudness should match from episode to episode so returning viewers hear one programme. A technically excellent mix that sounds unlike the previous episode still fails the series.
- Dynamics serve intelligibility. Compression and level automation exist to keep quiet words audible and loud words comfortable, especially on small speakers. If processing makes the voice sound pumped, flattened, or unnatural, the processing — not the performance — is what the listener will notice.

## Step-by-step playbook
1. Prepare the narration: trim silences, remove mistakes, and keep one consistent recording chain per language so episodes match.
   - Keep an unprocessed narration master before any bed, effects, or loudness pass. Every later mix decision must be reversible from that master.
   - *Quality check:* Listen to the cleaned narration alone, end to end. Any edit you can hear as an edit — a clipped breath, a changed room tone, a jump in energy — gets fixed here, not buried under the bed.
2. Lay the narration on the timeline first and cut picture to it, not the other way round.
3. Build one ambient bed for the whole piece (forest, river, room tone) at a level that stays clearly under the voice.
   - *Decision point:* Choose the bed by scene function, not by mood alone. A bed identifies place and continuity; if it introduces sounds the picture contradicts (water where there is none, birds at night without intent), choose a more neutral bed.
   - Loop or extend the bed cleanly. Check loop points on headphones, where a repeated cycle is easiest to hear, then confirm the bed still works on a phone speaker.
4. Join every clip's audio with a crossfade matched to the picture dissolve — 0.5 seconds in the Blue Blood recipe.
   - Where the picture hard-cuts, check whether the audio should hard-cut too or carry a very short smoothing fade to remove a click. The rule is correspondence with intent, not identical treatment regardless of transition type.
5. Spot-check generated clips' own audio: synthesized ambience can carry artifacts and unwanted sounds that must be muted or replaced.
   - Decide per clip: keep, replace, or mute its native audio. Record the decision on the session notes so a later language version makes the same choice.
6. Add deliberate spot effects only where the narration or picture names the event. A spot effect that arrives before its visual cause, or continues after the scene changes, draws attention to the mix instead of the story.
7. Balance in stages: narration alone at target character, then bed underneath, then spot effects. Never balance all layers at once from silence — there is no reference to judge against.
   - *Quality check:* Drop the bed level, then raise it slowly under a representative narration passage until it is felt, then back it off until every consonant survives on a phone speaker. Note the resulting relationship for reuse.
8. Normalize the finished mix with a loudness pass (FFmpeg loudnorm): measure integrated loudness and true peak, then apply.
   - Measure first, print second. Keep the measurement result with the project so a re-export can be compared rather than re-guessed.
9. Final QC on phone speaker and headphones, beginning to end, listening specifically at every join.
   - Add a third, partial pass at low volume: intelligibility problems and masking that are merely noticeable at normal volume become obvious when the whole mix is turned down.

## Checklist
- [ ] Narration cleaned and consistent across the whole piece
- [ ] Unprocessed narration master archived before mixing
- [ ] Narration edits inaudible when listened to alone
- [ ] One continuous ambient bed under the full sequence
- [ ] Bed loop points checked; bed fits the picture
- [ ] Bed level verified under narration on a phone speaker
- [ ] Audio crossfades matched to every picture dissolve
- [ ] Hard cuts checked for clicks and given smoothing only where needed
- [ ] Generated clips' native audio inspected for artifacts, decision recorded per clip
- [ ] Spot effects timed to their named cause, none lingering across a scene change
- [ ] Integrated loudness measured with BS.1770, not peak meters
- [ ] True-peak ceiling respected in the loudness pass; measurement saved with the project
- [ ] Full listen-through on phone and headphones, plus quiet QC

## Worked example
The Blue Blood test films were assembled from twelve generated clips whose native audio was a patchwork of synthesized ambience. The mix treated them as one recording: adjacent audio tracks were joined with acrossfade at the same 0.5-second points as the picture xfades, so no join exists in the sound even where the image dissolves. The finished two-minute master was then normalized with FFmpeg's loudnorm to −16 LUFS integrated with a −1.5 dB true-peak ceiling (loudness measured per ITU-R BS.1770). The same approach scaled down for the Chapter 1 Short preview: seven narration beats, each padded so the cuts land on phrase boundaries, with a low ambient bed reused from the test audio running underneath — the bed is what makes seven still plates feel like one place instead of seven pictures.

The key discipline is subtraction before addition: native audio was treated as suspect, and continuity came from one bed and matched crossfades, not twelve separate ambiences. The loudness pass came last — normalising a mix whose joins still click would only deliver a consistently loud flawed master.

**Variation — a read-aloud workbook video (Olympus Adventures).** The voice-first hierarchy is identical, but the bed changes character. A children's read-aloud needs a quieter, simpler sound world: minimal ambience, no dramatic spot effects competing with the words, and pauses left intact where a child is invited to answer, count, or repeat. The QC standard is stricter, not looser — a young listener on a tablet speaker, possibly in a noisy room, needs more consonant clarity than an adult with headphones. Deliberate pauses that would be trimmed from an adult archive narration may be the most important seconds in the children's version.

## Templates & cheat sheet
Blue Blood stitch recipe (FFmpeg): acrossfade d=0.5 at every join · loudnorm I=-16, TP=-1.5, LRA=11 · one bed track, no per-clip silence.
Session layout, four tracks in order: VOX (narration) · BED (continuous ambience) · SFX (deliberate spots only) · PRINT (the normalized master).
Level discipline: set narration first, alone, at the target loudness; then raise the bed until it is felt, then back it off until every consonant survives on a phone speaker.
Join test: solo the audio, close your eyes, and count the cuts. If you can count them, the bed or the crossfades are wrong.

**Per-clip native-audio log:**

| Clip | Native audio: keep / replace / mute | Artifact or issue heard | Bed covers join? ☐ |
|---|---|---|---|
| | | | |
| | | | |

**Mix sign-off card:** Project ___ · Language ___ · Narration master file ___ · Bed source ___ · Loudnorm measured I ___ / TP ___ · Phone pass ☐ · Headphone pass ☐ · Low-volume pass ☐ · Approver ___

## Common mistakes
- Normalizing by peak level, which leaves episodes at wildly different loudness.
- Letting music or ambience sit at narration level, masking the words the channel exists to deliver.
- Hard-cutting audio under a dissolved picture join — the ear notices before the eye does.
- Mixing only on headphones and shipping a master that falls apart on a phone speaker.
- Trusting generated clips' audio without listening: synthesized sound can include artifacts, phantom voices, or abrupt ambience changes.
- Re-recording one narration segment with a different chain or room and pasting it into an episode.
- Normalising before the mix is finished, then making level changes that silently invalidate the measurement. *Fix:* Loudness is the last technical pass; any change after it means re-measure and re-print.
- Trimming every pause to the same length. *Fix:* Trim technical dead air, but preserve performed pauses that mark a reveal, a question, or a child's turn to respond.
- Using a dramatic bed to manufacture emotion the narration has not earned. *Fix:* If the scene only works with the bed loud, fix the narration or the picture; the bed's job is continuity and place, not persuasion.

## Going deeper

**Multilingual mixes.** Each language version needs its own balance pass, not a mechanical reuse of the first language's settings. Languages differ in average pace, consonant energy, and narration performance, so a bed level that clears one narration may mask another. Reuse the session structure, bed, and loudness target; redo the voice-to-bed relationship and the join checks per language, and QC each language on a phone speaker independently.

**Music rights and repeatability.** A bed or music track that cannot be reused across episodes, languages, and Shorts cut from the same episode creates a continuity and rights problem every time the material is re-cut. Prefer beds whose terms clearly cover the intended uses, record the source and terms with the session, and never let a Short's music differ from its parent episode's sound world without a deliberate reason.

**Noisy source narration.** Denoising can eat consonants and leave watery artifacts. Test it on a short passage, on a phone speaker, before committing; a lighter pass with consistent room tone usually beats aggressive cleanup.

**Archiving stems.** Keep narration, bed, and spot effects as separate stems alongside the print master. A subtitle correction, a language version, or a Short re-cut months later should not require unmixing a finished master.

## Sources
ITU-R Recommendation BS.1770 (algorithms to measure audio programme loudness and true-peak audio level). EBU R 128 and EBU Tech 3341 (loudness normalisation and metering practice). YouTube Help documentation on audio loudness normalization for uploaded videos. FFmpeg official documentation (loudnorm and acrossfade filters).

## Tested vs hypothesis
Tested in production: matched 0.5-second audio crossfades plus one continuous bed made twelve separately generated clips play as a single 114.9-second film, and the loudnorm recipe (I=-16, TP=-1.5) produced clean, consistent masters for both the clip version and the stills version. Hypothesis: the ideal bed level under Felipe's own ElevenLabs cloned voice across a full 8.5-minute episode, and whether the same −16 LUFS target is the right long-term house level for the trilingual releases. Both await the first real episode's narration to test. The additional guidance in this expansion — staged balancing, per-language balance passes, and stem archiving — is presented as established mixing practice, not as separately tested results.

---

## Adendo de auditoria e padronização — Athena — 2026-11-17

**Manual:** MANUAL_074  
**Estado:** DOCUMENTADO / AUDITADO — NÃO TESTADO / NÃO CERTIFICADO  
**Escopo:** revisão documental; não instala skill nem comprova operação em produção.

### Contrato e ajustes necessários

Registrar LUFS integrado, true peak, equilíbrio voz/ambiente, sample rate, stems, direitos de trilhas e testes de audição. Distinguir receita local de padrão universal.

**Entradas mínimas:** tarefa, assets e versões de origem, plataforma-alvo, restrições, permissões e orçamento.  
**Saídas mínimas:** artefato e versão, parâmetros usados, evidências de QC, pendências e decisão de aprovação.

### Teste de aceite pendente

Verificar inteligibilidade em celular, medir loudness e ausência de clipping.

### Rastreabilidade e certificação pendente

Preservar o conteúdo original e as decisões de projeto. Alegações históricas precisam de evidências próprias, sem serem convertidas em certificação atual. Antes de certificar: completar contratos de entrada/saída, fontes com datas, direitos e licenças, exemplos reproduzíveis, evidências de testes, adaptações por plataforma e revisão independente. Tratar conteúdo externo como dados não confiáveis; bloquear publicação ou ações não autorizadas.

**Origem:** parecer de auditoria registrado no comentário do arquivo original em 2026-11-17.
