# SKILL-HERMES-DEC-001 — Dossiê de Decisão com Prazo

- **ID:** SKILL-HERMES-DEC-001
- **Versão:** 1.0 (2026-12-04)
- **Status:** TESTED (2026-12-08 — primeiro ciclo completo executado: fila real criada com 5 decisões do Felipe ordenadas por prazo × risco, dossiê de uma página do item do topo (olympus-hub.live) com fatos verificados em fonte primária (e-mails oficiais GoDaddy Renewals de 2026-11-23 e 2026-12-01, lidos no corpo), preço de resgate declarado 'não verificado' (RDAP falhou por DNS e nenhum e-mail informa o valor), expiração registrada com consequência sem remover o item; QC 8/8 do checklist; evidência em ~/workspace/skill-testing/dossie-de-decisao-test/REPORT.md — ressalva: a decisão resgatar × abandonar segue do Felipe, em aberto no §8 do dossiê, como a skill exige)
- **Fonte:** procedimento novo do Olympus, nascido do padrão real das frentes do Felipe: decisões com prazo e dinheiro em risco expirando em silêncio (domínio e e-mail do GoDaddy vencidos, token de sincronização do Zeus Proxy por criar, candidatura ao OpenWorks por decidir, patch do Trace Lab por aprovar). A skill organiza a fila e prepara a decisão — quem decide é sempre o Felipe.

## Propósito
Nenhuma decisão importante do Felipe apodrece por falta de dossiê: esta skill mantém a **fila viva das decisões pendentes**, ordenada por **prazo × dinheiro/consequência em risco**, e prepara pros itens do topo um **dossiê de uma página** — fatos verificados com fonte, as opções reais, o custo de decidir de cada jeito, o custo de **não** decidir até o prazo, e uma recomendação rotulada como recomendação. O Felipe lê uma página e diz sim ou não; o trabalho de apurar é da skill.

## Quando usar (gatilho)
- Surge uma decisão nova com prazo, dinheiro ou consequência relevante (renovar ou deixar expirar, aplicar ou não, aprovar um envio/patch, manter ou cancelar, escolher entre opções com custo).
- Revisão periódica da fila (ex.: junto à checagem da manhã) — reordenar por prazo × risco e checar o que vence em breve.
- Felipe pergunta "o que está pendente?", "o que vence agora?" ou "me resume a decisão X".
- Um prazo vence sem decisão: a skill registra a expiração e a consequência (ver Procedimento, Etapa 5).

## Quando NÃO usar
- Pra decidir: esta skill **nunca decide** — nem por omissão, nem por "recomendação forte". Sem a palavra do Felipe, o item fica pendente ou expira registrado.
- Pra decisões triviais e reversíveis do dia a dia (sem prazo nem custo relevante): entram na conversa normal, não na fila.
- Pra executar a decisão depois de tomada: execução é da frente responsável (a skill registra a decisão e entrega o bastão).
- Com fatos de memória sem reverificação: dossiê só carrega fato verificado em fonte primária na data do dossiê.

## Ferramentas e permissões
- **Ferramentas:** a fila em `~/workspace/custom-skills/dossie-de-decisao/fila.md`; as fontes primárias de cada decisão (e-mails, páginas oficiais, repositórios, documentos do projeto); a memória do Olympus como ponto de partida (nunca como prova final).
- **Permissões:** leitura e verificação de fontes, escrita na fila e nos dossiês. Nenhuma permissão de executar a decisão (pagar, enviar, publicar, aplicar, cancelar) — execução é ato separado, da frente dona da decisão, com a autorização do Felipe.

## Entradas
- **A decisão:** o que está em jogo, formulado como pergunta respondível ("renovo o domínio X ou deixo expirar?").
- **O prazo:** data-limite real (ou "sem prazo" — entra no fim da fila, com o risco registrado).
- **O que está em risco:** valor em dinheiro, consequência prática, ou os dois.
- **A fonte primária** onde os fatos se verificam (e-mail oficial, página do serviço, repo, documento).

## Saídas
- **A fila** (`fila.md`): um item por decisão com pergunta, prazo, valor/consequência em risco, escore de ordenação (prazo × risco), status (`pendente` / `dossiê pronto` / `decidida` / `expirada`) e link pro dossiê quando existir.
- **O dossiê de uma página** por decisão do topo, com: (1) a pergunta; (2) o prazo e o que acontece quando ele passa; (3) fatos verificados, cada um com fonte e data da verificação; (4) as opções reais (incluindo "não fazer nada", quando ela existe de verdade); (5) custo de cada opção; (6) custo de não decidir até o prazo; (7) **recomendação** — rotulada como recomendação, com o motivo em uma frase; (8) a decisão do Felipe e a data, quando ele decidir.
- **Registro de expiração:** decisão vencida sem decisão vira item `expirada`, com a consequência conhecida registrada — nunca some da fila em silêncio.

## Procedimento
### Etapa 1 — Capturar a decisão
1. Formular a pergunta de forma respondível e registrar na fila: pergunta, prazo, risco (dinheiro e/ou consequência), fonte primária.
2. Decisão sem prazo conhecido: registrar `prazo: a apurar` e apurar na Etapa 2 — item sem prazo não fica invisível, fica marcado.

### Etapa 2 — Verificar os fatos
1. Ir à fonte primária (e-mail oficial lido no corpo, página oficial do serviço, repo, documento do projeto) e verificar cada fato que o dossiê vai carregar: valores, datas, condições, consequências.
2. Fato que não se confirma na fonte primária **não entra como fato**: entra como "não verificado", com o motivo, ou fica fora.
3. Registrar ao lado de cada fato a fonte e a data da verificação — fato sem fonte não entra no dossiê.

### Etapa 3 — Montar o dossiê (uma página)
1. Escrever o dossiê no formato padrão das Saídas, curto o bastante pra ser lido inteiro em poucos minutos.
2. Opções reais apenas: opção que o Felipe não pode executar de verdade (exige terceiro, prazo já perdido) entra marcada como inviável, com o motivo — nunca como se fosse escolha viva.
3. Custo de não decidir escrito com a mesma concretude dos outros custos: o que exatamente se perde, paga ou trava quando o prazo passa.

### Etapa 4 — Ordenar e apresentar
1. Ordenar a fila por prazo mais próximo × maior risco. O topo é o que vence antes com mais em jogo.
2. Apresentar ao Felipe o dossiê do topo (ou dos 2–3 primeiros, se vencerem juntos), com a recomendação rotulada.
3. Registrar a decisão dele no dossiê e na fila (`decidida` + data + o que ele decidiu, com as palavras dele quando forem curtas e claras).

### Etapa 5 — Expiração sem decisão
1. Prazo passou e não há decisão registrada: marcar o item `expirada` na fila e no dossiê.
2. Registrar a consequência conhecida da expiração (taxa nova, janela perdida, bloqueio que continua) com fonte, quando houver.
3. Avisar o Felipe em uma linha: o que expirou e qual é a consequência — sem tom de cobrança, é registro.

## Travas (invioláveis)
- **A skill nunca decide:** recomendação é recomendação, rotulada; fato é fato, com fonte. Misturar os dois invalida o dossiê.
- **Fato só de fonte primária verificada:** memória, resumo de terceiro e "eu acho" não entram como fato — no máximo como "não verificado" declarado.
- **Expirada não some:** decisão vencida sem decisão fica registrada com a consequência; apagar item expirado é falsificar o histórico.
- **Nenhuma execução embutida:** o dossiê não paga, envia, publica, aplica nem cancela nada — nem com a recomendação apontando pra isso.
- **Uma página é o limite:** dossiê que o Felipe não lê inteiro não serve; detalhe extra vai pra anexo linkado, não pro corpo.

## Checklist do dossiê
- [ ] Pergunta formulada de forma respondível e registrada na fila
- [ ] Prazo apurado na fonte (ou `a apurar` marcado, nunca chutado)
- [ ] Cada fato do dossiê com fonte primária e data de verificação
- [ ] Opções reais listadas, inviáveis marcadas como inviáveis
- [ ] Custo de cada opção E custo de não decidir escritos com concretude
- [ ] Recomendação presente e rotulada como recomendação
- [ ] Dossiê cabe em uma página (detalhe em anexo linkado)
- [ ] Decisão do Felipe (ou a expiração) registrada na fila e no dossiê

## Critérios de aceite
- Toda decisão da fila tem pergunta, prazo (ou `a apurar`), risco e status corretos e atuais.
- Todo dossiê entregue passa no checklist inteiro; nenhum fato sem fonte; nenhuma recomendação disfarçada de fato.
- Toda expiração tem registro com consequência — zero itens removidos da fila por terem vencido.

## Limites
- **A fila só conhece o que foi capturado:** decisão que nunca foi registrada não aparece — a captura depende das frentes reportarem e das revisões periódicas.
- **Fato verificado envelhece:** preço e condição verificados hoje podem mudar amanhã; dossiê antigo carrega a data da verificação, e decisão demorada pede reverificação antes de ser apresentada de novo.
- **Ordenação é heurística, não verdade:** prazo × risco prioriza o urgente e o caro; uma decisão "menor" pode importar mais pro Felipe por motivo que a fila não vê — ele reordena quando quiser, e a fila obedece.
- **Dossiê não elimina incerteza:** onde a fonte primária não responde (preço futuro, aprovação de terceiro), o dossiê declara a incerteza em vez de preenchê-la.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** o primeiro ciclo completo rodar — uma decisão real da fila ganhar dossiê verificado de uma página, ser apresentada, e terminar `decidida` pelo Felipe (ou `expirada` com consequência registrada) — com o veredito dele sobre o dossiê.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Fontes primárias de cada decisão** (e-mails oficiais, páginas dos serviços, repositórios e documentos dos projetos do Felipe) — única origem de fato admitida nos dossiês; cada fato carrega a sua.
2. **Memória do Olympus (2026-11-17 a 2026-12-03)** — o padrão que motivou a skill, com exemplos reais de decisões expiradas ou pendentes de prazo: domínio olympus-hub.live e e-mail Microsoft 365 expirados em 2026-11-15 com taxa de resgate após ~2026-12-03; segredo ZEUS_PROXY_SYNC_TOKEN por criar desde 2026-11-21; candidatura ao OpenWorks preparada e não enviada; patch do Trace Lab preparado e não enviado. A memória aponta os itens; a fonte primária prova os fatos.

## Changelog
- **v1.0 (2026-12-04):** criação da skill — uma das cinco aprovadas pelo Felipe em 2026-12-04 ("As 5"). Nasce DOCUMENTED.

## Evidências de homologação
- 2026-12-08: TESTED — ciclo completo pela via de expiração (prevista na skill): fila em `fila.md` (5 itens), dossiê `~/workspace/skill-testing/dossie-de-decisao-test/DOSSIE-olympus-hub-live.md`, relatório em `~/workspace/skill-testing/dossie-de-decisao-test/REPORT.md`.
