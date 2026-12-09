# SKILL-HERMES-VID-007 — Animação 2D/3D

**Status:** DOCUMENTED (criada em 2026-12-09 por ordem do Felipe — nasce documentada; vira TESTED somente após homologação com evidência)
**Versão:** 1.0

## Ideia central

Animação é atuação desenhada no tempo: peso, intenção, ritmo e personalidade precisam ser legíveis frame a frame. Esta skill transforma os 12 princípios clássicos em decisões práticas para cenas 2D e 3D — e, quando a produção usa clipes gerados por IA, traduz os mesmos princípios em direção, seleção, correção e continuidade, sem fingir que prompt substitui pipeline de animação.

A pergunta que governa cada cena é: **o que o personagem quer neste momento, e o corpo mostra isso com clareza, peso e timing?**

## Quando usar

- Personagem, mascote, objeto ou cena que precise agir, reagir ou se mover com personalidade.
- Ciclos de andar, correr, gestos, expressões, interações e loops.
- Planejamento de cenas 2D/3D, storyboard animado, animatic, blocking e revisão frame a frame.
- Direção e QC de movimento em clipes gerados por IA que devam parecer animação deliberada, não movimento genérico.

## Escopo

- Fundamentos e aplicação dos 12 princípios.
- Escolha entre pose-to-pose e straight-ahead.
- Atuação, pantomima, expressão e leitura de silhueta.
- Ciclos de locomoção, ações repetíveis e loops.
- Pipeline 2D e 3D: layout, rigging, blocking, refinamento e render.
- Planejamento de cena, continuidade e QC em nível de frame.

## Não-escopo

- Gráficos, títulos e logotipos em movimento: usar `motion-design` (SKILL-HERMES-VID-006).
- Integrar o personagem a uma plate fotorrealista ou criar efeito complexo: usar `vfx-e-composicao` (SKILL-HERMES-VID-008).
- Reescrever a história ou substituir direção de roteiro: a skill anima a intenção aprovada e expõe quando a cena não a comunica.
- Aplicar cânone de Olympus Adventures fora de Olympus Adventures: `olympus-adventures-animation` é especialista daquele universo, não regra geral.
- Prometer rig, simulação ou render de estúdio sem verificar a ferramenta e o pipeline disponíveis.

## Entradas

- Objetivo da cena, roteiro ou beat aprovado e duração-alvo.
- Personagem: design, proporções, personalidade, limitações físicas e ficha de consistência.
- Ação: o que acontece, por quê, emoção, início e fim.
- Mundo e cena: cenário, câmera, luz pretendida, objetos de contato e continuidade com cenas vizinhas.
- Saída: 2D, 3D, clipe gerado por IA ou híbrido; formato, frame rate e destino.
- Referências de movimento e estilo aprovadas, com o que deve ser aprendido delas — sem copiar personagem ou obra protegida.

## Os 12 princípios como ferramentas

1. **Squash & Stretch:** deformação que comunica peso, velocidade e material sem perder volume nem identidade.
2. **Antecipação:** preparação legível antes da ação principal; o tamanho dela calibra força e intenção.
3. **Staging:** composição, silhueta e câmera deixam a ideia principal óbvia no primeiro olhar.
4. **Straight Ahead & Pose-to-Pose:** processos diferentes de construir a ação, escolhidos pelo tipo de cena — ver regras abaixo.
5. **Follow-Through & Overlapping Action:** partes do corpo, roupa, cabelo e acessórios continuam e chegam em tempos diferentes.
6. **Slow In & Slow Out:** espaçamento cria aceleração, peso e controle; movimento linear constante tende a parecer mecânico.
7. **Arcos:** trajetórias naturais para membros, cabeça, objetos e câmera; linhas retas só quando a rigidez é intencional.
8. **Ação Secundária:** gesto ou detalhe que enriquece a ação principal sem competir com ela.
9. **Timing:** número e espaçamento de frames definem força, emoção, idade, massa e personalidade.
10. **Exagero:** amplificação controlada da pose, expressão ou timing para clareza — nunca deformação aleatória.
11. **Desenho Sólido / Construção Sólida:** volume, perspectiva, anatomia e consistência do personagem em qualquer ângulo.
12. **Apelo:** design e atuação claros e memoráveis; apelo não é sinônimo de “fofo”, é legibilidade com carisma.

## Método

### 1. Beat e atuação antes de movimento

1. Escrever o verbo do personagem: hesitar, provocar, fugir, celebrar, carregar, esconder, decidir.
2. Definir subtexto: o que ele quer, o que o impede e o que muda ao fim da cena.
3. Escolher 2–4 poses-chave que contem a cena mesmo congeladas.
4. Marcar contatos obrigatórios: pés no chão, mão no objeto, olhar para o alvo, peso sobre uma perna.

### 2. Storyboard, thumbnails e animatic

1. Desenhar miniaturas rápidas das poses e da composição antes de detalhar.
2. Testar silhueta em preto: se a ação não se lê na silhueta, a pose não está pronta.
3. Montar animatic com duração real para validar staging, ritmo e compreensão sem custo de produção final.
4. Travar câmera e cortes antes do refinamento; animar detalhe para uma câmera que ainda vai mudar é desperdício.

### 3. Escolha do processo

- **Pose-to-pose:** padrão para atuação, diálogo, ação com contatos precisos e cenas que precisam de aprovação por etapas. Definir chaves, extremos, breakdowns e só então interpolar/refinar.
- **Straight-ahead:** útil para movimento fluido, imprevisível ou orgânico — fogo, tecido, improvisação corporal e certos efeitos desenhados. Exige revisão para não perder volume, direção e destino da ação.
- **Híbrido:** poses-chave para estrutura e straight-ahead em camadas secundárias ou trechos fluidos.

### 4. Pipeline 2D

1. Layout: composição, perspectiva, guias de cenário e posição dos personagens.
2. Keyframes: poses principais com intenção e silhueta.
3. Breakdowns: como o corpo passa de uma chave a outra; é onde a personalidade do movimento nasce.
4. Inbetweening: espaçamento conforme timing chart; mais desenhos perto das poses para desacelerar, menos no meio para acelerar.
5. Cleanup e cor sem apagar energia do rascunho.
6. Conferir volume, modelo do personagem, contatos e continuidade a cada passada.

### 5. Pipeline 3D

1. Modelagem e rig adequados às poses extremas que a cena exige; testar o rig antes de animar.
2. Layout/blocking de câmera e das poses principais em stepped mode.
3. Breakdowns e definição de contatos, peso e trajetórias.
4. Spline/refino: curvas, espaçamento, arcos, contraposto, follow-through e overlapping.
5. Polish: mãos, olhos, respiração, microações e ação secundária sem poluir a leitura.
6. Simulações e efeitos entram depois da atuação aprovada, salvo quando a física é a própria ação.
7. Render de teste em baixa para julgar movimento; beleza de render não aprova animação ruim.

### 6. Personagem e corpo humano

1. Começar por centro de massa, base de apoio e linha de ação.
2. Construir pose por grandes massas antes de dedos, roupa e detalhes.
3. Respeitar limites articulares e proporções da ficha do personagem; estilo pode dobrar a regra, erro não pode.
4. Encadear `anatomia-para-geracao-de-midia` (SKILL-HERMES-COACH-011) para proporções, contato, marcha e defeitos anatômicos em imagem/vídeo.
5. Mãos e olhar contam a intenção: olhar antecipa, mão confirma, corpo sustenta.

### 7. Ciclos e loops

1. Para andar: contato, rebaixamento, passagem e elevação; transferência de peso visível entre os apoios.
2. Para correr: incluir fase aérea quando o estilo e a velocidade pedem; sem flutuação involuntária.
3. Conferir ciclo em loop real, não só na sequência aberta: o ponto de emenda não pode pular.
4. Variar cabeça, braços e tronco para evitar robô simétrico, sem quebrar a mecânica.
5. Loop perfeito é requisito técnico; loop interessante exige microvariação ou progressão quando a duração aumenta.

### 8. Clipes gerados por IA

1. Traduzir princípios em direção observável: preparação, trajetória, contato, peso, reação e estado final.
2. Gerar trechos curtos por beat em vez de pedir uma cena inteira complexa de uma vez.
3. Encadear com `continuidade-de-video` (SKILL-HERMES-VID-004) quando um clipe continua o outro: âncora real, leitura do frame e QC de emenda.
4. Rejeitar ou corrigir deriva de proporção, membro extra, contato perdido, marcha sem peso e mudança de identidade.
5. Declarar quando a saída é movimento gerado selecionado/editado — não animação quadro a quadro produzida por pipeline tradicional.

### 9. Revisão por camadas

1. Primeiro: a cena se entende sem som e em miniatura?
2. Depois: poses, contatos e peso.
3. Depois: timing, espaçamento e arcos.
4. Depois: follow-through, ação secundária e polish.
5. Por último: render, cor e integração.

Não polir uma cena cuja atuação ainda não foi aprovada.

## Regras de decisão

- **Pose legível vence movimento constante:** personagem que nunca pousa não deixa o espectador ler intenção.
- **Contato manda:** pé ou mão que desliza sem intenção destrói peso; corrigir contato antes de adicionar detalhe.
- **Exagero com alvo:** amplificar a ideia principal; exagero igual em tudo vira ruído.
- **Timing é interpretação:** a mesma ação, com outro timing, vira outro personagem.
- **Menos poses, melhores:** para atuação clara, poucas poses fortes e breakdowns bem escolhidos vencem excesso de chaves confusas.
- **Estilo não desculpa inconsistência:** proporção, volume e regras do personagem são medidos contra a ficha aprovada.
- **Loop se julga emendado:** nunca aprovar ciclo vendo só do primeiro ao último frame sem testar a volta.

## Saídas

- Cena animada ou ciclo aprovado no formato combinado.
- Animatic, poses-chave, timing chart ou blocking quando forem entregáveis da etapa.
- Ficha de personagem/movimento atualizada com decisões reutilizáveis.
- Relatório de QC por cena: contatos, proporção, timing, emendas e desvios nomeados.
- Para IA: prompts de direção, âncoras usadas, clipes aceitos/rejeitados e motivo.

## Checklist de QC

- [ ] A intenção da cena se entende em silhueta e sem som.
- [ ] Poses-chave têm linha de ação, contraposto e centro de massa coerentes.
- [ ] Antecipação proporcional à força e à intenção da ação.
- [ ] Squash & stretch preserva volume e identidade do personagem/material.
- [ ] Contatos de pés, mãos e objetos não deslizam nem atravessam sem intenção.
- [ ] Trajetórias seguem arcos naturais; rigidez só quando é linguagem escolhida.
- [ ] Follow-through e overlapping chegam defasados, sem repetir o movimento principal em eco mecânico.
- [ ] Timing e espaçamento comunicam peso, emoção e personalidade pretendidos.
- [ ] Proporções, volume, rosto e acessórios permanecem consistentes em todos os ângulos e frames.
- [ ] Ciclo testado em loop: emenda invisível e transferência de peso presente.
- [ ] Ação secundária enriquece sem competir com a principal.
- [ ] Frames inicial e final se conectam às cenas vizinhas ou à âncora de continuidade.
- [ ] Render de teste conferido em velocidade real e em frames críticos pausados.

## Limites honestos

- Princípio bem aplicado não compensa design fraco, rig limitado, história confusa ou tempo de produção inexistente.
- Em clipes de IA, o controle é indireto: seleciona-se, ancora-se e corrige-se por regeneração/edição; não há garantia de precisão frame a frame equivalente a um pipeline 2D/3D completo.
- Rigging, simulação física, captura de movimento e render avançado dependem de ferramentas e arquivos que precisam ser verificados por projeto.
- Atuação sutil de longa duração exige mais referências, testes e revisão humana do que uma ação curta e ampla.

## Encadeamento

- `anatomia-para-geracao-de-midia` (SKILL-HERMES-COACH-011): anatomia, proporções, articulações, contato e marcha.
- `continuidade-de-video` (SKILL-HERMES-VID-004): encadeamento de clipes por âncora real e QC de emenda.
- `olympus-adventures-animation`: apenas para personagens, cânone e cenas de Olympus Adventures.
- `motion-design` (SKILL-HERMES-VID-006): gráficos e tipografia que acompanham a cena.
- `edicao-de-video-profissional` (SKILL-HERMES-VID-005): montagem, ritmo e integração da cena ao vídeo final.
- `generated_video_checks`: viabilidade e conferência de frames de vídeos gerados.
- `preview-de-entregavel` (SKILL-HERMES-AUD-002): prévia controlada e evidência antes da entrega.

## Critérios de homologação (→ TESTED)

- Produzir uma cena real para um projeto do Felipe, do beat ao arquivo final, usando este método.
- Arquivar animatic ou poses-chave, decisões de timing/contato, versão final e QC frame a frame com pelo menos um defeito detectado e corrigido — ou declaração fundamentada de passe limpo.
- Se a cena usar IA, registrar âncoras, clipes rejeitados e motivo das rejeições.
- Julgamento explícito do Felipe sobre clareza da atuação e consistência do personagem; só então promover a TESTED e registrar a evidência nesta skill e em `~/workspace/skill-intake/vereditos.json`.

## Evidências

- Nenhuma ainda. Criação é conhecimento documentado, não capacidade certificada.
