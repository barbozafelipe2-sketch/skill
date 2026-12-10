# SKILL-HERMES-CONT-001 — Herdeiro Silencioso

- **ID:** SKILL-HERMES-CONT-001
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (2026-12-09 — pipeline completo ordenado pelo Felipe: criar → melhorar → catalogar → testar; teste real executado com QC contra os critérios desta skill: página de legado real dos Shorts da Blue Blood (LEGADO.md no workspace do projeto) — checklist completo e armadilha real neutralizada (regra_visual superada no estado.json); entregável e QC em ~/workspace/hades-10-skills/testes/herdeiro-silencioso/REPORT.md)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "a skill que faz um agente novo entrar sem destruir o que já foi feito".

## Propósito
Projeto que morre, pausa por ordem do dono ou troca de agente não pode depender da memória de quem saiu. Esta skill produz a **página de legado**: a reconstrução de **uma página** do estado final de um projeto — onde parou (com evidência), por que parou (a causa registrada, não a presumida), o que **não pode ser esquecido** (decisões travadas, proibições, armadilhas já pagas), onde estão os artefatos (endereços), e o **próximo passo seguro** pra quem um dia retomar. O herdeiro — agente novo, outra IA, o próprio Felipe meses depois — lê uma página e continua sem destruir o que já foi feito nem repetir o que já foi pago pra aprender.

## Quando usar (gatilho)
- Projeto encerrado, cancelado ou pausado por decisão (do Felipe ou da frente) sem data de retomada.
- Troca de agente/IA dona de um projeto que continua.
- Projeto sem movimento há tempo relevante e com estado espalhado (risco de virar arqueologia).
- Antes de arquivar qualquer frente com artefatos vivos (repo, pasta, fila, automação).

## Quando NÃO usar
- Projeto ativo em execução normal: o estado dele é o CONTINUAR.md/VIGIA, não legado — legado é foto de encerramento/troca, não relatório de andamento.
- Pausa curta com retomada datada e mesmo agente: o CONTINUAR.md basta; legado seria duplicar.
- Pra apagar o projeto: legado **preserva**; exclusão é ato separado, com autorização própria, e o legado registra se ela acontecer.

## Relação com as primas (sem duplicar)
- **CONTINUAR.md / VIGIA:** o CONTINUAR.md é o estado vivo de trabalho em curso (retomar amanhã). A página de legado é o estado **final** de um projeto que parou ou trocou de dono (retomar um dia, por outro). Na troca de agente com projeto vivo, os dois coexistem: o legado congela o contexto; o CONTINUAR.md segue com o novo dono.
- **ancora (SKILL-HERMES-ANCORA-001):** a Âncora mantém o estado vivo **por frente** durante a vida dela. O legado é o fechamento dessa história quando a frente para — pode nascer da Âncora, mas é documento de encerramento, não de acompanhamento.
- **traducao-inter-ia (INT-001):** o handoff é de trabalho vivo entre IAs. O legado é o handoff **terminal**: quando não há receptor imediato, o bloco vai pra página de legado e espera o herdeiro.
- **autopsia-de-erro (APR-001):** se o projeto parou **por** uma falha, a causa na página de legado referencia a autópsia — o legado não re-diseca a falha, aponta pra dissecação.

- **Delimitação explícita (três herdeiros, objetos distintos):** Use herdeiro-silencioso quando o objeto é o legado de um projeto encerrado/pausado; use herdeiro-de-decisao quando o objeto é a página de decisão de uma sessão; use herdeiro-de-pr quando o objeto é assumir um PR abandonado.
- **Delimitação explícita:** Use herdeiro-silencioso quando o projeto parou (legado, sem receptor imediato); use traducao-inter-ia quando uma frente viva está mudando de IA (handoff).

## Ferramentas e permissões
- **Ferramentas:** os registros do projeto (CONTINUAR.md, relatórios, estado/estado.json, repos, pastas), a memória do Olympus e as decisões registradas do Felipe sobre o projeto.
- **Permissões:** ler, reconstruir e gravar a página de legado no workspace do projeto. Nenhuma permissão de retomar, apagar ou alterar o projeto legado — o herdeiro decide com o Felipe quando a hora chegar.

## Entradas
- **O projeto e seu motivo de parada/troca:** a decisão registrada (quem decidiu, quando, por quê) ou a ausência dela (declarada).
- **O estado final:** últimos artefatos, fila/pendências do projeto, automações ligadas a ele (crons, hooks) e o status de cada uma.
- **As decisões travadas e proibições** acumuladas no projeto (o que um herdeiro desavisado desfaria).

## Saídas
- **A página de legado** (uma página, no workspace do projeto, ex.: `LEGADO.md`), com: (1) o projeto em uma frase; (2) onde parou — estado final com evidência (arquivos, commits, contagens, datas); (3) por que parou — a causa registrada ou `causa não registrada` declarado; (4) o que não pode ser esquecido — decisões travadas, proibições, armadilhas e seus motivos; (5) mapa de artefatos — endereços de tudo que importa (repo, pastas, filas, automações e o estado delas: desligada/ativa/removida); (6) pendências que sobrevivem à parada (o que ainda pode vencer, cobrar ou quebrar sozinho); (7) o próximo passo seguro de retomada — o primeiro ato de quem voltar, e o que **não** fazer antes dele.
- **Registro da parada** no índice da frente (CONTINUAR.md ou memória do dia): a página existe, onde, e o que a disparou.

## Procedimento
### Etapa 1 — Reconstruir o estado final
1. Levantar dos registros (não da lembrança): último artefato produzido, última decisão, última execução — cada um com data e endereço.
2. Conferir automações do projeto (crons/hooks): ativas, pausadas ou removidas — automação órfã ligada é pendência viva, entra na seção 6.

### Etapa 2 — Fixar a causa e o intocável
1. A causa da parada sai do registro (ordem do Felipe, custo, bloqueio nomeado). Sem registro, escrever `causa não registrada` — inventar motivo elegante é a falha central desta skill.
2. Listar decisões travadas e proibições com o motivo de cada uma — é a seção que impede o herdeiro de "melhorar" o que foi decisão paga.

### Etapa 3 — Escrever a página e o passo seguro
1. Escrever a página no formato das Saídas, cabendo em uma leitura: detalhe vai pros artefatos linkados, não pro corpo.
2. O próximo passo seguro é **um** ato, executável e reversível por natureza (relêr, verificar, perguntar) — nunca "continuar a produção" genérico.
3. Registrar a existência da página no índice da frente e encerrar: o projeto para de ocupar a memória ativa sem virar buraco negro.

## Travas (invioláveis)
- **Uma página é o limite:** legado que ninguém lê inteiro não protege nada; o resto é endereço pros artefatos.
- **Causa só do registro:** motivo presumido ou reconstruído por simpatia é invenção — `causa não registrada` é resposta válida e obrigatória quando for o caso.
- **Automação órfã é pendência declarada:** legado que não lista cron/hook ativo do projeto está escondendo um processo vivo.
- **Legado não autoriza retomada:** a página prepara o herdeiro; retomar é decisão nova, do Felipe.

## Checklist do legado
- [ ] Estado final reconstruído dos registros, com datas e endereços
- [ ] Causa da parada do registro (ou `não registrada` declarado)
- [ ] Decisões travadas e proibições listadas com motivos
- [ ] Mapa de artefatos completo, incluindo automações e seus estados
- [ ] Pendências que sobrevivem à parada nomeadas
- [ ] Próximo passo seguro único e reversível
- [ ] Página gravada no workspace do projeto e registrada no índice da frente

## Critérios de aceite
- Todo projeto encerrado/pausado sem retomada datada ou trocado de agente tem página de legado completa no checklist.
- Um agente que nunca viu o projeto consegue, só com a página, dizer onde parou, por que, o que não tocar e qual o primeiro passo — sem perguntar a ninguém.
- Zero automações órfãs não declaradas em páginas de legado.

## Limites
- **O legado congela o passado, não o mundo:** endereços podem mudar e serviços podem morrer depois da página; quem retoma reverifica o mapa (fonte-viva) antes de agir sobre ele.
- **Reconstrução tardia perde detalhe:** legado escrito meses após a parada carrega as lacunas declaradas do que não foi registrado à época — outra razão pra escrever na parada, não depois.
- **Página não substitui os artefatos:** ela aponta; se o artefato sumiu, o legado registra a perda em vez de fingir completude.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** uma página de legado real for produzida pra um projeto real parado/trocado — checklist completo, causa do registro, automações conferidas — e o Felipe der o veredito sobre a página.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Proposta do Hades (2026-12-09):** texto da skill nº 10 da lista das 10.
2. **VIGIA (2026-12-03):** jobs longos e frentes vivem de CONTINUAR.md — o legado é o fechamento desse ciclo quando a frente para.
3. **Precedente interno (2026-12-03):** os Shorts da Blue Blood foram parados por ordem do Felipe com fila de refeitos preservada em estado.json — estado real que um herdeiro precisa encontrar pronto, não reconstruir de conversa.

## Changelog
- **v1.0 (2026-12-09):** criação da skill por ordem do Felipe ("Cria as 10"). Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo da Fase 2 do pipeline (Protocolo Universal — skill mode completo conferido item a item: ID/versão, entradas, saídas, ferramentas, permissões, limites, critérios, testes, relação com as primas — tudo presente) + SkillSpector SAFE (score 0, 0 issues; relatório em ~/workspace/tools/skillspector-reports/hades-10/herdeiro-silencioso.json). Correção aplicada: adicionada a seção "Evidências de homologação" (padrão das skills de referência HOM-001/DEC-001), que faltava na v1.0.

- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.

## Evidências de homologação
- 2026-12-09: TESTED — página de legado real dos Shorts da Blue Blood (LEGADO.md no workspace do projeto) — checklist completo e armadilha real neutralizada (regra_visual superada no estado.json). Entregável e QC: ~/workspace/hades-10-skills/testes/herdeiro-silencioso/REPORT.md. Scan SkillSpector SAFE (score 0) arquivado em ~/workspace/skill-intake/vereditos.json.

### Lições do teste real (v1.2, 2026-12-10)
- Teste real (entregável: `~/workspace/blue-blood-shorts-prod/LEGADO.md`, gravado no workspace do projeto como a skill manda; QC em `~/workspace/hades-10-skills/testes/herdeiro-silencioso/REPORT.md`): página de legado dos Shorts da Blue Blood com checklist completo — onde parou (10/10, nada publicado), causa só do registro (ordem do Felipe, 2026-12-03 17:00, cron removido) e automação conferida (nenhuma órfã ativa).
- Armadilha real detectada na reconstrução: o campo `regra_visual` do estado.json está superado e contradiz a lei estética vigente — a página o marca explicitamente, em vez de deixar o herdeiro seguir a regra morta.
- Pendências que sobrevivem nomeadas (fila de refeitos [6, 9, 2, 3, 4, 5, 7]; ElevenLabs até 2026-12-23) e próximo passo único, seguro e reversível (reler + conferir 1 frame do Short 06), com proibição de retomada automática.
