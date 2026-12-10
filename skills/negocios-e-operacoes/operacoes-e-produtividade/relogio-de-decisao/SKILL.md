# SKILL-HERMES-DEC-002 — Relógio de Decisão

- **ID:** SKILL-HERMES-DEC-002
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (2026-12-09 — pipeline completo ordenado pelo Felipe: criar → melhorar → catalogar → testar; teste real executado com QC contra os critérios desta skill: fila real de 6 decisões abertas do Felipe com relógio — prazos ancorados/rotulados, custo/dia com premissas, 1 item vencido reclassificado e 1 sem-relógio declarado; entregável e QC em ~/workspace/hades-10-skills/testes/relogio-de-decisao/REPORT.md)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "acaba com pendência eterna".

## Propósito
Decisão aberta não é neutra: ela **custa por dia** — janela que fecha, taxa que nasce, bloqueio que persiste, atenção que volta. Esta skill põe um **relógio** em cada decisão aberta relevante do Felipe: prazo real proposto, **custo/dia de espera** estimado e declarado com premissas, e um forçador de desfecho — quando o relógio vence, a decisão volta à mesa com três saídas únicas e registradas: **aprovar, reprovar ou adiar com data nova** (adiar sem data é proibido: é a pendência eterna com outro nome). O Relógio não decide nada; ele impede que a indecisão decida sozinha, em silêncio e de graça aparente.

## Quando usar (gatilho)
- Toda decisão que entra na fila do dossie-de-decisao ganha relógio na captura.
- Revisão periódica (semanal ou junto à checagem da manhã): relógios vencendo em 7 dias sobem pro topo.
- Decisão reaparecendo em conversa pela terceira vez sem desfecho: relógio criado na hora, com o histórico de aparições.
- Prazo externo real descoberto (janela de resgate, vencimento, fim de créditos): relógio ancorado nele.

## Quando NÃO usar
- Decisão trivial reversível do dia a dia (sem custo de espera mensurável nem prazo): relógio nela é burocracia.
- Decisão já desfechada: relógio para no registro do desfecho — não vira alarme zumbi.
- Pra pressionar o Felipe em decisão que é **dele por natureza e sem custo de espera real**: se o custo/dia é zero e não há prazo, o item fica na fila do dossiê sem relógio — a skill declara isso em vez de fabricar urgência.

## Relação com as primas (sem duplicar)
- **dossie-de-decisao (DEC-001):** a DEC-001 **prepara** a decisão (fila + dossiê de uma página com fatos verificados) e registra o desfecho. O Relógio **vigia o tempo** das decisões abertas: atribui prazo e custo/dia, dispara o retorno à mesa e proíbe adiamento sem data. O dossiê responde "o que decidir?"; o Relógio responde "até quando, custando quanto por dia?". Os dois moram na mesma fila (`dossie-de-decisao/fila.md`), com o relógio como campos do item.
- **custo-invisivel (FIN-002):** o custo/dia de espera sai do método dela (componentes e faixas), aplicado ao custo de **não** agir.
- **radar-de-trials-e-renovacoes:** vigia vencimentos de assinaturas/trials; quando um vencimento exige decisão (renovar/cancelar), ele nasce lá e ganha relógio aqui.

- **Delimitação explícita:** Use relogio-de-decisao quando o foco é o custo e o prazo de uma decisão que segue aberta (quanto custa esperar, até quando); use dossie-de-decisao quando o foco é o documento de decisão com prazo (fatos verificados numa página para decidir).

## Ferramentas e permissões
- **Ferramentas:** a fila de decisões (`~/workspace/custom-skills/dossie-de-decisao/fila.md`), as fontes primárias dos prazos (e-mails oficiais, páginas dos serviços, calendários de ciclo), e o canal de apresentação ao Felipe.
- **Permissões:** atribuir prazo proposto e custo/dia estimado, marcar vencimentos, apresentar e registrar desfechos. Nenhuma permissão de decidir ou executar — desfecho é palavra do Felipe, registrada com a data.

## Entradas
- **A decisão aberta:** pergunta respondível (formato DEC-001), data de abertura e contexto.
- **O prazo real** (externo, quando existe) ou a ausência dele (aí o Relógio propõe um, rotulado como proposto).
- **O custo de espera:** o que se perde, paga ou trava por dia/semana de espera, com fonte ou premissa declarada.

## Saídas
- **O item com relógio na fila:** decisão, abertura, prazo (real ou proposto, rotulado), custo/dia estimado com premissa, status (`correndo` / `vence em ≤7d` / `vencido — aguardando desfecho` / `desfechado: aprovado|reprovado|adiado até <data>`).
- **O retorno à mesa:** quando vence, apresentação curta ao Felipe: a decisão, o custo acumulado da espera até aqui, e as 3 saídas.
- **Registro do desfecho:** a palavra do Felipe e a data; adiamento só existe com data nova e novo custo/dia recalculado.

## Procedimento
### Etapa 1 — Capturar e ancorar
1. Registrar a decisão na fila (formato DEC-001) e abrir o relógio: data de abertura = hoje, salvo decisão preexistente (aí, a data real de abertura, com a fonte).
2. Ancorar o prazo: prazo externo verificado na fonte primária, ou prazo proposto por esta skill (rotulado `proposto`, com o motivo — janela, ciclo, custo).

### Etapa 2 — Precificar a espera
1. Estimar o custo/dia (ou custo/semana, quando o custo é discreto) pelo método da FIN-002: componentes nomeados (taxa que nasce na data X, bloqueio que persiste, janela que fecha), faixa quando incerto, `não mensurável` declarado quando for o caso — nunca número inventado pra parecer rigor.
2. Custo de espera zero e sem prazo real → item sem relógio, com a declaração registrada (a skill não fabrica urgência).

### Etapa 3 — Vigiar e devolver à mesa
1. Nas revisões periódicas, listar relógios por proximidade de vencimento × custo acumulado.
2. Relógio vencido: apresentar ao Felipe em formato curto (decisão, custo acumulado, 3 saídas) — uma vez por vencimento, sem virar spam diário; reapresentação só com fato novo (custo mudou, prazo externo apertou).

### Etapa 4 — Registrar o desfecho
1. Aprovar/reprovar → relógio para, desfecho e data registrados na fila e no dossiê.
2. Adiar → só com data nova expressa; relógio reinicia com a data e o custo/dia recalculado; adiamento sem data é registrado como `vencido — aguardando desfecho`, nunca como adiado.

## Travas (invioláveis)
- **Adiar sem data não existe:** é pendência eterna renomeada; o item fica `vencido`, visível.
- **Custo/dia com premissa ou não entra:** número sem fonte/premissa declarada é fabricação de urgência — proibido.
- **O Relógio nunca decide:** vencimento força a **pergunta**, jamais a resposta.
- **Sem spam:** um retorno à mesa por vencimento; insistência repetida sem fato novo desliga o alarme e mantém o registro.

## Checklist do relógio
- [ ] Decisão registrada na fila com data de abertura real
- [ ] Prazo ancorado (externo verificado ou proposto rotulado)
- [ ] Custo/dia estimado com componentes e premissas (ou zero/sem-relógio declarado)
- [ ] Vencimento apresentado uma vez, com custo acumulado e as 3 saídas
- [ ] Desfecho registrado com data (adiamento só com data nova)

## Critérios de aceite
- Toda decisão relevante aberta tem relógio ou a declaração de por que não tem.
- Zero adiamentos sem data registrados como adiamento.
- Zero custos/dia sem premissa declarada.

## Limites
- **Custo/dia é estimativa com premissa:** parte do custo de espera é difuso (atenção, opção que some sem aviso); a skill nomeia o difuso em vez de fingir precisão.
- **O relógio depende da captura:** decisão que nunca entrou na fila não tem relógio — a revisão periódica é o mecanismo de captura, com o limite conhecido da DEC-001.
- **Forçar a pergunta tem custo social:** apresentar vencimento demais banaliza o alarme; por isso a trava do fato novo governa reapresentações.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** a fila real de decisões abertas do Felipe for montada com relógio — prazo e custo/dia com premissas pra cada item relevante (e a declaração pros sem-relógio) — e o Felipe der o veredito sobre prazos e custos propostos.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Proposta do Hades (2026-12-09):** texto da skill nº 9 da lista das 10.
2. **dossie-de-decisao (DEC-001), Fontes:** o padrão real que motiva as duas — decisões do Felipe expirando em silêncio (domínio e e-mail GoDaddy, token do Zeus Proxy, OpenWorks) — a DEC-001 organiza a fila; o Relógio impede a expiração silenciosa.
3. **Precedente interno (2026-11-15 → 2026-12-09):** o domínio olympus-hub.live expirou em 2026-11-15 e a decisão renovar × abandonar seguiu aberta na janela de resgate — o caso-tipo do custo de espera sem relógio.

## Changelog
- **v1.0 (2026-12-09):** criação da skill por ordem do Felipe ("Cria as 10"). Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo da Fase 2 do pipeline (Protocolo Universal — skill mode completo conferido item a item: ID/versão, entradas, saídas, ferramentas, permissões, limites, critérios, testes, relação com as primas — tudo presente) + SkillSpector SAFE (score 0, 0 issues; relatório em ~/workspace/tools/skillspector-reports/hades-10/relogio-de-decisao.json). Correção aplicada: adicionada a seção "Evidências de homologação" (padrão das skills de referência HOM-001/DEC-001), que faltava na v1.0.

- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.

## Evidências de homologação
- 2026-12-09: TESTED — fila real de 6 decisões abertas do Felipe com relógio — prazos ancorados/rotulados, custo/dia com premissas, 1 item vencido reclassificado e 1 sem-relógio declarado. Entregável e QC: ~/workspace/hades-10-skills/testes/relogio-de-decisao/REPORT.md. Scan SkillSpector SAFE (score 0) arquivado em ~/workspace/skill-intake/vereditos.json.

### Lições do teste real (v1.2, 2026-12-10)
- Teste real (entregável: `FILA-RELOGIO.md` em `~/workspace/hades-10-skills/testes/relogio-de-decisao/`, QC no REPORT.md da mesma pasta): fila real com 6 decisões abertas do Felipe — prazos externos verificados, 1 proposto e rotulado, 1 declarado `a apurar`; zero prazos chutados.
- Casos-limite exercitados: item vencido (volume Railway/rocky-data) foi reclassificado como verificação, não mantido como decisão viva; GUARDIAN-001 ficou sem relógio, declarado — sem urgência fabricada.
- Limite descoberto: nenhum custo/dia monetário foi inventado (custos são risco nomeado); dois fatos seguem não verificados na fonte primária (preço de resgate do domínio, data do lapse do ChatGPT Plus) e pedem verificação antes de qualquer item voltar à mesa como dossiê.
