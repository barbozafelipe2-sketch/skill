# Vídeo Cinematográfico — SKILL-HERMES-VID-001

- **Status:** DOCUMENTED (criada em 2026-12-08 a pedido do Felipe; homologação no primeiro uso real)
- **Versão:** 1.1 (auditoria 2026-12-08 — adicionadas as seções Saídas e Evidências; método inalterado)
- **Ideia central:** clipes cinematográficos gerados por IA com direção de verdade — plano, luz, paleta e cânone travados ANTES de gerar — e QC de frames antes de entregar. Uso principal: **Blue Blood Shorts** e teasers/clipes cinematográficos em geral.

## Quando usar

Felipe pede um clipe cinematográfico, teaser, cena de vídeo com estética de cinema, ou qualquer Short/cena do universo Blue Blood.

## Entradas

- Roteiro ou descrição da cena (batidas, duração alvo, formato).
- Foto de referência de cenário/personagem, quando houver (obrigatória no fluxo vertical — ver regra 2 do Procedimento).
- Universo/cânone aplicável: Blue Blood tem lei própria (abaixo); outros temas usam a direção que o Felipe aprovar na conversa.

## Saídas

- Clipes gerados e montados no formato travado (vertical 9:16 quando aplicável), com QC de frames registrado (skill `generated_video_checks`).
- Arquivo final de vídeo + thumbnail em JPG; correções reenviadas com nome de arquivo novo.
- Na entrega: desvios não corrigidos nomeados e a separação pedido × produção × verificação.

## Lei estética — Blue Blood (inegociável)

- **Amazônia cyberpunk LIMPA e ecológica:** cidade futurista integrada à floresta, tecnologia limpa, **DIA/entardecer dourado dominante**; neon e holograma só como acentos suaves.
- **A cidade é comunidade EVOLUÍDA:** torres eco-tech elegantes (modelo = capa oficial aprovada), porto moderno, embarcações avançadas, drones, ponte futurista.
- **PROIBIDO:** sujeira, sucata, lixo, visual apocalíptico, noite eterna, visual ribeirinho atual/pobre, casas pequenas densas, varal, parabólica, casa-barco com painel solar. (Reprovações dele em 2026-12-03: Short 10 "completamente cyberpunk" e Short 09 "parece umas favelas" — nunca repetir esse erro.)
- Exceção registrada: Short 08 é noite pela própria história (paleta teal conversa com a capa).
- **Cânone do teaser:** só Santarém 2193, caps. 1–11 do Livro I; provocar a pergunta, **nunca responder**. Proibido: 2325, portais, fábricas de humanos, sangue azul estável, nome/origem da "Blue Matter" em 2193, identidades míticas como fato, eventos dos caps. 12–28.
- **Shorts: ~30 s, 720×1280, SEM ÁUDIO.** A narração é a voz clonada do Felipe no ElevenLabs, gerada e adicionada por ele — nunca embutir voz/áudio gerado no clipe.

## Procedimento

1. **Travar a direção antes de gerar:** cena, plano/câmera, luz, paleta e (se Blue Blood) conferir a cena contra a lei estética acima e contra a capa-âncora (`~/workspace/blue-blood-shorts-prod/capa-referencia-aprovada.png`).
2. **REGRA DO VERTICAL (correção dele, 2026-11-21):** o gerador ignora "vertical" no texto quando a foto de referência é panorâmica e entrega 1632×544. Correção obrigatória: **recortar a foto de referência pra 9:16 ANTES de gerar** (crop central + scale 720×1280) — aí o vídeo nasce vertical de verdade, tela cheia. **Fundo desfocado pra caber é REJEITADO por ele** ("tá embaçado pra caber") — nunca usar padding desfocado.
3. **Testar a menor peça primeiro:** formato, gesto ou estética novos = 1 clipe curto de teste antes de produzir a série. `media.generate_video` faz clipes de ~10 s, entrada só texto + imagem (sem vídeo-para-vídeo, sem áudio); **máximo de 6 vídeos com sucesso por mensagem do usuário** — peça maior = gerar os clipes e **costurar com ffmpeg** (concat), nomeando o plano de montagem antes de começar.
4. **Gerar** com prompt que carrega a direção travada no passo 1 (não confiar em "vertical"/"cinematográfico" soltos no texto — direção se ancora na imagem de referência e na descrição de luz/plano).
5. **QC obrigatório (skill `generated_video_checks`):** extrair frames de cada clipe com ffmpeg e conferir frame a frame contra as batidas pedidas e contra a lei estética (no Blue Blood: metade ancestral × metade futurista quando a cena pede, regra da cidade, luz dominante certa). Frame reprovado = regenerar a cena, nunca montar por cima do erro.
6. **Montar e entregar:** costura via ffmpeg quando houver mais de um clipe; imagens de apoio/thumbnail sempre em **JPG, nunca WebP** (o app iOS dele não renderiza WebP). **Vídeo corrigido é reenviado com NOME DE ARQUIVO NOVO** — o app faz cache pelo nome e mostraria a versão velha.
7. **Na mensagem de entrega, nomear todo desvio não corrigido** (segundo/cena onde está) e separar: o que foi pedido ao gerador × o que ele produziu × o que a conferência de frames verificou.

## Critérios de qualidade (checklist de homologação)

- [ ] Direção (plano, luz, paleta, cânone) travada antes da primeira geração
- [ ] Vertical: referência recortada pra 9:16 antes de gerar; zero padding desfocado
- [ ] Blue Blood: cena passa na lei estética e no cânone do teaser (2193, caps. 1–11, sem responder a pergunta)
- [ ] Blue Blood Shorts: ~30 s, 720×1280, sem áudio embutido
- [ ] Frames extraídos e conferidos contra as batidas — nenhum clipe entregue sem QC
- [ ] Arquivos de imagem em JPG; vídeo corrigido com nome novo
- [ ] Desvios não corrigidos nomeados na entrega

## Limites

- Não gera vídeo-para-vídeo nem aceita áudio de entrada: trilha/narração entram na montagem (ffmpeg) ou pelo Felipe (ElevenLabs).
- Teto de 6 vídeos por mensagem: séries maiores são planejadas em lotes, com estado registrado (no Blue Blood, `~/workspace/blue-blood-shorts-prod/estado.json`).
- Produção dos Blue Blood Shorts está PARADA por ordem dele (2026-12-03); retomar só com ordem expressa — esta skill não autoriza retomar.

## Evidências e testes

- Nenhum uso real executado sob esta versão; o status permanece DOCUMENTED — homologação no primeiro uso real, contra o checklist acima.
- Auditoria de texto em 2026-12-08 (protocolo Olympus Universal Knowledge & Skills): estrutura completada (versão, saídas, evidências); método e regras travadas do Felipe preservados.
