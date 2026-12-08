# SKILL-SL-004 — AI Video Generation Direction

- **ID:** SKILL-SL-004
- **Fonte:** Skills Library (Hermes) — manual local `AI Video Generation Direction`
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a dirigir vídeo gerado por IA com âncoras, invariantes e um único movimento por clipe, de modo que dezenas de clipes formem uma série com autoria visual única, medindo custo em segundos aprovados e não em clipes gerados.

## Quando usar (gatilho)
- Ao produzir clipes para episódios (ex.: pipeline Blue Blood, ~30 clipes curtos por episódio) ou material de Olympus Adventures.
- Ao dirigir um loop/design-preservation (ex.: orbes: design exato preservado, anel 100% estático, só o núcleo se move).
- Quando um clipe gerado sai com era errada, design alterado, texto embutido ou movimento excessivo.
- Ao planejar a shot list de um episódio a partir da narração travada.

## Quando NÃO usar

- Pedindo texto dentro do quadro — título, placa e legenda entram em pós-produção; texto gerado erra ortografia, idioma e gênero.
- Confiando ao modelo 'manter parado' o que deve ficar estático (anéis, molduras) — mascara-se da geração ou compõe-se em pós a partir do still original.
- Re-rolando o clipe sem nomear o defeito — defeito se nomeia em uma frase e corrige-se o bloco do prompt responsável; duas falhas seguidas com o mesmo defeito = bloco errado; terceira falha no mesmo tipo de cena = muda a forma da cena.
- Tratando a divulgação de conteúdo sintético/alterado como pós-pensamento — segue a política da plataforma (YouTube) como restrição de produção.

## Entradas
- Narração travada (a shot list nasce dela).
- Still âncora aprovado por cena (capa, plate, character sheet) ou necessidade de gerá-lo/aprová-lo primeiro.
- Invariantes do projeto: design, paleta, era, figurino; elementos estáticos a compor em pós.
- Orçamento de geração (quota/dinheiro) e duração alvo por clipe (5–15s).
- Envelope do gerador DESTE workspace, quando a produção é aqui: `media.generate_video` aceita só texto + imagem (sem áudio de entrada, sem vídeo-para-vídeo, sem lip-sync com áudio fornecido), gera clipes de ~10 s e tem teto de 6 vídeos com sucesso por mensagem do usuário — a shot list nasce dentro desse envelope e a montagem é via ffmpeg.

## Saídas
- Shot list, prompts congelados por tipo de cena e clipes aprovados.
- Log de custo por segundo aprovado e galeria de rejeitos nomeados.

## Procedimento
1. Escreva a shot list a partir da narração: uma linha por clipe com a frase que ilustra, duração (5–15s) e seu único movimento. Se uma frase precisa de dois movimentos, são dois clipes — divida no papel.
2. Escolha ou produza o still âncora de cada cena. Se não houver still aprovado, gere e aprove um still primeiro (stills são muito mais baratos que rejeitos de vídeo). Aprove a âncora como cânone, não como "bom o bastante".
3. Escreva o prompt em três blocos: (1) invariantes — design, paleta, era, o que fica idêntico à âncora; (2) o único movimento permitido, descrito fisicamente com magnitude (ex.: "camera pushes in slowly, about ten percent over the clip"); (3) exclusões — sem texto, sem personagens extras, sem desvio de era.
4. Gere exatamente um clipe de teste por tipo de cena. Assista em tamanho real e em tamanho de celular, de três formas: reprodução completa (movimento), frames pausados (desvio de design e texto embutido) e mudo (se o movimento sozinho se lê corretamente).
5. Revise contra a checklist. Se falhar, nomeie o defeito em uma frase (era drift, design change, motion excess, baked-in text, anatomy break, stereotype pull) e corrija o bloco do prompt responsável — não apenas re-role. Duas falhas seguidas com o mesmo defeito = bloco errado, reescreva; terceira falha no mesmo tipo de cena = mude a forma da cena (outra âncora, movimento mais simples ou still com movimento de câmera).
6. Quando um clipe passar, congele seu prompt como padrão da cena e gere o lote restante daquele tipo. Faça spot-review do primeiro output do lote contra o teste aprovado antes de gerar o resto; lotes rodam do texto congelado copiado verbatim, nunca redigitado.
7. Componha elementos estáticos (molduras, anéis, títulos) no editor a partir dos stills originais, nunca de frames gerados.
8. Registre por cena: gerações gastas, aprovações e custo por segundo aprovado. Revise o log antes de planejar a shot list do próximo episódio.
9. Mantenha galeria de rejeitos com o defeito nomeado — conjunto de treino para prompts melhores e evidência de auditoria.

## Ferramentas/permissões
Ferramentas de geração de vídeo citadas nas fontes do manual (Runway Gen-4 image-to-video, Veo, Kling AI) e editor para composição de estáticos; nenhuma permissão específica declarada além do uso da quota/orçamento de geração.

## Limites e riscos
- Texto nunca é gerado dentro do quadro: títulos, placas e legendas entram em pós-produção (texto gerado produz erros de ortografia/idioma/gênero).
- Elementos que devem ficar parados não são confiados ao modelo "manter parado": mascarar da geração ou compor depois a partir do still.
- Áudio gerado é dirigido/revisado separadamente; na dúvida, gerar mudo e construir a cama sonora na edição.
- Divulgação de conteúdo sintético/alterado segue a política da plataforma (YouTube Help) — restrição de produção, não pós-pensamento.
- Hipótese do manual: o teto de custo por segundo aprovado medido em orbes/plates generaliza para cenas de episódio completo — a confirmar no primeiro episódio completo.

## Critérios de aceite
- Shot list escrita a partir da narração travada, um movimento por clipe
- Still âncora anexado e aprovado antes de gerar
- Invariantes listados no prompt (design, cores, era, figurino)
- Exatamente um movimento descrito, em termos físicos com magnitude
- Exclusões listadas (sem texto, sem personagens extras, sem desvio de era)
- Nenhum texto pedido dentro do quadro
- Elementos estáticos mascarados ou planejados para composição em pós
- Clipe de teste revisado em tamanho real e de celular antes do lote
- Defeito nomeado em uma frase para cada rejeito
- Padrão congelado e spot-checado antes do lote completo rodar
- Custo por segundo aprovado registrado

---

## Anexo fundido — `video-e-voz-por-ia-producao` (fusão 2026-11-20, auditoria de skills)

Anexo de fontes do Radar (ex-SKILL-RAD-05): produção de vídeo/voz por IA conforme vetada pelo Radar (Higgsfield via MCP e presets). O MAPA DE FERRAMENTAS vivo (HeyGen/Kling/ElevenLabs, com datas e estados) vive na SKILL-RAD-09 (`ferramentas-e-novidades-de-ia`) — consultar lá antes de produzir.

> **Nota de auditoria (2026-12-08) — anexo DESATUALIZADO como rota viva:** o Felipe **cancelou o Higgsfield em 2026-12-05**, após testes reais. O texto do anexo abaixo fica preservado como registro de fonte do Radar, NÃO como recomendação de produção. O mapa de ferramentas vivo é a SKILL-RAD-09 (`ferramentas-e-novidades-de-ia`); neste workspace, a skill operacional de direção de vídeo é `video-cinematografico` (SKILL-HERMES-VID-001) e o QC de frames é `generated_video_checks`.

Texto preservado da skill fundida:

# SKILL-RAD-05 — Vídeo e voz por IA (produção): gerar vídeo dentro do Claude via Higgsfield MCP

- **ID:** SKILL-RAD-05
- **Fonte:** Radar de Criadores — biblioteca temática, capítulo 5 — Vídeo e voz por IA (produção)
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Capacitar a gerar vídeo por IA sem sair do chat do Claude: conectar o servidor MCP oficial do Higgsfield (mcp.higgsfield.ai) e gerar por comandos/presets em linguagem natural, escolhendo o preset pelo formato desejado — UGC de produto, drama curto, motion graphics, volume, troca de personagem e outros — testando barato antes de adotar, porque cada geração consome créditos pagos.

## Quando usar (gatilho)
- Ao produzir vídeo para os canais do Felipe nos formatos cobertos pelos presets (terceiro canal/UGC e testes de formato).
- Ao testar um formato de vídeo novo antes de investir numa pilha de produção separada.
- Ao avaliar custo por geração de uma ferramenta de vídeo por IA.

## Entradas
- Claude com acesso ao servidor MCP oficial do Higgsfield (mcp.higgsfield.ai).
- Conta/créditos Higgsfield — cada geração consome créditos pagos.
- O formato desejado do vídeo, para escolher o preset.

## Procedimento
1. **Conecte o MCP:** ligue o servidor MCP oficial do Higgsfield (mcp.higgsfield.ai) dentro do Claude.
2. **Escolha o preset pelo formato desejado:** /ugc-flow (vídeo estilo UGC para produto), /short-drama (cenas curtas), /katana (motion graphics), /content-factory (volume), /genjutsu (troca de personagem), /marketing-adapt-video, /stickman-explainer.
3. **Gere por comando em linguagem natural,** orquestrando a geração de dentro do chat do Claude, como demonstrado em gravação de tela no post-fonte.
4. **Teste barato primeiro:** a própria legenda do post-fonte manda testar barato — valide formato e custo por geração com testes pequenos antes de adotar o fluxo em produção.
5. **Mire os formatos certos:** /ugc-flow e /short-drama miram os formatos dos canais do Felipe (terceiro canal e série); priorize esses presets nos testes.

## Saídas
- Vídeos gerados dentro do Claude via Higgsfield MCP, no preset correspondente ao formato.
- Uma avaliação de custo por geração e de adequação do preset, antes de qualquer adoção em produção.

## Ferramentas/permissões
Claude, servidor MCP oficial do Higgsfield (mcp.higgsfield.ai) e seus presets (/ugc-flow, /short-drama, /katana, /content-factory, /genjutsu, /marketing-adapt-video, /stickman-explainer); créditos pagos do Higgsfield por geração.

## Limites
- Cada geração consome créditos pagos do Higgsfield — o fluxo não é gratuito e o custo escala com o volume.
- Consistência de personagem continua presa a prompt, sem resolver o cânone da Olympus Adventures.
- O post-fonte é funil (comentar "GUIA" → DM → comunidade paga IA Club), com engajamento modesto (337 likes em ~191 mil seguidores); o capítulo admite o workflow demonstrado em tela, não o produto pago por trás dele.
- O capítulo contém um único item admitido; não cobre outras ferramentas de vídeo/voz além do Higgsfield via MCP.

## Critério de pronto/teste
- O MCP conecta e o preset escolhido gera o vídeo no formato pretendido.
- O custo em créditos do teste foi registrado antes de qualquer uso em produção.
- Nenhuma promessa de consistência de personagem/cânone foi assumida além do que o prompt entrega.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.

**Changelog — auditoria 2026-12-08 (v1.0.2):** nota de envelope do gerador local (`media.generate_video`) nas Entradas; anexo Higgsfield (SKILL-RAD-05) marcado como desatualizado — cancelado pelo Felipe em 2026-12-05 — e rebaixado a registro de fonte, com referências cruzadas pra SKILL-HERMES-VID-001 e `generated_video_checks`. Método preservado.
