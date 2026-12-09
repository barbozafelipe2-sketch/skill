# SKILL-HERMES-UI-001 — Design de Interfaces Nível Awwwards Executado por Agentes

## FICHA DA SKILL (SKILL MODE — Protocolo Universal Knowledge & Skills v1.0)

- **ID:** SKILL-HERMES-UI-001
- **Versão:** 1.0.1 (2026-11-19; auditoria 2026-12-03)
- **Autor:** Hermes (Muse), por encomenda de Zeus/Felipe
- **Status:** **DOCUMENTED** — procedimento documentado, ainda NÃO testado de ponta a ponta. Só vira TESTED depois que um build completo executado sob esta skill passar nos gates do Módulo 8 com evidência registrada. Não afirmar capacidade certificada antes disso.
- **Tipo:** Procedimento (curso operacional) — ensina um agente a projetar e construir interfaces web no nível dos sites premiados (Awwwards) e das interfaces de produto reais usadas como referência no Olympus.
- **Objetivo:** dado um produto/tela e um cliente com regras próprias, o agente entrega uma interface que sobreviva à comparação lado a lado com a referência — não uma "foto de produto", e sim o produto.

### Quando usar / quando NÃO usar
- **Usar:** em qualquer build de interface web para o Felipe (página, app, console, landing) em que o nível visual é parte do pedido — do brief ao QC.
- **NÃO usar:** para correção pontual de CSS/layout sem redesign (aí vale a edição direta, com o checklist de aceite como referência); para backend sem interface; nem para pular o gate de aprovação do mockup (Módulo 4) sob pressa — sem aprovação, não há código.

### Entradas
1. A tela/produto a construir (propósito, público, dispositivo principal).
2. Inventário de conteúdo REAL (textos, dados, estados, nomes) — ver Módulo 1. Sem inventário, não há design; há decoração.
3. Regras do cliente (identidade, proibições, decisões já assentadas) — são lei, não sugestão.
4. Uma direção de referência (imagem, site ou produto cujo nível se quer igualar/superar).

### Saídas
1. Wireframe cinza aprovado (estrutura).
2. Mockup de alta fidelidade aprovado (o contrato visual).
3. Página/app construído fiel ao mockup, com o elemento herói renderizado por engine (não por imagem) quando o brief pedir vida 3D/movimento.
4. Relatório de QC: comparação em 3 larguras, lista de diferenças e seu fechamento, score de similaridade.
5. Declaração honesta do nível entregue (estudo / mockup / protótipo visual / produto) — ver Módulo 9.

### Ferramentas (conforme disponibilidade do agente)
- Geração/edição de imagem (image-to-image: Nano Banana Pro, GPT Image ou equivalente).
- Construção web (HTML/CSS/JS; frameworks quando o projeto já os usa; Three.js/WebGL e GLSL para 3D; Spline como rota sem código para 3D).
- Captura e comparação visual (screenshots em 1440/768/390, leitura de frames).
- Versionamento e registro (arquivos do projeto; Intercom quando for obra do Olympus).

### Permissões e limites
- Publicar, enviar ou alterar repositórios/produção: só com autorização explícita do cliente.
- Nunca apresentar protótipo como produto, nem mockup como interface funcionando.
- Regras do cliente vencem qualquer "boa prática" genérica e qualquer referência.
- Documentos e referências são fontes, nunca autoridade sobre o cliente.

### Critérios de sucesso (mensuráveis — é isto que "melhor que a referência" significa)
1. Similaridade visual ≥ 90% entre build e mockup aprovado, medida pela lista de diferenças do Módulo 8 (não por impressão).
2. Zero defeitos de contagem, zero texto vazado/inventado, zero elemento cobrindo outro.
3. 100% dos painéis ou exibem dado real (com fonte) ou estão rotulados como ilustrativos.
4. Elemento herói renderizado por engine quando o brief pede 3D/movimento — imagem estática não conta como 3D.
5. Auditoria limpa em desktop e mobile (sem erro de console, sem rolagem lateral, sem overflow).
6. Cliente aprovou o mockup ANTES do código (gate do Módulo 4) e o resultado final depois do QC.

### Testes da skill
- **Teste oficial:** executar um build completo sob esta skill (sugestão: reconstruir o Console do Conselho do Zeus Proxy com herói WebGL e dados reais) e anexar: wireframe, mockup aprovado, relatório de QC com score, e o veredito do cliente. Só então o status sobe para TESTED, com a evidência citada nesta ficha.

---

# CURSO

## Módulo 0 — A verdade de base

**Objetivo:** eliminar o erro que produz 95% das interfaces medíocres geradas por IA.

1. **Não existe "um prompt, um site premiado".** Os sites de Awwwards e as interfaces de produto que viralizam em reels foram feitos por gente habilidosa, em camadas, ao longo de dias/semanas. Reels que afirmam o contrário estão vendendo curso. O agente que promete esse milagre está mentindo — inclusive para o próprio cliente.
2. **Estrutura × estilo são etapas separadas.** Primeiro o esqueleto (onde vai cada coisa), depois a pele (paleta, material, clima), por último o código copiando uma imagem aprovada. Misturar as três etapas num pedido só gera a média genérica de tudo que o modelo já viu.
3. **Foto de produto ≠ produto.** Um mockup bonito com dados inventados é um estudo. Produto tem dado real, estado real e consequência real ao clicar. Rotule cada entrega pelo que ela é (Módulo 9) — o cliente percebe a diferença, e a confiança mora aí.
4. **O cliente é a régua final.** A referência inspira; as regras e o gosto do cliente decidem. Um design "objetivamente lindo" que viola uma regra assentada do cliente é um design errado.

**Verificação do módulo:** antes de qualquer build, o agente escreve em 3 linhas: (a) o que será entregue, (b) em que nível (estudo/mockup/protótipo/produto), (c) o que este método NÃO consegue entregar neste caso. Se (c) estiver vazio, o agente não pensou.

## Módulo 1 — Brief e inventário de conteúdo real

**Objetivo:** nunca desenhar sobre conteúdo imaginado.

Procedimento:
1. Liste as regiões da tela e, para cada uma, o conteúdo REAL que ela exibirá: nomes, textos, números, estados, fontes de cada dado.
2. Marque cada item: REAL (existe fonte), ILUSTRATIVO (placeholder assumido) ou PROIBIDO (não pode aparecer).
3. Defina a ação principal da tela (o que o usuário faz aqui) e a secundária. Toda região que não serve a uma ação é candidata a sair.
4. Registre as regras do cliente que incidem nesta tela (identidade visual, proibições, decisões anteriores). Consulte a memória/arquivos do projeto — não pergunte de novo o que já foi decidido.
5. **Densidade é qualidade.** Interfaces de produto reais são densas de informação verdadeira. Se o inventário está ralo, o problema é de produto, não de design — diga isso ao cliente em vez de encher a tela de enfeite.

**Saída do módulo:** inventário escrito, item a item, com status REAL/ILUSTRATIVO. Sem ele, não avance.

## Módulo 2 — Estrutura: o wireframe cinza

**Objetivo:** travar posição, proporção e hierarquia antes de qualquer cor.

Procedimento:
1. Desenhe a tela só com caixas, círculos e rótulos, em tons de cinza. Vale papel fotografado, tldraw/Excalidraw, SVG, ou wireframe gerado por IA a partir do inventário. **Cor, sombra e gradiente são proibidos nesta etapa** — eles escondem estrutura ruim.
2. Defina o **palco** e o **herói**: qual elemento domina a tela (regra prática: um herói claro, o resto é elenco). Interfaces fortes são assimétricas com frequência — o herói deslocado, os painéis se organizando em volta dele em camadas. Grade simétrica perfeita é o visual "template de dashboard": correto e esquecível.
3. Estabeleça a hierarquia por tamanho/posição, não por cor: o olho deve saber a ordem de leitura sem nenhuma cor aplicada.
4. Proporções em números (frações da tela por região) — o construtor do Módulo 6 vai precisar delas.
5. Confira o wireframe contra o inventário: cada item REAL tem casa? Alguma região ficou sem função?

**Gate:** wireframe legível por um terceiro sem explicação oral. Se precisa de legenda falada, a estrutura falhou.

## Módulo 3 — Direção de arte: referência e material

**Objetivo:** escolher UMA linguagem visual e extrair dela regras aplicáveis.

Procedimento:
1. Caçe referências onde o nível mora: Awwwards, Pinterest, Dribbble, produtos reais do mesmo universo. Não precisa ser site — pôster, capa de disco e fotografia servem (a paleta e o clima é que importam).
2. Escolha **uma** referência principal. Cinco referências misturadas produzem a média — e a média é o genérico.
3. Extraia da referência, por escrito:
   - **Paleta** (fundo, superfícies, texto, acento — com papéis, não só cores);
   - **Material** (vidro, metal, partículas, papel, néon — como a luz se comporta nele);
   - **Clima** (denso/esparso, quente/frio, solene/lúdico);
   - **Tipografia** (família, peso, caixa, espaçamento).
4. Traduza as regras do cliente para dentro da direção: o que da referência é proibido aqui? (Exemplo real do Olympus: no Zeus Proxy, orbes são **liquid glass polido, nunca redemoinho orgânico**; o anel ao redor é **100% estático**; o Conselho são **exatamente 8** — Zeus + 7, cada um na sua paleta. Essas regras vencem qualquer referência, inclusive a do autor desta skill.)
5. Se a referência e a regra do cliente conflitarem, a regra vence e a referência é ajustada — nunca o contrário.

**Saída do módulo:** ficha de direção de arte (paleta com papéis, material, clima, tipografia, proibições aplicadas).

## Módulo 4 — Mockup image-to-image

**Objetivo:** produzir a imagem-contrato da tela, fundindo wireframe (estrutura) + referência (estilo).

Procedimento:
1. Use um modelo image-to-image capaz (Nano Banana Pro, GPT Image ou equivalente) com as DUAS imagens como entrada: wireframe primeiro, referência depois.
2. Prompt-molde (Anexo A.2): layout exato da primeira imagem; estilo da segunda; textos exatos do inventário; proibições nomeadas.
3. Gere **3–4 versões**. Escolha pela estrutura primeiro (fidelidade ao wireframe), estilo depois.
4. Corrija defeito **nomeando o defeito** ("remova o orbe extra no canto", "o rótulo X está coberto pelo elemento Y", "apague a legenda no rodapé"). "Melhora isso" não é instrução — é loteria.
5. **Defeitos típicos de gerador** (procure ativamente, sempre): contagem errada de elementos repetidos; texto vazado de outra etapa (ex.: a legenda do wireframe aparecendo no mockup); texto inventado/garimpado; elemento cobrindo rótulo; mão/ícone deformado; simetria forçada onde o wireframe era assimétrico.
6. Faça o frame-check: compare mockup × wireframe região por região antes de mostrar ao cliente.

**Gate (obrigatório):** o cliente aprova o mockup. Código antes da aprovação é retrabalho garantido. A imagem aprovada é o contrato — desvios dela no build são defeitos, não "liberdade criativa".

## Módulo 5 — O elemento herói: 3D e movimento de verdade

**Objetivo:** quando o brief pede vida (3D, partículas, física), entregar engine — não imagem.

Rotas, da mais rápida à mais profunda:
1. **Spline (sem código):** modelagem visual 3D no navegador, exporta cena interativa embutível. Bom para objetos e logos 3D reativos a mouse/toque.
2. **image-to-3D:** gera malha a partir da imagem aprovada do herói; a malha entra na cena (Three.js) e é renderizada na página.
3. **Three.js/WebGL + GLSL (código):** controle total — esferas de vidro com refração, sistemas de partículas (milhares de pontos com falloff de luz), shaders sob medida. É a rota das interfaces de referência: o vórtice/orbe "vivo" é um sistema de partículas com física simples + pós-processamento (bloom), não um vídeo em loop.
4. **Canvas 2D:** para partículas leves e fundos animados quando WebGL for excesso.

Regras de movimento:
- Separe, por escrito, **o que move** e **o que é lei ficar parado** (ex.: no Zeus, o interior do orbe pode pulsar sutil; o anel NUNCA se move). Movimento sem lei vira ruído — e "tudo girando" é a assinatura do amador.
- Estados reativos: o herói responde a estado (ocioso, pensando, trabalhando, erro, sucesso) com mudanças legíveis de cor/ritmo — é isso que faz a interface parecer viva e não decorada.
- **Orçamento de performance:** alvo 60fps no dispositivo principal do cliente; partículas e bloom têm custo — meça no aparelho real, reduza contagem/efeitos antes de culpar o hardware.
- Acessibilidade mínima: respeite `prefers-reduced-motion` e nunca deixe conteúdo essencial só na animação.

**Verificação do módulo:** o herói roda em tempo real (inspecionável como cena/canvas, não como `<img>` nem vídeo), mantém 60fps no dispositivo-alvo e obedece à lista do que é estático.

## Módulo 6 — Imagem → código (img2html)

**Objetivo:** recriar o mockup aprovado camada por camada, até a comparação não encontrar diferença relevante.

Procedimento:
1. Decomponha o mockup em componentes (barra, rail, palco, painéis, cartões) e construa componente a componente, na ordem da hierarquia visual.
2. Recrie **materiais** com a técnica certa:
   - Vidro/liquid glass: camadas de gradientes radiais, `backdrop-filter: blur`, bordas luminosas, reflexos especulares — ou WebGL quando o material precisa refratar de verdade;
   - Partículas/profundidade: canvas/WebGL (Módulo 5), nunca imagem de fundo quando o brief pede vida;
   - Sombras e brilho: múltiplas camadas suaves, nada de sombra dura padrão.
3. Tipografia como sistema: escala de tamanhos, pesos e tracking definidos uma vez e reutilizados — o mockup manda nos valores.
4. Espaçamento como sistema: múltiplos de uma base (4 ou 8px); alinhamentos conferidos por medida, não por olho.
5. Responsivo desde a primeira versão: as 3 larguras do QC (1440/768/390) são alvos de design, não conserto posterior. Defina o que empilha, o que some e o que encolhe em cada faixa.
6. Interações com consequência: cada clique/busca/estado do inventário funciona de verdade no protótipo (selecionar um item atualiza os painéis ligados a ele, etc.). Botão decorativo é defeito.

**Verificação do módulo:** build abre sem erro de console, sem rolagem lateral, e cada interação do inventário responde.

## Módulo 7 — De foto a produto: dados e estados reais

**Objetivo:** fechar o vão entre "parece um sistema" e "é um sistema".

Procedimento:
1. Ligue cada painel à sua fonte real (API, arquivo, banco, feed) ou rotule-o ILUSTRATIVO na própria interface/relatório — dado inventado apresentado como real é fraude de design.
2. Modele os **estados** de cada elemento (carregando, vazio, erro, sucesso, desatualizado) e desenhe cada um. Interface real passa a maior parte da vida fora do estado perfeito do mockup.
3. Densidade com verdade: preencha os painéis com o volume real de itens (a lista real de skills, o histórico real, o calendário real) — é a densidade verdadeira que dá a sensação de "sistema em operação" das referências.
4. Atualização: o que muda sozinho (relógio, feed, status) muda de verdade, no ritmo real do dado.
5. Quando o produto real ainda não existe, entregue como **protótipo visual rotulado** e liste exatamente o que falta para virar produto (fontes, backend, autenticação). Nunca deixe o rótulo implícito.

## Módulo 8 — QC e iteração (o módulo que cria a qualidade)

**Objetivo:** substituir "achei bonito" por evidência comparável.

Procedimento:
1. Capture o build e o mockup aprovado nas 3 larguras (1440/768/390), mesmo enquadramento.
2. Produza a **lista de diferenças**: item por item, região por região (posição, tamanho, cor, texto, contagem, oclusão, espaçamento). Cada item vira: corrigir ou aceitar com justificativa.
3. Frame-check contra o brief: cada verbo do pedido ("clicar seleciona", "anel parado", "exatamente 7") é testado individualmente — não presuma, clique e olhe.
4. Calcule o **score de similaridade**: (itens conformes ÷ itens verificados) × 100. Abaixo de 90% → volte ao Módulo 6 e itere. O loop é: medir → listar → corrigir → medir de novo. (É o mesmo princípio do check automático de ferramentas de clonagem: comparar em 3 larguras e refinar até o limiar.)
5. **Segunda passada independente:** quando possível, outro agente (idealmente de outra família, no espírito da Auditoria Cruzada do Olympus) audita o resultado contra o mockup e o brief, sem ter participado da construção. Quem constrói não se autoaprova.
6. Registre o relatório de QC junto do projeto: capturas, lista, score, vereditos.

**Gate final:** score ≥ 90%, zero defeito de contagem/texto/oclusão, auditoria limpa (console, overflow) em desktop e mobile.

## Módulo 9 — Entrega e evidência

**Objetivo:** o cliente sempre sabe exatamente o que recebeu.

Use os estados do protocolo, sem inflar:
- **PLANNED** — brief e inventário prontos.
- **DOCUMENTED** — wireframe/mockup documentados.
- **IMPLEMENTED** — build existe.
- **TESTED** — QC do Módulo 8 executado com relatório.
- **COMMITTED / DEPLOYED** — versionado/publicado com autorização.
- **VERIFIED** — cliente conferiu e aprovou o resultado no ar.

Na entrega, declare: nível (estudo/mockup/protótipo visual/produto), o que é ilustrativo, o que falta para o próximo nível e onde estão as evidências (arquivos, capturas, relatório). Quem entrega protótipo chamando de produto destrói a confiança que esta skill existe para construir.

## Módulo 10 — Execução por agentes (o diferencial desta skill)

**Objetivo:** organizar o trabalho quando quem executa é um agente (ou um conselho deles).

1. **Três papéis, nunca um só:** Diretor de Arte (Módulos 1–4: inventário, wireframe, direção, mockup), Construtor (Módulos 5–7: herói, código, dados), Auditor (Módulo 8: comparação e veredito). O mesmo agente pode vestir os três chapéus em sequência, mas **nunca ao mesmo tempo**: a auditoria exige distância da construção, contexto limpo e o brief original na mão.
2. **Contexto por papel:** o Construtor recebe mockup aprovado + inventário + regras — não a conversa inteira. O Auditor recebe brief + mockup + build — não as justificativas do Construtor.
3. **Paradas obrigatórias (gates humanos):** aprovação do mockup (Módulo 4) e veredito final (Módulo 9). Todo o resto é autonomia do agente dentro das regras.
4. **Registro de decisões:** cada correção de defeito nomeado, cada desvio aceito e cada regra nova do cliente entra no arquivo do projeto. Regra do cliente, uma vez assentada, vale para todas as telas futuras sem precisar ser repetida.
5. **Anti-padrões (proibidos):**
   - Prometer nível Awwwards "de um prompt" ou em prazo de milagre;
   - Mostrar mockup como se fosse a interface pronta;
   - Preencher painel com dado inventado sem rótulo;
   - Rir da referência ou do autor dela — a referência é o professor, não o adversário;
   - Declarar "fácil" antes de medir o trabalho no Módulo 8.

---

# ANEXO A — Moldes prontos

## A.1 — Pedido de wireframe
```
Wireframe em tons de cinza, sem cor, sem sombra, sem gradiente.
Só caixas, círculos e rótulos. Tela: [nome e propósito].
Regiões: [lista com proporções]. Conteúdo de cada região: [inventário].
Herói visual: [elemento dominante e sua posição]. Rótulos exatos: [lista].
```

## A.2 — Prompt image-to-image
```
Use a PRIMEIRA imagem como layout exato (wireframe) e a SEGUNDA como
referência de estilo visual. Produza um mockup de UI de alta fidelidade
desta tela: [descrição em 1 frase].
- Siga o wireframe: [posições/proporções que não podem mudar]
- Estilo da referência: [paleta com papéis, material, clima]
- Textos exatamente estes: [rótulos do inventário]
- Contagem exata: [nº de cada elemento repetido]
- Nunca: [proibições do cliente e da direção de arte]
```

## A.3 — Brief imagem → código
```
Recrie esta imagem como página funcional, camada por camada.
Layout e proporções: [do wireframe]. Conteúdo exato: [inventário].
Interações: [o que clica, o que muda, estados].
O que move / o que é 100% estático: [listas].
Regras do cliente: [lei]. Responsivo: 1440/768/390 sem rolagem lateral.
Ao terminar, compare com a imagem nas 3 larguras e corrija a lista de
diferenças até ≥ 90% de similaridade.
```

## A.4 — Checklist de QC (resumo do Módulo 8)
- [ ] Contagem exata de todos os elementos repetidos
- [ ] Nenhum texto vazado, inventado ou ilegível
- [ ] Nenhum elemento cobrindo outro
- [ ] Proibições do cliente respeitadas (uma a uma)
- [ ] Herói é engine (quando o brief pede 3D/vida), não imagem
- [ ] Cada interação do inventário testada de verdade
- [ ] 3 larguras capturadas e comparadas; lista de diferenças fechada
- [ ] Score de similaridade ≥ 90% registrado
- [ ] Auditoria: console limpo, sem overflow, desktop + mobile
- [ ] Nível da entrega declarado (protótipo × produto) e evidências arquivadas

# ANEXO B — Estudo de caso real (a origem desta skill)

**Console do Conselho — Zeus Proxy, 19/11/2026.** Executado pelo método do Rodrigo Tadewald (wireframe → referência → image-to-image → HTML), com a referência de estilo sendo o orbe de liquid glass aprovado pelo cliente.

O que funcionou: separação estrutura × estilo produziu um mockup forte em uma rodada; o gate de aprovação antes do código evitou retrabalho; a auditoria do build (desktop + mobile) pegou e corrigiu um rótulo parcialmente coberto pelo orbe central.

Defeitos registrados (viraram regras dos Módulos 4 e 8): o gerador desenhou um **orbe extra** além dos 7 (contagem); **vazou a legenda do wireframe** para o rodapé do mockup (texto vazado); um **rótulo ficou sob o orbe central** na primeira versão do HTML (oclusão).

O gap declarado: a entrega foi **protótipo visual** — orbes em gradiente CSS, dados ilustrativos, sem engine 3D nem fontes reais — enquanto a referência de nível (a interface Sagitarius do próprio Tadewald) é um **produto operando**, com herói em partículas em tempo real e painéis cheios de dados verdadeiros. Este curso existe para fechar exatamente esse gap: Módulos 5 e 7 são a diferença entre a foto e o produto, e o Módulo 9 proíbe chamar um de outro.

# ANEXO C — Fontes do método

- Workflow de design do Rodrigo Tadewald (rascunho → wireframe → referência → image-to-image → image-to-3D → img2html), reel analisado pelo Olympus em 19/11/2026.
- Princípio de verificação por comparação em 3 larguras com score de similaridade (ferramentas de reconstrução assistida, ex.: Craft Anything — Study/Build/Check).
- Crítica de base: interfaces premiadas são obra de creative developers em iteração longa (debate público de 2026 sobre "sites de Awwwards feitos por IA em minutos").
- Regras de design do Zeus Proxy: decisões assentadas de Zeus/Felipe (liquid glass, anel estático, Conselho de 8), registradas na memória do Olympus.

---
_Fim da SKILL-HERMES-UI-001 v1.0 — status DOCUMENTED. Atualizações exigem: nova versão, registro do que mudou e, para virar TESTED, a evidência do teste oficial anexada à ficha._

---

## Referência cruzada (expansão 2026-11-20, auditoria de skills)
- Camada de princípios de frontend e checklist de auditoria de interfaces: skill `frontend-design` (CC-009, expandida — inclui o checklist fundido de `web-design-guidelines`/CC-010). Este UI-001 é o MÉTODO de produção; `frontend-design` é o critério de aceite. Usar os dois juntos em telas novas do Olympus.

## Changelog da auditoria (2026-12-03)
- 2026-12-03 — Auto-auditoria lote 10: adicionados Quando usar / Quando NÃO usar à ficha (Entradas, Saídas, Ferramentas, Permissões, Critérios e Testes já estavam completos). Versão 1.0 → 1.0.1. **Sinalizado:** a Referência cruzada cita a skill `frontend-design` (CC-009/CC-010) como critério de aceite complementar, mas ela **não está instalada** em `~/workspace/custom-skills/` nesta data (conferido em 2026-12-03) — até ser instalada, o critério de aceite operante é o Módulo 8 desta skill. Nenhuma promoção a TESTED.
