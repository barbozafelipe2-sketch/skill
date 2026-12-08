# Continuidade de Vídeo — SKILL-HERMES-VID-004

- **Status:** TESTED (criada e homologada em 2026-12-08 a pedido do Felipe — cadeia real de 3 clipes, 2 emendas QC-aprovadas, 1 desvio nomeado; ver Evidências)
- **Versão:** 1.2 (seção de minimização de glitches incorporada ao método, a pedido do Felipe)
- **Ideia central:** transformar clipes curtos de IA (10–15 s) numa sequência longa com continuidade impecável, emendando cada clipe no próximo a partir do **último frame real** do anterior — nunca da imaginação do gerador. O agente lê onde o vídeo parou (último milissegundo), descreve a imagem inteira, e o clipe seguinte nasce daquele frame: mesmo sujeito, mesma fase do movimento, mesma direção, mesma luz e sombra.

## Quando usar
Felipe pede continuação de um vídeo, "continua esse vídeo", uma cena longa feita de clipes emendados (5, 10 ou mais), ou um filme montado de clipes curtos (ex.: os clipes de ~15 s do Google Flow/Veo). Vale pra qualquer universo (Blue Blood segue também a lei da VID-001).

## Entradas
- O vídeo ou clipe inicial (arquivo) OU a descrição da cena de abertura + prompt original.
- O prompt de cada clipe anterior, quando houver (a continuidade lê vídeo **e** prompt juntos).
- Direção da sequência: para onde a cena vai (batidas), formato (9:16/16:9), duração alvo total.

## Saídas
- A cadeia de clipes numerada (`clip-01.mp4`, `clip-02.mp4`, …) + o vídeo costurado final.
- Registro de emendas: por emenda, o frame-âncora usado, a descrição lida dele e o veredito do QC (aprovada / aprovada com desvio nomeado / refeita).
- Na entrega: desvios de emenda não corrigidos, nomeados por número da emenda.

## O método (o loop da emenda)
1. **Travar a direção da sequência** (com a VID-001 quando for cinematográfico): batidas da cena longa, formato, luz dominante. Continuidade prefere **movimento contínuo** (andar, navegar, pedalar) a para-e-anda: movimento que não para esconde a emenda; cena parada a expõe.
2. **Gerar o clipe N** (o primeiro, do prompt; os seguintes, do passo 5).
3. **Extrair o último frame REAL** com ffmpeg (`-sseof -0.1` / último frame exato) e também os frames do último segundo. Esse frame é a âncora — a verdade da emenda. Guardar como `ancora-N.jpg` (JPG, nunca WebP).
4. **Ler a âncora por inteiro** (visão, sem resumir): posição e pose do sujeito; **fase do movimento** (ex.: perna esquerda à frente, meio-passo); direção e velocidade do deslocamento; posição e movimento da câmera; **direção da luz e das sombras**; roupa, props e acessórios; âncoras do fundo (o que está em cada terço do quadro). Escrever a leitura em texto — ela vira parte do próximo prompt.
5. **Gerar o clipe N+1 ancorado:** passar a âncora como imagem de referência + prompt = "continua exatamente desta imagem" + a leitura do passo 4 em palavras (mesmo movimento, mesma direção, mesmo ritmo) + **só a novidade desta batida** (o que muda/agora acontece). Não redescrever a cena do zero: redescrição livre é o que quebra identidade, roupa e fundo.
6. **QC da emenda** (com `generated_video_checks`): comparar o último frame do clipe N com os primeiros frames do N+1 — sujeito (rosto/roupa/proporções), posição no quadro, direção do movimento, lado da sombra, fundo. Veredito por emenda:
   - **Aprovada:** costura invisível ou quase → concat direto.
   - **Desvio nomeado:** diferença pequena e legível (ex.: câmera fecha um pouco mais) → aceita, registrada.
   - **Reprovada:** sujeito/fundo/direção trocou → regenerar o N+1 (máx. 2 tentativas por emenda). Se persistir: mudar a estratégia — cortar o clipe N um pouco antes, num **pico de movimento** (fim de passo, ápice do gesto), e re-ancorar dali. Último recurso declarado: micro-crossfade de 2–3 frames, nomeado na entrega como emenda suavizada, nunca escondido.
7. **Costurar** com ffmpeg (skill `ffmpeg`): concat dos clipes aprovados, sem crossfade onde a emenda passou limpa. Áudio/narração entram depois, pelo fluxo próprio (VID-002/SL-006) — clipe de continuidade nasce mudo.

## Minimização de glitches (dentro da skill, não na edição manual)
Os miniglitches nascem no gerador; a skill os ataca em três camadas:

**Prevenção (antes de gerar)**
- **Âncora ótima, não último frame cego:** ler os frames dos últimos ~0,5 s e escolher como âncora o frame mais limpo **em movimento** (pico do passo/gesto). Frame quase parado expõe o glitch; frame em movimento o esconde. Se o último frame já vier glitchado, a âncora volta alguns frames até o frame limpo mais próximo — e o corte do clipe N acompanha a âncora.
- **Retomar pelo snapshot quando existir:** preferir `resume_from_snapshot_id` (o contexto da geração continua) a reenviar a imagem solta; a extração do frame continua obrigatória pro QC. (Na demo Miami, a retomada por snapshot segurou o veleiro melhor que referência nova.)
- **Terminar o clipe ANTES da mudança de geometria** (ponte, curva, rampa, porta): é o gatilho comprovado da deriva de câmera. Re-ancorar depois dela.
- **Trava repetida no prompt:** lado e distância da câmera, direção e ritmo do movimento ditos como restrição explícita em todo clipe da cadeia (funciona em caminho reto; na geometria, vale a regra anterior).

**Detecção (QC da emenda, passo 6 reforçado)**
- Além da leitura visual, comparar âncora × primeiro frame com medida (SSIM/diferença via ffmpeg): emenda abaixo do limiar volta pra regeneração sem depender só do olho.
- **Best-of-2 em emenda crítica:** gerar 2 candidatos pro mesmo clipe e costurar o de melhor escore de emenda. Custa 1 geração a mais por emenda; usar nas emendas que o Felipe vai olhar de perto (abertura, clímax), não na cadeia inteira.

**Correção no pipeline (na costura, passo 7 — automática, não é "editar depois")**
- **Micro-trim da emenda:** aparar 2–4 frames de cada lado do corte no ponto de maior movimento — a maioria dos miniglitches mora exatamente nesses frames.
- **Estabilização leve + casamento de cor** entre clipes vizinhos na costura (skills `ffmpeg` e `color-grading`): tira o tremidinha e o salto de exposição que o olho lê como glitch.
- Micro-crossfade de 2–3 frames continua último recurso, sempre nomeado.

**Limite honesto:** zerar glitch não depende da skill — depende do gerador. O que a skill entrega é: emenda típica invisível (provado nas emendas 1–2 do teste), glitch residual raro, detectado e nomeado, nunca escondido.

## Regras que não se quebram
- **Âncora é sempre frame real extraído**, nunca frame "parecido" gerado de novo nem o snapshot de outro clipe.
- **Um movimento por clipe** e a fase do movimento registrada por escrito — é ela que faz o passo continuar em vez de recomeçar.
- **Limite da ferramenta (verificado):** `media.generate_video` faz ~10 s por clipe, entrada texto+imagem (sem vídeo-para-vídeo, sem áudio), **máx. 6 vídeos gerados por mensagem**. Cadeia de 5–10 clipes = gerar em lotes e costurar; cadeia de filme (ex.: 1 h = 240+ clipes de 15 s) roda como **programa VIGIA** (fila + CONTINUAR.md, lotes por sessão), nunca numa conversa só — e o Felipe aprova o primeiro lote antes da produção longa.
- **Deriva de câmera em mudança de geometria (lição do teste, 2026-12-08):** a trava de câmera segura em caminho reto, mas quando o caminho muda de geometria (ponte, curva, rampa), o gerador tende a re-encenar a câmera (no teste: perfil → trás do sujeito, nas 2 tentativas, mesmo com instrução reforçada). Mitigação: terminar o clipe ANTES da mudança de geometria e re-ancorar depois dela — ou aceitar a migração como transição dirigida e nomeá-la.
- **Identidade é ancorada, não garantida:** o gerador pode derivar (evidência SL-004: magnitude de movimento não é controlável por prompt; elementos inventados acontecem). Por isso o QC de emenda é obrigatório e desvio se nomeia — "idêntico" é a meta verificada frame a frame, não uma promessa.
- Blue Blood: a lei estética da VID-001 vale em TODOS os clipes da cadeia; um clipe que fere a lei é reprovado mesmo com emenda perfeita.

## Critérios de homologação (DOCUMENTED → TESTED)
Cadeia real de ≥3 clipes com sujeito em movimento, ≥2 emendas com QC registrado (frame final × frame inicial comparados), costura final entregue, e desvios nomeados. Teatro (cadeia sem leitura de âncora ou sem QC) não homologa.

## Evidências
- 2026-12-08 (pré-skill): demo Miami — clip 3 gerado retomando o snapshot do clip 2 manteve o mesmo veleiro (bandeira, casco) em movimento contínuo; costura v2 de 3 clipes entregue. Foi a prova de conceito que motivou esta skill.
