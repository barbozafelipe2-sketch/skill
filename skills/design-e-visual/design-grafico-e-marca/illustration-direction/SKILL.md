---
name: illustration-direction
description: Direct illustration generation so characters, worlds, and style stay consistent with approved canon across a series, using reference anchors, written feature lists, and forbidden lists to raise first-pass yield. Use when commissioning, generating, or compositing art for Olympus Adventures, Blue Blood plates, or any scene with a canon character or defined world. Triggers: "generate illustration", "direct art for page", "keep character consistent", "canon art", "illustration direction".
---

# SKILL-SL-070 — Illustration Direction

- **ID:** SKILL-SL-070
- **Fonte:** Skills Library (Hermes) — manual local `Illustration Direction`
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Direct illustration generation so characters, worlds, and style stay consistent with approved canon across a series, using reference anchors, written feature lists, and forbidden lists to raise first-pass yield and protect Felipe's approval time.

## Quando usar (gatilho)
- Commissioning, generating, or compositing art for Olympus Adventures pages or Blue Blood plates
- Any scene with a canon character, a defined world/era, or counting/writable educational content
- When a new page type, volume, medium, or generation tool is introduced

## Quando NÃO usar
- Gerando personagem de cânone só com texto quando existe model sheet — e, em conflito, vale a referência aprovada, não o brief ou a memória (o brief é que se corrige).
- Com texto, números ou marca d'água essenciais dentro da arte gerada — contagens e textos vivem em overlays editáveis.
- Com cena lotada em página infantil — um sujeito, uma ação; o ponto de ensino se perde na multidão.
- Empilhando âncoras — âncoras demais se misturam e não combinam com nenhuma; usar o menor conjunto que fixa as features em risco.

## Entradas
- Approved character model sheets (canon source, outranks written briefs/bibles)
- World anchor: approved page, cover, or plate fixing era, place, and rendering style
- Scene description: narrative job, characters present, action in one sentence
- Series style spec: palette values, line quality, texture, lighting
- Blank surfaces required for counts, overlays, and writable elements

## Saídas
- Candidate image(s) checked feature-by-feature against canon, delivered for Felipe's pick
- Direction brief with written canon list and forbidden list
- Updated reference/anchor library with the newly approved image
- Rejection log with causes tagged

## Procedimento
1. Extract the de facto canon: read the approved sheets and list each character's fixed features — skin tone, hair form and color, emblem and its exact placement (including where it is forbidden), outfit colors, proportions. Write the list into the brief itself; "as usual" is a failure.
2. Write the direction brief: scene, characters, action, composition, palette references, and an explicit forbidden list (wrong emblem forms, extra characters, text, watermarks, anachronisms, spoilers).
3. Generate with anchors: pass the approved reference images with the prompt — character sheet for each character present plus one world anchor. Never generate a canon character from text alone when a sheet exists. If the tool cannot accept the anchor, or anchor sets conflict, stop and resolve the reference question first.
4. Select against the checklist: compare candidates feature by feature. Inspect at full size, zoomed to emblem, hands, and hair. A beautiful image with the wrong emblem is a failed image.
5. Composite the exact layer: add counts, overlays, and writable elements as editable vectors over the art's deliberately plain blank surfaces. Keep essential text out of the generated image; typeset it later.
6. Deliver as a candidate, with the spec noted. Felipe picks the winner; never declare your own version official.
7. Archive approvals as canon: the approved image joins the reference set and governs the next page.
8. Log rejections by cause (wrong emblem, ratio drift, baked text, etc.). Review the log when a new page type or volume starts and promote the most frequent cause into the standard brief.

## Ferramentas/permissões
- Image generation tools/models in use (with reference-image, seed, and variation controls per vendor documentation)
- Approved model sheets and Visual Bible as primary sources
- No specific tool is mandated by the manual beyond anchor-capable generation

## Limites e riscos
- Approved reference wins over any written brief or memory when they disagree — the brief must be corrected, not the sheet
- Art must be generated text-free for essential words/numbers; exact counts live only in editable overlays
- One subject, one action per children's page; crowded scenes hide the teaching point
- Background/crowd figures must be generic, emblem-free, and quieter than the cast
- Too many anchors can blend into a match for none of them — use the smallest set that fixes the features at risk

## Critérios de aceite
- Canon features were extracted from the approved sheet, not from memory or the written brief
- The brief carries the written canon list and an explicit forbidden list
- Anchor reference images were supplied with the generation
- Emblem, hair, outfit colors, and proportions match the sheet feature by feature — checked zoomed, at full size
- Head-to-body ratio matches the approved references
- The image contains no essential text, numbers, or watermark
- Counting and writable surfaces are blank, ready for editable overlays
- Palette matches the recorded series values
- One clear subject and action per image
- Rejections logged by cause; recurring causes promoted into the standard brief
- The file is delivered as a candidate for Felipe's pick, not as a finished official

## Checklist de verificação
- [ ] Model sheets lidos e features escritas no brief (não memória)
- [ ] Forbidden list explícita presente
- [ ] Âncoras fornecidas na geração
- [ ] Checagem zoomed de emblema, mãos, cabelo
- [ ] Sem texto essencial baked-in
- [ ] Superfícies blank para overlays
- [ ] Entregue como candidato, não oficial

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
