# SKILL-HERMES-COACH-011 — Anatomia Humana Aplicada à Geração de Imagem e Vídeo

**Status:** DOCUMENTED
**Versão:** 1.0

## Ideia central

Anatomia como disciplina de engenharia de prompt e de QC: o corpo humano tem proporções, limites articulares e mecânica de peso que o gerador NÃO sabe — quem especifica e quem confere precisa saber. A skill trabalha nas duas direções: **construção** (especificar o corpo no prompt de um jeito que o modelo acerte: proporção numérica, pose mecanicamente possível, mão ocupada, pé no chão) e **conferência** (checklist de defeitos anatômicos pra revisar frames e clipes ANTES da entrega, com rota de correção por defeito). Ela é a camada de ANATOMIA que falta às skills de direção e QC de mídia (`ai-image-direction-character-consistency` SL-005, `ai-video-generation-direction` SL-004, `generated_video_checks`) — não duplica o QC geral delas; entra onde o erro é do corpo.

## Quando usar

- Toda geração (imagem ou vídeo) com pessoa em quadro: personagem, avatar, apresentador, figura de fundo com corpo visível.
- Ao montar a ficha de personagem (proporção e traços que precisam se manter entre clipes).
- Na revisão de qualquer frame/clipe gerado com gente, antes de declarar aprovado — sozinha ou dentro do fluxo do `generated_video_checks`.
- Quando um resultado sai "estranho" e ninguém sabe dizer por quê: a resposta quase sempre está no checklist da Parte B.

## Parte A — Construção (o lado do prompt)

### A1. Proporções em números, nunca em adjetivos

"Proporcional", "atlético", "normal" não especificam nada. Especifica-se em **unidades de cabeça** (altura total ÷ altura da cabeça):

- **Adulto canônico: 7,5 cabeças.** 8 cabeças = idealizado/heróico (moda chega a 8,5–9 — é estilo, não erro, quando consistente).
- **Criança (aprox.):** recém-nascido ~4 cabeças; ~2 anos ~5; ~6 anos ~6; ~10–12 anos ~7. Personagem infantil desenhado com 7,5 cabeças lê como adulto pequeno — defeito clássico.
- **Marcos na régua de 7,5:** queixo = 1; mamilos ≈ 2; umbigo ≈ 3; sínfise púbica ≈ 4 (**é o meio do corpo** — perna e tronco têm o mesmo comprimento); joelhos ≈ 6; tornozelos ≈ 7,25.
- **Relações que o gerador quebra com frequência** (declarar no prompt quando o enquadramento as expõe): mão ≈ comprimento do rosto (queixo à linha do cabelo); pé ≈ comprimento do antebraço; cotovelo na altura do umbigo quando o braço pende; punho na altura da sínfise púbica com o braço solto; ombros ≈ 2 cabeças de largura (homem) / ≈ 1,5–2 (mulher); quadris femininos ≈ largura dos ombros.
- Variação de personagem se escreve como desvio numérico da régua ("6,5 cabeças, pernas curtas, tronco longo"), não como adjetivo — e o desvio escolhido entra na ficha do personagem pra valer em TODOS os clipes.

### A2. Mecânica da pose: o que o corpo pode e não pode fazer

- **Equilíbrio primeiro:** em pé, o centro de massa precisa cair dentro da base de apoio (entre os pés, ou sobre o pé de apoio). Prompt de pose em pé nomeia o **pé de apoio** e o que o resto faz a partir dele. Pose sem base declarada = personagem flutuando ou caindo em câmera lenta.
- **Contrapposto:** peso num pé só → quadril inclina pro lado do apoio, ombros inclinam ao contrário, coluna curva em S suave. É a pose "natural em pé" — declarar "peso na perna direita, quadril relaxado" produz mais realismo que qualquer adjetivo de elegância.
- **Limites articulares (goniometria padrão, valores aproximados de adulto saudável — variação individual existe):** ombro flexão/abdução até ~180°; cotovelo flexão ~145–150°, extensão 0° (**cotovelo não dobra pra trás**); antebraço prona/supina ~80–90° pra cada lado; punho flexão ~80°, extensão ~70°; pescoço flexão ~50°, extensão ~60°, rotação ~80°; quadril flexão ~120°, extensão ~20–30°; joelho flexão ~135°, extensão 0° (**joelho não flexiona ao contrário — hiperextensão em quadro é defeito**); tornozelo dorsiflexão ~20°, flexão plantar ~50°; tronco flexão ~80–90°, extensão ~25–30°, flexão lateral ~35°, rotação ~30–45°.
- Uso no prompt: a restrição entra como frase mecânica ("joelhos flexionados a 90°, cotovelos junto ao corpo, cabeça virada 45° sobre o ombro"), não como nome de pose de yoga que o modelo pode não conhecer. Pose que exige articulação além da faixa = pedir o defeito.

### A3. Mãos e pés — a zona clássica de falha

- **Mão ocupada erra menos que mão livre.** Sempre que a cena permite: mão segurando objeto nomeado, apoiada em superfície, no bolso, fechada em punho suave. Grip se especifica pelo objeto ("segurando a caneca pela alça, dedos enrolados") — o contato dá ao modelo a geometria dos dedos.
- **Disciplina de contagem:** enquadramento que expõe mão exige prompt que a simplifique — mão de costas, semi-fechada, parcialmente fora de quadro ou em luva quando o estilo permite. Mão aberta, espalmada, de frente, com os 5 dedos separados é o pedido de maior risco que existe; só se faz quando a mão É o assunto.
- **Pés:** pé descalço ou de sandália expõe dedos — mesmo tratamento das mãos. Pé calçado em chão: exigir **contato e sombra de contato** ("sola inteira no chão, sombra sob o pé") — pé sem sombra de contato flutua, mesmo com a sola certa.
- Em vídeo, mão em movimento rápido some no blur e perdoa; mão parada em close é onde o defeito mora — planejar o enquadramento sabendo disso.

### A4. Músculo, superfície e roupa

- **Flexão se vê, extensão se lê:** bíceps salienta com cotovelo flexionado e some com o braço estendido; tríceps marca na extensão; panturrilha marca com o pé em ponta ou empurrando o chão; antebraço marca no grip. Prompt de "braço forte" sem ação produz volume genérico; prompt com ação ("levantando a caixa, cotovelos flexionados") produz o músculo certo no lugar certo.
- **Respiração e tronco:** peito sobe/desce sutil em vídeo parado; barriga e costelas se movem em fala e esforço. Ausência total de movimento torácico em clipe de pessoa parada = leitura de manequim (ver B).
- **Pele sobre articulação:** joelho e cotovelo têm relevo próprio (patela, olécrano) — superfície lisa demais nesses pontos lê como borracha.
- **Roupa veste um corpo:** o drapeado segue o corpo por baixo — tecido tensiona sobre joelho dobrado, ombro e cotovelo, e cai solto onde não há apoio. Roupa que ignora a pose (dobra onde o corpo está reto, lisa onde está dobrado) denuncia a geração tanto quanto um dedo a mais.

### A5. Movimento para vídeo — o vocabulário do peso

- **Ciclo da marcha (referência documentada):** apoio ≈ 60% do ciclo, balanço ≈ 40%; fases — contato inicial, resposta à carga, apoio médio, apoio terminal, pré-balanço, balanço inicial/médio/terminal. O que o olho lê como "andar": **transferência de peso** — o tronco desloca pro lado do pé que apoia, o quadril sobe e desce ~2× por ciclo, os braços balançam em oposição às pernas (braço direito com perna esquerda).
- **"Floaty" tem diagnóstico:** personagem que desliza sem subir/descer, sem deslocar o tronco e com os pés que não "aceitam" o peso na pisada = transferência de peso ausente. Correção no prompt: nomear a transferência ("peso passando da perna esquerda pra direita a cada passo, quadris oscilando, calcanhar tocando primeiro").
- **Antecipação e follow-through no corpo:** antes de levantar, o corpo desce um pouco; ao parar de andar, o tronco continua um instante; cabelo e roupa chegam depois do corpo. Pedir esses dois tempos no prompt ("ele se inclina antes de empurrar", "o casaco balança ao parar") separa movimento humano de movimento de boneco.
- Corrida: existe fase de voo (os dois pés fora do chão) — na caminhada, **nunca**: quadro de caminhada com os dois pés no ar é defeito mecânico.
- Encadeia com `continuidade-de-video` (VID-004): a âncora de continuidade carrega pose e fase do movimento — clip novo que recomeça a marcha na fase errada quebra a costura mesmo com o personagem idêntico. E com `video-cinematografico` (VID-001): direção de cena decide o enquadramento; esta skill decide se o corpo dentro dele é possível.

## Parte B — QC anatômico (o lado da conferência)

Revisar frame a frame (e, em vídeo, nas costuras e nos frames de contato com o chão). Cada defeito: como detectar → rota de correção.

| # | Defeito | Como detectar | Correção |
|---|---|---|---|
| 1 | Dedos a mais/a menos, dedos fundidos ou em leque impossível | Contar dedo a dedo em todo frame com mão visível; olhar as pontas e as bases | Regenerar com mão ocupada/simplificada (A3); se a mão não é o assunto, recortar/refazer o enquadramento |
| 2 | Membro extra, membro faltando, membro nascendo do lugar errado | Contar braços/pernas e seguir cada um da origem (ombro/quadril) à ponta | Regenerar — defeito estrutural não se conserta com retoque de prompt menor; rejeitar o frame |
| 3 | Articulação dobrando contra o eixo (joelho/cotovelo pra trás, punho em ângulo impossível, pescoço girado além de ~80°) | Comparar com as faixas de A2; seguir o eixo do osso | Regenerar nomeando a restrição mecânica violada ("joelhos dobram pra trás" → "pés plantados, joelhos apontando pra frente") |
| 4 | Deriva de proporção entre clipes (personagem "cresce", perna alonga, cabeça muda) | Medir em unidades de cabeça no frame 1 de cada clipe e comparar com a ficha | Regenerar o clipe desviante com a régua numérica da ficha no prompt; deriva pequena e consistente vira defeito de continuidade (VID-004) |
| 5 | Junção pescoço–ombro quebrada (cabeça flutuando, trapézio ausente ou fundido, pescoço longo/curto demais) | Olhar a linha ombro→pescoço→mandíbula; pescoço adulto ≈ meia cabeça de altura visível | Regenerar declarando a junção ("ombros relaxados, pescoço curto, cabeça apoiada"); close de rosto é o enquadramento de maior risco |
| 6 | Olhos/dentes assimétricos além do natural | Assimetria leve é humana; defeito é olho em alturas diferentes, íris desencontradas, dentes como bloco único ou em número visível errado | Regenerar; em retrato, pedir olhar dirigido a um ponto nomeado (alinha as íris) |
| 7 | Marcha sem transferência de peso ("floaty") | Assistir em velocidade normal E lenta: tronco não desloca, quadril não oscila, pé não aceita peso | Regenerar com o vocabulário de A5; se só um trecho flutua, cortar no pico de movimento (regra da VID-004) |
| 8 | Pé flutuando / sem contato com o chão | Sombra de contato ausente, sola sem compressão, os dois pés no ar em caminhada | Regenerar exigindo contato e sombra (A3); frame isolado pode ser salvo por recorte que exclui o pé |
| 9 | Mão atravessando objeto ou corpo (interpenetração) | Seguir o contorno da mão contra o objeto que ela segura | Regenerar nomeando o grip e o objeto (A3); interpenetração em frame-chave = rejeitar |
| 10 | Tronco de manequim em vídeo (sem respiração, sem micro-movimento) | Pessoa "parada" por 3+ segundos sem nenhum movimento torácico ou de ombros | Regenerar pedindo respiração e micro-ajuste de peso ("respirando, peso trocando de pé") |
| 11 | Roupa ignorando o corpo (A4) | Tecido liso sobre articulação dobrada, dobra flutuando sem apoio | Regenerar nomeando tensão e queda do tecido sobre a pose |

**Regra de veredito:** defeito estrutural (2, 3, 9 em frame-chave) = rejeita o frame/clipe, não "passa com ressalva". Defeito local fora do foco (1 ou 8 em figura de fundo desfocada) pode passar declarado. O QC registra o defeito pelo número da tabela — relatório diz "B3 no frame 12", não "tinha um problema no joelho".

## Fundamentação (documentada × heurística)

- **Proporções por unidades de cabeça e marcos corporais:** tradição documentada de anatomia para artistas — Andrew Loomis, *Figure Drawing for All It's Worth*; Elliot Goldfinger, *Human Anatomy for Artists: The Elements of Form* (1991); George Bridgman, *Constructive Anatomy* / *Complete Guide to Drawing from Life*. Os valores de A1 são dessa tradição.
- **Faixas articulares de A2:** goniometria padrão (Norkin & White, *Measurement of Joint Motion: A Guide to Goniometry*) — valores aproximados de adulto saudável, não constantes individuais.
- **Ciclo da marcha de A5:** análise de marcha clássica (Perry & Burnfield, *Gait Analysis: Normal and Pathological Function*) — percentuais ~60/40 e fases são a referência documentada.
- **Heurísticas de oficina (rotuladas, não são literatura):** "mão ocupada erra menos", "close de mão parada é o maior risco", ordem de risco por enquadramento — experiência prática de geração, registrada como heurística e aberta a revisão com evidência de uso.

## Fronteira: erro × estilo

Estilização é legítima e esta skill NÃO "corrige" estilo aprovado. O teste é interno ao estilo escolhido: **erro** é o que quebra a anatomia que o próprio estilo declarou (personagem de 6 cabeças cujo joelho dobra ao contrário continua errado); **estilo** é o desvio consistente e intencional (as proporções infantis do Olympus Adventures, o heróico de 8,5 cabeças, traço cartoon). Antes de aplicar o checklist, lê-se a ficha do personagem/projeto: o QC confere o corpo contra a régua DELE, não contra a régua canônica — e divergência da ficha é defeito mesmo quando o frame, isolado, "parece ok".

## Regras

- Prompt de pessoa sem régua numérica (A1) e sem base de apoio declarada (A2) está incompleto — adjetivo não substitui número nem mecânica.
- Nenhum frame/clipe com pessoa entra em entrega sem passar pela Parte B; defeito se registra pelo número da tabela.
- Correção de defeito usa a rota da tabela; "regenera e torce" sem mudar a especificação que causou o defeito é rodada inválida.
- Ficha de personagem carrega: régua em cabeças, desvios declarados, mão dominante/ocupações típicas e os defeitos recorrentes daquele personagem — QC sem ficha é QC pela metade.
- Esta skill não substitui o QC geral do `generated_video_checks` nem a direção do SL-005/SL-004: ela fornece a camada anatômica dentro deles.

## Limites honestos

- Prompt bem especificado REDUZ defeito anatômico; nenhum gerador atual garante mão, junção ou marcha corretas — por isso a Parte B existe: a skill promete detecção e correção dirigida, não geração perfeita.
- As faixas articulares e proporções são referências populacionais/artísticas: pessoas reais variam, e personagem com corpo fora do padrão (atleta extremo, idoso, criança, deficiência) se especifica pelo corpo DELE, não pela régua canônica forçada.
- QC de vídeo por frames amostrados pode perder defeito de 2–3 frames; em clipe hero (rosto/mão em close por segundos), a revisão é contínua, não amostrada.

## Critérios de homologação (→ TESTED)

- Uma sessão real de geração com pessoa em quadro usando a Parte A (régua numérica + mecânica no prompt) desde a primeira versão.
- A Parte B aplicada aos frames/clipes dessa sessão com relatório por número de defeito — tendo pego pelo menos 1 defeito real e corrigido pela rota da tabela, OU passado limpo com a revisão registrada frame a frame.
- Evidência arquivada (prompts, frames, relatório de QC) em pasta de teste da skill.

## Evidências

- Nenhuma ainda — skill criada em 2026-12-08 por ordem do Felipe; homologação pendente da primeira sessão real de geração com pessoa.
