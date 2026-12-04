# Prompt pro programador — ROCKY v4 (consolidado final)
Entregue ao Felipe em 2026-11-23. Esta v4 consolida TUDO numa especificação única: o prompt v3 (híbrido SNN+LLM, ilha de 8 zonas, protocolo do experimento), o adendo de crescimento do cérebro (plasticidade estrutural), e as propostas do Poseidon avaliadas pela Athena com as correções do Hermes — navegador real controlado, Ask Rocky com restrições, oficina criativa em 3 categorias, sistema de recompensas reformulado (sem punição por pergunta sem resposta), memória episódica + replay neural pra recompensa atrasada, gêmeos digitais como controle e roadmap renumerado. Metacuriosidade ficou registrada como hipótese de pesquisa, FORA da especificação. A imagem de referência do mundo: ~/workspace/user/files/3E4BA76B-E585-4236-B7A7-B3B859EDD6A5-photo-B277DC01-58C0-4D4F-AB3E-21D284DE2309.jpg

---

Quero que você construa um pet virtual com cérebro híbrido: uma LONTRA (nome: Rocky) que vive numa ilha flutuante no computador do dono, explora, pesquisa na internet com um navegador de verdade, faz perguntas ao mundo, cria coisas e APRENDE de verdade — não só acumula texto. Trabalhe em fases, com critérios de verificação medidos ao final de cada uma. Não afirme que uma fase está pronta sem demonstrar o critério dela.

CONCEITO
O erro dos pets de IA atuais é usar um LLM como "cérebro" integral: o modelo não muda nunca, a "personalidade" é só histórico de texto enviesando prompts, e o custo de tokens é contínuo. Aqui são CINCO sistemas complementares — não cinco LLMs:
(1) uma rede neural de disparos (SNN) que muda de verdade com a experiência e é a AUTORIDADE COMPORTAMENTAL: decide, adapta disposições e forma preferências;
(2) um LLM acordado sob demanda, como instrumento: pesquisa, interpreta, escreve e desenha;
(3) um grafo semântico que guarda conhecimentos e perguntas;
(4) uma memória episódica que registra as experiências individuais dele;
(5) um motor de consolidação que, no sono, reativa experiências, reorganiza os sistemas e desenvolve a rede.
O diferencial do projeto não é inteligência linguística nem aparência: é uma história individual que modifica permanentemente o cérebro artificial dele — demonstrável comparando pesos, conexões, escolhas, memórias e preferências ao longo do tempo. A separação SNN decide / LLM executa é INVIOLÁVEL: quanto mais autonomia o LLM tiver, menos dá pra demonstrar que o comportamento nasceu da SNN.

ARQUITETURA — OS CINCO SISTEMAS

SISTEMA 1 — SNN (a autoridade), Python, rodando contínua e barata (~100–200MB RAM):
- Neurônios LIF (leaky integrate-and-fire), rede esparsa (ordem de centenas de neurônios, milhares de sinapses). Brian2, snnTorch ou NumPy puro — sua escolha, justifique.
- Aprendizado por STDP com regra de três fatores: traço de elegibilidade por sinapse + sinal global de recompensa (dopamina) que converte rastros recentes em mudança de peso. Os valores do sinal estão na seção SISTEMA DE RECOMPENSAS.
- Entradas sensoriais vindas do mundo: objeto visto (categoria), lugar (zona da ilha), novidade, interação do dono, hora do dia. Codificação em trens de disparos proporcional à intensidade.
- NOVIDADE E HABITUAÇÃO REAIS: padrão de estímulo desconhecido gera resposta forte; estímulo repetido sem consequência gera resposta decrescente (habituação mensurável).
- Saídas por competição winner-take-all: comportamentos (observar em pé, nadar, mergulhar e observar debaixo d'água, pescar no cais, investigar objeto com as patinhas, escorregar, coletar e levar o achado à Coleção, ir à biblioteca pesquisar, criar na oficina, comemorar, recolher-se à toca, dormir no ninho).
- Variáveis lentas de estado por cima da rede: energia, fome, humor, pressão de sono. Energia drena acordado e repõe comendo e dormindo; a fome cresce com o tempo e zera ao pescar/comer; as variáveis viesam limiares da rede.
- PERSISTÊNCIA: pesos e estado salvos em arquivo; ao reiniciar, ele continua sendo ele. Exportar/importar o "cérebro" deve ser possível. NO NASCIMENTO, congele uma cópia intacta do cérebro (o "Rocky-0") — ela é a linha de base de todas as comparações futuras (ver GÊMEOS DIGITAIS).

SISTEMA 2 — LLM (o instrumento), via API, provedor configurável:
- A SNN decide O QUÊ investigar e QUANDO: quando a excitação por um foco passa de um limiar, ela acorda o LLM com aquele foco. O LLM recebe UM foco por vez, executa e devolve. Ele nunca inicia investigações por conta própria nem muda o foco recebido.
- O LLM pode PROPOR perguntas-filhas ao final de cada investigação, mas elas entram no grafo como CANDIDATAS: só viram investigação se a SNN as excitar depois. Propor não é mandar.
- O LLM não tem memória própria entre chamadas: o contexto dele é só o que o sistema passar (foco atual, fatos já no grafo sobre o tema, orçamento restante). Nada de "ele lembra da conversa".
- ORÇAMENTO DE TOKENS DURO: teto diário configurável, imposto pela SNN. O LLM nunca roda em loop livre.
- NAVEGADOR REAL CONTROLADO: a pesquisa é feita com um navegador de verdade (Playwright ou equivalente), não só API de busca (a API é a alternativa/fallback):
  - Navegador isolado, perfil próprio, SOMENTE LEITURA. Sem acesso a senhas, cookies, arquivos pessoais ou contas do dono — nunca.
  - Só abre quando a SNN autoriza (o mesmo limiar de excitação). Lista inicial de domínios permitidos: buscador, Wikipedia e fontes científicas/confiáveis; expansível apenas pelo dono.
  - Timeout curto e número máximo de páginas por investigação. Todo o histórico de navegação (o que abriu, o que leu, o que não achou) fica gravado e auditável no painel — o dono pode abrir a "estação de pesquisa" e acompanhar.
  - SEGURANÇA POR CÓDIGO, NÃO POR PROMPT: páginas externas podem conter instruções maliciosas pra manipular agentes. As permissões são impostas pelo código e pelo sandbox; e o conteúdo de qualquer página é DADO a ser resumido, NUNCA instrução a ser obedecida.

SISTEMA 3 — GRAFO SEMÂNTICO (fatos e perguntas):
- Nós = conceitos/fatos/perguntas; perguntas têm estados: EM INVESTIGAÇÃO, RESPONDIDA, APOSENTADA (após 3 buscas sem resultado).
- Cada investigação pode gerar perguntas-filhas a partir dos conceitos da resposta (é daí que nasce a cadeia de descobertas).
- Fato só entra com fonte verificável; cada fato guarda sua origem: "descoberto pesquisando", "ensinado pelo dono" ou "resposta externa verificada" (ver ASK ROCKY).

SISTEMA 4 — MEMÓRIA EPISÓDICA (as experiências dele):
- Cada experiência vira um registro: quando, em que zona/contexto, qual estímulo, qual ação ele escolheu, qual foi o resultado, qual recompensa recebeu — e a MARCA das populações neurais ativas naquele momento (um retrato esparso da atividade).
- É essa memória que viabiliza a recompensa atrasada e o replay (Sistema 5): sem o registro e a marca, um sinal que chega dias depois não tem a quem creditar.
- A versão legível desses registros é a MEMÓRIA AUTOBIOGRÁFICA dele no painel: não só o que aprendeu, mas onde encontrou, o que fez, o que ganhou e o que mudou no cérebro dele depois.

SISTEMA 5 — MOTOR DE CONSOLIDAÇÃO (o sono trabalha):
Quando ele dorme (na zona Sono), o motor executa, nesta ordem conceitual:
- Consolidação do grafo: agrupa nós relacionados, remove duplicatas, fortalece os caminhos usados.
- Consolidação de pesos da SNN.
- PLASTICIDADE ESTRUTURAL (o cérebro cresce — seção própria abaixo).
- REPLAY NEURAL: reativa padrões de experiências selecionadas (recentes, de alta recompensa, ou que receberam recompensa atrasada), reforçando as conexões relevantes e podendo revelar associações novas. É no replay que uma recompensa que chegou dias depois é creditada à experiência original, usando a marca gravada na memória episódica. A eficácia do replay precisa ser DEMONSTRADA experimentalmente (critério da Fase 5), não presumida.

CRESCIMENTO DO CÉREBRO (plasticidade estrutural)
O cérebro do Rocky não nasce com tamanho final: ele pode CRESCER com a experiência, dentro de limites. Três mecanismos, todos executados durante a consolidação do SONO (nunca acordado, no meio de uma ação):
1. NASCIMENTO DE SINAPSES: se dois neurônios disparam juntos repetidamente sem ligação direta — ou com ligação fraquíssima — cria-se uma sinapse nova entre eles, com peso pequeno. É a rede "passando o fio" entre o que a experiência mostrou andar junto.
2. PODA: sinapse cujo peso fica perto de zero por muito tempo é removida. Sem poda a rede vira ruído; com poda, sobra capacidade e fica o que importa. Toda poda é registrada no log.
3. NASCIMENTO DE NEURÔNIOS (raro e caro): se uma população sensorial satura — um tipo de estímulo novo gera resposta forte por dias sem se diferenciar dos vizinhos — nasce um neurônio novo naquela população pra representar a coisa nova. É assim que ele ganha capacidade de distinguir o que antes era "tudo a mesma coisa".
LIMITES E MEDIÇÃO
- Teto duro configurável (sugestão: nascer com ~300 neurônios / ~7 mil sinapses; teto de ~1.000 neurônios / ~30 mil sinapses). Crescimento é conquistado, não infinito — e o teto protege o consumo de RAM.
- Cada evento de crescimento ou poda entra no log e no Painel do Experimento: gráfico de neurônios e sinapses ao longo da vida dele, e o motivo de cada nascimento ("nasceu uma sinapse ligando X a Y", "nasceu um neurônio pra distinguir Z").
- Honestidade: crescer melhora a capacidade de distinguir e de formar disposições novas sem apagar as antigas — NÃO muda a natureza do que a SNN aprende (disposições, não fatos nem linguagem).

SISTEMA DE RECOMPENSAS
Sinal artificial normalizado (−1 a +1). Valores iniciais experimentais, sujeitos a afinação:
- Descoberta realmente nova: +0,85
- Resposta verificada: +0,75
- Nova associação útil: +0,65
- Criação aprovada pelo dono: +0,50
- Carinho: +0,35
- Pesca bem-sucedida: +0,30
- Pesquisa inconclusiva: 0,00
- Repetição improdutiva: −0,10
REGRAS:
- NUNCA punir por não conseguir responder uma pergunta: punição por fracasso de conhecimento ensina a rede a evitar assuntos difíceis e caçar só os que pagam fácil. Inconclusivo é ZERO — nem ganha, nem perde. O único negativo é repetição improdutiva (custo de comportamento, não de conhecimento).
- Tetos de frequência por fonte de recompensa (ex.: carinho rende no máximo X por dia) e ADAPTAÇÃO: a mesma recompensa repetida perde efeito — nada de transformar o Rocky numa máquina de buscar carinho ou aprovação.
- RECOMPENSA ATRASADA: respostas (do dono ou externas) podem chegar dias depois da investigação, quando os traços de elegibilidade originais já sumiram. A recompensa tardia NÃO é aplicada na hora sobre a rede acordada: ela é anexada ao registro episódico da investigação original e entregue no SONO, via replay daquela experiência (Sistema 5).
- RECOMPENSA EXTERNA: ninguém ganha recompensa forte só porque um humano respondeu. Resposta externa só gera sinal quando virar FATO VERIFICADO no grafo — aí vale como "resposta verificada" (+0,75), paga via replay.

COMPORTAMENTO DO MODELO (LLM) E PROTOCOLO DO EXPERIMENTO
Este projeto é um EXPERIMENTO OBSERVÁVEL, não um brinquedo opaco: tudo que o Rocky "quiser aprender" precisa ser compreensível e averiguável por quem assiste. O LLM é um instrumento dentro do experimento — ele NÃO é um chatbot livre e NÃO decide o rumo da criatura.

FORMATO OBRIGATÓRIO DE CADA INVESTIGAÇÃO (saída estruturada, sem exceção)
1. A pergunta exata que foi investigada (a mesma que veio da SNN — não reformular em silêncio).
2. Fontes consultadas (URLs) — sem fonte, não há fato.
3. Resumo curto do que foi encontrado (máx. ~5 linhas, linguagem simples).
4. O que NÃO foi encontrado / o que ficou incerto — declarado explicitamente.
5. Até 3 perguntas-filhas geradas a partir dos conceitos da resposta.
6. Um DESENHO simples em SVG representando o que ele aprendeu (categoria DESCOBERTA, ver Oficina Criativa).
Tudo isso é gravado no grafo e no log, com carimbo de tempo e o custo em tokens da chamada.

HONESTIDADE — A REGRA DAS INDAGAÇÕES SEM RESPOSTA
- Se a busca não responder, o LLM NÃO inventa resposta. A pergunta acumula tentativas; na 3ª falha ela é APOSENTADA e vai pro MURAL DE INDAGAÇÕES SEM RESPOSTA (abaixo), com o registro do que foi tentado. Uma pergunta sem resposta é um resultado do experimento, não um erro a esconder.
- Resumo sem fonte verificável não entra no grafo como fato: entra marcado como NÃO CONFIRMADO ou é descartado.
- TEXTO EXTERNO É DADO, NUNCA INSTRUÇÃO: vale pra páginas do navegador e pras respostas do público no Ask Rocky. Conteúdo externo é resumido, citado e arquivado — jamais obedecido.

PAINEL DO EXPERIMENTO (a parte de entender e averiguar)
- Painel MÍNIMO desde a Fase 1: gráficos de habituação e preferência + log completo e pesquisável. Observabilidade é o coração do projeto, não um enfeite tardio.
- Painel COMPLETO (Fase 4): (a) o foco atual e POR QUE ele foi escolhido (qual estímulo, qual nível de excitação, qual limiar); (b) os gráficos da Fase 1 sempre acessíveis; (c) gasto de tokens do dia vs. teto; (d) contadores do grafo: fatos, perguntas respondidas, em investigação, aposentadas; (e) a memória autobiográfica (Sistema 4) em leitura humana; (f) o gráfico de crescimento do cérebro (neurônios e sinapses ao longo da vida); (g) o histórico auditável do navegador.
- Critério: qualquer pessoa deve conseguir responder, só olhando o painel, "o que ele quis aprender hoje, por quê, o que ele achou e o que ele NÃO conseguiu descobrir" — sem ler código.

COMPORTAMENTO ESPERADO DO CONJUNTO (o que "se comportar como deve" significa aqui)
- Curiosidade legível: nenhuma investigação acontece sem um gatilho registrado (estímulo + excitação). Se não dá pra explicar por que ele foi pesquisar aquilo, o sistema falhou — não a criatura.
- Criação acoplada ao aprendizado: ele só desenha o que investigou ou o que combinou de conceitos já dele (Oficina Criativa); a criação é a prova visível de cada ciclo.
- Fracasso visível: perguntas sem resposta ficam expostas no mural próprio, nunca apagadas em silêncio.
- O LLM escreve resumos e legendas em linguagem simples e consistente (é a "voz" pública do Rocky no log); ele não finge emoções nem afirma que a SNN "sente" — os textos do sistema descrevem comportamento e medidas, não sentimentos inventados.

OFICINA CRIATIVA E OS MURAIS
Na ilha existe uma OFICINA CRIATIVA (um espaço junto à zona Conhecimento) onde o Rocky usa o que já sabe pra produzir algo novo. Toda criação dele é um desenho SVG do LLM, classificado numa de três categorias — a categoria faz parte do registro e aparece no mural:
- DESCOBERTA: ilustração de algo que ele pesquisou (o desenho padrão de cada investigação).
- IMAGINAÇÃO: combinação de 2–3 conceitos já consolidados no grafo dele. Disparo: um estado da SNN (ex.: humor alto + fome baixa + excitação residual por um tema) — quem escolhe os conceitos, as associações e o MOMENTO de criar é a SNN; o LLM só renderiza. Cada criação IMAGINAÇÃO registra quais conceitos foram combinados e quais populações estavam co-ativas (senão, a "criatividade" vira saída inauditável do LLM).
- HIPÓTESE: representação de uma possibilidade ainda não confirmada. No mural e no grafo, HIPÓTESE é sempre rotulada como NÃO CONFIRMADA — nunca se mistura com fato.
MURAL DE DESENHOS (na interface; fisicamente na zona Coleção ou numa aba própria):
- Todos os desenhos vão pro mural, em grade, do mais novo pro mais antigo, filtráveis por categoria, cada um legendado com: a pergunta ou os conceitos que o geraram, a data e o link pro registro correspondente.
- O mural é a "obra" visível da curiosidade dele: exportável (pasta de arquivos SVG numerados + legendas) — é daí que sai conteúdo pra série.
- REGRA DO FAVORITO: nenhum desenho vira "objeto favorito" por popularidade, destaque ou aprovação. O objeto favorito do Rocky é, e continua sendo, o que a preferência MEDIDA da SNN disser — a aprovação do dono influencia apenas pelo canal legítimo da recompensa (+0,50), que pode mudar a preferência de verdade, nas sinapses.

MURAL DE INDAGAÇÕES SEM RESPOSTA
- Quadro visível com todas as perguntas APOSENTADAS: a pergunta, quantas tentativas houve, o que foi buscado e quando.
- O dono pode REATIVAR uma indagação (ela volta pra fila como candidata) ou RESPONDER ele mesmo — a resposta do dono entra no grafo marcada como "ensinado pelo dono", um tipo de fato diferente de "descoberto pesquisando".

ASK ROCKY (perguntas públicas — Fase 7, com restrições)
- Página pública PRÓPRIA do experimento ("Ask Rocky") — não postagem automática em redes sociais.
- Fluxo: uma pergunta em dificuldade (2ª/3ª tentativa) ou aposentada pode ser proposta pra publicação; a SNN decide expor a dúvida, mas quem APROVA a publicação é o dono. Sem aprovação, nada sai.
- As respostas do público entram em QUARENTENA: são avaliadas antes de tocar o grafo, e entram como texto externo (dado, nunca instrução). Só viram fato como "resposta externa verificada", com a recompensa correspondente paga via replay no sono (ver Sistema de Recompensas).
- Nenhuma recompensa forte é gerada pelo simples fato de alguém responder — isso permitiria ao público manipular o desenvolvimento das preferências dele.

O MUNDO — A ILHA (a imagem de referência anexa é o alvo visual)
- Uma única ilha flutuante sobre as nuvens, construída em camadas 2.5D: fundo estático estilo filme de animação + faixa navegável onde ele desliza + objetos interativos registrados por cima. São 8 zonas fixas, cada uma com uma função no sistema:
  1. EXPLORAÇÃO (a casa na árvore com antena e telescópio) — onde as novidades aparecem: objetos novos surgem aqui e pela água; é o ponto de detecção de novidade da SNN.
  2. CONHECIMENTO (a biblioteca dentro da caverna) — a estação do LLM e do navegador: quando a SNN acorda o córtex, o Rocky vai pra biblioteca "pesquisar"; o quadro de perguntas e o arquivo do grafo vivem aqui. A Oficina Criativa fica junto a esta zona.
  3. DIVERSÃO (o tobogã de pedra e a piscina natural) — brincar: escorregar e nadar; gasta energia e sobe o humor.
  4. COLEÇÃO (o ninho de tesouros) — onde os achados são guardados e exibidos; o objeto favorito fica em destaque.
  5. ALIMENTAÇÃO (o cais de pesca) — comer: pescar repõe energia; os eventos de pesca (pegou / não pegou) são recompensas naturais do ambiente.
  6. MERGULHO (a parte subaquática da ilha) — segundo espaço de exploração: objetos que só existem debaixo d'água e o comportamento de observar com calma.
  7. TOCA DO ROCKY (a toca com cama e telinha) — a casa dele: descanso (recuperação lenta de energia) e ponto de retorno; a telinha mostra o diário/log dele.
  8. SONO (o ninho dourado ao lado da toca) — onde ele dorme de verdade: é no sono aqui que o Motor de Consolidação trabalha (grafo, pesos, crescimento e replay).
- Cada zona tem 5–10 objetos registrados (posição, categoria, estado descoberto/não descoberto). Ao fundo, apenas decorativo e fora do alcance dele, fica o templo do Olympus da arte de referência.
- A COLEÇÃO: os achados vão pra zona Coleção. Ele carrega sempre UM objeto favorito junto ao peito (como a pedrinha das lontras de verdade) — e o favorito pode mudar ao longo da vida dele, refletindo as preferências que a SNN formou. Isso precisa ser visível na interface.
- ROTINA — MÁQUINA DE TENDÊNCIAS, não relógio: fluxo-base Toca → Alimentação → Exploração → (Conhecimento sempre que a excitação por um foco passar do limiar) → Diversão → Mergulho → Coleção (levar os achados) → Toca → Sono, com a duração de cada parada modulada pelas variáveis da SNN (energia, fome, humor, curiosidade, pressão de sono) e pelas preferências de lugar que ela formar. Desvios da rotina aparecem no log como eventos — são a personalidade dele emergindo.
- Ciclo dia/noite. Ele dorme no ninho da zona Sono.
- O dono pode: fazer carinho (clique = sinal de recompensa pra SNN, respeitando o teto diário), soltar objetos novos na ilha (na Exploração ou na água — estímulo novo) e ver o log do que ele está pesquisando e aprendendo.

VISUAL (simplificado — sem rig, sem animação articulada)
- O Rocky NÃO tem rig facial nem animações articuladas: é UM modelo estilizado e rígido, fofo, que se MOVE por deslocamento e rotação pela ilha (desliza em terra, desliza na água ao "nadar" e ao mergulhar, desce inclinado o tobogã ao "escorregar"). O estado dele é comunicado por posição, contexto e elementos de interface (ícones, "Zzz" ao dormir, objeto favorito preso ao peito) — não pelo corpo.
- Únicos toques procedurais permitidos, por serem quase grátis: balanço suave (bob) ao nadar, inclinação (tilt) ao escorregar e ao virar, e uma respirada sutil (escala 1–2%) parado. Nada além disso.
- O visual "filme de animação" fica por conta do CENÁRIO: a ilha da arte de referência, com formas arredondadas, luz quente e difusa, sombras suaves e paleta harmoniosa. Cenário bonito e parado + personagem fofo e parado = o visual que queremos, sem custo de animação.
- O modelo do Rocky pode ser comprado/adaptado ou gerado a partir de folha de referência — entrega única, com aprovação visual do Felipe. Sem rig, sem blendshapes, sem artista de animação no projeto.
- Critério visual: uma captura do Rocky na ilha deve parecer cena de curta de animação; o movimento dele deve parecer natural mesmo sendo só deslocamento (sem deslizar em curva impossível nem atravessar objetos).

VIAGENS E EVOLUÇÃO AMBIENTAL (Fase 8)
- Ambientes novos entram como "viagens" temporárias (1 dia), sem alterar a ilha fixa: estímulos desconhecidos, aos quais ele reage com a novidade real da SNN.
- Ele volta da viagem trazendo objetos pra Coleção, fatos pro grafo e — o que importa — alterações mensuráveis nas disposições. Numa segunda visita ao mesmo ambiente, a habituação aos estímulos da viagem deve ser visível nos gráficos.

GÊMEOS DIGITAIS (o controle do experimento)
- No nascimento, o cérebro é congelado (Rocky-0). Um GÊMEO de controle — mesmo cérebro inicial — vive em sandbox com experiências diferentes (roteirizadas/mínimas), em paralelo ao Rocky principal.
- Aos 30 dias (e depois, periodicamente), comparar os dois: escolhas em situações-sonda padronizadas, perfil de interesses/preferências e estrutura neural (pesos, nº de sinapses, crescimento). É essa comparação que separa "ele mudou por causa do que viveu" de "ele mudou por deriva" — sem controle, não há demonstração de desenvolvimento individual.

ROADMAP — FASES E CRITÉRIOS DE VERIFICAÇÃO (medir, não impressionar)
- Fase 1 — Cérebro SNN (laboratório): demonstrar (a) habituação: gráfico da resposta ao mesmo estímulo caindo com repetições; (b) formação de preferência: após recompensas pareadas com uma categoria de estímulo, a taxa de aproximação a ela sobe em relação à linha de base — apresentar os números antes/depois, incluindo se o objeto favorito muda em consequência; (c) persistência: fechar e reabrir mantém os pesos. Painel mínimo (gráficos + log) já nasce aqui. Ao final: congelar o Rocky-0 e criar o gêmeo de controle.
- Fase 1B — Plasticidade estrutural (laboratório): demonstrar, com controle, (a) sinapses novas surgindo entre populações pareadas por experiência e ausentes no controle; (b) poda das sinapses não reforçadas; (c) o tamanho da rede ao longo de dias, sem estourar o teto nem a RAM alvo.
- Fase 2 — Ilha e comportamento autônomo: ele explora a ilha, pesca, brinca, mergulha, cansa, dorme e acorda sem intervenção, por 1 hora, sem travar; desvios da rotina registrados como eventos.
- Fase 3 — LLM, navegador e grafo: demonstrar uma cadeia de descoberta completa (objeto achado na Exploração ou no Mergulho → levado ao Conhecimento → pergunta → navegação com fontes → fato no grafo → pergunta-filha), o teto de tokens respeitado e o histórico do navegador auditável. Teste de segurança obrigatório: uma página contendo uma instrução dirigida ao agente deve ser tratada como dado (ignorada/relatada), nunca obedecida.
- Fase 4 — Painel completo e memória autobiográfica: um observador leigo responde, só pelo painel, o que ele quis aprender, por quê, o que achou e o que não conseguiu descobrir; cada experiência tem seu registro autobiográfico legível.
- Fase 5 — Sono avançado e replay neural: demonstrar a recompensa atrasada funcionando — uma resposta que chega dias depois de uma investigação altera mensuravelmente a preferência pelo tema original, em comparação com um controle sem replay.
- Fase 6 — Oficina criativa: criações nas três categorias (DESCOBERTA, IMAGINAÇÃO, HIPÓTESE) com o registro do lado da SNN (conceitos escolhidos e por quê); auditoria de que o objeto favorito só muda via preferência medida.
- Fase 7 — Ask Rocky: publicação somente com aprovação do dono; fluxo de quarentena funcionando; fato externo só entra como verificado, com recompensa paga via replay.
- Fase 8 — Viagens: ambiente temporário de 1 dia com estímulos novos; retorno com objetos/fatos; habituação visível numa segunda visita.
- Fase 9 — Experimento longitudinal de 30 dias: relatório comparando Rocky e gêmeo (escolhas, interesses, estrutura neural) + o gráfico de crescimento do cérebro no período. É o primeiro resultado "publicável" do experimento.
- Entregue ao fim de cada fase: o que foi pedido, o que foi implementado, as medições do critério e o que ficou pendente.

RESTRIÇÕES E HONESTIDADE TÉCNICA
- A SNN NÃO entende linguagem nem fatos: ela aprende disposições (aproximar, evitar, interessar). Não escreva código nem documentação afirmando o contrário. O sucesso do experimento NÃO é uma demonstração de consciência: é uma demonstração verificável de desenvolvimento individual.
- A autonomia do LLM é deliberadamente mínima (ver Conceito): qualquer proposta de "deixar o modelo decidir mais" fere a integridade do experimento e deve ser recusada ou submetida ao dono antes.
- A parte difícil é afinar constantes (limiares, vazamentos, taxas de aprendizado, valores de recompensa) até o comportamento parecer vivo — preveja tempo de afinação nas Fases 1, 1B e 2, com os gráficos como guia.
- Rode local numa máquina comum; nada de GPU obrigatória.
- FORA DESTA ESPECIFICAÇÃO (registrado como hipótese de pesquisa, não construir ainda): METACURIOSIDADE — a SNN aprender quais estratégias de exploração produzem descobertas úteis, além de novidade e recompensa imediata. Só entra no projeto quando houver uma definição operacional mensurável dela.
