---
name: manual-069-ai-content-pipelines
description: "Manual interno Olympus: AI Content Pipelines. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1_BfnN_csgbzVcsgwZ75MBqvj7d783Fwe/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

# AI Content Pipelines

## Why it matters
A channel is not a video; it is a repeatable system that produces videos. Felipe's Blue Blood channel needs an episode every week plus Shorts, and Olympus Adventures needs narrated page content — all produced by a small operation where generation quota is the scarcest resource. A content pipeline connects script, generated assets, voice, editing, quality control, and approval into stages with gates, so that episode twelve costs the same effort as episode one and no stage's failure contaminates the rest. The central lesson of Hermes' first production tests is economic: generation volume is the bottleneck and the budget — everything else (stitching, grading, subtitling, assembly) is comparatively cheap local computation. Pipelines are designed around that fact or they die by it.

A pipeline also protects quality under deadline pressure. Without gates, a rushed week quietly skips exactly the steps that catch defects — the frame check, the full listen, the approval — and the channel publishes its worst work when it is busiest. With gates, rushing has a visible price: a gate is passed with its evidence, or explicitly waived by the person entitled to waive it. Nothing is skipped invisibly.

## Core principles
1. **Stages with gates, not one big generation.** Script → asset list → generation → assembly → QC → approval → publish. Each stage has an input, an output, and a check. Nothing publishes from the middle of the line. A gate is a specific question with a specific answerer — "is this text approved to spend voice on?", "does the rendered file match the canon?" Vague gates ("looks fine") are not gates.
2. **Generation is the expensive stage; design to minimize it.** Count generations like money. Still images cost a fraction of video clips; a zoom over a still costs nothing. Minimizing means spending motion where the audience receives value — hooks, reveals, trailers — not where a still and a slow zoom carry the same beat.
3. **Anchors and templates amortize.** An approved character sheet, a cover anchor, a fixed stitch recipe, a caption style — each is paid for once and reused every episode. Every reused anchor is also a consistency guarantee: the audience sees the same approved design again instead of a fresh approximation.
4. **The script is the timing source.** Narration durations set scene lengths. Assembly follows the voice; the voice never gets time-stretched to fit a pre-cut video. When a scene and its narration disagree about length, the scene is wrong by definition; the fix is in the visuals or the text — never in the playback speed of a voice.
5. **QC by extracted evidence.** Judge a render by its frames — stills pulled from the output file — not by the prompt's intentions or the preview in the generation tool. The tool's preview is a different render path from the exported file; the file the audience will see is the only honest object of inspection.
6. **Human approval is a stage, not a courtesy.** Felipe approves scripts before voice is spent, and approves the assembled piece before anything is published. The pipeline stops at those gates. Approval must name its artifact — this script version, this view copy — with a verdict and a date; "approved" attached to no version approves nothing, because the next edit silently inherits it.
7. **Keep masters and view copies.** Archive a high-quality master; let a light copy travel for review. Losing the master means re-generating — the one cost the pipeline exists to avoid. QC verdicts about artifacts and legibility belong to the master, since a light encode can create defects the master does not have — and hide defects it does.
8. **Failures are pipeline data.** Every failed generation, broken transition, and rejected asset is recorded with its cause, in the episode's notes. A failure only fixed is a cost; a failure recorded becomes a cheaper asset list or a new QC check for every later episode.
9. **One canon, one source of truth per asset type.** Approved art lives in one archive, the current script in one document, the current recipe in one place. When two versions of an asset compete, the pipeline stops until someone names the canonical one. Most "mystery inconsistencies" in generated series are two folders quietly disagreeing about which file is approved.

## Step-by-step playbook
1. **Write the script in beats and build the beat map.** Each beat: narration text, the visual it needs, target duration. The beat map is the pipeline's bill of materials. *Quality check:* every beat must name its visual in concrete terms (which plate, which character, which setting) — a beat whose visual is still an abstraction cannot be costed or generated, and it will be discovered mid-production at the worst price.
2. **Cost the asset list before generating.** Per beat, decide the cheapest sufficient asset: existing approved art, a new still, a short clip. Total the count; if it exceeds the episode budget, redesign beats toward stills before spending anything. *Decision point:* costing is where format arguments are settled. If the budget forces a choice between motion in the hook and motion in the middle, the hook wins by default in short-form work — record the reasoning in the beat map so the next episode inherits the decision instead of re-arguing it.
3. **Generate in batches, cheapest-risk first.** Produce the assets a beat depends on most, review them against the anchor set, and regenerate failures while the batch context is fresh. Text-free visuals only; all words are added in assembly. *Quality check per asset, at intake:* compare against the anchor for character design, palette, and canon details before the asset enters the episode folder. An off-canon asset discovered at assembly costs a regeneration plus a re-edit; the same asset caught at intake costs only the regeneration.
4. **Record or generate the voice per beat.** Voice files arrive per beat (Felipe's cloned-voice MP3s for finals; generic TTS for previews). Measure every duration — these numbers drive the edit. Record measured durations in the beat map beside the targets; a beat that measures far from its target signals a text problem (too dense, too thin) worth fixing at the script stage of the *next* episode, even when this episode can absorb it.
5. **Assemble with the fixed recipe.** Join clips with short crossfades, lay one continuous ambient bed under everything, apply one uniform grade (contrast, saturation, grain, a vignette) so separately generated pieces read as one film, and normalize loudness. For stills, apply slow zooms and pans (the Ken Burns treatment) inside the same recipe. *Decision point:* any temptation to special-case one scene's grade or transition is a canon question, not an editing preference — if the exception is right, it belongs in the recipe for every episode; if not, it does not belong in this one either.
6. **Run frame QC.** Extract frames from the finished file — per scene, plus mid-transition frames — and inspect them for canon details, garbled text, broken transitions, and black frames. Include the first and last frames explicitly: openings and endings are where encoding and stitching defects cluster, and where the audience's first and last impressions form. *Quality check:* QC notes reference timestamps and frame files, not impressions, so a fix can be verified against the same evidence that raised it.
7. **Deliver a view copy for approval.** Light encode, correct aspect and captions burned in. The gate is Felipe's verdict; notes come back as beat-level fixes, not a restart. Deliver with the beat map, so approval comments can name beats instead of describing scenes from memory — beat-level notes are actionable, scene descriptions are archaeology.
8. **Publish and archive the kit.** On approval: master, view copy, script, beat map, asset files, and QC frames go into the episode folder. The next episode starts from this folder's templates, not from a blank page. *Final check:* the folder must let a fresh operator reproduce the episode's decisions — which assets were approved, which failed and why, what the measured durations were — without interviewing the people who made it.

## Checklist
- Beat map exists: narration, visual, target duration per beat
- Every beat's visual named concretely enough to cost and generate
- Asset list costed in generation count before anything is generated
- Cheapest sufficient asset chosen per beat (existing art → still → clip)
- Anchors attached for every generated asset; visuals text-free
- Each generated asset checked against the anchor set at intake, before assembly
- Voice generated per beat; all durations measured and recorded in the beat map
- Assembly uses the fixed recipe (crossfades, uniform grade, ambient bed, loudnorm)
- Recipe exceptions treated as canon decisions, not per-scene improvisation
- Frames extracted from the actual output and inspected, including transitions, first and last frames
- QC notes reference timestamps/frames so fixes can be verified against the same evidence
- View copy delivered with the beat map; approval received and recorded against a named version before publishing
- Master and full production kit archived in the episode folder
- Failure notes recorded so the next episode's asset list avoids them

## Worked example
The Blue Blood stitching test built the pipeline's economics in one night. Twelve generated clips (two test minutes) were stitched with 0.5-second crossfades, a uniform grade, and loudness normalization — and the result proved the assembly recipe: separately generated clips read as one continuous piece. But the same test consumed roughly half of a weekly free-tier usage allowance for two minutes of material; at that rate, a full episode of generated clips would exceed a week's allowance. The pipeline was redesigned around the finding: the Chapter 1 Short uses seven approved still plates with slow zooms, a per-beat generic-voice preview (67 seconds) for approval, and the cloned voice only for the final — zero video generation; the expensive stage now runs only where motion earns its cost, such as a trailer.

Read as a pipeline story, the test did three things at once. It validated the assembly stage (the recipe's crossfades, grade, and normalization genuinely fused heterogeneous clips), it priced the generation stage honestly (the allowance measurement turned a vague sense of "expensive" into a budget the beat map must respect), and it produced a format decision that every later episode inherits without re-testing: stills plus zoom as the default, clips as the exception. That inheritance is the point of running tests inside a pipeline rather than as isolated experiments — the result is not a video, it is a standing rule with evidence attached. The Chapter 1 Short then exercised the redesigned line end to end: approval spent on a cheap preview, the scarce cloned voice spent only on approved text, and frame QC performed on the actual rendered file.

**Variation — the same pipeline at Olympus Adventures scale.** The children's workbook channel runs the identical stages with different assets: the "generation" stage is mostly selection from already-approved page art, the voice stage is narration over page visuals, and the expensive resource is not clip quota but approval attention — every piece is children's content, so the approval gate carries a suitability check alongside the quality check. The pipeline absorbs this without redesign: the beat map gains a column, the QC checklist gains an item, and the gates stay where they were. A pipeline that needs rebuilding for each channel was never a pipeline; it was a project plan. The test of the design is exactly this reuse with changed parameters.

## Templates & cheat sheet
**Beat map (one row per beat)**
```
# | NARRATION (summary) | VISUAL | ASSET TYPE | DUR (measured) | STATUS
1 | Santarém, 2193…     | port plate | existing still + zoom | 6.5s | approved
```
**Stitch recipe (production standard here)** — crossfade 0.5s between clips; acrossfade the audio on the same points; one grade pass over the joined video (contrast ≈1.04, saturation ≈1.06, light temporal grain, vignette); loudness normalize to −16 LUFS integrated; masters at high quality (CRF 18), view copies lighter (CRF 24–26). **Cost rule:** episode generation budget is set in clip count before scripting is approved — if the beat map exceeds it, beats convert to stills on paper, not mid-production.

**Asset intake log (one row per generated asset)**
```
EPISODE ___  BEAT ___  ASSET: <file>  TYPE: still / clip / reused
ANCHOR CHECK: pass / fail — <canon detail at issue>  TEXT ARTIFACTS? Y/N
DECISION: approved / regenerate — <reason>  GENERATION #: <count spent so far>
```
**Gate record (one per episode)**
```
SCRIPT GATE: version <id> approved by <who> on <date>
QC GATE: frames checked <date> — defects found: <count + pointers>
PUBLISH GATE: view copy <file/version> approved by <who> on <date>
WAIVERS: <any gate waived, by whom, why — or "none">
```

## Common mistakes
- **Designing around clips because clips look better** — then discovering the quota buys two minutes a week. Cost the asset list first.
- **Hard cuts between separately generated clips** — every clip has its own light and grain; without crossfades and a uniform grade, the seams announce themselves.
- **Cutting to a fixed grid** — scenes of exactly ten seconds regardless of narration phrasing; the voice must set the timing.
- **Skipping frame QC** — approving from the generation tool's preview while the rendered file hides a garbled sign, a text artifact, or a broken transition that only extracted frames reveal.
- **Regenerating what could be reused** — approved art from earlier episodes re-generated instead of pulled from the archive, paying the generation cost twice.
- **No approval gate before the expensive stage** — generating a full asset set from an unapproved script, then discovering the script was the problem.
- **Version-less approval** — "approved" said about a script or cut that then gets edited, so the published piece was never actually approved by anyone. *Fix:* approvals name an artifact and version in the gate record; any later change re-opens the gate for the changed beats.
- **Checking assets only at assembly** — off-canon details, wrong counts, and text artifacts discovered after the edit is built, when fixing them costs regeneration plus re-assembly. *Fix:* intake-check every asset against the anchor set the moment it is generated, and log the verdict in the intake log.
- **Letting the view copy become the archive** — the light review encode saved, the master lost or never rendered, and a later re-issue forced back through generation. *Fix:* the publish step is incomplete until the master is in the episode folder and verified to open and play.

## Going deeper
**Throughput math before cadence promises.** A pipeline's sustainable cadence is set by its slowest scarce stage, not by enthusiasm. Estimate it honestly: generations available per period, divided by generations a finished episode actually consumes (including failures and regenerations, from the intake logs — not the optimistic beat-map count), gives episodes per period. If the arithmetic does not support the planned cadence, change the format (more stills, shorter episodes, clip exceptions narrowed) on paper, where changes are free, instead of discovering the shortfall mid-season. Recompute whenever a stage's real cost changes; quota regimes and failure rates both move.

**Batching and context windows.** Generation quality improves when related assets are produced in one batch with the same anchors and prompt context — characters stay consistent and failures cluster where they can be fixed together. The trade-off is blast radius: a wrong anchor poisons the whole batch. The advanced pattern is a pilot asset first (the most visible or most reused asset of the batch), approved against the canon, and only then the full batch behind it. The pilot costs one generation and de-risks the rest.

**Edge cases.** Mid-season canon changes (a character redesign, a corrected emblem, a retconned detail) must propagate deliberately: list every archived asset the change touches, decide per asset whether it is re-generated, grandfathered, or restricted from future reuse, and record the decision in the kit of the first episode produced under the new canon — silent propagation guarantees a series that contradicts itself. Aspect-ratio variants (a Short cut from a long episode, or the reverse) are separate renders with their own frame QC, never crops assumed safe: reframing moves text, faces, and canon details to edges the original QC never inspected. Finally, treat the ambient bed and grade as canon too: a new bed or a "slightly better" grade introduced mid-season is audible and visible as a season break, and belongs in the same deliberate-change process as a redesign.

## Sources
- FFmpeg official documentation — xfade, acrossfade, zoompan, and loudnorm filters (the assembly recipe)
- ITU-R BS.1770 — loudness measurement standard behind the normalization step
- ElevenLabs official documentation — voice generation used at the pipeline's voice stage
- YouTube Help and Creator Academy — official guidance on Shorts and channel publishing
- Project-internal primary source: the Blue Blood test production folders (beat maps, stitch logs, QC frames) in Felipe's workspace

## Tested vs hypothesis
**Tested in production:** the stitch recipe (crossfades + uniform grade + loudnorm made twelve separately generated clips read as one film, verified by extracted frames); the generation-cost finding (twelve clips ≈ half a weekly free-tier allowance) that moved the format to stills plus zoom; per-beat voice previews as the approval gate before cloned voice is spent. **Hypothesis:** that a weekly episode cadence is sustainable on the stills-first design with clips reserved for trailers and hooks — the pilot season is the test; and that viewers will not meaningfully distinguish the stills-plus-zoom format from full motion in this genre. The added practices in this edition — intake logs, gate records, pilot-asset batching, and throughput estimates from logged costs — are stated as established production guidance consistent with the sources above, not as personally tested results.


---

## Adendo de auditoria e padronização — Athena — 2026-11-17

**Manual:** MANUAL_069 — AI Content Pipelines (Hermes)  
**Status:** DOCUMENTADO / AUDITADO — NÃO TESTADO / NÃO CERTIFICADO.  
**Origem:** parecer de auditoria individual registrado nos comentários do arquivo no Google Drive.  
**Escopo:** complemento documental; não instala skills, não altera runtime e não certifica testes.

### Contrato operacional e ajustes necessários

Versionar artefatos imutáveis e manifestos de proveniência para roteiro → assets → áudio → render → QA → aprovação → publicação. Registrar source_id, hash, versão, licença, custo, dependências, status e responsável por cada gate. Verificar masters e cópias finais separadamente; não publicar sem aprovação explícita do artefato exato.

**Contrato mínimo de entrada:** `task_id`, `actor_id`, `project_id`, `input_artifacts`, `constraints`, `authorized_tools`, `approval_required`, `budget_limit`, `version`. Validar presença, tipos e permissões no host real; campos não aplicáveis devem ser explicitamente documentados.

**Contrato mínimo de saída:** `status`, `output_artifacts`, `evidence`, `validation`, `cost`, `limitations`, `next_action`. Usar estados `DOCUMENTED`, `BLOCKED`, `FAILED`, `TESTED` e `APPROVED` somente quando sustentados por evidência; jamais confundir planejamento com execução.

### Testes de aceite a executar (não executados)

Render com frame faltante deve falhar no QC; tentativa de publicação sem aprovação vinculada à versão exata deve ser bloqueada.

Registrar para cada teste: ambiente/host, versão, entrada, resultado esperado, resultado observado, data, artefato/log e responsável. Sem execução verificável, manter o status de **não testado**.

### Pendências para certificação

- Definir schema de entradas e saídas e adaptador específico do host/provedor.
- Revisar fontes, datas, licenças e autorizações relevantes.
- Executar testes em sandbox com evidências reproduzíveis e sem exposição de segredos.
- Obter revisão independente e aprovação antes de uso operacional sensível ou publicação.

**Rastreabilidade:** conteúdo original mantido integralmente; adendo derivado do parecer de 2026-11-17.
