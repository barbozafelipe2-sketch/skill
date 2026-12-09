# SKILL-HERMES-BOOK-001 — Auditoria de Livro (originalidade · potencial de marketing · cirurgias críticas)

- **ID:** SKILL-HERMES-BOOK-001
- **Versão:** 1.2 (2026-12-08 — revisão Athena; histórico anterior preservado nos commits)
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada; vira TESTED após a primeira auditoria real executada com este procedimento e evidência registrada)
- **Fonte:** pedido do Felipe de 2026-12-03 ("o laboratório de skill tem que preparar uma skill de auditoria de livro quanto a originalidade, potencial de marketing, uma auditoria crítica que aponta exatamente as cirurgias a ser feitas, onde ser feitas") + base obrigatória definida por ele: 5 livros, 5 websites e 5 métodos de escritores renomados, todos verificados em fonte primária/confiável em 2026-12-03 (ver seção Fontes).

## Propósito
Auditar um livro ou manuscrito em **três frentes** e entregar um relatório único, acionável:

1. **ORIGINALIDADE** — o que é genuinamente novo vs. derivado: premissa, mundo, voz, estrutura; comparação com títulos comparáveis (comps) do mesmo gênero; riscos de clichê e de semelhança excessiva.
2. **POTENCIAL DE MARKETING** — posicionamento, gancho de uma frase, público, categoria, comps comerciais, vendabilidade da premissa e da capa/sinopse, elementos compartilháveis (cenas/frases que viram conteúdo).
3. **AUDITORIA CRÍTICA CIRÚRGICA** — a frente central: lista numerada de **cirurgias**, cada uma com localização exata, diagnóstico, prescrição concreta, gravidade e o método-fonte que a justifica.

A auditoria **aponta e prescreve**; ela não reescreve o livro. Cada afirmação do relatório precisa apontar pra um trecho, uma cena ou um dado — nada de impressão vaga ("o ritmo é lento") sem localização e evidência.

## Quando usar (gatilho)
- Ao avaliar um manuscrito próprio ou de terceiro antes de publicar, lançar ou investir em revisão profissional.
- Ao decidir se um livro tem diferenciação real no seu gênero e potencial comercial defensável.
- Ao preparar a pauta de uma revisão editorial (o relatório vira o plano de trabalho do editor/autor).
- Ao auditar um livro já publicado pra diagnosticar por que não vende ou não engaja (as frentes 2 e 3 se aplicam; a frente 1 vira diagnóstico de posicionamento).

## Quando NÃO usar
- Pra **reescrever** o manuscrito — esta skill diagnostica e prescreve; a execução das cirurgias é trabalho separado (autor/editor).
- Pra parecer jurídico sobre plágio ou infração de direitos — a frente de originalidade é **avaliação comparativa editorial**, não parecer legal nem garantia.
- Com apenas sinopse ou primeiros capítulos, **sem declarar** que é auditoria parcial (ver Limites).
- Pra não-ficção técnica/manual sem narrativa: as frentes 1 e 2 se aplicam parcialmente; a frente 3 (cenas, valor, promessas) é desenhada pra narrativa — declarar a adaptação.

## Ferramentas e permissões
- **Ferramentas:** leitura de arquivos locais (docx/md/txt) e do Google Drive/Docs quando o manuscrito estiver lá; busca web para montar e conferir os comps (nunca de memória); planilha ou tabela markdown pro mapa de cenas.
- **Permissões:** esta skill **nunca edita o manuscrito** — só lê e produz o relatório em arquivo separado. Subir o relatório pro Drive/GitHub ou enviá-lo a terceiros exige aprovação do autor do livro (ou do Felipe, quando o livro for dele). Manuscrito de terceiro é material confidencial: não citar trechos fora do relatório entregue ao solicitante.

## Entradas
- **Manuscrito:** texto completo (preferencial) ou por capítulos, em arquivo legível (docx, md, txt, Google Doc). Sem o texto, não há auditoria cirúrgica — só análise de premissa/sinopse, e o relatório deve dizer isso na capa.
- **Metadados obrigatórios:** título (mesmo provisório), gênero e subgênero, público-alvo declarado, formato pretendido (romance, série, não-ficção narrativa), estágio (rascunho, revisado, publicado).
- **Metadados desejáveis:** comps que o autor tem em mente ("quero ser lido como X encontra Y"), capa e sinopse/contracapa atuais (pra frente 2), restrições do autor (o que ele NÃO quer mudar — registradas, mas não vetam cirurgias: viram observação na prescrição).
- **Contexto do ecossistema do Felipe (quando o livro for dele):** cânone e documentos do projeto (ex.: na saga Blue Blood, CÂNONE GERAL e BLUEPRINT vigentes) entram como restrição de mundo — cirurgia que viola cânone declarado precisa ser marcada como tal, não prescrita em silêncio.

## Saídas — o relatório de auditoria (formato fixo)
Um único documento com as seções, nesta ordem:

0. **Capa da auditoria** — livro, autor, gênero, estágio, cobertura (completo/parcial: capítulos lidos), data, versão da skill.
1. **Veredito em 5 linhas** — uma frase por frente + a cirurgia nº 1 (a mais grave) nomeada.
2. **Frente 1 — Originalidade:** mapa de diferenciação (premissa/mundo/voz/estrutura: novo, derivado, clichê — com evidência), tabela de comps editoriais, riscos nomeados.
3. **Frente 2 — Potencial de marketing:** posicionamento proposto, gancho de uma frase (e 2 alternativas), público e categoria, comps comerciais, auditoria de capa/sinopse, inventário de elementos compartilháveis.
4. **Frente 3 — Cirurgias:** lista numerada ordenada por gravidade (ver formato da cirurgia abaixo), com o mapa de cenas como anexo de referência.
5. **Anexos:** mapa de cenas completo; registro de promessas (Sanderson); tabela de comps usada nas frentes 1 e 2.

### Formato obrigatório de cada cirurgia
```
CIRURGIA NN — <título curto do problema>
- Localização: capítulo X, cena Y (trecho de abertura/fala que ancora a cena; página/posição quando houver)
- Diagnóstico: o que está errado e por que prejudica o leitor/o livro (com evidência do texto)
- Prescrição: a correção concreta — cortar, mover, reescrever o quê, fundir cenas, antecipar/postergar, descompactar trecho Z
- Gravidade: ESTRUTURAL | PROSA | RITMO (estrutural = arquitetura/promessa/valor; prosa = frase/parágrafo; ritmo = distribuição/velocidade)
- Método-fonte: qual dos 5 métodos (ou qual livro/fonte) fundamenta esta cirurgia
- Esforço estimado: baixo | médio | alto
- Pós-operatório: como verificar que a cirurgia funcionou (o que reler/conferir depois da execução — ex.: nova carga da cena, promessa paga no cap. X)
```
O relatório é salvo como arquivo próprio na pasta do projeto do livro, nomeado `auditoria-<slug-do-livro>-<AAAA-MM-DD>.md` — nunca dentro do arquivo do manuscrito.

## Procedimento

### Etapa 1 — Leitura estrutural (o livro inteiro, sem caneta)
1. Ler o manuscrito completo marcando apenas: onde você quis parar de ler, onde acelerou, onde se emocionou. Essas marcas viram hipóteses pras etapas seguintes — nunca conclusões sozinhas.
2. Extrair a **ideia controladora** (McKee): a frase causal "[valor] acontece/prevalece porque [meio]" que o clímax prova. Se não der pra formular, isso já é a Cirurgia 01 candidata (gravidade estrutural).
3. Extrair a **promessa central** (Sanderson): o que o capítulo 1 promete em tom, história, personagem/conflito e estrutura — é contra ela que o resto será medido.

### Etapa 2 — Mapa de cenas (a planilha da auditoria)
Construir a tabela cena a cena (modelo Story Grid), uma linha por cena:
- nº, capítulo, POV, nº de palavras (aprox.), evento em uma frase;
- **valor em jogo e carga** na abertura e no fecho (+/−) — cena que termina na mesma carga em que começou é suspeita (McKee/Coyne);
- **Cinco Mandamentos** (Coyne): incidente incitante, complicação progressiva/turning point, crise (dilema real), clímax (a escolha em ação), resolução — marcar o que falta;
- **função** (Vonnegut, regra 4): a cena revela personagem, avança a ação, ambos ou nenhum;
- **promessas**: abre/mantém/paga alguma promessa (Sanderson).
O mapa é a evidência-mãe do relatório: toda cirurgia estrutural ou de ritmo cita linhas dele.
**Regra de escala:** em livros muito longos (acima de ~150 mil palavras), o mapa de cenas continua integral pras frentes estrutural e de ritmo, mas as cirurgias de PROSA podem ser levantadas por amostragem declarada (capítulo 1, um capítulo do meio, o capítulo do clímax + busca de padrões recorrentes no texto todo) — a amostragem usada é declarada na capa do relatório.

### Etapa 3 — Auditoria de originalidade (Frente 1)
1. **Decompor a obra em 4 camadas** — premissa, mundo/sistema, voz, estrutura — e classificar cada uma: NOVO (não encontrado nos comps), DERIVADO (variação reconhecível de algo existente), CLICHÊ (solução padrão do gênero sem torção própria). Exigir evidência: pra cada "novo", dizer novo **em relação a quê**; pra cada "derivado", nomear a fonte provável.
2. **Montar os comps editoriais** (3–6 títulos do mesmo gênero/público, recentes e clássicos): o que cada um faz na camada analisada e onde o manuscrito se distancia ou se cola. Referência de método pra comps: o guia de comps de Jane Friedman (janefriedman.com) — comp bom é recente, do mesmo público e comparável em promessa, não só em tema.
3. **Teste do clichê por camada:** listar os 5 movimentos mais previsíveis do gênero e checar quantos o manuscrito executa sem torção. Gênero não é defeito — executar a **cena obrigatória** do gênero é esperado (Coyne); o defeito é executá-la **sem assinatura**.
4. **Risco de semelhança excessiva:** se alguma camada (premissa, mundo, personagem central, reviravolta) for substancialmente idêntica à de um comp nomeável, registrar como RISCO ALTO com a comparação lado a lado. Registrar também o que é **coincidência de gênero** (não é risco) vs. **derivação específica** (é risco).
5. Saída da frente: mapa de diferenciação + veredito de originalidade em 3 níveis por camada — sem nota única pro livro inteiro. **Rúbrica dos níveis (obrigatória, pra o veredito não virar gosto):** FORTE = a camada não tem equivalente direto nos comps auditados E a torção própria é nomeável em uma frase; SUFICIENTE = base reconhecível do gênero, mas com torção própria clara e sustentada ao longo do livro; FRÁGIL = execução padrão do gênero, sem torção nomeável, ou torção que aparece uma vez e some.

### Etapa 4 — Auditoria de potencial de marketing (Frente 2)
1. **Posicionamento (Holiday):** completar a fórmula "Isto é um ___ que faz ___ para ___. Isso ajuda as pessoas a ___." Se a frase não sair do manuscrito sem forçar, o problema é do livro ou da sinopse — registrar qual dos dois. Aplicar o teste das três escalas: uma frase, um parágrafo, uma página (Holiday, *Perennial Seller*, parte II).
2. **Gancho de uma frase:** escrever o gancho principal + 2 alternativas, cada um testado contra: diz o que é, pra quem é, e o que tem de diferente (liga com a Frente 1 — gancho que promete o que a originalidade não sustenta é propaganda enganosa e vira cirurgia).
3. **Público e categoria:** público primário nomeável (não "jovens e adultos"), categoria de prateleira/loja onde o livro compete, e a categoria que ele poderia **possuir** (Holiday: possuir uma categoria vale mais que disputar uma lotada).
4. **Comps comerciais** (diferentes dos editoriais da Frente 1 quando necessário): 3–5 títulos com vendas/público comparáveis, usados pra prometer mercado — com a ressalva honesta de que comp comercial é argumento de posicionamento, não previsão de vendas.
5. **Capa e sinopse:** auditar contra o gênero (a capa comunica gênero+tom em 2 segundos de thumbnail?), contra a promessa (a sinopse vende a promessa central da Etapa 1?) e contra os comps (parece pertencer à mesma prateleira?). Recursos de apoio: guias de capa/descrição do BookBub Insights e do Kindlepreneur.
6. **Inventário de compartilháveis:** cenas, frases e imagens do livro que viram conteúdo (posts, shorts, cortes) sem spoiler destrutivo. Livro sem nenhum compartilhável nomeável tem custo de marketing maior — registrar como achado, com os 3–5 candidatos mais fortes quando existirem.
7. **Teste perene (Holiday):** o apelo depende de moda do momento ou de tema/emoção durável? Registrar o que envelhece rápido no posicionamento atual.
8. **Veredito da frente:** potencial ALTO | MÉDIO | BAIXO, sempre decomposto nos 4 sub-itens que o sustentam (gancho, categoria/comps, capa/sinopse, compartilháveis) — veredito sem decomposição não entra no relatório. BAIXO em gancho ou em compartilháveis vira cirurgia na Frente 3, não só observação.

### Etapa 5 — Cirurgias (Frente 3, a auditoria crítica cirúrgica)
Gerar as cirurgias a partir das evidências das Etapas 1–4, aplicando os métodos como instrumentos de diagnóstico (cada cirurgia cita o seu). **São 5 métodos de escritores renomados** (King, McKee, Vonnegut, Sanderson, Palahniuk) **+ os instrumentos dos livros-base** (Coyne/Story Grid na estrutura, Browne & King na prosa, Holiday no marketing) — não confundir as duas listas: a base é 5 livros + 5 sites + 5 métodos, e Coyne entra como livro, não como sexto método.

| Método | O que ele detecta | Cirurgia típica |
|---|---|---|
| **McKee** — carga de valor + ideia controladora | cena que não vira (carga igual no início e no fim); cena que não serve à ideia controladora | cortar a cena, ou reescrevê-la pra virar o valor; realinhar/remover fio que contradiz a ideia controladora |
| **Coyne / Story Grid** — Cinco Mandamentos + planilha | cena sem crise real, sem clímax ou sem resolução; cena obrigatória do gênero ausente ou sem assinatura | reconstruir a cena com o mandamento faltante; inserir/reforçar a cena obrigatória |
| **King** — 2ª versão = 1ª − 10% + kill your darlings | gordura mensurável: trechos que não são a história; o trecho amado que não serve ao livro | corte quantificado por capítulo (meta %); remoção do darling nomeado, com o motivo |
| **Vonnegut** — 8 regras (regra 4 à frente) | frase/cena que não revela personagem nem avança a ação; começo longe demais do fim; personagem sem desejo | cortar ou fundir a cena; antecipar o início; dar desejo explícito ao personagem |
| **Sanderson** — Promise, Progress, Payoff | promessa aberta e nunca paga; meio sem sinalização de progresso (onde o leitor abandona); payoff diferente da promessa | pagar, plantar melhor ou remover a promessa; inserir marcos de progresso; realinhar o payoff |
| **Palahniuk** — proibição dos thought verbs | abstração contada em vez de mostrada: "sabia", "percebeu", "queria", "amava" sem evidência física | descompactar o trecho em detalhe sensorial/ação que deixe o leitor concluir (prescrever o trecho exato e o tipo de evidência que falta) |

Regras da lista de cirurgias:
1. **Ordenar por gravidade:** estruturais primeiro, depois ritmo, depois prosa. Dentro da mesma gravidade, pela ordem em que aparecem no livro.
2. **Localização exata ou não entra:** cirurgia sem capítulo/cena/trecho identificável volta pra Etapa 2 — impressão sem endereço não é cirurgia, é resenha.
3. **Prescrição executável:** "melhorar o diálogo" não é prescrição; "cortar as 3 falas expositivas da cena 2 do cap. 4 e mover a informação X pra ação Y" é.
4. **Teto prático:** se a lista passar de ~25 cirurgias, agrupar as de prosa recorrentes em cirurgias-padrão ("padrão thought verb — 14 ocorrências; tratar globalmente; exemplos nas linhas…"), mantendo as estruturais individuais.
5. Cada cirurgia registra **esforço estimado** — o autor decide a ordem de execução; a auditoria decide a ordem de importância.

### Etapa 6 — Relatório final e conferência
1. Montar o relatório no formato fixo das Saídas, com o veredito de 5 linhas escrito **por último** (ele resume, não precede, a análise).
2. Rodar o checklist de verificação (abaixo) e corrigir o que faltar antes de entregar.
3. Entregar o relatório como documento (md/docx) ao solicitante, com o mapa de cenas anexo. Não aplicar nenhuma cirurgia ao manuscrito nesta skill.

## Checklist de verificação (antes de entregar o relatório)
- [ ] Cobertura declarada na capa (completo ou parcial — capítulos lidos nomeados).
- [ ] Ideia controladora e promessa central formuladas (ou a ausência delas é a Cirurgia 01).
- [ ] Mapa de cenas cobre 100% das cenas do material lido, com carga de valor e Cinco Mandamentos por cena.
- [ ] Frente 1 classifica as 4 camadas (premissa/mundo/voz/estrutura) com evidência e comps nomeados — nenhum "original" sem "em relação a quê".
- [ ] Riscos de clichê e de semelhança nomeados separadamente (gênero ≠ derivação).
- [ ] Frente 2 tem: posicionamento na fórmula, gancho + 2 alternativas, público nomeável, categoria, comps comerciais, auditoria de capa/sinopse, inventário de compartilháveis.
- [ ] Toda cirurgia tem os 7 campos do formato (localização, diagnóstico, prescrição, gravidade, método-fonte, esforço, pós-operatório).
- [ ] Cirurgias ordenadas por gravidade; nenhuma sem localização exata; prescrições executáveis.
- [ ] Nenhuma afirmação factual sobre mercado/comps sem fonte ou sem o selo de estimativa.
- [ ] Limites declarados no relatório (auditoria parcial, comparativo ≠ jurídico) quando aplicáveis.

## Critérios de aceite do relatório
- Um editor profissional consegue executar as 5 primeiras cirurgias **sem fazer nenhuma pergunta** ao auditor.
- O autor consegue dizer, ao fim da leitura, qual é a promessa do livro, pra quem ele é, e qual a primeira coisa a corrigir.
- Nenhuma cirurgia contradiz outra (ex.: cortar a cena que outra cirurgia manda expandir) — conflitos resolvidos ou explicitados com a recomendação do auditor.

## Limites honestos
- **A auditoria aponta; não reescreve.** Prescrição não é texto novo: a execução muda o livro e pode gerar problemas novos — depois das cirurgias estruturais, o correto é reauditar o trecho alterado.
- **Cobertura parcial = auditoria parcial.** Sem o manuscrito completo, originalidade e payoff (Sanderson) não podem ser vereditados — só sinalizados. O relatório declara a cobertura na capa, sem exceção.
- **Originalidade é avaliação comparativa, não garantia legal.** Os comps auditados são uma amostra do gênero, não o universo: "não encontrei igual nos comps" ≠ "não existe igual" ≠ "não infringe nada".
- **Marketing é potencial, não previsão.** Comps comerciais e práticas dos sites-fonte descrevem o que costuma funcionar; nenhum relatório desta skill promete vendas, ranking ou viralização.
- **Método não é dogma.** Os 5 métodos são instrumentos de diagnóstico com tradições diferentes (McKee e Vonnegut divergem, p.ex., sobre suspense/informação). Quando dois métodos prescrevem coisas opostas pra mesma cena, o relatório registra a tensão e recomenda — não finge consenso.
- **Gosto do auditor não é evidência.** Toda cirurgia precisa de âncora no mapa de cenas, num método-fonte ou num dado de mercado citado. "Eu não gostei" nunca entra como diagnóstico.

## Teste de homologação (como esta skill vira TESTED)
- **Primeiro uso real previsto:** auditar um livro completo do próprio Felipe (candidato natural: *Herança da Terra*, Livro I da saga Blue Blood, já finalizado) seguindo este procedimento sem atalhos.
- **Passa se:** o relatório sai no formato fixo completo, o checklist fecha 100%, as 5 primeiras cirurgias são executáveis sem perguntas de esclarecimento, e o Felipe (autor) confirma que o veredito das 3 frentes é justo e acionável.
- **Falha se:** qualquer cirurgia estrutural ficar sem localização exata, ou um veredito de frente sair sem a decomposição exigida (rúbrica da Frente 1 / sub-itens da Frente 2) — registrar a falha aqui, corrigir a skill e repetir o teste.
- Enquanto o teste não roda, o status permanece **DOCUMENTED** — uso real com evidência é o único caminho pra TESTED (Protocolo Universal Knowledge & Skills).

## Fontes (base obrigatória — verificadas em 2026-12-03)

### 5 livros
1. **Stephen King — *On Writing: A Memoir of the Craft* (Scribner, 2000).** VERIFICADO (editora/ano e a fórmula citados em múltiplas fontes, incl. reprodução do trecho). *Contribui:* a régua quantitativa de corte (2ª versão = 1ª − 10%), "tirar tudo o que não é a história", disciplina de revisão com a porta aberta.
2. **Robert McKee — *Story: Substance, Structure, Style, and the Principles of Screenwriting* (1997).** VERIFICADO (ano, subtítulo e conceitos confirmados). *Contribui:* ideia controladora, carga de valor por cena, o Gap expectativa×resultado — a espinha dorsal diagnóstica da Frente 3.
3. **Shawn Coyne — *The Story Grid: What Good Editors Know* (Black Irish Entertainment, 2015).** VERIFICADO (ano/editora em citação bibliográfica; método descrito em fontes múltiplas). *Contribui:* o mapa de cenas em planilha, os Cinco Mandamentos, cenas obrigatórias e convenções de gênero — a ferramenta de localização exata das cirurgias e o teste de cena obrigatória da Frente 1.
4. **Renni Browne & Dave King — *Self-Editing for Fiction Writers: How to Edit Yourself Into Print* (HarperCollins, 1993; 2ª ed. revisada 2004, ISBN 9780060545697).** VERIFICADO (página da editora HarperCollins). *Contribui:* a camada de prosa da auditoria — show vs. tell, diálogo, POV, monólogo interior, proporção — técnica de editor profissional aplicada pelo próprio autor.
5. **Ryan Holiday — *Perennial Seller: The Art of Making and Marketing Work That Lasts* (2017).** VERIFICADO (ano e estrutura em 4 partes: Processo Criativo, Posicionamento, Marketing, Plataforma). *Contribui:* toda a arquitetura da Frente 2 — posicionamento/packaging/pitch, a fórmula "isto é um ___ que faz ___ para ___", as três escalas (frase/parágrafo/página) e o teste de durabilidade (perene vs. moda).

### 5 websites
6. **janefriedman.com — Jane Friedman.** VERIFICADO (site ativo; arquivo com 5.600+ artigos; guias de comps, sinopse, caminhos de publicação; newsletters The Bottom Line/The Hot Sheet). *Contribui:* o método de escolher comps editoriais e comerciais, padrões de sinopse/query e a leitura de mercado tradicional vs. independente das Frentes 1 e 2.
7. **reedsy.com (blog e recursos).** VERIFICADO (marketplace ativo fundado em 2014; blog, Reedsy Learning, Discovery). *Contribui:* referências de ofício e de edição profissional (o que um editor de desenvolvimento cobra de um manuscrito), guias de capa e de marketing — régua externa pra calibrar diagnóstico e prescrição.
8. **insights.bookbub.com — BookBub Partners Blog (Insights).** VERIFICADO (blog ativo; guias de marketing com dados da plataforma, ex.: "140 Book Marketing Ideas"). *Contribui:* práticas mensuráveis da Frente 2 — capa que converte, descrição, promoções, construção de público e o que gera clique/compartilhamento.
9. **kindlepreneur.com — Dave Chesson.** VERIFICADO (site ativo; 500+ artigos, curso gratuito de Amazon Ads, ferramentas como Publisher Rocket). *Contribui:* a camada de vendabilidade na Amazon — categorias, palavras-chave, descrição do produto e anúncios — usada na auditoria de categoria/capa/sinopse da Frente 2.
10. **thecreativepenn.com — Joanna Penn.** VERIFICADO (site ativo; podcast desde 2009; livros *Successful Self-Publishing* e *How to Market a Book*). *Contribui:* a visão de negócio do autor independente (múltiplas rendas, longo prazo, formatos) que tempera a Frente 2 — potencial de marketing medido em anos, não só no lançamento.

### 5 métodos de escritores renomados
11. **Stephen King — corte de 10% + "kill your darlings".** VERIFICADO: a fórmula "2nd Draft = 1st Draft – 10%" está em *On Writing* (2000), reproduzida do bilhete de um editor da juventude de King. NOTA DE ATRIBUIÇÃO HONESTA: a frase "kill your darlings" foi cunhada por **Arthur Quiller-Couch** ("murder your darlings", *On the Art of Writing*, 1916) e **popularizada por King** em *On Writing* ("Kill your darlings, kill your darlings, even when it breaks your egocentric little scribbler's heart…") — a skill cita assim, sem atribuir a cunhagem a King.
12. **Robert McKee — carga de valor por cena + ideia controladora.** VERIFICADO em *Story* (1997) e em material do próprio McKee: toda cena deve virar um valor em jogo de positivo pra negativo ou vice-versa; cena que não vira não é evento — corta-se ou conserta-se. A ideia controladora é a frase causal que o clímax prova.
13. **Kurt Vonnegut — as 8 regras.** VERIFICADO: publicadas na introdução de *Bagombo Snuff Box* (1999) como "Creative Writing 101" (Princeton/Open Culture reproduzem a lista). A regra 4 é a régua de função da cena/frase: **"Every sentence must do one of two things — reveal character or advance the action."** (Nota: o ensaio "How to Write With Style" é outro texto, de estilo de prosa — não confundir as duas listas.)
14. **Brandon Sanderson — Promise, Progress, Payoff.** VERIFICADO no site oficial (aulas de plot da BYU, série 2020 e 2025, Lecture #2): o capítulo 1 faz promessas de tom, história, personagem/conflito e estrutura; o meio precisa sinalizar progresso ("signposts") ou o leitor abandona; o payoff deve ser "uma resposta surpreendente mas satisfatória à promessa" — cada subtrama roda seu próprio ciclo.
15. **Chuck Palahniuk — proibição dos "thought verbs" + descompactar.** VERIFICADO: ensaio de 2013 ("In six seconds, you'll hate me. But in six months, you'll be a better writer…") — banir thinks/knows/understands/realizes/believes/wants/remembers/imagines/desires (e loves/hates) e **descompactar** ("un-pack") cada abstração em evidência física e detalhe sensorial, deixando o leitor pensar e saber por conta própria. É o show-don't-tell em nível cirúrgico, frase a frase.

*Regra de citação desta skill: nenhum método entra num relatório com citação literal longa; usa-se a formulação canônica curta (como acima) e a referência. Página/edição específica só é citada quando conferida no exemplar — na dúvida, citar obra e ano, nunca página inventada.*

---

## Registro da auditoria da própria skill (v1.0 → v1.1, 2026-12-03, pedido do Felipe)
Apertos encontrados e corrigidos nesta revisão:
1. **Contagem de métodos inconsistente:** a tabela da Etapa 5 listava 6 nomes sob o rótulo "5 métodos" (Coyne contado como método). Corrigido: 5 métodos de escritores + instrumentos dos livros-base, explicitado no texto e no skill.yaml.
2. **Sem seção de ferramentas/permissões** (exigida pelo Protocolo Universal pra SKILL MODE). Adicionada: leitura local/Drive, web só pra comps, proibição de editar o manuscrito e de distribuir o relatório sem aprovação.
3. **Vereditos sem régua:** originalidade usava forte/suficiente/frágil sem definição; marketing não tinha veredito. Adicionadas a rúbrica de 3 níveis da Frente 1 e o veredito ALTO/MÉDIO/BAIXO decomposto em 4 sub-itens na Frente 2.
4. **Cirurgia sem pós-operatório:** o formato ganhou o 7º campo (como verificar que a cirurgia funcionou) e o checklist foi atualizado de 6 pra 7 campos.
5. **Sem regra de escala:** livros muito longos não tinham orientação; adicionada a amostragem declarada só pra prosa, mantendo o mapa integral pra estrutura/ritmo.
6. **Sem caminho de homologação:** adicionada a seção de teste (primeiro uso real, critérios de passa/falha) — sem ela, a skill ficaria DOCUMENTED pra sempre sem critério de saída.
7. **Relatório sem destino definido:** nomeação e local do arquivo do relatório fixados (arquivo próprio na pasta do projeto do livro, nunca dentro do manuscrito).
## Revisão Athena — 2026-12-08
Status da revisão: DOCUMENTED. Procedimento ampliado; nenhum teste de runtime ou homologação independente executado nesta revisão. Preservar o conteúdo anterior e aplicar este adendo como refinamento de critérios, sem ampliar permissões.

### Auditoria editorial granular e controle de qualidade v1.2
- Fixar versão/hash do manuscrito, edição, idioma, capítulos e cânone. Inventariar cenas com ID estável e cobertura de leitura (capítulos/cenas lidos versus total). Uma amostra não autoriza nota global definitiva; trecho ilegível ou ausente permanece não auditado.
- Executar passadas distintas: estrutura/causalidade; cronologia, deslocamentos, posse de objetos, idades e conhecimento dos personagens; POV/voz/diálogo e atribuições; ritmo, redundâncias, vícios sintáticos, exposição burocrática, repetição de gestos; microedição de gramática e pontuação; coerência de tecnologia e worldbuilding; impacto emocional e promessa ao leitor; comps e posicionamento. Não confundir preferência estilística com erro nem eliminar marcas autorais deliberadas.
- Manter ledger de continuidade por capítulo/cena: data, local, personagem, estado físico, objeto, informação conhecida, promessa/payoff, fonte e contradição. Distinguir contradição objetiva, ambiguidade deliberada e hipótese de leitura. Consultar capítulos vizinhos antes de prescrever.
- Para cada cirurgia preservar o formato original e acrescentar ID, prioridade P0–P3 (separada da categoria estrutural/prosa/ritmo), confiança, trecho âncora curto, dependências, impacto no cânone e teste de releitura. Agrupar ocorrências repetitivas sem perder todas as localizações. Não atribuir porcentagem de autoria por IA a partir do estilo.
- Se solicitado nota, publicar rubrica ancorada de 0–10 por dimensão, pesos declarados antes da avaliação, evidências, cobertura e incerteza; não inflar por expectativa do autor. Não usar nota para compensar contradição estrutural grave. Comparáveis verificados por data, gênero, público e mercado; ausência de dados não prova falta de potencial.
- Reteste após revisão autorizada: comparar versões, conferir cenas alteradas e adjacentes, verificar preservação de eventos/cânone e marcar resolvido/parcial/regressão/não verificado. Testes de homologação adicionais NOT_RUN: objeto muda de lugar sem transição; diálogo sem atribuição ambígua; repetição proposital; contradição distante; manuscrito incompleto; comp sem fonte. Skill continua diagnóstico, não edição automática.
