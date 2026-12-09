# Olympus Adventures Animation

- **ID:** olympus_adventures_animation
- **Versão:** 1.0.2 (2026-12-08)
- **Status:** TESTED (homologada em 2026-12-09 pelo programa horário — teste real com entregável, ver Evidências)

## Evidências de homologação
- 2026-12-09: teste curto próprio desta cópia instalada — scene list prévia a partir do cânone de `olympus_adventures_pages`, vídeo por código 720×1280/24 fps/6,0 s com Grande Lanterna como overlay de geometria fixa 3×4=12; QC por script nos frames amostrados do MP4 (1,5 s: emblema dourado na frente e lanterna 0/12; 4,5 s: costas com 0 px dourados e lanterna exatamente 1/12 na célula central) PASS; fixture negativa (emblema nas costas + grade 3×5) reprovada nos dois desvios. Relatório: `~/workspace/skill-testing/olympus-adventures-animation-underscore-test/REPORT.md`; entregável: `deliver/oa-animation-underscore-test_back-front_v1.mp4` na mesma pasta.

## Quando usar / quando NÃO usar
- Usar em Shorts animados e testes de episódio gerados do Olympus Adventures, contra o cânone aprovado.
- NÃO usar em páginas estáticas do workbook (usar `olympus_adventures_pages`) nem em Reels narrados a partir da arte do workbook (usar `olympus_adventures_instagram`).

## Entradas
- Roteiro/cena pretendida, o cânone de personagens da skill Olympus Adventures Pages e a arte aprovada disponível.

## Saídas
- Vídeo local conferido por frames amostrados, com cada desvio nomeado na mensagem de entrega (cena e segundo, quando disputado).

## Ferramentas/permissões
- Gerador de vídeo já conectado e ferramentas de extração/conferência de frames no workspace; entrega local — nada sobe para a pasta Workbook do Drive sem autorização explícita do Felipe.

## Limites
- Animação completa é a exceção aprovada; o formato regular é a arte narrada com zoom/pan lento, até o Felipe decidir diferente (ver corpo).

## Critérios de aceite
- Toda cena amostrada confere com a scene list (costas sem emblema, contagens exatas, grade 3×4 da Grande Lanterna, estado acesa/apagada conforme a cena); desvio encontrado é regenerado ou declarado, nunca descrito como resolvido sem prova.

## Plan the test before generating

- Read the approved character canon in the Olympus Adventures Pages skill before you script a scene, and follow that canon over any scene brief that conflicts with it.

- Write a scene list before you generate, naming for each scene the characters shown, whether each character faces the camera or shows a back, every counted element and its exact count, and whether the Great Lantern is lit or dark.

- Build a short test first when the format is new, and scale to a full episode only after the user approves the test.

- Keep full animation as the exception the user approved, and use narrated workbook art with a slow zoom or pan as the regular format until the user decides otherwise.

## Generate scenes against the canon

- Show the lightning emblem only on the front of Zeus vest, and keep every back view of Zeus plain blue with no emblem, no symbol and no bolt.

- Build the Great Lantern from approved art or an editable overlay with exactly 12 compartments in a 3 by 4 grid, instead of trusting a generated clip to draw the grid.

- Regenerate any clip that returns the wrong count, the wrong grid or an emblem on a back, instead of describing the error away.

- Keep counted elements clear of scenery edges and other objects, so each element reads as its own item in the frame.

- Keep the lantern lit or dark exactly as the scene list says for that scene, with no glow added for effect.

## Check the frames before delivery

- Sample frames from every scene of the assembled video before you deliver it, including at least one frame for each character back view and each counted element.

- Check each sampled frame against the scene list for back views, emblems, counts, the lantern grid and the lantern state.

- Name every deviation you find in the delivery message, with the scene it sits in, and say whether you regenerated it or shipped the test with it.

- Claim a clean pass only for what the sampled frames actually show, and say which seconds you checked when the user disputes a frame.

## Deliver and handle a disputed frame

- Deliver the video as a local file, and upload nothing to the Drive Workbook folder without explicit authorisation from the user.

- Resend a corrected video under a new file name, because an app can keep showing a cached copy of the earlier file under the same name.

- Ask the user for the exact second when they still see an error after a resend, then check that second and report what that frame shows.

- Record each canon correction the user makes in the Olympus Adventures Pages skill, so the next scene starts from the corrected canon.

## Referências cruzadas

- Cânone de personagens e páginas: skill Olympus Adventures Pages — é lá que cada correção de cânone se registra, como manda a seção de entrega acima.
- Formato regular (arte do workbook narrada com zoom/pan lento): `ken-burns-photo-animation` (SKILL-SL-012).
- Fluxo de produção de animação com gates e orçamento de geração: `animation-production-workflows` (SKILL-SL-018).
- QC geral de vídeo gerado FORA do cânone Olympus Adventures: `generated_video_checks` — dentro do cânone OA, esta skill prevalece.

## Alternatives for better results

- Compare a narrated zoom version against an animated version of the same scene before committing a series to full animation.

- Reuse approved workbook art for a scene when generated clips keep breaking its count or grid, rather than regenerating the same scene repeatedly.

- Show the user one corrected scene for approval before remounting a whole episode around it.

---

**Changelog — auditoria 2026-12-03 (v1.0.1):** adicionada ficha SKILL MODE (ID/versão/status DOCUMENTED, Quando usar/NÃO usar, Entradas, Saídas, Ferramentas/permissões, Limites e Critérios); método preservado sem alteração.

---

**Changelog — auditoria 2026-12-08 (v1.0.2):** espelho e cópia instalada (hífen) sincronizados a partir da cópia instalada auditada em 2026-12-03 (o espelho guardava a versão pré-auditoria); seção genérica de conectores substituída por referências cruzadas. Método e cânone preservados.
