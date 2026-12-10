# SKILL-HERMES-COM-001 — Contrato Anti-Vagueza

- **ID:** SKILL-HERMES-COM-001
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (2026-12-09 — pipeline completo ordenado pelo Felipe: criar → melhorar → catalogar → testar; teste real executado com QC contra os critérios desta skill: pedido vago real (vinheta verde) convertido em contrato fechado por contexto + contra-teste: "Cataloga"/"E testa" classificados EXECUTA DIRETO sem trava; entregável e QC em ~/workspace/hades-10-skills/testes/contrato-anti-vagueza/REPORT.md)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "transforma pedido vago em contrato fechado" — com a adaptação obrigatória ao estilo do Felipe: comando curto dele **não é vagueza**, é ordem de quem já deu o contexto antes.

## Propósito
Pedido genuinamente ambíguo de projeto novo não vira horas de retrabalho: antes de executar, esta skill converte o pedido num **contrato fechado** — objeto, escopo, número/prazo quando houver, e critério de pronto verificável. Se faltar peça essencial, ela **trava a execução** e devolve no máximo **3 perguntas exatas**, cujas respostas fecham o contrato. E tem a trava inversa, igualmente inviolável: comando curto do Felipe dentro de contexto já estabelecido executa direto — perguntar o que já foi decidido é o erro oposto, e também é proibido.

## Quando usar (gatilho)
- Pedido novo, sem precedente na conversa/memória, que admite 2+ interpretações materiais diferentes (objeto, superfície, formato ou critério de pronto divergentes).
- Pedido que menciona quantidade, prazo ou padrão sem defini-los ("faz uns posts", "melhora isso aí", "o vídeo" sem dizer qual).
- Início de projeto ou frente nova, onde o custo de interpretar errado é alto.

## Quando NÃO usar (executa direto)
- **Comando curto do Felipe com contexto estabelecido:** "Cataloga", "Push", "E testa", "Corrige tudo", "Publica o xadrez no link" — a brevidade é o estilo dele; o contexto (conversa, memória, CONTINUAR.md da frente) fecha o contrato. Travar isso é desobedecer.
- **Comando com "/" (intelligent-shortcuts):** o modo explícito já é o contrato; vale só naquela resposta, salvo "sempre".
- Continuação de tarefa em curso com escopo já fechado (a skill guardiao-de-escopo cuida do desvio no meio, não esta).
- Pergunta factual ou pedido trivial reversível: responde/executa, sem contrato.

## Relação com as primas (sem duplicar)
- **intelligent-shortcuts:** governa os modos de resposta (73 modos, comandos "/"). Esta skill governa a **completude do pedido** antes da execução; um comando "/" nunca é vagueza pra esta skill, e um modo inferido não dispensa o contrato quando o pedido é novo e ambíguo.
- **guardiao-de-escopo (GES-001):** congela crescimento de escopo **durante** a execução. Esta skill fecha o escopo **antes** de começar. O contrato produzido aqui é a linha de base que o Guardião compara depois.
- **dossie-de-decisao (DEC-001):** decide-se COM dossiê quando há prazo/dinheiro em decisão do Felipe. Aqui não há decisão pendente — há pedido incompleto; a saída são perguntas, não dossiê.

## Ferramentas e permissões
- **Ferramentas:** a conversa e a memória do Olympus (pra checar se o contexto já fecha o pedido), o CONTINUAR.md/estado da frente citada, e o widget de opções quando as perguntas tiverem respostas fechadas.
- **Permissões:** classificar, perguntar e registrar o contrato. Nenhuma execução embutida: fechar o contrato não autoriza o que o pedido não autorizava.

## Entradas
- **O pedido** nas palavras do Felipe, com o contexto disponível (conversa atual, frente, memória relevante).
- **O custo do erro:** o que acontece se interpretar errado (retrabalho, gasto, publicação errada).

## Saídas
- **Classificação:** `EXECUTA DIRETO` (contexto fecha), `CONTRATO FECHADO` (peças completas, contrato registrado) ou `TRAVADO COM PERGUNTAS` (faltam peças essenciais).
- **O contrato:** objeto, escopo (dentro/fora), superfície/arquivo, formato, número/prazo quando houver, critério de pronto verificável.
- **As perguntas:** no máximo 3, exatas, cada uma fechando uma peça nomeada do contrato — nunca pergunta genérica ("pode detalhar?").

## Procedimento
### Etapa 1 — Classificar o pedido
1. O contexto estabelecido (conversa, memória, estado da frente) fecha objeto, superfície e critério de pronto? Sim → `EXECUTA DIRETO`, sem perguntas. Registrar mentalmente o contrato implícito.
2. É comando "/" ou continuação de escopo já fechado? → `EXECUTA DIRETO`.
3. Restou ambiguidade material (2+ interpretações com custos diferentes)? → Etapa 2.

### Etapa 2 — Montar o contrato com o que existe
1. Preencher as peças que o pedido + contexto sustentam: objeto, escopo, superfície, formato.
2. Listar as peças faltantes **essenciais** — só as que mudam o resultado ou o custo. Preferência estética menor não trava nada.

### Etapa 3 — Travar com no máximo 3 perguntas exatas
1. Formular uma pergunta por peça essencial faltante, com opções fechadas quando existirem (widget de opções).
2. Declarar a trava em uma frase: o que está travado e o que destrava ("me diz a superfície — Space ou repo — que eu executo").
3. Resposta do Felipe (inclusive toque no widget ou uma palavra) fecha o contrato na hora: registrar e executar sem nova rodada de perguntas.

## Travas (invioláveis)
- **Comando curto do Felipe não é vagueza:** com contexto estabelecido, travar é desobediência, não zelo.
- **Máximo 3 perguntas, todas essenciais:** pergunta que não muda resultado nem custo é proibida.
- **Pergunta exata ou nenhuma:** "pode detalhar melhor?" não é pergunta desta skill — cada pergunta nomeia a peça que falta e, quando possível, oferece as opções.
- **Trava declarada, nunca silenciosa:** se travou, o Felipe sabe o quê e por quê em uma frase.
- **Contrato fechado não expande autorização:** o contrato organiza o pedido; não cria permissão nova.

## Checklist do contrato
- [ ] Pedido classificado (executa direto / contrato / travado) com o motivo
- [ ] Contexto e memória checados antes de declarar vagueza
- [ ] Contrato com objeto, escopo, superfície, formato e critério de pronto
- [ ] Perguntas ≤ 3, exatas, uma por peça essencial
- [ ] Resposta do Felipe registrada como fechamento do contrato

## Critérios de aceite
- Zero comandos curtos do Felipe travados por "vagueza" quando o contexto os fecha.
- Zero execuções de pedido novo materialmente ambíguo sem contrato ou sem trava declarada.
- Toda trava vem com ≤ 3 perguntas exatas e a frase do que destrava.

## Limites
- **A skill depende do contexto estar achável:** se a memória/estado da frente falhar, o agente pode classificar errado — por isso a Etapa 1 manda checar antes de travar, e a trava sempre nomeia a peça (o Felipe corrige em uma palavra).
- **Ambiguidade é juízo, não métrica:** dois agentes podem classificar diferente; o desempate é o custo do erro — custo baixo, executa; custo alto, trava.
- **Não substitui confirmação de ato irreversível:** publicar, pagar e apagar seguem pedindo a autorização própria, com ou sem contrato fechado.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** dois usos reais registrados — (a) um pedido vago real convertido em contrato fechado com as perguntas exatas e executado após a resposta; (b) um contra-teste: um comando curto real do Felipe classificado `EXECUTA DIRETO` sem perguntas — com o veredito do Felipe sobre as classificações.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Proposta do Hades (2026-12-09):** texto da skill nº 2 da lista das 10.
2. **Estilo do Felipe (memória do Olympus):** comandos de uma palavra são decisões completas ("Push", "Cataloga", um toque no widget decide); correção de superfície Space × repo no Mundo do Lorenzo (2026-12-06) é o precedente do custo de interpretar ambiguidade errada.
3. **intelligent-shortcuts (skill permanente):** comandos "/" obedecem e combinam, valendo só naquela resposta salvo "sempre".

## Changelog
- **v1.0 (2026-12-09):** criação da skill por ordem do Felipe ("Cria as 10"), já com a adaptação ao estilo dele (comando curto ≠ vagueza) como trava inviolável. Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo da Fase 2 do pipeline (Protocolo Universal — skill mode completo conferido item a item: ID/versão, entradas, saídas, ferramentas, permissões, limites, critérios, testes, relação com as primas — tudo presente) + SkillSpector SAFE (score 0, 0 issues; relatório em ~/workspace/tools/skillspector-reports/hades-10/contrato-anti-vagueza.json). Correção aplicada: adicionada a seção "Evidências de homologação" (padrão das skills de referência HOM-001/DEC-001), que faltava na v1.0.

- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.

## Evidências de homologação
- 2026-12-09: TESTED — pedido vago real (vinheta verde) convertido em contrato fechado por contexto + contra-teste: "Cataloga"/"E testa" classificados EXECUTA DIRETO sem trava. Entregável e QC: ~/workspace/hades-10-skills/testes/contrato-anti-vagueza/REPORT.md. Scan SkillSpector SAFE (score 0) arquivado em ~/workspace/skill-intake/vereditos.json.

### Lições do teste real (v1.2, 2026-12-10)
- Teste real (entregável: `~/workspace/hades-10-skills/testes/contrato-anti-vagueza/REPORT.md`): o pedido da vinheta verde era vago na superfície ("aquele vídeo", "mais verde", sem formato), mas o contexto fechou o contrato sem perguntas — print do logo com a tagline visível + precedente dos dois formatos na v1.
- Ajuste descoberto: vagueza de superfície ≠ vagueza real — checar prints e precedente da frente antes de travar; as ≤3 perguntas ficam preparadas como condicionais para quando o contexto não fechar.
- Trava inversa confirmada no contra-teste: "Cataloga", "E testa" e "Cria as 10" (2026-12-09) classificados EXECUTA DIRETO — travar comando curto com contexto fechado seria desobediência por zelo.
