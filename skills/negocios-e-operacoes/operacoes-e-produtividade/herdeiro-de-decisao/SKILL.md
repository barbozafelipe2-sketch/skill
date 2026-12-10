# SKILL-HERMES-BIZ-010 — Herdeiro de Decisão

- **ID:** SKILL-HERMES-BIZ-010
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (criada por ordem do Felipe em 2026-12-09, a partir da proposta nº 10 do lote business tool do Hades; nasce documentada — vira TESTED após a primeira página real de decisão com QC aprovado, conforme homologacao-real)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "pega reunião longa e devolve em 1 página: o que foi decidido, quem faz o quê e até quando; reunião que vira ação, não só conversa".

## Propósito
Reunião sem herdeiro vira conversa que ninguém consegue cobrar depois. Esta skill pega uma reunião, sessão ou thread de decisões (com o Felipe, entre agentes, ou mista) e devolve **a página única da decisão**: o que foi **decidido** (com as palavras da decisão), **quem faz o quê**, **até quando**, o que ficou **aberto** (e de quem é a próxima palavra) e o que foi **explicitamente não decidido** — pra que, semanas depois, qualquer um (inclusive um agente novo) saiba o que vale sem reler a reunião inteira. Uma página é o limite; a reunião original continua existindo como fonte, linkada.

## Quando usar (gatilho)
- Ao fim de qualquer sessão com decisões: reunião, call, thread longa de chat, sessão de trabalho entre agentes do Olympus.
- Quando uma sessão gera 3+ compromissos ou uma decisão que outras frentes vão cobrar depois.
- Quando alguém pergunta "o que ficou decidido naquilo?" — a resposta é esta página (ou a ausência dela, declarada).

## Quando NÃO usar
- Pra gerar as ações e o recap completo da reunião: isso é `meeting_follow_up` (decisões, action items, e-mails e tarefas detalhados). Esta skill é a **página que sobrevive** — o extrato cobrável, não o pacote completo.
- Pra decidir o que a reunião não decidiu: item sem decisão registrada entra como **aberto**, com dono da próxima palavra — nunca promovido a decisão pela skill.
- Sem acesso à sessão real (transcrição, thread, notas): página montada de memória de agente é rascunho rotulado, não herdeiro.

## Relação com as primas (sem duplicar)
- **meeting_follow_up (skill de sistema):** transforma a reunião no pacote de trabalho — recap, e-mails, tarefas, action items detalhados. O herdeiro é **uma página só**, otimizada pra ser relida e cobrada meses depois; os dois podem nascer da mesma reunião, com funções distintas (executar × herdar).
- **herdeiro-silencioso (CONT-001, lote 1):** é o legado do **projeto que morre ou troca de agente** (onde parou, por que parou, próximo passo seguro). O herdeiro de decisão é da **reunião que acaba**: o projeto segue vivo; o que se herda é o conjunto de decisões e compromissos daquela sessão. Projeto morto com reuniões dentro: o silencioso cita as páginas de decisão como artefatos.
- **traducao-inter-ia (INT-001, lote 1):** traduz handoffs entre IAs em trabalho vivo. Quando o handoff carrega decisões de uma sessão, a página daqui é a fonte que a tradução preserva — a INT-001 não resume decisão por conta própria.
- **dossie-de-decisao (DEC-001):** prepara a decisão **antes** dela (fatos, opções, prazo). O herdeiro registra a decisão **depois** dela, com os compromissos que nasceram. Decisão registrada aqui que exige dossiê futuro vira item da fila do DEC-001.
- **ancora (ANCORA-001):** estado vivo da frente. A página de decisão é um artefato datado e imutável da sessão; a âncora pode apontar pra ela, mas não a reescreve.
- **Delimitação explícita (três herdeiros):** Use o herdeiro-de-decisao quando é a página de decisão de **uma sessão** (reunião/thread) com o projeto vivo; use herdeiro-silencioso quando é o legado de um **projeto encerrado** que morre ou troca de agente; use herdeiro-de-pr quando é **assumir um PR abandonado** no GitHub.

## Ferramentas e permissões
- **Ferramentas:** a fonte da sessão (thread do chat, transcrição, notas, log), o arquivo onde a página vive (workspace da frente ou do projeto).
- **Permissões:** leitura da sessão e escrita da página. Nenhuma permissão de cobrar, enviar ou executar os compromissos — execução e cobrança são das frentes e do Felipe.

## Entradas
- **A sessão:** identificador (data, participantes, onde está registrada) e a fonte relível dela.
- **O recorte:** a sessão inteira ou um trecho decisório nomeado (sessão com 5 assuntos pode gerar 1 página com 5 blocos ou páginas por assunto — declarar o recorte).

## Saídas
- **A página da decisão** (uma página, estrutura fixa):
  1. **Cabeçalho:** sessão (o quê, quando, quem), fonte linkada, data da página.
  2. **Decidido:** cada decisão em uma linha — o que vale a partir de agora, com a formulação mais fiel possível às palavras de quem decidiu.
  3. **Quem faz o quê:** compromisso × responsável nomeado × prazo (data real ou "sem prazo definido" declarado).
  4. **Aberto:** o que ficou sem decisão, quem deve a próxima palavra e até quando (se houver).
  5. **Não decidido de propósito:** itens discutidos e conscientemente adiados/rejeitados — pra ninguém ressuscitá-los como "ficou combinado".
  6. **Supersessões:** decisões desta sessão que revogam ou alteram decisões anteriores nomeadas (com a referência) — decisão nova que contradiz antiga sem citar é ambiguidade plantada.

## Procedimento
### Etapa 1 — Ler a sessão inteira (ou o recorte declarado)
1. Percorrer a fonte completa buscando verbos de decisão e compromisso ("fica decidido", "eu faço", "pode seguir", taps em options, ordens diretas).
2. Distinguir decisão de discussão: opinião, proposta e hipótese NÃO entram em "Decidido" — vão pra "Aberto" ou ficam fora, com o critério declarado.

### Etapa 2 — Extrair com fidelidade
1. Cada decisão entra com a formulação mais próxima das palavras originais; paráfrase que muda o sentido é erro de extração.
2. Compromisso sem responsável nomeado na sessão entra como "responsável não nomeado" — a skill não atribui dono por inferência.
3. Prazo que a sessão não deu entra como "sem prazo definido" — nunca estimado.

### Etapa 3 — Cruzar com o que já valia
1. Decisão que altera decisão anterior: citar a anterior em "Supersessões" (documento/data). Sem acesso ao histórico, declarar que o cruzamento não foi feito.
2. Contradição interna da própria sessão (decidiu X e depois Y incompatível): registrar as duas com os momentos e marcar a contradição — a skill não escolhe a vencedora.

### Etapa 4 — Fechar em uma página e endereçar
1. Cortar até caber em uma página: detalhe vai pra fonte linkada, não pra página.
2. Salvar no workspace da frente com nome datado e registrar o endereço — página sem endereço não é herdável.

## Travas (invioláveis)
- **Decisão só da fonte:** nada entra em "Decidido" que não esteja na sessão registrada; memória do agente sem fonte relível gera rascunho rotulado.
- **Fidelidade sobre elegância:** a formulação de quem decidiu manda; "melhorar" a decisão ao transcrever é falsificação.
- **Aberto não vira decidido:** item sem decisão explícita fica em "Aberto" com o dono da próxima palavra — a página não decide pela sessão.
- **Uma página é o limite:** página que ninguém relê não herda nada; o excesso é cortado pro link da fonte, nunca empilhado.

## Checklist da página
- [ ] Cabeçalho com sessão, participantes, fonte linkada e data
- [ ] Cada decisão com formulação fiel à fonte
- [ ] Cada compromisso com responsável (ou "não nomeado") e prazo (ou "sem prazo definido")
- [ ] "Aberto" com dono da próxima palavra por item
- [ ] "Não decidido de propósito" presente (mesmo que vazio, declarado)
- [ ] Supersessões citadas (ou cruzamento declarado como não feito)
- [ ] Contradições internas marcadas, não resolvidas pela skill
- [ ] Cabe em uma página; endereço salvo registrado

## Critérios de aceite
- Quem não estava na sessão sabe, em 2 minutos: o que vale, quem deve o quê, até quando, e o que está aberto.
- Cada linha é conferível na fonte em segundos.
- Nenhuma decisão aparece na página que a sessão não tomou.

## Limites
- **A página herda a qualidade da fonte:** sessão mal registrada (sem transcrição, decisões "no ar") gera página com lacunas declaradas — a skill não reconstrói o que não foi registrado.
- **Página não cobra ninguém:** ela torna o compromisso cobrável; cobrar é ato do Felipe ou da frente.
- **Decisão verbal posterior pode revogar a página:** a página é imutável como registro da sessão; revogações novas geram páginas novas que a citam em "Supersessões".

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** uma sessão real com decisões reais virar página única com o checklist completo, cada linha conferida contra a fonte — com o relatório de QC registrado.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **A fonte de cada sessão herdada** — citada no cabeçalho; cada linha da página é conferível nela.
2. **Sessão das skills do Hades neste chat (2026-12-09, 20:29–20:41)** — 6 listas, decisões de pipeline e itens abertos documentados na conversa e em ~/MEMORY.md; caso de referência e do primeiro teste.

## Changelog
- **v1.0 (2026-12-09):** criação da skill — lote business tool das propostas do Hades, ordem do Felipe ("mesmo pipeline"). Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo contra o Protocolo Universal (skill mode completo: ID/versão, entradas, saídas, ferramentas, permissões, limites, critérios, testes, evidências — todos presentes) e contra as fronteiras com as primas declaradas; SkillSpector estático (--no-llm): **SAFE, score 0, 0 issues** (relatório em ~/workspace/tools/skillspector-reports/hades-10-business/herdeiro-de-decisao.json). Nenhuma correção estrutural necessária; versão promovida pelo ciclo de auditoria.
- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.

## Evidências de homologação
- **TESTED em 2026-12-09** (teste real do pipeline do lote business): página única da sessão das skills do Hades de 2026-12-09 20:29–20:41 (PAGINA-DECISAO-2026-12-09.md) — 9 decisões com supersessões e antecipações rotuladas, 5 itens abertos com decisor. Relatório: ~/workspace/hades-10-skills-business/testes/herdeiro-de-decisao/REPORT.md.

### Lições do teste real (v1.2, 2026-12-10)
- Entregável do teste: PAGINA-DECISAO-2026-12-09.md — página única da sessão das skills do Hades de 2026-12-09 (20:29–20:41 EST): 9 decisões com decisor e horário, 5 itens abertos com decisor.
- Ajuste descoberto: a supersessão explícita é onde páginas de decisão costumam mentir — aqui D2 registra que D3 revogou o arranjo de D1 (o Hades não cria mais a Prova de Execução), em vez de fingir que a primeira decisão ainda vale.
- Antecipações D7/D8 foram rotuladas como decisão do Hermes por padrão, sujeita a veto — não atribuídas ao Felipe; prazos sem registro saíram como "sem prazo fechado registrado".
- Limite: a página só usa o que está na conversa e na memória registrada — nenhum prazo, número ou compromisso fora da fonte.
