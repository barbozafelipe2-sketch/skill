# SKILL-HERMES-INT-001 — Tradução Inter-IA

- **ID:** SKILL-HERMES-INT-001
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (2026-12-09 — pipeline completo ordenado pelo Felipe: criar → melhorar → catalogar → testar; teste real executado com QC contra os critérios desta skill: dois handoffs reais produzidos (Hermes→Hades: decisão das 10; Hermes→Athena: GUARDIAN-001) com checklist de preservação 8/8 e aprovação pendente marcada NÃO CONSTA; entregável e QC em ~/workspace/hades-10-skills/testes/traducao-inter-ia/REPORT.md)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "converte o que uma IA quis dizer para o que a outra precisa saber para continuar, sem inventar consulta que nunca aconteceu".

## Propósito
No Olympus, trabalho muda de mãos entre IAs (Hermes, Athena, Artemis, Apollo, Poseidon, Hades) — e cada troca perde contexto, decisão e pendência se o handoff for um resumo solto. Esta skill produz o **bloco de handoff** no formato que a IA receptora consegue executar: o que é a frente, o que já foi **decidido** (e por quem, quando), o que está **pendente** (e de quem), o que foi **executado e verificado** (com prova, padrão VER-001), o que é **proibido/não repetir**, e o **próximo passo exato** esperado do receptor. E a trava central: handoff **nunca inventa** consulta, aprovação, leitura ou acordo que não aconteceu — o que não se sabe entra como `NÃO CONSTA`, não como suposição elegante.

## Quando usar (gatilho)
- Ao passar uma frente, decisão ou tarefa de uma IA pra outra (inclusive Hermes → Felipe colar pra outra IA, ou entre sessões/agentes do próprio Hermes).
- Ao preparar bloco de importação/exportação entre bibliotecas, repos ou sistemas de agentes diferentes.
- Quando um handoff recebido está incompleto e precisa ser devolvido com o que falta nomeado.

## Quando NÃO usar
- Mensagem simples dentro da mesma sessão e contexto (não é handoff, é conversa).
- Pra transferir **autoridade**: handoff transmite contexto, nunca permissão — aprovação do Felipe não viaja por handoff sem o registro dela.
- Pra resumir documento comum sem mudança de agente: isso é resumo, não tradução inter-IA.

## Relação com as primas (sem duplicar)
- **claude-handoff (catálogo):** handoff de sessões de código (contexto de implementação entre sessões Claude). Esta skill é o handoff **geral do Olympus**, entre IAs diferentes e sobre qualquer frente (decisão, projeto, biblioteca) — quando o destino é sessão de código, o formato dela pode ser o veículo, mas o checklist de preservação é desta.
- **Auditoria Cruzada do Olympus:** audita a obra registrada no HISTORY_LOG entre IAs. O handoff desta skill é o que **alimenta** essa troca com contexto íntegro; a auditoria confere a obra, o handoff preserva o contexto.
- **herdeiro-silencioso (CONT-001):** o legado é o handoff **final** de um projeto que morreu ou trocou de dono, em uma página. Handoff desta skill é de trabalho **vivo**, em andamento.
- **prova-de-execucao (VER-001):** o bloco "executado" do handoff só carrega o que passa no portão dela; o resto entra como pendente ou não verificado.

- **Delimitação explícita:** Use traducao-inter-ia quando uma frente viva muda de IA (handoff entre IAs diferentes, no formato executável); use claude-handoff quando é só passar uma conversa/sessão para um agente novo. E use herdeiro-silencioso, não esta, quando o projeto parou (legado terminal).

## Ferramentas e permissões
- **Ferramentas:** as fontes primárias da frente (documentos, repos, STATUS/HISTORY do Intercom quando aplicável, CONTINUAR.md da frente, memória do Olympus) e o canal de entrega (texto pro Felipe colar, doc, arquivo).
- **Permissões:** ler, montar e entregar o bloco. Nenhuma permissão de executar o próximo passo — quem executa é o receptor, dentro da autoridade dele.

## Entradas
- **A frente/tarefa:** o que está sendo passado, com suas fontes primárias.
- **O receptor:** qual IA/agente recebe e o que se espera dele (continuar, importar, auditar, decidir-preparar).
- **O histórico relevante:** decisões, execuções, pendências e proibições registradas.

## Saídas
- **O bloco de handoff**, com as seções: (1) Frente e objetivo; (2) Estado atual (executado × verificado, com provas); (3) Decisões tomadas (quem, quando, texto curto); (4) Pendências (o quê, de quem depende, prazo se houver); (5) Proibições e cuidados (o que não repetir, o que exige aprovação); (6) Próximo passo exato do receptor; (7) Fontes (onde o receptor relê o primário); (8) Lacunas declaradas (`NÃO CONSTA`: o que não foi possível confirmar).
- **Checklist de preservação** conferido item a item antes de enviar (contexto / decisão / pendência / prova / proibição / próximo passo).

## Procedimento
### Etapa 1 — Coletar do primário
1. Montar o conteúdo a partir das fontes primárias e dos registros (não da lembrança da sessão): decisões com data e autor, execuções com prova, pendências com dono.
2. O que não estiver em registro relível entra na seção Lacunas como `NÃO CONSTA` — nunca preenchido por inferência.

### Etapa 2 — Traduzir pro receptor
1. Escrever pensando no que o receptor **não** sabe: ele não viu a conversa, não tem a memória e não conhece as convenções implícitas — todo nome, arquivo e regra que importa é nomeado com endereço.
2. Separar fato, decisão e pendência em seções próprias: texto corrido que mistura os três é handoff falho.
3. Próximo passo em uma frase executável: verbo + objeto + critério de pronto.

### Etapa 3 — Conferir e enviar
1. Rodar o checklist de preservação item a item; item sem fonte volta pra Etapa 1 ou vira `NÃO CONSTA`.
2. Entregar no canal combinado (texto colável, doc, arquivo) e registrar a entrega (data, emissor, receptor, frente) no registro da frente.

## Travas (invioláveis)
- **Nunca inventar consulta que não aconteceu:** aprovação, leitura, acordo ou verificação sem registro entram como `NÃO CONSTA` — inventar é a falha central desta skill.
- **Autoridade não viaja:** o handoff não transfere permissão nem aprovação do Felipe; ele cita a aprovação registrada, com data, ou declara que ela não consta.
- **Decisão sem autor e data não é decisão:** entra como pendência ou lacuna até o registro aparecer.
- **O receptor não herda o que não está no bloco:** se não está escrito com endereço, não foi passado — a completude é responsabilidade do emissor.

## Checklist de preservação
- [ ] Frente e objetivo nomeados
- [ ] Executado × verificado com provas (padrão VER-001)
- [ ] Decisões com autor e data
- [ ] Pendências com dono (e prazo, se houver)
- [ ] Proibições e cuidados explícitos
- [ ] Próximo passo executável em uma frase
- [ ] Fontes com endereços relíveis
- [ ] Lacunas declaradas como `NÃO CONSTA`

## Critérios de aceite
- Todo handoff entre IAs sai no formato desta skill e passa no checklist inteiro.
- Zero aprovações/consultas/verificações inventadas: tudo que o bloco afirma tem registro ou está marcado `NÃO CONSTA`.
- O receptor consegue começar pelo próximo passo sem pedir o contexto de novo (quando pede, a lacuna volta como ajuste desta skill).

## Limites
- **Handoff preserva, não ressuscita:** contexto que nunca foi registrado não pode ser traduzido — a seção Lacunas é a fronteira honesta do bloco.
- **Formato do receptor manda no veículo:** cada IA tem seu canal (colar texto, doc, repo); a estrutura das seções é fixa, o veículo adapta.
- **Handoff envelhece:** bloco de frente viva tem data; reutilizar handoff antigo sem reverificar o estado é reutilizar retrato como se fosse espelho (fonte-viva).

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** um handoff real entre IAs rodar neste formato — bloco completo, checklist de preservação conferido item a item, zero invenções (tudo com registro ou `NÃO CONSTA`) — com o veredito do Felipe sobre o bloco.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Proposta do Hades (2026-12-09):** texto da skill nº 8 da lista das 10.
2. **Protocolo Hermes / Intercom:** as IAs do Olympus não compartilham memória automática; STATUS_ATUAL e HISTORY_LOG são a memória comum registrada — o handoff desta skill é a ponte pontual entre eles.
3. **Precedente interno (2026-12-09):** a própria contribuição do Hades (GUARDIAN-001) chegou com a proposta de "bloco de handoff pra Athena importar no padrão SHA-256" — o caso real que motiva o formato.

## Changelog
- **v1.0 (2026-12-09):** criação da skill por ordem do Felipe ("Cria as 10"). Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo da Fase 2 do pipeline (Protocolo Universal — skill mode completo conferido item a item: ID/versão, entradas, saídas, ferramentas, permissões, limites, critérios, testes, relação com as primas — tudo presente) + SkillSpector SAFE (score 0, 0 issues; relatório em ~/workspace/tools/skillspector-reports/hades-10/traducao-inter-ia.json). Correção aplicada: adicionada a seção "Evidências de homologação" (padrão das skills de referência HOM-001/DEC-001), que faltava na v1.0.

- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.

## Evidências de homologação
- 2026-12-09: TESTED — dois handoffs reais produzidos (Hermes→Hades: decisão das 10; Hermes→Athena: GUARDIAN-001) com checklist de preservação 8/8 e aprovação pendente marcada NÃO CONSTA. Entregável e QC: ~/workspace/hades-10-skills/testes/traducao-inter-ia/REPORT.md. Scan SkillSpector SAFE (score 0) arquivado em ~/workspace/skill-intake/vereditos.json.

### Lições do teste real (v1.2, 2026-12-10)
- Teste real (entregável: `HANDOFFS.md` em `~/workspace/hades-10-skills/testes/traducao-inter-ia/`, QC no REPORT.md da mesma pasta): dois handoffs reais nas 8 seções do formato, com checklist de preservação conferido item a item.
- Trava exercitada de verdade: no bloco Hermes→Athena (GUARDIAN-001), a aprovação do Felipe foi registrada como NÃO CONSTA, com dono e pendência — o "se você aprovar" do Hades não foi presumido como aprovação dada.
- Limite declarado nos blocos: handoff é mapa, não fonte — autoridade não viaja; a importação segue dependendo da aprovação do Felipe e do arquivo-fonte, citados com endereço relível.
