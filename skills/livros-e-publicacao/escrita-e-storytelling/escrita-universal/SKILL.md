# Escrita Universal — SKILL-HERMES-ESC-001

**Versão 2.0 · Status: DOCUMENTED** (homologação é processo separado, com Felipe — ver §10; esta skill NÃO está TESTED)

Sistema operacional editorial: a porta de entrada de TODA escrita — literária ou não. Qualquer agente usa esta skill pra escrever qualquer tipo de texto, classificando o pedido em dimensões, consultando o DNA do autor/projeto, aplicando técnicas documentadas de mestres e revisando com critérios próprios de cada família textual.

## Changelog
- **v1.0 (2026-12-03)** — taxonomia por estilos: roteador "perguntar antes de escrever", 23 módulos de estilo com 5 autores-modelo cada, núcleo universal de ofício.
- **v2.0 (2026-12-03)** — **sistema operacional editorial**, reestruturada após a auditoria de arquitetura do Felipe (nota 8,2/10). Mudanças de fundamento: (1) Intent Router por hierarquia de contexto substitui a pergunta obrigatória; (2) classificação em dimensões independentes substitui o modelo 1 primário + 1 secundário; (3) Technique Library centrada na TÉCNICA (cartões), não na voz do autor; (4) 15 módulos funcionais de orquestração; (5) Authorial DNA por escritor/projeto; (6) Human Prose como módulo de revisão; (7) expansão pra 12 famílias textuais além da literatura. Os módulos de estilo da v1 foram **reaproveitados integralmente** como matéria-prima (taxonomia + biblioteca de técnicas).

---

## §1 — Módulo 01 · Intent Router (a regra nº 1 da v2)

**Nunca pergunte o que você já pode saber.** A hierarquia obrigatória, nesta ordem:

1. **Identificar a intenção** do pedido (o que o usuário quer produzir, pra quê).
2. **Recuperar o contexto existente** — projeto em andamento, cânone, memória, preferências registradas, documentos do projeto.
3. **Verificar o que já é conhecido** — tipo de texto, público, idioma, extensão, voz: o que o contexto responde não se pergunta.
4. **Perguntar SOMENTE o que estiver faltando** — e só o que muda a execução.
5. **Executar.**

**Regras derivadas:**
- **Projeto conhecido** (capítulo de saga em andamento, série com cânone, cliente com DNA registrado): perguntar de novo o que o projeto já define é **proibido** — é atrito, não cuidado. Recupere, declare o que assumiu e execute.
- **Cold start** (sem contexto nenhum): aí sim vale o briefing completo — tipo de texto (menu da taxonomia, §4/§5), tema, extensão alvo, público, idioma. Se o usuário não souber algum item, ofereça um **padrão declarado** e siga; nunca trave a entrega por falta de briefing perfeito.
- **Declaração de premissas:** o que foi assumido (não perguntado) deve ser declarado na entrega ("assumi X pelo cânone do projeto; corrija se for outro").

## §2 — Módulo 02 · Literary Taxonomy — classificação em DIMENSÕES

Todo texto se classifica em **dimensões independentes** (não em uma gaveta única). Múltiplas influências são permitidas, **com hierarquia declarada e coerência** — sem teto de estilos.

| Dimensão | Pergunta | Exemplos |
|---|---|---|
| **Formato** | Qual é a forma? | romance, novela, conto, poema, crônica, roteiro, artigo, discurso |
| **Gênero** | Qual é o pacto de gênero? | sci-fi, fantasia, terror, mistério, romance amoroso, histórico |
| **Subgênero** | Qual é o recorte? | ecotech, cyberpunk, biopunk, solarpunk, noir, cozy |
| **Tom** | Qual é a temperatura? | sombrio, épico, intimista, humorístico, melancólico |
| **Voz** | Como a prosa soa? | contemplativa, visceral, objetiva, irônica, lírica |
| **Perspectiva** | Quem narra e de onde? | 1ª pessoa, 3ª limitada, 3ª onisciente, 2ª pessoa, múltipla |
| **Estrutura** | Como o tempo se organiza? | linear, fragmentada, circular, múltiplas linhas, epistolar |
| **Público** | Pra quem? | infantil (por faixa), juvenil, adulto, técnico, acadêmico |
| **Finalidade** | Pra quê? | entreter, ensinar, emocionar, persuadir, vender, documentar |

A classificação dimensional é a primeira linha da declaração de saída (§9). Dimensão desconhecida e relevante = item de pergunta do Router (só se o contexto não responder).

## §3 — Os 15 módulos funcionais (orquestração)

> **Carga seletiva (regra operacional de economia):** o agente carrega e aplica SOMENTE os módulos que a tarefa pede. Escrever uma carta não carrega o Pacing Engine de romance; um capítulo de saga não carrega copywriting. Declarar na saída quais módulos foram ativados.

- **01 · Intent Router** — §1. Classifica a intenção, recupera contexto, pergunta só o que falta. É interno e governa todos os outros.
- **02 · Literary Taxonomy** — §2, §4 e §5. Classifica o texto nas 9 dimensões e aponta os módulos de estilo/família aplicáveis em `references/`.
- **03 · Authorial DNA** — §6. O perfil vivo do escritor e do projeto: consulta obrigatória antes de produzir; atualização SOMENTE por correção aprovada (via módulo 15).
- **04 · Technique Library** — §7 e `references/tecnicas.md`. Cartões de técnica (descrição, fonte, aplicação, contraindicações, exemplo original, critérios). A técnica é o objeto; a voz, nunca.
- **05 · Narrative Architecture** — estrutura de história: arcos, atos, cenas, promessa/progresso/pagamento. **Roteia pra `story-structure` (SL-029)** em história longa; este módulo só decide e encaixa.
- **06 · Character Psychology** — desejo, ferida, contradição, arco: personagens como sistemas de motivação, não como funções. Sem skill dedicada: aplica os cartões de técnica e os módulos de estilo (interioridade, narrador, psicologia nos gêneros).
- **07 · Emotional Engineering** — objetivos emocionais por unidade (capítulo/cena/texto): qual emoção, em quem, por qual mecanismo (antecipação, identificação, custo). Alimenta o planejamento editorial do fluxo (§8).
- **08 · Dialogue Engine** — diálogo como ação: objetivo por réplica, subtexto, vozes individualizadas (vocabulário, ritmo, o que cada um nunca diz). Detalhado nos módulos de estilo (teatro, romance, policial) e no Human Prose (§6.2).
- **09 · Sensory Immersion** — imagem concreta e os cinco sentidos como âncora de cena; especificidade sensorial contra a abstração genérica. Vive no núcleo universal (§6.1) e nos cartões T02/T09/T11.
- **10 · Pacing Engine** — ritmo: alternância pressão/respiro, tamanho de unidade, ganchos de virada, dosagem de informação. Detalhado por formato nos módulos de estilo (conto ≠ romance ≠ vídeo).
- **11 · Human Prose** — §6.2. Revisão de naturalidade: tabela vício → ação editorial. Não é lista de palavras proibidas; detectores de IA não são prova de autoria.
- **12 · Canon & Continuity** — fatos, cronologia, nomes e regras do projeto sob guarda. **Roteia pra `book-editing-continuity` (SL-033)** e, em mundo sci-fi, pra **`sci-fi-worldbuilding` (SL-031)** (ledger de cânone). Este módulo convoca; não reimplementa.
- **13 · Editorial Revision** — revisão em passes (estrutura → cena → frase → prova). **Roteia pra SL-033** (passes de edição/continuidade) e pra **`auditoria-de-livro` (BOOK-001)** na auditoria pós-escrita de livro.
- **14 · Publication Readiness** — o texto está pronto pro seu destino? (formato, normas da família, direitos, créditos, metadados). Usa o checklist próprio de cada módulo de estilo/família como portão.
- **15 · Learning & Feedback** — fecha o ciclo: correções do usuário aprovadas viram atualização do Authorial DNA (§6) e, quando gerais, candidatas a ajuste desta skill — sempre com aprovação do Felipe. Feedback não aprovado não altera DNA nem skill.

## §4 — Taxonomia literária: os 23 módulos de estilo (`references/estilos/`)

Cada módulo traz: definição e contrato com o leitor · estrutura ponto a ponto · técnicas explícitas numeradas · métrica/ritmo/linguagem · erros proibidos · checklist de entrega · **5 autores-modelo** com obra de referência e técnica documentada convertida em regra.

1. **Poesia lírica** (`poesia-lirica.md`) — o eu e a imagem em estado de concentração: Pessoa, Dickinson, Neruda, Cecília Meireles, Rilke.
2. **Poesia épica/narrativa** (`poesia-epica-narrativa.md`) — o verso longo que carrega mundo e destino: Homero, Virgílio, Dante, Camões, Milton.
3. **Formas fixas e poesia popular** (`formas-fixas-poesia-popular.md`) — soneto, haicai, trova, cordel e slam: a restrição como motor. Petrarca, Bashō, Shakespeare, Patativa do Assaré, Marc Smith.
4. **Conto** (`conto.md`) — a forma curta de efeito único e elipse: Poe, Tchekhov, Machado, Katherine Mansfield, Borges.
5. **Romance** (`romance.md`) — a forma longa total: arco, subtramas e o tempo de uma vida. Flaubert, Machado, Woolf, García Márquez, Toni Morrison.
6. **Novela** (`novela.md`) — entre o conto e o romance: uma linha, um destino, sem gordura. Conrad, Thomas Mann, Clarice Lispector, Rulfo, Melville.
7. **Crônica** (`cronica.md`) — o cotidiano brasileiro em prosa breve com lastro lírico: Rubem Braga, Rachel de Queiroz, Fernando Sabino, Paulo Mendes Campos, Nelson Rodrigues.
8. **Teatro/dramaturgia** (`teatro-dramaturgia.md`) — texto pra ser corpo e voz em cena: Sófocles, Shakespeare, Brecht, Tennessee Williams, Nelson Rodrigues.
9. **Ensaio e artigo de opinião** (`ensaio-opiniao.md`) — o pensamento acontecendo em público: Montaigne, Orwell, Sontag, Didion, Antonio Candido.
10. **Redação dissertativa-argumentativa** (`redacao-dissertativa.md`) — a grade do ENEM como método: Aristóteles, Perelman, Inep, Paulo Freire, Djamila Ribeiro.
11. **Biografia, memórias e autobiografia** (`biografia-memorias.md`) — a vida real com regime de verdade declarado: Agostinho, Carolina Maria de Jesus, Maya Angelou, Isaacson, Zweig.
12. **Não-ficção narrativa / jornalismo literário** (`nao-ficcao-narrativa.md`) — literatura sob proibição de inventar: Wolfe (4 dispositivos), Capote, Talese, Eliane Brum, Kapuściński.
13. **Literatura infantil** (`literatura-infantil.md`) — por faixa etária, com respeito absoluto pela inteligência da criança: Lobato, Sendak, Dr. Seuss, Ruth Rocha, Andersen.
14. **Mistério/policial** (`misterio-policial.md`) — o jogo justo da pista plantada: Poe, Conan Doyle, Christie, Chandler, Rubem Fonseca.
15. **Terror/horror** (`terror-horror.md`) — medo em camadas sobre gente amada: Mary Shelley, Lovecraft, Shirley Jackson, King, Mariana Enriquez.
16. **Ficção científica** (`ficcao-cientifica.md`) — um novum derivado até o fim (mundo sci-fi → SL-031): Asimov, Le Guin, Philip K. Dick, Octavia Butler, Ted Chiang.
17. **Fantasia** (`fantasia.md`) — mundo secundário com consistência interna e custo: Tolkien, Sanderson, Le Guin, C. S. Lewis, Martin.
18. **Romance amoroso** (`romance-amoroso.md`) — o arco da relação e o contrato HEA/HFN: Austen, Emily Brontë, Charlotte Brontë, Nora Roberts, Jorge Amado.
19. **Ficção histórica** (`ficcao-historica.md`) — invenção só nos silêncios do documento: Mantel, Eco, Saramago, Yourcenar, Ana Miranda.
20. **Humor e sátira** (`humor-satira.md`) — a premissa cômica sem piscar e o alvo pra cima: Swift, Twain, Millôr, Verissimo, Sérgio Porto.
21. **Microficção** (`microficcao.md`) — a elipse total em uma respiração: Monterroso, Lydia Davis, Dalton Trevisan, Kafka; Hemingway registrado como **lenda de atribuição** (baby shoes, sem prova documental).
22. **Carta/diário/epistolar** (`carta-diario-epistolar.md`) — o documento endereçado e o não-dito: Sêneca, Kafka, Stoker, Alice Walker, Pessoa.
23. **Canção/letra de música** (`cancao-letra-musica.md`) — **módulo adicionado além do mínimo da ordem v1**: texto pra ser cantado (prosódia, refrão, boca), com critérios que a poesia de página não cobre. Chico Buarque, Dylan, Noel Rosa, Leonard Cohen, Caetano Veloso.

## §5 — Famílias textuais além da literatura (`references/familias/`)

Cada família tem **critérios de qualidade próprios** — nunca avalie um texto pelos critérios de outra família (romance não é artigo científico; documentação não é ensaio). Cada módulo traz contrato, estrutura ponto a ponto, técnicas, erros proibidos, checklist próprio e 5 referências de ofício verificáveis.

1. **Escrita acadêmica/científica** (`escrita-academica-cientifica.md`) — IMRaD, citação e reprodutibilidade. Refs: APA, ABNT, Day & Gastel, Eco, Strunk & White.
2. **Jornalismo/investigação** (`jornalismo-investigacao.md`) — verificação, documento e contraditório. Refs: Woodward & Bernstein, Kovach & Rosenstiel, Caco Barcellos, Elio Gaspari, jornalismo de dados.
3. **Copywriting/publicidade** (`copywriting-publicidade.md`) — efeito mensurável dentro da verdade do produto. Refs: Ogilvy, Hopkins, Schwartz, Cialdini, Copyhackers.
4. **Comunicação empresarial** (`comunicacao-empresarial.md`) — decisão produzida e tempo poupado: BLUF, pirâmide de Minto. Refs: Minto, memorandos Amazon, Strunk & White, Butterick, Duarte.
5. **Roteiro de cinema/TV** (`roteiro-cinema.md`) — plano de filmagem em texto: formato, cena que vira valor. Refs: McKee, Syd Field, Goldman, Snyder, Jorge Furtado.
6. **Roteiro de vídeo e de jogos** (`roteiro-video-jogos.md`) — retenção segundo a segundo; narrativa que sobrevive à agência do jogador. Refs: McKee, Berger, Remedy/Sam Lake, ZA/UM, Schell.
7. **Documentação técnica** (`documentacao-tecnica.md`) — tarefa concluída pelo leitor; modelo Diátaxis. Refs: Procida/Diátaxis, Microsoft Style Guide, Google Style Guide, Tufte, Write the Docs.
8. **Discursos e apresentações** (`discursos-apresentacoes.md`) — texto pro ouvido e pro corpo. Refs: Aristóteles, King Jr., Duarte, Churchill, tradição oral popular brasileira.
9. **Escrita educacional** (`escrita-educacional.md`) — aprendizagem verificável: objetivo observável, exemplo trabalhado, erro comum. Refs: Freire, Vygotsky, Mayer, Sweller, Lobato.
10. **Textos filosóficos** (`textos-filosoficos.md`) — rigor de conceito e argumento: definição, distinção, objeção forte. Refs: Platão, Descartes, Hume, Beauvoir, Wittgenstein.
11. **Comunicação pessoal/profissional** (`comunicacao-pessoal-profissional.md`) — a mensagem como ato social: pedido, recusa, feedback, agradecimento. Refs: Carnegie, Rosenberg, Voss, Grant, Minto.
12. **Adaptação** (`adaptacao.md`) — fidelidade ao efeito entre meios e públicos; **tradução literária → TRAD-001**. Refs: Hutcheon, McKee, prática Jackson/Tolkien, Lobato, Eisenstein.

## §6 — Módulo 03 · Authorial DNA

O DNA é o perfil de escrita **do escritor e do projeto**, consultado antes de produzir qualquer texto e atualizado **somente** por correções aprovadas do usuário (módulo 15). Objetivo declarado: **usar as técnicas dos mestres pra desenvolver a identidade do autor — nunca escrever "como" um autor famoso.** Técnica se aprende; voz não se falsifica.

### DNA semeado — Felipe / Blue Blood (preferências documentadas, 2026-12-03)
- Uso **natural e completo dos artigos** — nada de prosa-telegrama sem artigo onde a língua o pede.
- **Evitar frases de efeito artificiais** — o impacto vem da cena e da consequência, não do aforismo colado.
- **Evitar construções repetitivas típicas de IA** (paralelismo mecânico, estruturas espelhadas em série, conectivos em rodízio).
- **Profundidade psicológica preservada** — interioridade e motivação não se sacrificam por ritmo.
- **Gatilhos emocionais de capítulo planejados** — cada capítulo tem objetivo emocional declarado no planejamento (módulo 07).
- **Não revelar mistérios antes da hora** — a dosagem de revelação segue o blueprint; o texto provoca a pergunta, não a responde fora de época.
- **Respeitar cânone e blueprints** — fato estabelecido em livro anterior ou no cânone é lei (módulo 12); divergência só com decisão do Felipe.
- **Coerência entre os livros da saga** — a série é um organismo: voz, regras do mundo e arcos atravessam volumes.
- **Exposição científica sem didatismo excessivo** — ciência por uso e consequência, nunca aula disfarçada de diálogo.
- **Equilíbrio acontecimento × consequência** — todo evento relevante cobra seu preço em cena posterior; nada acontece de graça.

### Como o DNA cresce
Correção do Felipe aprovada → registra-se a regra no DNA do projeto (com data) → aplica-se dali em diante sem precisar ser repetida. Correção pontual ("só neste texto") NÃO entra no DNA.

## §6.1 — Núcleo universal de ofício (vale pra todos os módulos)
1. **Voz e ponto de vista são decisões, não acidentes** — declare-os na classificação (§2) e sustente-os.
2. **Imagem concreta antes de abstração** — o leitor sente o que pode ver/ouvir/tocar; conceito sem âncora sensorial é névoa.
3. **Ritmo é sintaxe** — varie tamanho de frase e de parágrafo com intenção; uniformidade é o som da máquina.
4. **Mostrar vs. contar** — mostre o que deve ser vivido (emoção, virada, caráter); conte o que deve ser atravessado (tempo, logística, contexto). Contar bem é técnica, não pecado.
5. **Abertura promete; fecho paga** — a primeira unidade instala a pergunta ou o efeito; a última o resolve ou o transforma.
6. **Anti-clichê e anti-genericidade** — texto sem especificidade sensorial, sem risco e sem uma frase que só este autor escreveria = **reescrever**, não polir.
7. **O cânone do usuário manda** — em projeto do usuário, cânone e decisões dele vencem qualquer regra desta skill, inclusive as dos mestres.
8. **Limite ético** — técnicas documentadas, sim; falsificar autoria (escrever "como" autor vivo, assinar estilo alheio), não. Fato verificável não se inventa em nenhuma família não-ficcional.

## §6.2 — Módulo 11 · Human Prose (tabela de revisão)

Aplicar na passagem de revisão de TODO texto. Avaliar **contexto, intenção, ritmo e função** — esta tabela **não é uma lista de palavras proibidas**, e **detectores de IA não são prova de autoria** (declarado: nenhum detector decide se um texto é humano; a revisão é editorial, não forense).

| Vício detectado | Ação editorial |
|---|---|
| Frases simétricas demais / paralelismo mecânico | Variar estruturas: quebrar o espelho, mudar a ordem, misturar comprimentos |
| Artigos faltando (prosa-telegrama) | Corrigir a naturalidade: restituir os artigos que a língua pede |
| Metáforas repetitivas / imagem reciclada no mesmo texto | Eliminar a redundância: uma imagem forte por ideia; a segunda ocorrência sai ou muda |
| Frase de efeito gratuita | Substituir por ação ou observação concreta que produza o efeito sem declará-lo |
| Diálogo expositivo (personagem conta o que ambos sabem) | Converter em subtexto: conflito, desvio, o não-dito trabalhando |
| Emoção explicada demais ("ela estava muito triste") | Trocar por comportamento e percepção: o gesto, o detalhe que ela nota, o que ela faz |
| Parágrafos uniformes (mesmo tamanho, mesmo ritmo) | Diversificar o ritmo: parágrafo de uma frase onde pesa; bloco denso onde acumula |
| Personagens com a mesma voz | Individualizar vocabulário, sintaxe e silêncios de cada um |
| Adjetivação excessiva | Precisão: um substantivo exato e um verbo forte no lugar de três adjetivos |
| Encerramentos previsíveis (moral, resumo, "e assim...") | Variar a resolução: imagem final, gesto, frase que abre em vez de fechar |

## §7 — Módulo 04 · Technique Library (índice)

Biblioteca completa em `references/tecnicas.md` — 15 cartões no formato: descrição · fonte · aplicação · contraindicações · exemplo original (criado pra skill) · critérios de avaliação. **Regra de ouro: aprender a técnica ≠ reproduzir a voz.**

| # | Técnica | Fonte-autor | Uso primário |
|---|---|---|---|
| T01 | Unidade de efeito | Poe | conto, terror, microficção |
| T02 | Iceberg / omissão | Hemingway | conto, romance, diálogo |
| T03 | Economia e preparação ("arma") | Tchekhov | toda ficção narrativa |
| T04 | Profundidade histórica do universo | Tolkien | fantasia, sci-fi, histórica |
| T05 | Consequências sociais da tecnologia | Asimov | sci-fi |
| T06 | Ecologia-poder-sistemas | Herbert | sci-fi, fantasia, épica |
| T07 | Antropologia cultural | Le Guin | sci-fi, fantasia |
| T08 | Ciência como tensão | Crichton | sci-fi, thriller |
| T09 | Extraordinário no cotidiano | García Márquez | romance, conto, crônica |
| T10 | Ironia e narrador | Machado de Assis | romance, crônica, ensaio |
| T11 | Interioridade / fluxo | Clarice Lispector | romance, novela, conto |
| T12 | Inventividade linguística | Guimarães Rosa | romance, conto, poesia |
| T13 | Tensão e cotidiano | King | terror, romance, suspense |
| T14 | Clareza e crítica | Orwell | ensaio, opinião, não-ficção |
| T15 | Distribuição de pistas | Christie | mistério/policial |

Os módulos de estilo trazem, além dos cartões, os 5 autores-modelo de cada tipo com suas técnicas convertidas em regra — a biblioteca cresce por eles.

## §8 — Fluxo operacional (a ordem de trabalho)

1. **Intent Router + Context Recovery** (módulo 01) — intenção, contexto, o que já é conhecido; pergunta só o que falta.
2. **Authorial DNA** (03) — consultar o DNA do escritor/projeto.
3. **Literary Taxonomy** (02) — classificar nas 9 dimensões; escolher módulos de estilo/família.
4. **Technique Library** (04) — selecionar os cartões de técnica da tarefa.
5. **Project Canon** (12) — levantar os fatos e regras do projeto que vinculam este texto (→ SL-033/SL-031).
6. **Planejamento editorial** — blueprint da unidade: estrutura, objetivos emocionais (07), personagens (06), ritmo (10).
7. **Produção** — escrever, ativando seletivamente as skills especializadas (SL-029 na arquitetura; departamentos conforme o caso).
8. **Human Prose** (11) — passagem de naturalidade pela tabela §6.2.
9. **Continuity Audit** (12) — conferir cânone, cronologia e nomes (→ SL-033).
10. **Literary Quality** — checklist do módulo de estilo/família marcado item a item.
11. **Fact Checking** — todo fato verificável conferido (obrigatório nas famílias não-ficcionais; na ficção, nos fatos reais usados).
12. **Correção/validação** — passes finais (→ SL-033; livro → BOOK-001).
13. **Entrega** — no formato do §9.
14. **Feedback** (15) — correções aprovadas alimentam o Authorial DNA; a skill aprende pelo DNA, não por improviso.

## §9 — Formato de saída obrigatório

Antes do texto, **declarar**:
- **Classificação dimensional** (formato × gênero × subgênero × tom × voz × perspectiva × estrutura × público × finalidade — só as dimensões pertinentes);
- **Método:** módulos funcionais ativados + módulo(s) de estilo/família + cartões de técnica aplicados;
- **Premissas assumidas** pelo contexto (o que não foi perguntado e por quê);
- **Extensão e estrutura previstas.**

Depois do texto, **nota de conformidade**: o checklist do módulo aplicável, item a item marcado (✓/✗ com justificativa do ✗), + desvios declarados do plano.

## §10 — Homologação (checklist do parecer, 2026-12-03)

> **Um único uso NÃO homologa a skill universal.** Homologação é processo com Felipe, em projetos reais. **Laboratório oficial de validação: *A Herança da Terra* (Blue Blood, Livro I).** Status permanece **DOCUMENTED** até o processo concluir.

- [ ] 1. Verificar as fontes de todas as técnicas (cartões e autores-modelo) contra as obras citadas
- [ ] 2. Auditar duplicações com as skills existentes (SL-029, SL-031, SL-033, BOOK-001, TRAD-001) — roteamento sem reimplementação
- [ ] 3. Testar poesia e formas fixas (produção real avaliada pelo Felipe)
- [ ] 4. Testar ficção longa (capítulo de saga com cânone ativo)
- [ ] 5. Testar não-ficção (biografia/narrativa com fact-check)
- [ ] 6. Testar escrita comercial e técnica (copy + documentação, pelos critérios próprios)
- [ ] 7. Testar recuperação de contexto (projeto conhecido sem perguntas redundantes)
- [ ] 8. Testar preservação da voz (DNA aplicado; nenhuma imitação de autor famoso)
- [ ] 9. Testar continuidade (auditoria de cânone sem furos)
- [ ] 10. Testar revisão sem descaracterizar (Human Prose preservando a voz do autor)
- [ ] 11. Medir consumo de tokens (carga seletiva funcionando: tarefa simples não carrega a skill inteira)
- [ ] 12. Validar em projetos reais, com o laboratório oficial *A Herança da Terra*

## §11 — Roteamento (departamentos — nunca reimplementar)

| Necessidade | Skill |
|---|---|
| Estrutura de história longa | `story-structure` (SL-029) |
| Mundo e cânone sci-fi | `sci-fi-worldbuilding` (SL-031) |
| Edição e continuidade | `book-editing-continuity` (SL-033) |
| Auditoria pós-escrita de livro | `auditoria-de-livro` (BOOK-001) |
| Tradução literária | `traducao-de-livros` (TRAD-001) |

## §12 — Fontes principais

Poe, resenha de Hawthorne (*Graham's*, 1842) e "The Philosophy of Composition" (1846) · Tchekhov, carta a Lazarev (1 nov. 1889); recordações de Gurlyand (1904) e Shchukin (1911) como atribuições de terceiros · Hemingway, *Death in the Afternoon* (1932), cap. 16 · King, *On Writing* (2000) e *Danse Macabre* (1981); Quiller-Couch (1916) pela atribuição correta de "kill your darlings" · Tolkien, "On Fairy-Stories" (1939/1947) · Sanderson, "Sanderson's Laws of Magic" (brandonsanderson.com) · Wolfe, *The New Journalism* (1973) · Inep, *Cartilha do Participante — A Redação do ENEM* (competências C1–C5) · McKee, *Story* (1997) · Procida, *Diátaxis Framework* · Kovach & Rosenstiel, *The Elements of Journalism* (2001) · Hutcheon, *A Theory of Adaptation* (2006) · Minto, *The Pyramid Principle* (1985) · tradição crítica e de ofício de cada gênero, conforme registrado nos cartões de técnica e nos módulos.
