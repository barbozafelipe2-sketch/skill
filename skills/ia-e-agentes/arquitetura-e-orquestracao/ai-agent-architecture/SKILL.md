# SKILL-SL-002 — AI Agent Architecture

- **ID:** SKILL-SL-002
- **Fonte:** Skills Library (Hermes) — manual local `AI Agent Architecture`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a projetar, avaliar e auditar sistemas de agentes — distinguindo workflow de loop de agente, definindo contratos de ferramentas, estado, orçamentos e gates de aprovação — para que o agente falhe visivelmente, pare dentro do orçamento e deixe rastro auditável.

## Quando usar (gatilho)
- Ao desenhar um workflow/agente novo ou decidir se uma tarefa precisa de agente, workflow fixo ou resposta one-shot.
- Ao avaliar um sistema de agentes de terceiros (ex.: Paperclip, Automaton, OpenJarvis, Zeus Proxy) antes de instalar/adotar.
- Ao adicionar delegação/subagentes, ferramentas ou gates a um sistema existente.
- Após falha em produção, troca de modelo/prompt/ferramentas, para re-testar contra o conjunto de avaliação.

## Quando NÃO usar
- Para construir agente quando os passos podem ser escritos antes e não ramificam por julgamento do modelo — isso é workflow fixo, não agente.
- Para substituir guardrails por segurança em nível de prompt — "pedir gentilmente" não substitui remover capacidade ou bloquear a ferramenta.
- Para escalar multi-agente antes de um agente único falhar demonstradamente em coordenação.
- Para tratar organizações multi-agente "zero-human" como produtores confiáveis validados — são experimentos demonstrados.

## Entradas
- Tarefa a executar e a decisão que genuinamente exige modelo em runtime.
- Ferramentas disponíveis/necessárias e seus efeitos colaterais.
- Definição de "done", limites de passos/custo/tempo e lista de ações irreversíveis.
- Lojas de estado disponíveis (arquivos/DB) e requisitos de identidade/permissões (contas, escopos, ambientes).

## Saídas
- Design one-pager do agente/workflow (classe, loop, ferramentas, estado, guardrails, kill switch, logs).
- Tabela de classificação de ferramentas e configuração de gates/orçamentos.
- Conjunto de avaliação executado com resultados comparados e manual do operador.

## Procedimento
1. Classifique a tarefa: one-shot, workflow fixo ou loop aberto de agente. Se os passos podem ser escritos antes e não ramificam por julgamento do modelo, construa workflow; agente só se a ramificação é o trabalho. Nomeie a única decisão que exige modelo em runtime — se não houver, não há agente.
2. Desenhe o loop: entradas, ferramentas, decisão do modelo em cada passo e condição de saída — incluindo saídas de falha (max steps, orçamento, erro irrecuperável de ferramenta, rejeição humana em gate).
3. Defina os contratos das ferramentas: nome, propósito em uma linha, entradas tipadas, formato do resultado e significado dos erros, escritos para um estranho inteligente. Prefira valores enumerados e IDs explícitos; documente efeitos colaterais na própria descrição. Teste: lendo só a descrição, dá para prever quando NÃO chamar a ferramenta?
4. Desenhe a loja de estado: o que persiste (arquivos/DB), o que é efêmero, o que dispara o carregamento de cada peça, e a fonte da verdade para cada tipo de estado (progresso, preferências, histórico), evitando sobrescrita entre execuções concorrentes/retomadas.
5. Defina os guardrails: orçamentos (passos, tokens, dinheiro), ações permitidas e lista de gates de aprovação imposta fora do modelo. Classifique cada ferramenta uma vez — autônoma, autônoma-com-log ou gated — na configuração, não no prompt.
6. Construa a menor versão: um agente, poucas ferramentas, tarefa real em alvo inofensivo. Evite multi-agente até um agente único falhar demonstradamente em coordenação.
7. Instrumente antes de escalar: trace cada execução (passos, erros de ferramenta, custo). Corrija a maior classe de falha. Teste: reconstruir, só pelo log, o que o agente fez, por quê e quanto custou.
8. Adicione delegação só onde compensa: subtarefas paralelas, independentes ou pesadas em contexto. Dê a cada subagente brief limitado, orçamento próprio e formato de retorno definido.
9. Teste contra o conjunto de avaliação: rode as tarefas fixas com resultados conhecidos após cada mudança relevante (prompt, ferramentas, modelo, guardrails), incluindo ao menos um caso adversarial (saída malformada, instruções contraditórias em conteúdo recuperado, pedido que deve bater em gate).
10. Escreva o manual do operador: como iniciar, monitorar, pausar, matar e recuperar o sistema (inclusive limpeza/rollback após parada com ações parciais) — operável sem ler código.

## Ferramentas/permissões
nenhuma ferramenta específica — conhecimento procedimental (o manual cita, como fontes, documentação de tool use/agent SDKs e a especificação MCP)

## Limites e riscos
- Segurança em nível de prompt ("pedir gentilmente para não fazer") não substitui remover capacidade ou bloquear a ferramenta.
- Organizações multi-agente em larga escala / "zero-human companies" são experimentos demonstrados, não produtores confiáveis validados; viés de LLM-julgador e custo de coordenação são preocupações documentadas.
- Padrões de orquestração (chaining, routing, parallelization, orchestrator–worker, evaluator–optimizer) só devem subir de degrau quando a falha específica do padrão mais simples justificar.
- Resumos de contexto podem descartar silenciosamente uma restrição — manter restrições duras em bloco persistente recarregado verbatim.

## Critérios de aceite
- Condição de saída escrita em uma frase
- Saídas de falha definidas (orçamento, timeout, erro irrecuperável, rejeição humana)
- Orçamento imposto por código, não por gentileza do prompt
- Ações irreversíveis bloqueadas fora do modelo
- Descrições de ferramentas legíveis por estranho inteligente, com efeitos colaterais declarados
- Cada ferramenta classificada como autônoma, logged ou gated — em configuração
- Fonte da verdade do estado nomeada para cada tipo de estado
- Trace completo de uma execução real revisado por humano
- Conjunto de avaliação executado após a última mudança de prompts, ferramentas ou modelo
- Operador consegue iniciar, pausar, matar e recuperar sem ler código
- CVEs/advisories conhecidos checados para cada componente

---

## Anexo fundido — `agentes-claude-code-e-mcp` (fusão 2026-11-20, auditoria de skills)

Anexo de fontes do Radar (ex-SKILL-RAD-01): agentes, Claude Code e MCP conforme vetados pelo Radar (cursos do Nick Saraev, mods do Ben AI, regra das 8 tentativas da Sabrina) como camada de fontes desta skill canônica (SL-002). A camada de integração MCP executável é a skill irmã `mcp-tool-integration` (SL-003).

Texto preservado da skill fundida:

# SKILL-RAD-01 — Agentes, Claude Code e MCP: construir agentes e trabalhar com Claude Code em paralelo

- **ID:** SKILL-RAD-01
- **Fonte:** Radar de Criadores — biblioteca temática, capítulo 1 — Agentes, Claude Code e MCP
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacitar a construir agentes de IA e a trabalhar com Claude Code de forma estruturada: montar um primeiro agente no n8n (LLM + ferramentas + memória), operar o Claude Code de ponta a ponta (CLAUDE.md, skills, sub-agentes, worktrees, MCP), desenhar a arquitetura de um agente pessoal com memória em markdown e voz, e escalar corretamente quando o vibe coding com agentes trava — pela Regra das 8 tentativas.

## Quando usar (gatilho)
- Ao criar um agente novo, simples ou para cliente, sem escrever código (padrão n8n).
- Ao organizar ou escalar o trabalho com Claude Code num projeto (contexto, skills, paralelização).
- Ao desenhar ou revisar a arquitetura de um agente pessoal (memória, skills, voz, integrações, dashboard).
- Quando um agente de código falha repetidamente no mesmo problema durante vibe coding.

## Entradas
- Para o agente no n8n: conta/ambiente n8n, modelo (LLM) escolhido e a API externa que servirá de ferramenta.
- Para Claude Code: projeto/repositório, CLAUDE.md e estrutura `.claude` (skills, hooks, comandos).
- Para a arquitetura pessoal: notas em markdown (memória, calendário, objetivos) e integrações pretendidas (ex.: Google Agenda, Gmail).
- Para escalonamento: o código gerado até o ponto da falha repetida.

## Procedimento
1. **Distinga automação de agente:** automação tradicional segue fluxo fixo; agente de IA é o modelo decidindo quais ferramentas usar. Todo agente segue o esqueleto mínimo: **LLM + ferramentas + memória** dentro de um workflow.
2. **Monte o primeiro agente no n8n (receita em 6 passos):** distinguir automação de agente → criar workflow com chat trigger → adicionar o nó AI Agent ligado a um modelo → plugar as ferramentas externas (no exemplo do capítulo, uma API de clima — o "Weatherbot") → ligar a memória de conversa para manter contexto → testar no chat do n8n. Montado uma vez, o padrão vira gabarito reutilizável para agentes novos.
3. **Opere o Claude Code como sistema único:** instalação e IDE; CLAUDE.md como "cérebro do projeto"; hooks e slash commands; estrutura da pasta `.claude`; gestão de contexto; MCP — avaliando quanto de token cada MCP custa antes de adotar; criação de skills (estrutura e construção); sub-agentes; agent teams; git worktrees; deploy de APIs.
4. **Paralelize com sub-agentes + worktrees:** rode várias instâncias ao mesmo tempo, cada worktree isolada no mesmo repositório (exemplo mostrado no capítulo: escalar classificação de e-mails); transforme skills em sub-agentes especializados reutilizáveis.
5. **Desenhe o agente pessoal (padrão SAGITARIUS):** cérebro = Claude Code; memória em notas pessoais em markdown (memória, calendário, objetivos); skills como nós de um grafo que, ao clicar, mostram as conexões; voz via pipeline STT > LLM > TTS; integrações com Google Agenda e Gmail; interface como dashboard espacial que torna skills, memória e objetivos visíveis e clicáveis.
6. **Escale com a Regra das 8 tentativas:** se a IA falhar 8 tentativas seguidas no mesmo problema, pare de repetir prompts vagos — leia o código gerado e dê instruções técnicas detalhadas (no caso demonstrado, desacoplar a rotação do boss lendo posição/rotação do estado global, num jogo 3D construído com Windsurf AI + Claude Sonnet 3.7 + Three.js/React Three Fiber sem edição manual).

## Saídas
- Agente funcional no n8n seguindo o gabarito LLM + ferramentas + memória, testado no chat.
- Setup de Claude Code organizado (CLAUDE.md, skills, sub-agentes, worktrees) e custo de tokens dos MCPs avaliado.
- Arquitetura de agente pessoal documentada, com dashboard de skills/memória/objetivos como referência.
- Problema travado destravado por instrução técnica detalhada após leitura do código, quando a Regra das 8 é acionada.

## Ferramentas/permissões
n8n (nó AI Agent, chat trigger, memória), Claude Code (CLAUDE.md, pasta `.claude`, hooks, slash commands, MCP, skills, sub-agentes, git worktrees), Windsurf AI, Three.js/React Three Fiber, pipeline de voz STT > LLM > TTS, Google Agenda e Gmail — conforme citados nos vídeos do capítulo.

## Limites e riscos
- Conclusão honesta registrada no capítulo: 100% vibe coding não se sustenta em projeto real — a Regra das 8 existe porque o vibe coding puro quebra.
- O curso de Claude Code de Nick Saraev é topo de funil da comunidade paga dele (Maker School), mas o capítulo registra o conteúdo técnico como real e completo.
- O tutorial passo a passo do SAGITARIUS fica no curso pago do autor; o capítulo extrai a arquitetura descrita abertamente na legenda e demonstrada em tela, não o passo a passo.
- Cada MCP conectado ao Claude Code consome tokens de contexto — adotar sem avaliar o custo degrada a gestão de contexto.

## Critérios de aceite
- Agente no n8n responde no chat usando a ferramenta plugada e mantém contexto pela memória.
- Trabalho paralelo roda em worktrees isoladas sem conflito, com skills convertidas em sub-agentes reutilizáveis.
- Falha repetida foi escalada na 8ª tentativa com instrução técnica derivada da leitura do código — não com o 9º prompt vago.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
