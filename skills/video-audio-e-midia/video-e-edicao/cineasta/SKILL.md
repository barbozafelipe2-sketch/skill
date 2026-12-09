# SKILL-HERMES-VID-009 — Cineasta (jogo de câmera, blocking e timing)

**Status:** DOCUMENTED (criada em 2026-12-09 por ordem do Felipe como `jogo-de-camera-blocking-e-timing`; renomeada para **Cineasta** e carregada com pesquisa técnica no mesmo dia — nasce documentada; vira TESTED somente após homologação com evidência)
**Versão:** 1.1

## Ideia central

Esta é a camada de planejamento que decide **onde a câmera está, para onde ela se move, onde cada personagem está, para onde ele se move e em que instante o plano deve terminar — antes de qualquer geração**. Em vídeo gerado, o limite do clipe não pode ser descoberto no fim da produção: ele entra no desenho da cena desde a primeira batida.

A regra que governa a skill é simples: **nenhum clipe termina porque o tempo acabou; ele termina porque a batida concluiu ou porque entregou uma âncora limpa para continuar**. Mudança de ângulo, mudança de cena e reação importante são eventos planejados, não acidentes causados pelo esgotamento do clipe.

## O método Cineasta

A skill tem duas camadas que trabalham juntas:

1. **Núcleo operacional (este arquivo):** o método de pré-produção — mapa de batidas, shot cards, blocking A→B, timing desenhado de trás para frente, economia de produção e QC contra o card. É a disciplina que impede o desperdício de gerações.
2. **Biblioteca de ofício (`references/`):** o repertório técnico pesquisado em universidades, livros canônicos e técnicas documentadas de diretores e diretores de fotografia de Hollywood — gramática de plano, lente, luz e composição (`references/gramatica.md`), técnicas nomeadas com fonte (`references/tecnicas.md`) e a bibliografia verificada que sustenta tudo (`references/fontes.md`).

O fluxo é: o **problema da cena** escolhe a técnica na biblioteca (seção "Biblioteca por problema de cena", ao final do método); a técnica entra no shot card como decisão de câmera/lente/luz; o núcleo operacional garante que ela caiba no tempo, no eixo e no orçamento. Técnica sem timing vira enfeite caro; timing sem técnica vira plano correto e sem alma.

## Quando usar

- Antes de gerar qualquer cena com movimento de câmera relevante.
- Quando personagens atravessam o espaço, interagem, entram, saem ou precisam manter direção de tela.
- Quando uma cena precisa ser dividida em vários clipes ou ângulos.
- Quando há risco de a ação ficar cortada no meio, da câmera não completar o movimento ou da continuação nascer de um frame ruim.
- Em sequências de ação, diálogo, revelação, perseguição, demonstração de produto, dança, esporte, caminhada e qualquer cena em que câmera e corpo precisam agir sincronizados.

## O que ela não faz

- Não substitui a direção visual e o cânone da `video-cinematografico` (VID-001).
- Não substitui os princípios de atuação e movimento da `animacao-2d-3d` (VID-007).
- Não substitui a anatomia, marcha, equilíbrio e limites corporais da `anatomia-para-geracao-de-midia` (COACH-011).
- Não executa a emenda entre clipes: isso é da `continuidade-de-video` (VID-004). Esta skill decide **onde a emenda deve acontecer** e que frame ela precisa receber.
- Não monta o filme final: a montagem é da `edicao-de-video-profissional` (VID-005). Esta skill entrega planos desenhados para que a montagem não precise salvar uma cena mal cronometrada.
- Não promete que um gerador obedecerá perfeitamente ao plano. O plano existe para reduzir risco, detectar desvio cedo e dar uma rota de correção nomeada.

## Encadeamento obrigatório

- **VID-001 — direção cinematográfica:** universo, luz, paleta, linguagem e cânone visual.
- **SL-005 — direção de imagem e consistência:** identidade, figurino, cenário e continuidade visual do personagem.
- **COACH-011 — anatomia aplicada:** marcha, transferência de peso, base de apoio, direção do olhar, articulações e contato com o chão.
- **VID-007 — animação:** antecipação, ação principal, follow-through, ciclos, atuação e legibilidade da pose.
- **VID-004 — continuidade:** âncora real, leitura do último frame, emendas e correções entre clipes.
- **VID-005 — edição profissional:** como os planos serão montados, ritmo final, som e versões.
- **`generated_video_checks`:** conferência dos frames e dos desvios após a geração.

## Entradas

Antes do mapa de batidas, reunir o que existir e declarar o que faltar:

- Objetivo da cena em uma frase: o que o espectador precisa entender, sentir ou descobrir.
- Roteiro, diálogo ou sequência de eventos.
- Duração desejada da cena e formato de destino: 9:16, 1:1, 16:9 ou outro.
- Personagens, figurinos, objetos de interação e cenário.
- Referências visuais, frame inicial ou âncora, quando existirem.
- Diálogo, música, ruídos ou cue sonoro que possam comandar o corte.
- Envelope real de produção disponível: duração aproximada por clipe, número de gerações do lote, necessidade de aprovação e ferramentas de geração/QC.
- Restrições de cânone, identidade, anatomia, cenário e continuidade.

Se o envelope não for conhecido, ele é declarado como **NÃO CONFIRMADO** e o plano usa uma margem conservadora. Nunca desenhar uma cena presumindo gerações infinitas.

## Princípios inegociáveis

1. **Um clipe = um ângulo.** Se a batida pede outro ângulo, ela vira outro clipe.
2. **Um movimento primário de câmera por clipe.** Um segundo movimento só entra se for microajuste subordinado e não disputar atenção com o principal.
3. **Uma ação primária de personagem por clipe.** Reações pequenas, respiração e microgestos podem acompanhar; duas ações grandes no mesmo clipe pedem divisão.
4. **O fim é desenhado antes do começo.** Primeiro define-se o frame final útil; depois constrói-se o caminho até ele.
5. **A janela final é inviolável.** O trecho final do clipe serve para concluir a câmera, concluir ou estabilizar a ação e produzir o frame de corte/âncora. Não se coloca uma nova ação importante nessa janela.
6. **Câmera e personagem obedecem à mesma partitura.** Cada movimento tem cue de início, fase de sincronização e cue de assentamento.
7. **Plano que não cabe não é comprimido à força.** Ele é dividido, simplificado ou substituído pelo fallback previsto.
8. **Toda geração nasce de um shot card aprovado.** Sem card, sem geração.

## Método

### 1. Mapa de batidas antes de gerar

Dividir a cena em batidas narrativas. Batida é uma mudança observável de ação, informação, emoção ou relação espacial — não é sinônimo de clipe. Uma batida pode caber num clipe, pedir dois ângulos ou ser resolvida por um insert.

Para cada batida, registrar:

| Campo | Pergunta que responde |
|---|---|
| ID da batida | Qual evento é este? |
| Função | Revelar, seguir, isolar, pressionar, destabilizar, respirar, transicionar ou concluir? |
| Ação primária | O que o personagem faz, em verbo único? |
| Informação nova | O que o espectador sabe ao final que não sabia no início? |
| Emoção/reação | Que mudança precisa ser lida no corpo ou no rosto? |
| Orçamento relativo | Quanto do tempo total da cena essa batida merece? |
| Ponto de corte ideal | Em que ação, olhar, oclusão, som ou conclusão ela entrega para o próximo plano? |
| Risco | O que pode falhar na geração? |

Somente depois do mapa é permitido transformar batidas em clipes. Nenhuma geração exploratória substitui esse mapa quando a cena tem câmera, personagem e corte para coordenar.

### 2. Desenhar o tempo de trás para frente

Para cada clipe, escolher primeiro um destes finais válidos:

- **Ação concluída:** o personagem termina o gesto e assenta numa pose legível.
- **Reação concluída:** o olhar/reação chega ao alvo e permanece tempo suficiente para ser lido.
- **Câmera concluída:** o movimento chega ao enquadramento final planejado e estabiliza.
- **Âncora limpa:** o frame final é estável, legível e adequado para a VID-004 iniciar o clipe seguinte.
- **Oclusão/transição desenhada:** uma passagem, objeto, corpo ou movimento cobre a lente no ponto exato do corte.

Depois, distribuir o orçamento interno do clipe em proporções. A tabela abaixo é um ponto de partida para um clipe comum, **não uma régua rígida de segundos**:

| Janela | Proporção orientativa | Função |
|---|---:|---|
| Abertura e assentamento | 5–15% | Estabelecer composição, posição, direção e primeira leitura do espaço. |
| Ação principal + movimento principal | 45–65% | Executar a única ação primária enquanto a câmera cumpre sua função. |
| Conclusão da câmera/reação | 10–20% | Completar a trajetória, revelar o alvo ou deixar a reação pousar. |
| Saída, respiro ou preparação da âncora | 10–20% | Assentar corpo, olhar e composição; produzir o frame final utilizável. |

Adaptar as proporções ao tipo de plano:

- **Plano de revelação:** dar mais peso à conclusão da câmera e ao tempo de leitura do que foi revelado.
- **Plano de ação:** proteger o pico da ação e a pose de assentamento; nunca gastar a janela final iniciando outro gesto.
- **Plano de diálogo/reação:** proteger o olhar, a escuta e a pausa; movimento de câmera deve ser menor e terminar antes da fala/reação decisiva.
- **Plano de transição:** a oclusão ou o elemento de passagem é a ação principal; nada compete com ele no fim.
- **Plano de continuação:** a janela da âncora é sagrada; o clipe pode terminar com movimento contínuo somente quando a fase do movimento estiver legível e registrada para a VID-004.

#### Regra de divisão obrigatória

Dividir a batida em dois clipes quando qualquer uma destas condições aparecer:

- A ação e a câmera não conseguem concluir com folga antes da janela final.
- O personagem precisa executar duas ações grandes em sequência.
- A cena pede mudança de ângulo para compreender a geografia ou a reação.
- Uma reação merece leitura própria e seria atropelada pela ação.
- O caminho do personagem cruza o eixo ou muda a direção de tela sem um plano neutro/de travessia.
- O frame final precisaria ser simultaneamente clímax, reação e âncora.

### 3. Jogo de câmera: vocabulário com intenção

Escolher o movimento pela função narrativa, nunca por decoração.

| Movimento | Uso preferencial | Cuidado de timing |
|---|---|---|
| **Câmera fixa** | Observar, criar tensão, deixar atuação e blocking carregarem a cena. | O personagem precisa concluir a ação dentro do quadro; prever entrada, pico e assentamento. |
| **Push-in** | Aproximar de uma descoberta, decisão, ameaça ou emoção. | Começar depois que o alvo está estabelecido; desacelerar e pousar antes da reação final. |
| **Pull-back** | Revelar contexto, solidão, consequência ou escala. | Garantir tempo para o novo espaço ser lido depois que a câmera assenta. |
| **Pan** | Seguir olhar, transferir atenção entre dois pontos ou revelar lateralmente. | Definir ponto A, ponto B e cue de parada; não terminar ainda varrendo o espaço. |
| **Tilt** | Relacionar corpo/objeto ao alto ou ao chão; revelar altura e hierarquia. | Assentar no detalhe final; evitar competir com deslocamento complexo do personagem. |
| **Tracking lateral** | Acompanhar deslocamento mantendo perfil, direção e geografia. | Sincronizar velocidade com a marcha; preservar margem à frente do movimento. |
| **Follow / lead** | Acompanhar por trás ou pela frente, mantendo progressão e destino. | Definir se a câmera antecipa ou reage; terminar em chegada, virada ou âncora de fase de passo legível. |
| **Órbita** | Mudar a relação espacial, revelar outro lado ou intensificar confronto. | Órbita muda o eixo percebido: planejar início, fim e nova geografia; nunca improvisar meia-volta sem função. |
| **Crane / drone rise** | Revelar escala, mapear o espaço ou concluir com expansão. | Reservar a maior janela de conclusão; subir enquanto o personagem executa outra ação complexa aumenta o risco. |
| **Descida** | Aproximar do mundo do personagem, pousar numa ação ou revelar detalhe no chão. | O destino final precisa estar bloqueado desde o início; terminar sobre o detalhe, não procurando por ele. |
| **Handheld controlado** | Urgência, instabilidade, presença documental ou subjetividade. | A instabilidade não pode apagar poses, olhar nem o frame final; definir intensidade e limites. |
| **Rack focus** | Transferir importância entre planos sem mover a câmera. | O objeto/personagem que recebe foco é o destino da batida; deixar tempo de leitura após a troca. |
| **Whip pan / whip move** | Transição energética ou elipse curta. | O borrão é o corte: terminar no destino ou usar o whip como oclusão desenhada, nunca como tentativa de esconder falta de plano. |
| **Zoom/dolly zoom** | Alterar relação psicológica ou espacial de forma marcante. | Usar raramente e com intenção explícita; testar no plano-herói antes de multiplicar. |

#### Trajetória, velocidade e easing

Todo movimento registra:

- **Posição e composição inicial.**
- **Posição e composição final.**
- **Trajetória:** reta, arco, subida, descida, lateral, aproximação ou combinação simples.
- **Velocidade relativa:** lenta, moderada ou rápida — sempre comparada à ação do personagem.
- **Easing:** aceleração inicial, velocidade constante, desaceleração no destino ou curva combinada justificada.
- **Cue de partida:** primeiro passo, virada de cabeça, abertura de porta, início de fala, som, olhar ou outro evento.
- **Cue de assentamento:** personagem planta o pé, pousa o objeto, completa a virada, fixa o olhar ou chega à marca final.

A câmera não deve “chegar atrasada” ao acontecimento principal nem terminar seu movimento depois que a informação já passou. Se câmera e personagem disputam o clímax, simplificar um dos dois.

### 4. Blocking de personagens

Blocking é a geografia legível do corpo no espaço e no quadro.

#### Marcas e trajetórias

Para cada personagem relevante, definir:

- **Marca inicial (A):** posição no cenário e no quadro, usando terços, profundidade e relação com objetos.
- **Marca final (B):** onde ele termina e em que pose/estado.
- **Trajetória A→B:** reta, curva, desvio, parada intermediária ou permanência deliberada.
- **Orientação corporal:** frente, perfil, três-quartos, costas e direção do deslocamento.
- **Olhar:** alvo exato, momento da mudança de olhar e duração da fixação.
- **Interação:** distância entre personagens/objetos no início, no pico e no fim.
- **Entrada/saída:** de onde entra, por qual borda/profundidade sai e se a saída é completa ou apenas funcional.
- **Personagem imóvel:** imobilidade também é blocking; registrar quem permanece como âncora espacial enquanto o outro se move.

#### Eixo, direção e olhar

- Estabelecer a geografia com um plano de referência ou descrição espacial inequívoca antes da cobertura.
- Manter a **regra dos 180°**: durante uma interação, preservar o lado do eixo até que um movimento visível, plano neutro ou nova geografia redefina a relação.
- Preservar **direção de tela** em deslocamentos consecutivos: quem sai caminhando para a direita não reaparece, sem transição planejada, caminhando para a esquerda no mesmo trajeto.
- Alinhar **eyelines**: A olha para a posição real de B no espaço e na altura correta; o olhar comanda pan, corte e reação.
- Se o eixo precisar ser cruzado, mostrar a travessia, usar plano frontal/neutro ou redesenhar a geografia. Nunca cruzar por acidente entre gerações.

#### Sincronização corpo × câmera

Construir uma partitura curta por clipe:

1. **Cue 0 — prontidão:** personagem na marca A; câmera na composição inicial.
2. **Cue 1 — início:** o primeiro sinal corporal dispara ou acompanha a partida da câmera.
3. **Cue 2 — fase principal:** marcha, gesto ou interação e câmera avançam com velocidades compatíveis.
4. **Cue 3 — pico:** maior informação, contato, revelação ou mudança de direção acontece com enquadramento já útil.
5. **Cue 4 — assentamento:** personagem planta, pousa, fixa o olhar ou conclui; a câmera desacelera e encontra a composição final.
6. **Cue 5 — respiro/âncora:** manter somente o necessário para o corte ou continuação, sem iniciar nova ação.

A marcha e o contato seguem a COACH-011: transferência de peso, fase do passo, base de apoio e sombra/contato com o chão. Um personagem não deve deslizar para a marca B enquanto a câmera finge sofisticação ao redor dele.

### 5. Timing de corte: mudar antes de estourar

O corte é projetado a partir do último frame útil, não descoberto na revisão.

#### Pontos de corte preferenciais

Cortar em um destes eventos, nesta ordem de preferência conforme a cena:

1. **No pico ou logo após o pico de uma ação legível.**
2. **Numa pose de assentamento após a conclusão do gesto.**
3. **Numa mudança de olhar que entrega a atenção ao próximo plano.**
4. **Numa oclusão natural ou desenhada:** corpo, porta, objeto, primeiro plano ou whip cobre a transição.
5. **Num cue sonoro:** batida, impacto, início de fala, respiração, passo ou silêncio marcado.
6. **Num frame-âncora estável**, quando a continuação importa mais que o impacto do corte.

Evitar cortar:

- No meio de um gesto cuja conclusão era a informação da batida.
- Enquanto a câmera ainda procura o enquadramento final.
- No instante em que uma reação começa, antes que ela possa ser lida.
- Numa fase ambígua da marcha, quando o próximo clipe depende da fase exata.
- Depois de um “tempo morto” que só existe porque o gerador continuou além da batida.

#### Ângulo novo é clipe novo

Nunca pedir a uma única geração que contenha corte interno, troca de ângulo, salto temporal ou mudança de cenário. Se a intenção é “mostrar de frente e depois de lado”, são dois shot cards, com relação de eixo, olhar, fase da ação e ponto de corte definidos entre eles.

### 6. Economia inteligente de produção

Antes de gerar, fazer uma passada de economia sobre todos os cards.

#### Pontuar valor e risco

Atribuir notas simples de 1 a 5:

- **Valor narrativo (V):** quanto a cena perde se o plano for removido ou simplificado.
- **Risco/complexidade (R):** número de personagens, interação física, distância percorrida, complexidade da câmera, mudança de luz/espaço, precisão de identidade/anatomia e importância da emenda.
- **Custo provável (C):** gerações esperadas, dependências e probabilidade de retrabalho.

Leitura prática:

- **V alto + R baixo:** produzir cedo; é valor barato.
- **V alto + R alto:** plano-herói; proteger orçamento, testar primeiro e aprovar o card com mais rigor.
- **V baixo + R baixo:** manter simples ou fundir com plano vizinho.
- **V baixo + R alto:** simplificar, substituir, cortar ou transformar em insert/reação. Nunca gastar o lote salvando um plano decorativo.

#### Ordem inteligente do lote

1. Aprovar todos os shot cards antes da primeira geração.
2. Resolver dúvidas caras com referência, diagrama de blocking, frame-chave ou descrição de composição — não com geração completa.
3. Gerar primeiro o plano-herói ou a emenda crítica que pode invalidar os demais.
4. Gerar em seguida os planos dependentes dessa âncora/geografia.
5. Deixar planos independentes e inserts para o fim do lote.
6. Respeitar o envelope real conhecido: clipes curtos, aproximadamente 10 segundos por geração quando esse for o pipeline, e no máximo 6 gerações bem-sucedidas por mensagem do usuário. Se o envelope vigente for outro, registrar o envelope real no plano e adaptar os lotes.
7. Fazer checkpoint de aprovação no ponto mais barato: card, frame-guia, primeiro plano-herói e primeira emenda — nunca depois que toda a cena foi gerada no escuro.

#### Um plano contínuo ou cobertura?

Preferir **um plano contínuo** quando:

- A geografia e a progressão espacial são a informação principal.
- A ação é simples, legível e cabe com folga.
- A continuidade emocional/corporal vale mais que a variedade de ângulos.
- A emenda seguinte se beneficia de uma trajetória contínua.

Preferir **cobertura em clipes separados** quando:

- Uma reação precisa de leitura própria.
- Há mudança de escala ou informação que um único enquadramento não entrega.
- A ação é arriscada demais para depender de uma única geração longa.
- O corte no pico da ação aumenta clareza ou energia.

A escolha precisa ter uma frase de justificativa no plano da cena. “Mais bonito” não é justificativa suficiente.

#### Fallbacks obrigatórios

Cada shot card nasce com pelo menos um fallback executável:

- Reduzir a trajetória da câmera ou torná-la fixa.
- Enquadrar mais fechado para reduzir corpo inteiro, marcha ou cenário problemático.
- Dividir a batida em ação + reação.
- Começar com o personagem já próximo da marca B, eliminando uma travessia arriscada.
- Trocar deslocamento por entrada/saída mais curta.
- Usar insert de objeto, detalhe ou reação como ponte.
- Cortar mais cedo num pico de movimento, conforme a VID-004, quando a geração real entregar uma conclusão antecipada utilizável.
- Substituir órbita/crane por pan, tilt ou push-in mais simples.

Fallback não é improviso de emergência: ele é escrito antes, para que uma falha degrade o plano com elegância em vez de paralisar a produção.

### 7. Shot card — saída padrão

Um card por clipe. Campos obrigatórios:

```markdown
## SHOT [ID] — [nome curto da batida]

- **Objetivo:** [o que o plano comunica]
- **Duração-alvo:** [duração ou proporção da cena]
- **Formato / lente:** [aspecto; distância focal de referência em mm (equivalente full-frame), T-stop pretendido, profundidade de campo e compressão desejadas — gramática em `references/gramatica.md`]
- **Técnica de referência:** [técnica da biblioteca usada neste plano, ex.: "oner invisível (Spielberg)", ou "nenhuma — plano funcional"]
- **Composição inicial:** [personagens, terços, profundidade, direção e espaço livre]
- **Composição final:** [frame exato em que o plano deve pousar]
- **Câmera:** [um movimento primário]
- **Trajetória + velocidade + easing:** [caminho, ritmo e forma de partir/assentar]
- **Cue da câmera:** [evento que inicia e evento que encerra o movimento]
- **Blocking:** [marca A→B, trajetória, orientação, quem fica imóvel]
- **Fase corporal / olhar:** [fase da marcha/gesto e alvo do olhar, conforme COACH-011/VID-007]
- **Timing interno:**
  - Abertura/assentamento: [%]
  - Ação + câmera: [%]
  - Conclusão/reação: [%]
  - Respiro/âncora: [%]
- **Ponto de corte:** [evento exato]
- **Transição:** [corte na ação, olhar, oclusão, som, match, continuidade ou outra nomeada]
- **Âncora VID-004:** [não precisa / frame final / snapshot / último frame real após geração]
- **Risco:** [V, R, C + principal modo de falha]
- **Fallback:** [degradação planejada]
- **Prompt deve preservar:** [ação única, câmera única, composição inicial/final e proibições]
- **Proibido neste clipe:** [sem corte interno, sem troca de ângulo, sem ação extra nomeada]
```

#### Tradução do card para a instrução de geração

A instrução de cada geração deve preservar, sem diluir:

1. Frame/composição inicial.
2. Personagem, marca e ação primária.
3. Fase corporal e direção do olhar.
4. Um único movimento de câmera, com trajetória e easing.
5. Composição final e estado de assentamento.
6. Duração pretendida e ponto de término.
7. Proibições relevantes: sem corte interno, sem novo ângulo, sem personagem extra, sem iniciar outra ação no fim.

Se a instrução final não permite identificar o card de origem, ela está genérica demais e volta para o planejamento.

### 8. QC contra o card

Depois da geração, comparar o clipe real com o card, não com uma impressão vaga de “ficou bom”.

#### Checklist

- A câmera executou **somente** o movimento primário planejado?
- O movimento concluiu e assentou antes do corte?
- A velocidade/easing ajudaram a ação ou competiram com ela?
- A composição inicial corresponde ao card?
- A composição final corresponde ao frame desenhado?
- O personagem partiu da marca A e chegou à marca B pela trajetória prevista?
- A fase da marcha/gesto está legível e anatomicamente crível?
- O olhar acertou o alvo e teve tempo de leitura?
- A direção de tela e o eixo de 180° foram preservados?
- A ação principal concluiu ou entregou uma âncora limpa?
- O corte caiu no evento planejado?
- Houve truncamento acidental no meio do gesto?
- A janela final foi desperdiçada com tempo morto ou uma ação nova?
- O desvio de timing pode ser nomeado em segundos/proporção e relacionado a uma causa provável?

#### Rotas de decisão

- **Aceitar:** função, timing e frame final cumprem o card, mesmo com variação estética menor.
- **Aceitar com corte anterior:** a batida conclui antes do fim; cortar no pico ou no assentamento real, descartando a sobra.
- **Aceitar como âncora alternativa:** o frame final difere, mas é limpo e superior/equivalente; registrar o desvio e atualizar os cards dependentes antes de continuar.
- **Regenerar com correção nomeada:** apontar uma causa por tentativa — câmera longa demais, ação dupla, trajetória corporal ambígua, easing inadequado ou janela final invadida.
- **Acionar fallback:** duas falhas no mesmo ponto, risco desproporcional ao valor ou custo maior que o orçamento reservado.

Não regenerar “para ver se melhora” sem dizer o que será alterado. Cada nova tentativa muda uma variável principal ou executa o fallback.

## Biblioteca por problema de cena

Antes de preencher os cards, classificar cada batida pelo seu problema dominante e consultar a técnica correspondente em `references/tecnicas.md`. A técnica escolhida entra no campo **Técnica de referência** do shot card; a gramática fina (mm, T-stop, ratio de luz, altura) sai de `references/gramatica.md`. Resumo de roteamento:

### Revelação — o espectador descobre junto ou depois do personagem
- **Oner invisível / moving master (Spielberg):** blocking e câmera reenquadram dentro do plano; a revelação acontece sem corte. → tecnicas.md §1
- **Pull-back de contexto:** a câmera recua e o espaço novo é a informação. → gramatica.md §4
- **Dolly zoom (Hitchcock):** revelação psicológica — o mundo muda de tamanho atrás do rosto. → tecnicas.md §2

### Perseguição — movimento com destino e ameaça
- **Steadicam baixa em perspectiva de um ponto (Kubrick):** seguir por trás, na altura do perseguido, corredores convergindo ao centro. → tecnicas.md §4
- **Movimento em camadas (Kurosawa):** natureza, grupo, indivíduo, câmera e corte se movendo em ritmos diferentes; teleobjetiva comprime a ameaça. → tecnicas.md §5
- **Tracking lateral com margem de avanço:** perfil legível e direção de tela preservada. → gramatica.md §4

### Diálogo — duas pessoas, uma relação que muda
- **Câmera motivada / quadro que não procura (Fincher):** a câmera só se move quando o personagem se move; sem pan corretivo. → tecnicas.md §7
- **Luz que serve à cobertura (Deakins):** uma situação de luz motivada que funciona para todos os ângulos da cena, sem religar a cada setup. → tecnicas.md §9
- **Moving master de diálogo (Spielberg):** two-shot que vira singles pelo blocking, sem cortar. → tecnicas.md §1; cobertura clássica em gramatica.md §7

### Poder e intimidade — hierarquia e proximidade
- **Ângulo baixo + simetria central (Kubrick):** poder como geometria; o espaço manda no personagem. → tecnicas.md §4; gramatica.md §3
- **Grande-angular perto (Lubezki/Malick):** lente larga a poucos centímetros do rosto — intimidade com o mundo visível ao redor. → tecnicas.md §8
- **85mm e fundo comprimido:** intimidade isolada, fundo próximo e desfocado. → gramatica.md §2
- **Arco de cor (Storaro):** a relação entre os personagens muda de cor dominante ao longo da sequência. → tecnicas.md §10

### Escala — o mundo maior que o personagem
- **Grande formato / enquadramento IMAX (Nolan–van Hoytema):** personagem pequeno em espaço real e profundo, foco profundo, escala prática antes de efeito. → tecnicas.md §11
- **Pull-back e crane de conclusão:** reservar a maior janela de leitura ao espaço revelado (método §2). → gramatica.md §4

### Suspense — o espectador sabe mais que o personagem
- **Informação assimétrica (Hitchcock):** mostrar a ameaça ao público antes; a câmera visita a ameaça (insert) e volta à conversa banal. → tecnicas.md §3
- **Quadro travado (Fincher):** a ameaça entra num quadro que não se mexe — o movimento dentro do quadro vira o evento. → tecnicas.md §7
- **Duração e geometria (Kubrick):** corredores simétricos e tempo estendido; o dread mora na espera. → tecnicas.md §4

### Transição — sair de um plano/espaço para outro sem costura feia
- **Corte no movimento (Kurosawa):** cortar no pico do gesto ou num elemento que atravessa o quadro (bandeira, corpo, objeto). → tecnicas.md §5
- **Zoom escondido no movimento (Altman–Zsigmond):** reenquadrar durante um dolly/pan para o zoom não ser percebido. → tecnicas.md §12
- **Oclusão desenhada e whip:** método §5 deste arquivo.

### Plano-sequência (one-take) — a cena inteira num fôlego
- **Copa shot (Scorsese–Ballhaus–McConkey):** travelling de status — a câmera segue o personagem por espaços que se abrem para ele. → tecnicas.md §6
- **Oner invisível (Spielberg):** cobertura disfarçada de plano único. → tecnicas.md §1
- **Take longo de luz natural (Lubezki–Iñárritu):** um ponto de vista contínuo, lentes largas, luz existente; no pipeline gerado, montar por elos VID-004 quando o clipe único não couber. → tecnicas.md §8

## Saídas

A skill entrega, antes da geração:

1. **Mapa de batidas da cena**, com função, orçamento relativo e ponto de corte.
2. **Plano de eixo e geografia**, com marcas, direções de tela e eyelines.
3. **Shot cards completos**, um por clipe/ângulo.
4. **Ordem de produção em lotes**, respeitando o envelope e os checkpoints de aprovação.
5. **Lista de riscos e fallbacks** por plano.
6. **Registro de QC pós-geração**, quando a skill acompanha a produção, com aceite, corte alternativo, regeneração nomeada ou fallback.

## Regras de ouro

- **Planejar o fim antes de gerar o começo.**
- **Ângulo novo não se pede dentro do clipe: vira clipe novo.**
- **A câmera se move por uma razão que cabe numa frase.**
- **Quem se move, quem fica parado e quem olha para onde são decisões, não sugestões vagas.**
- **A última janela do clipe não recebe ação nova.**
- **Plano caro precisa valer a história que conta.**
- **Fallback escrito antes é direção; fallback inventado depois é remendo.**
- **Desvio sem nome não vira aprendizado nem correção.**

## Limites honestos

- Geradores de vídeo podem ignorar trajetórias, trocar a fase do movimento, alterar a geografia ou não concluir a câmera exatamente como instruído. O shot card reduz ambiguidade, mas não transforma prompt em controle mecânico absoluto.
- Proporções de timing são ferramentas de planejamento, não leis físicas. Diálogo, comédia, ação, contemplação e horror usam respiros diferentes; o card deve justificar desvios.
- Um plano contínuo pode parecer elegante no papel e ser o caminho mais arriscado para identidade, anatomia ou cenário. A economia de produção manda pesar risco, não só quantidade de clipes.
- Se o material de referência não define geografia, identidade ou estado inicial, a skill declara a lacuna em vez de fingir precisão.
- A homologação exige produção real: desenhar cards bonitos sem gerar e conferir a cena não promove a skill.

## Critérios de homologação (→ TESTED)

- Planejar uma cena real com pelo menos três clipes/ângulos usando mapa de batidas e shot cards completos.
- Produzir a cena respeitando os lotes e checkpoints definidos.
- Demonstrar pelo menos um caso em que o timing planejado **preveniu** um corte no meio da ação — ou detectou um truncamento e o corrigiu por corte no pico, regeneração nomeada ou fallback previsto.
- Arquivar cards, clipes, QC frame a frame e registro dos desvios de timing.
- Confirmar no QC que a câmera concluiu o movimento principal e que cada corte caiu num evento planejado ou teve desvio nomeado e tratado.

## Fontes e lastro

Toda a biblioteca desta skill foi pesquisada na web em 2026-12-09 e está registrada em `references/fontes.md`, com URL e data de acesso, classificada item a item:

- **VERIFIED:** título/autor/edição ou conteúdo de currículo conferido em página da editora, da instituição ou do próprio autor.
- **DOCUMENTED:** técnica ou prática registrada em entrevista, revista especializada (American Cinematographer/ASC, Filmmaker Magazine) ou análise nomeada — é conhecimento documentado, não lei física.
- **HYPOTHESIS / HEURÍSTICA:** leituras psicológicas de lente/ângulo e velocidades de movimento são convenções de ofício; onde a gramática usa números de oficina, eles estão rotulados como heurística.

Nenhuma citação de diretor foi inventada: falas aparecem apenas parafraseadas a partir das fontes listadas. A estética e o cânone de cada projeto continuam morando nas suas skills próprias (Blue Blood = VID-001); a Cineasta é ofício agnóstico de projeto.

## Evidências

- Nenhuma de produção ainda. Skill criada em 2026-12-09 como DOCUMENTED e carregada com a pesquisa bibliográfica/técnica registrada em `references/fontes.md`; a primeira produção real com shot cards e QC de timing será o teste de homologação.
