# SKILL-HERMES-VID-008 — VFX e Composição

**Status:** DOCUMENTED (criada em 2026-12-09 por ordem do Felipe — nasce documentada; vira TESTED somente após homologação com evidência)
**Versão:** 1.0

## Ideia central

VFX não é “efeito bonito”: é fazer uma plate e elementos de origens diferentes parecerem fotografados juntos, no mesmo espaço, com a mesma luz, câmera, ótica e física. Esta skill planeja o plano antes de produzi-lo, separa o que é viável no pipeline atual do que exige ferramenta dedicada e, quando o plano excede o envelope, entrega uma especificação técnica de handoff — nunca um resultado falso vestido de VFX.

A pergunta que governa cada plano é: **o espectador acredita que aquilo estava lá quando a câmera gravou?**

## Quando usar

- Inserir, remover, substituir ou estender algo numa imagem/cena.
- Chroma key, limpeza, integração de elemento gerado, objeto 3D, texto físico ou ambiente digital.
- Fogo, fumaça, água, partículas, energia, clima ou destruição como elemento de cena.
- Preparar um plano para ferramenta dedicada ou fornecedor de VFX com especificação completa.
- Avaliar viabilidade e custo de um efeito antes de roteirizar ou vender a cena.

## Escopo

- Leitura e planejamento do plano, viabilidade e desenho da solução.
- Pensamento de plate: câmera, luz, perspectiva, escala, marcadores e material de referência.
- Conceitos e preparação para tracking/matchmove, chroma key, rotoscopia, cleanup e integração.
- Composição de elementos: luz, sombra, perspectiva, cor, grão, desfoque e motion blur compatíveis.
- Elementos e passes de render, organização de versões e QC do plano final.
- Especificação/handoff quando a execução exige software ou especialista fora do pipeline atual.

## Não-escopo

- Prometer fotorrealismo, simulação física complexa ou matchmove preciso sem ferramenta e teste verificados.
- Substituir direção de fotografia: VFX precisa de plate e luz pensadas, não corrige qualquer captação.
- Animar personagem por performance: usar `animacao-2d-3d` (SKILL-HERMES-VID-007); VFX integra e finaliza o plano.
- Color grading geral do filme: usar `color-grading`; aqui a cor serve à integração do elemento ao plano.
- Usar imagem, modelo, textura ou HDRI sem direito de uso confirmado.

## Envelope honesto de ferramentas

Verificação deste ambiente em 2026-12-09:

- Localizados no PATH: **FFmpeg 8.1.2**, **FFprobe**, **Python 3.12.3**, **Node.js 24.22.1**, `npm` e `npx`.
- Disponíveis como capacidades do fluxo do Hermes: geração/edição de imagem e vídeo por IA, pipelines por código (HTML/CSS/JS, Canvas/SVG, Python e Three.js quando o projeto os usa) e automação de inspeção, extração de frames, composição básica e conversão via FFmpeg.
- **Não localizados no PATH nesta verificação:** Blender, After Effects e Nuke. Isso não prova ausência absoluta na máquina; prova que não podem ser prometidos como rota disponível sem nova verificação e teste.

### O pipeline atual tende a entregar

- Composições 2D simples e controladas: inserções, telas, cartazes, elementos gráficos com perspectiva e máscaras simples.
- Cleanup limitado em áreas estáveis e pouco complexas.
- Extensões/alterações geradas por IA com seleção rigorosa de frames e integração editorial.
- Elementos estilizados, partículas simples por código/geração e composição de camadas com luz, sombra, grão e blur aproximados.
- Cenas 3D web/Three.js e renders por código quando o objetivo é estilizado, diagramático ou moderado — não fotorrealismo de cinema por padrão.

### Exige ferramenta dedicada, teste específico ou handoff

- Matchmove preciso em câmera livre com ótica complexa.
- Chroma key difícil: cabelo fino, transparência, reflexo, motion blur intenso ou spill severo.
- Rotoscopia longa e detalhada, cleanup em plate movimentada com textura complexa.
- Simulações físicas críveis de água, fogo volumétrico, fumaça densa, tecido, multidão ou destruição.
- CGI fotorrealista integrado com passes, HDRI, materiais medidos e iluminação complexa.
- Remoção de objeto principal em movimento com fundo revelado complexo.

Quando um plano cai nesta segunda lista, a saída correta é **spec de VFX + estimativa de requisitos + handoff**, não uma tentativa maquiada.

## Entradas

- Roteiro/brief do plano: o que acontece, duração, função narrativa e critério de “acreditar”.
- Plate ou descrição da captação/geração: resolução, frame rate, movimento de câmera e formato.
- Elemento desejado: objeto, ambiente, fenômeno, remoção ou substituição.
- Referências visuais e físicas: luz, escala, material, clima e comportamento real do fenômeno.
- Dados de câmera/cena quando existirem: lente, distância, altura, movimento, medidas e marcadores.
- Restrições: prazo, ferramenta permitida, orçamento de tentativas, destino e necessidade de fonte editável.

Sem plate nem desenho do plano, a primeira saída é um plano de captação/geração — não a composição final.

## Método

### 1. Ler o plano e classificar a dificuldade

1. Descrever em uma frase o evento visual e o ponto de vista.
2. Listar interações: contato, sombra, reflexo, oclusão, fumaça sobre objetos, água sobre superfícies, luz emitida.
3. Classificar cada interação como simples, moderada ou crítica.
4. Identificar o frame mais difícil — é ele que define a viabilidade, não o frame mais bonito.

### 2. Viabilidade antes de produzir

1. Mapear a rota: captação prática, geração IA, 2D, 3D, stock licenciado, ferramenta dedicada ou híbrida.
2. Fazer um teste pequeno no frame mais difícil antes de produzir o plano inteiro.
3. Se o teste não sustenta luz, perspectiva, borda ou movimento, mudar a solução: simplificar câmera, trocar ângulo, esconder a emenda, dividir o plano ou emitir handoff.
4. Registrar o que foi prometido: efeito final, aproximação estilizada ou apenas conceito/spec.

### 3. Plate thinking

1. Câmera parada ou movimento simples facilita integração; movimento complexo exige tracking e dados.
2. Incluir referência de escala, cinza/cor ou objeto conhecido quando a produção é controlada.
3. Fotografar/gerar o fundo limpo quando remoção ou extensão será necessária.
4. Evitar zoom, foco ou exposição mudando sem necessidade durante o trecho do efeito.
5. Pensar nas bordas: onde o elemento entra, sai, é ocluído e toca o mundo.

### 4. Tracking e matchmove — conceitos de preparação

1. Tracking 2D acompanha um ponto/padrão para colar elemento em superfície relativamente estável.
2. Matchmove reconstrói a câmera 3D para que elementos virtuais compartilhem perspectiva e movimento.
3. Um track utilizável precisa de textura, contraste e pontos distribuídos; superfície lisa, borrão e oclusão constante degradam o resultado.
4. Antes de aceitar o track, testar nos frames extremos e nos momentos de maior velocidade; deriva pequena no início vira erro óbvio no fim.
5. Sem ferramenta verificada de matchmove, não prometer inserção 3D precisa em câmera livre: simplificar o plano ou especificar handoff.

### 5. Chroma key

1. Separação começa na plate: fundo uniforme, distância do sujeito, luz separada e spill controlado valem mais que “força” no keyer.
2. Avaliar bordas difíceis antes: cabelo, véu, vidro, reflexo, fumaça e motion blur.
3. Separar matte principal, detalhe de borda e tratamento de spill; preservar transparência real em vez de recortar tudo como sólido.
4. Testar sobre o fundo final, não sobre fundo neutro: é lá que halo, cor e contraste aparecem.
5. Se a plate não sustenta o key, a correção é recapturar/gerar melhor ou mudar o desenho — não aumentar parâmetros até destruir a borda.

### 6. Rotoscopia e cleanup

1. Dividir formas por movimento e articulação; uma máscara única para um corpo inteiro tende a vibrar.
2. Trabalhar pelos frames-chave e corrigir deriva antes de interpolar longos trechos.
3. Cleanup começa por clonar/gerar áreas coerentes com textura, perspectiva e luz do fundo revelado.
4. Movimento de câmera, parallax e mudança de luz elevam a dificuldade: declarar quando o cleanup é parcial ou perceptível.
5. Conferir em movimento e em pausa: borda que “respira” denuncia a composição.

### 7. Integração de CGI e elementos

Conferir e casar, nesta ordem:

1. **Geometria:** escala, horizonte, perspectiva, ponto de contato e oclusões.
2. **Câmera:** movimento, vibração, rolling/parallax aparente e profundidade de campo.
3. **Luz:** direção, dureza, cor, intensidade, sombras próprias e projetadas, reflexos e luz de contorno.
4. **Material:** textura, roughness/brilho, transparência e resposta à luz coerentes com a cena.
5. **Ótica:** foco, aberração, vinheta, grão/ruído e motion blur compatíveis com a plate.
6. **Atmosfera:** névoa, poeira, fumaça e distância aérea quando a profundidade pede.
7. **Cor:** pretos, brancos e saturação do elemento assentados no mesmo espaço da plate antes do look final.

Um elemento nítido demais, limpo demais ou sem sombra de contato “flutua”, mesmo quando o modelo é bom.

### 8. Partículas, fogo, fumaça e água

1. Tratar fenômeno como comportamento, não textura: origem, direção, velocidade, dissipação, luz própria e interação com vento/objetos.
2. Separar elemento principal, partículas secundárias, brilho/luz na cena, fumaça residual e sombras/reflexos quando aplicável.
3. Em geração por IA ou stock, selecionar pelo comportamento físico e pela luz — não só pela aparência num frame.
4. Escala é crítica: partícula grande demais ou fumaça rápida demais revela miniatura/efeito.
5. Simulação volumétrica crível e interativa é classe dedicada; sem ferramenta verificada, usar elemento prático/licenciado, geração aprovada em teste ou handoff.

### 9. Passes e organização

Quando houver render 3D ou composição por camadas, preservar quando aplicável:

- Beauty/cor principal.
- Alpha/mattes e IDs de objeto/material.
- Sombras e oclusões separadas.
- Reflexos, especular e luzes principais quando o render permitir.
- Profundidade/Z para desfoque e atmosfera.
- Elementos de fumaça/fogo/partículas em camadas próprias.
- Versão sem look final para permitir integração antes de `color-grading`.

Nomear plano, versão, elemento e data; “comp_final2” não é sistema.

### 10. Composição final e QC do plano

1. Montar do fundo para a frente: plate, extensões, sombras, elementos, atmosfera, luz interativa, grão e look local.
2. Revisar bordas em zoom e o plano inteiro em velocidade real.
3. Revisar em telas claras/escuras e pausar nos frames de contato, maior movimento e transição.
4. Comparar antes/depois para garantir que o efeito não destruiu performance, leitura ou continuidade.
5. Só declarar plano final quando a versão, os passes e as limitações estiverem registrados.

## Regras de decisão

- **O frame mais difícil decide:** viabilidade se prova nele, não no frame hero.
- **Esconder é técnica legítima:** corte, sombra, fumaça, foco, enquadramento ou mudança de ângulo podem salvar um efeito sem fingir capacidade maior.
- **Contato vende realidade:** sombra, oclusão e interação luminosa têm prioridade sobre detalhe decorativo.
- **Menos efeito, mais crença:** um elemento simples integrado vence um espetáculo flutuando na plate.
- **Teste antes de escala:** nenhum plano longo entra em produção sem um trecho curto aprovado.
- **Fora do envelope = handoff:** especificar necessidade, arquivos, dados de câmera, referências, critério de aceite e ferramenta sugerida; não entregar aproximação chamando-a de final.
- **Nenhum passe, nenhuma promessa editável:** se o cliente pode pedir ajuste, preservar camadas/passes ou declarar que a saída é achatada.

## Saídas

- Plano de VFX finalizado quando estiver dentro do envelope e passar no QC.
- Ou: teste de viabilidade com veredito e rota recomendada.
- Ou: especificação de handoff com descrição do plano, dificuldade, dados necessários, referências, passes esperados, ferramenta/classe de especialista e critérios de aceite.
- Registro de versões, elementos usados, licenças/fontes e limitações restantes.
- Frames de QC: contato, maior movimento, borda crítica e frame final.

## Checklist de QC

- [ ] Perspectiva, horizonte, escala e ponto de contato corretos.
- [ ] Track sem deriva perceptível nos frames extremos e de maior velocidade.
- [ ] Bordas sem halo, recorte duro indevido, vibração ou perda de detalhe fino.
- [ ] Spill de chroma tratado sem descolorir pele, roupa ou objetos.
- [ ] Direção, dureza e cor da luz do elemento combinam com a plate.
- [ ] Sombras próprias/projetadas e reflexos presentes onde a física os exige.
- [ ] Motion blur, foco, profundidade de campo e grão compatíveis com a plate.
- [ ] Pretos, brancos, saturação e atmosfera assentam o elemento na mesma cena.
- [ ] Fogo/fumaça/água/partículas têm escala, velocidade e dissipação críveis para a proposta.
- [ ] Cleanup não deixa textura repetida, borrão fantasma ou fundo “respirando”.
- [ ] O plano funciona em velocidade real e nos frames críticos pausados.
- [ ] Versão entregue corresponde à ficha; limitações e camadas/passes estão declarados.

## Limites honestos

- A maior parte dos planos de VFX falha por plate, luz ou interação mal planejadas — não por falta de “mais efeito”.
- Geração por IA pode produzir um frame convincente e ainda falhar em consistência temporal, contato ou física; cada plano precisa de QC em movimento.
- Sem ferramenta dedicada verificada, esta skill planeja, testa rotas alternativas e especifica; ela não executa matchmove, roto longa, key extremo ou simulação volumétrica em padrão de estúdio.
- Fotorrealismo é um veredito do teste no frame difícil, nunca uma promessa feita a partir do roteiro.

## Encadeamento

- `threejs-r186` (SKILL-HERMES-3D-005): cenas e elementos 3D em Three.js dentro do envelope web/código.
- Skills 3D instaladas (`3d-high-poly-models`, `3d-high-resolution-textures`, `3d-sky-background`, `3d-virtual-tour`): modelo, material, céu/luz e ambiente quando o plano usa esses ativos.
- `color-grading` (SKILL-SL-013): integração tonal fina e look depois da composição.
- `preview-de-entregavel` (SKILL-HERMES-AUD-002): prévia controlada e evidência visual do plano.
- `animacao-2d-3d` (SKILL-HERMES-VID-007): movimento e atuação dos elementos animados.
- `edicao-de-video-profissional` (SKILL-HERMES-VID-005): função editorial, duração e integração do plano à sequência.
- `anatomia-para-geracao-de-midia` (SKILL-HERMES-COACH-011): corpo, contato e movimento quando o efeito envolve pessoas.

## Critérios de homologação (→ TESTED)

- Executar um plano real de um projeto do Felipe, do planejamento ao arquivo final, dentro do envelope declarado.
- Arquivar plate/elemento de origem, teste do frame mais difícil, versões, frames de QC e o plano final em movimento.
- Registrar pelo menos uma decisão de integração fundamentada no QC — correção aplicada, simplificação escolhida ou limitação declarada.
- Se o primeiro uso real cair fora do envelope, a homologação só conta se a skill produzir spec/handoff completa e o Felipe aprovar essa rota; nunca contar uma aproximação como plano final.
- Julgamento explícito do Felipe sobre a credibilidade do plano; só então promover a TESTED e registrar a evidência nesta skill e em `~/workspace/skill-intake/vereditos.json`.

## Evidências

- Nenhuma ainda. Criação é conhecimento documentado, não capacidade certificada.
