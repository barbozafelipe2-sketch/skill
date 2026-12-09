# Generated Video Feasibility and Frame Check

- **ID:** generated_video_checks
- **Versão:** 1.0.2 (2026-12-08)
- **Status:** TESTED (não promovida a TESTED nesta auditoria — auditar o texto não é usar a skill; as evidências do skill.yaml são do loop de melhoria que a criou)

## Quando usar / quando NÃO usar
- Usar em vídeos gerados fora do cânone de uma série, quando viabilidade, sincronia, gesto ou voz precisam ser testados antes de construir.
- NÃO usar em vídeos dentro do cânone Olympus Adventures (usar `olympus_adventures_animation`) nem em vídeos de dança do avatar Muse (skill própria desse formato).

## Entradas
- O pedido literal do usuário: quem faz o quê, layout/divisão do quadro, origem da voz/áudio e formato/duração.
- Arquivos de referência fornecidos (imagem, clipe, áudio) e o gerador disponível e suas entradas aceitas.

## Saídas
- Clipe de teste ou vídeo final com frames extraídos e conferidos contra os verbos do pedido.
- Mensagem de entrega que separa: o que foi pedido ao gerador, o que ele produziu e o que a conferência de frames verificou — com todo desvio não corrigido nomeado (segundo/painel).

## Ferramentas e permissões
- Usa apenas o gerador de vídeo/imagem já conectado e ferramentas de extração de frames (ex.: ffmpeg) no workspace; gerar vídeo pode consumir créditos do gerador — teste mínimo primeiro, conforme a seção de teste.
- Não publica, não envia e não agenda nada: a entrega é o arquivo ao usuário.

## Restate the request and test feasibility first

- Restate the request back in three lines before you generate, naming who does what, the layout or split of the frame, and where the voice or audio comes from.

- Treat words such as synchronized, identical, same voice and perfect timing as feasibility risks, and test each one against what the generator can actually do before you build.

- Check what the generator accepts as input, such as text, an image or supplied audio, and say plainly before building when it cannot do what the request needs, for example lip syncing a generated actor to supplied audio.

- Offer the closest buildable version when the exact request is not feasible, and let the user choose it instead of delivering a weaker version as if it matched.

## Build the smallest testable piece first

- Build one short test clip or one panel first when the format, the gesture or the sync is new, and scale only after that test passes the frame check.

- Prefer a reference image or reference clip over a written description when the user needs a specific person, gesture or product to match.

- Generate panels that must move together from one shared source where the tool allows it, rather than generating independent panels and hoping they align.

## Check frames against the requested actions

- Extract frames from the finished video before you deliver it, covering every panel, every named action and every moment where a voice should match a mouth.

- Check each frame against the verbs in the request, not against how polished the video looks, so a finger snap reads as a snap and not a pinched gesture, and the speaking panel is the one whose mouth moves.

- Listen to or inspect the audio track for rhythm and voice quality against the request, and name a mismatch you find instead of letting the user find it.

- Regenerate or rebuild any part that fails this check, and never claim success for a video whose own extracted frames already show the defect.

## Deliver with the limits named

- Name every deviation you found and could not fix in the delivery message, with the second or panel where it sits.

- Distinguish what you requested from the generator, what it produced, and what the frame check verified, in that order.

- Resend a corrected video under a new file name, because an app can keep showing a cached copy of the earlier file under the same name.

- Record a correction the user makes about a gesture, a sync point or a voice as a check for the next generated video, not as a one time fix.

## Referências cruzadas

- Este QC é a etapa obrigatória de conferência das skills `video-cinematografico` (SKILL-HERMES-VID-001), `video-com-avatares` (SKILL-HERMES-VID-002) e `anuncios-em-video` (SKILL-HERMES-VID-003).
- Envelope do gerador neste workspace (`media.generate_video`): entrada só texto + imagem — sem áudio de entrada, sem lip-sync com áudio fornecido, sem vídeo-para-vídeo; clipes de ~10 s; teto de 6 vídeos com sucesso por mensagem do usuário. Declarar o limite ANTES de construir, conforme a seção de viabilidade acima.

## Alternatives for better results

- Show the user the short test clip for approval before spending generation on a full length version of a new format.

- Cut a request that needs perfect sync into separately verified clips and join them in editing, when the generator cannot hold the sync on its own.

- Use real footage or a real product photo for the moment that must be exact, and generated clips for the scenes around it.


---

**Changelog — auditoria 2026-12-03 (v1.0.1):** adicionados ID/versão/status, Quando usar/NÃO usar, Entradas, Saídas e Ferramentas/permissões; método preservado sem alteração.

**Changelog — auditoria 2026-12-08 (v1.0.2):** espelho do repositório sincronizado a partir da cópia instalada (o espelho guardava a versão pré-auditoria de 2026-12-03); seção genérica de conectores substituída por referências cruzadas e pelo envelope do gerador local. Método preservado.

**Evidência de homologação:** TESTED em 2026-12-08 — uso real: demo 'Miami · Amanhecer' (2 clipes gerados 720x1280 verticais nativos, QC de frames contra as batidas, montagem ffmpeg com crossfade/fades/título; 1 desvio nomeado no clipe 2 — tracking lateral virou vista de popa). Arquivos: ~/workspace/video-demo-skills/ (miami-amanhecer-demo-v1.mp4 + frames QC).
