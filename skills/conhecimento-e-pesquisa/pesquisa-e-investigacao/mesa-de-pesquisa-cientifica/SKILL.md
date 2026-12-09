# SKILL-HERMES-PESQ-001 — Mesa de Pesquisa Científica (consenso · mapa · fonte primária)

- **ID:** SKILL-HERMES-PESQ-001
- **Versão:** 1.0 (2026-12-04)
- **Status:** TESTED (2026-12-08, programa horário de testes: funil completo em varredura rápida sobre claim real do Hercules Hub — creatina + treino de resistência — com ficha de claim entregue, 2 textos completos PMC lidos além do abstract, COI do position stand declarado na ficha e QC 19/19; evidência em ~/workspace/skill-testing/mesa-de-pesquisa-cientifica-test/REPORT.md + FICHA.md)
- **Fonte:** cinco ferramentas de pesquisa acadêmica assistida da lista citada (Elicit, Consensus, Semantic Scholar, Connected Papers, SciSpace), combinadas sob a disciplina de evidência do Olympus (fonte primária ou não é fato).

## Propósito
Responder "o que a ciência realmente diz sobre X?" com **funil de literatura**: primeiro o consenso, depois o mapa do campo, depois a varredura ampla, e sempre terminar na **fonte primária aberta e lida** — nunca no resumo de uma IA. A saída não é um texto bonito: é uma **ficha de claim** dizendo o que pode ser afirmado, o que não pode, e com qual citação.

## Quando usar (gatilho)
- Claim de saúde, treino, nutrição, longevidade ou performance que pode virar conteúdo do Hercules Hub ou decisão do Felipe (complementa a `nutricao-baseada-em-evidencias`, que responde perguntas de nutrição; esta mesa serve a qualquer tema e entrega a ficha de claim).
- Claim técnico/científico em material de criador do Radar antes de entrar numa skill ou num post.
- Pergunta dos cursos (Economia, Aviação, Conhecimentos Gerais) que exige literatura, não opinião.
- Comparar o que dois lados de um debate científico realmente sustentam, com fontes dos dois lados.

## Quando NÃO usar
- Pergunta factual simples que a documentação oficial ou uma busca comum resolve (não gastar o funil à toa).
- Conselho médico individual: a mesa informa literatura; aplicação individual é do profissional responsável (mesma trava da skill de nutrição).
- Como substituto de ler o estudo: resumo de IA (SciSpace/Elicit) é rascunho de leitura, nunca a citação final.
- Fontes piratas (Sci-Hub, LibGen, Anna's Archive) pra obter paywall: fora de qualquer procedimento do Olympus. Artigo inacessível se declara inacessível.

## Ferramentas e permissões
- **consensus.app** — ponto de partida do consenso: respostas montadas a partir de artigos revisados por pares, com contagem de estudos a favor/contra. Leitura; plano gratuito limitado.
- **connectedpapers.com** — mapa visual do campo: artigo-semente → rede de trabalhos relacionados, o que veio antes e o que derivou. Leitura.
- **semanticscholar.org** — varredura ampla gratuita (busca, citações, TLDRs). Leitura.
- **elicit.com** — extração estruturada de vários artigos (pergunta → tabela de estudos com métodos e resultados). Leitura; gratuito limitado.
- **scispace.com** — leitura assistida de artigo aberto (explicação de trechos, tabelas, métodos). Apoio de leitura, nunca fonte.
- **Permissões:** só leitura e consulta pública. Sem login em nome do Felipe, sem plano pago, sem upload de manuscrito dele sem aprovação.

## Entradas
- **Pergunta** formulada como afirmação testável ("suplemento X melhora Y em população Z?"), não como tema solto.
- **Destino do resultado:** conteúdo do Hub, skill, decisão pessoal, aula — muda o rigor exigido e o formato da ficha.
- **Prazo/escopo:** varredura rápida (consenso + 3 fontes) ou profunda (mapa + tabela de estudos).

## Saídas
- **Ficha de claim:** (1) pergunta; (2) classificação do consenso — `CONSENSO FORTE` / `DEBATIDO` / `EVIDÊNCIA FRACA` / `SEM EVIDÊNCIA`; (3) afirmação permitida (a frase que pode ser dita, com o grau de certeza); (4) afirmação proibida (o exagero que a fonte não sustenta); (5) citações primárias abertas e lidas (autor, ano, periódico, link/DOI); (6) lacunas e conflitos de interesse conhecidos.
- **Mapa do campo** (quando varredura profunda): artigo-semente, os 3–5 trabalhos centrais e a linha de derivação.

## Procedimento
### Etapa 1 — Formular a pergunta
Transformar o tema numa pergunta testável com população, intervenção/exposição e desfecho. Pergunta vaga volta pro Felipe antes de gastar busca.

### Etapa 2 — Consenso primeiro
Consensus: registrar a direção do consenso e a contagem de estudos. Divergência forte já classifica o tema como DEBATIDO e muda o tom de tudo que sair daqui.

### Etapa 3 — Mapa do campo
Connected Papers a partir do artigo mais citado/relevante: identificar os trabalhos centrais e se o "estudo famoso" citado por criadores é o centro do campo ou um ponto fora da curva.

### Etapa 4 — Varredura e extração
Semantic Scholar (amplitude, gratuito) e Elicit (tabela de estudos: método, amostra, resultado). Registrar tipo de estudo de cada um — revisão sistemática/meta-análise pesa mais que estudo isolado; estudo em animal/in vitro não vira claim de humano.

### Etapa 5 — Fonte primária ou não é fato
Abrir e ler pelo menos as 2–3 fontes primárias que sustentam a ficha (métodos e resultados, não só o abstract). SciSpace pode ajudar a destrinchar, mas a citação é do artigo. Artigo atrás de paywall sem acesso = declarado, nunca contornado por fonte pirata.

### Etapa 6 — Ficha de claim
Montar a saída no formato padrão, com a frase permitida escrita no grau de certeza que a evidência paga — nem um degrau acima.

## Travas de evidência (invioláveis)
- **Abstract não é prova:** claim citado exige métodos/resultados lidos.
- **Correlação não é causa**, e estudo isolado não derruba consenso (nem o confirma).
- **Preprint se rotula preprint**; retratação verificada derruba a fonte na hora.
- **Resumo de IA não se cita:** Elicit/SciSpace/Consensus orientam a busca; a ficha cita artigos.
- **Conflito de interesse** de estudo financiado pela indústria interessada entra na ficha, sempre.
- **Número sem fonte não entra:** toda quantidade da ficha aponta pra uma citação primária.

## Checklist da pesquisa
- [ ] Pergunta testável formulada (população, exposição, desfecho)
- [ ] Consenso consultado e classificação registrada
- [ ] Mapa do campo feito (varredura profunda) ou dispensa justificada
- [ ] Tipos de estudo registrados (meta-análise × isolado × animal/in vitro)
- [ ] 2–3 fontes primárias abertas e lidas além do abstract
- [ ] Afirmação permitida × proibida escritas na ficha
- [ ] Lacunas, paywalls e conflitos de interesse declarados

## Critérios de aceite
- Toda ficha termina com classificação do consenso e pelo menos uma citação primária lida (ou a declaração explícita de que não há fonte acessível).
- Nenhuma trava violada; nenhum claim acima do grau da evidência.

## Limites
- As ferramentas indexam melhor o inglês e as ciências biomédicas; literatura em português e temas fora do eixo biomédico rendem menos — declarar quando a varredura for pobre.
- Consensus/Elicit têm cotas gratuitas; varredura profunda pode precisar de sessões separadas.
- A mesa classifica evidência; não decide pelo Felipe nem substitui o profissional da área quando a aplicação é individual.

## Teste de homologação
Primeira pergunta real do Felipe (um claim do Hub, do Radar ou dos cursos) respondida por este funil, com ficha de claim entregue e fontes primárias lidas. Passando, a skill sobe pra TESTED com a evidência registrada; falhando, o ajuste entra no changelog antes de qualquer promoção.

## Fontes (2026-12-04)
- Lista de origem: "50 sites úteis" — post de @linojpx (Lino Yt) no Threads, 2026-12-03, carrossel creditado a @dicascomluciano; itens usados: #34 Elicit, #35 Consensus, #36 Connected Papers, #37 Semantic Scholar, #38 SciSpace.
- Natureza de cada ferramenta conforme sua página pública oficial (consulta gratuita com limites, sem login pra uso básico).

## Evidências de homologação
- **2026-12-08 — TESTED:** pesquisa real executada por este funil (varredura rápida): pergunta testável sobre creatina monohidratada + treino de resistência; consenso registrado com contagens (agregador público, com ressalva de que consensus.app não foi operado com login); mapa reconstruído por linhagem de citações com dispensa justificada do grafo interativo; fontes primárias abertas e lidas além do abstract — Kreider et al. 2017 (JISSN, DOI 10.1186/s12970-017-0173-z, PMC5469049, incl. Funding/Competing interests) e Chilibeck et al. 2017 (OAJSM, DOI 10.2147/OAJSM.S123529, PMC5679696, métodos/resultados/sensibilidade), Harris et al. 1992 como raiz do campo; ficha com classificação CONSENSO FORTE, afirmação permitida ancorada em +1,37 kg [0,97–1,76], afirmações proibidas, lacunas e COI; QC por script 19/19. Entregável: ~/workspace/skill-testing/mesa-de-pesquisa-cientifica-test/FICHA.md; relatório: ~/workspace/skill-testing/mesa-de-pesquisa-cientifica-test/REPORT.md.

## Changelog
- **v1.0 (2026-12-04):** criação da skill (ideia nº 1 da seleção feita a partir da lista dos 50 sites, aprovada pelo Felipe). Nasce DOCUMENTED.
- **2026-12-08:** promovida a TESTED pelo programa horário de testes (evidência acima). Sem espelho em ~/workspace/skill-repo/ para esta skill — verificado nesta rodada.
