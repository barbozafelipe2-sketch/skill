# SKILL-HERMES-AGENT-001 — Criação de Agentes (base oficial Anthropic)

- **ID:** SKILL-HERMES-AGENT-001
- **Versão:** 1.0 (2026-12-08)
- **Status:** DOCUMENTED (não testada — conhecimento documentado destilado de fontes primárias, não capacidade certificada; vira TESTED após o primeiro agente construído com este procedimento numa tarefa real, com evidência registrada)
- **Fonte:** ordem direta do Felipe (2026-12-08) — "todo o conteúdo, todas as fontes, todos os cursos transformados em uma skill de criação de agente pra servir de base na hora de codificar e criar um agente". Formada pela `radar-skill-factory` a partir EXCLUSIVAMENTE de documentação e cursos oficiais da Anthropic, lidos na fonte em 2026-12-08. Fontes e mapa de cursos: `references/fontes-e-cursos.md`. Padrões destilados com esqueletos: `references/padroes.md`.

## Objetivo
Ser a base única de referência e procedimento do Hermes sempre que for projetar, codificar ou revisar um agente: arquitetura, escolha workflow × agente autônomo, os 5 padrões oficiais da Anthropic, harness de longa duração, memória, skills, subagentes, MCP, hooks, gates de aprovação, segurança e avaliação — destilados das fontes primárias, não de resumos de terceiros.

## Quando usar
- Ao projetar um agente novo (qualquer frente: Olympus/Zeus Proxy, Miami, automações, bots de cliente).
- Ao codificar com Claude Agent SDK, Claude Code, API direta ou MCP.
- Ao revisar/auditar um agente existente (próprio ou de terceiro) contra os padrões oficiais.
- Ao decidir se uma tarefa pede workflow determinístico, agente autônomo, ou nem sistema agêntico.
- Ao montar harness de tarefa longa (várias sessões/janelas de contexto).

## Quando NÃO usar
- Tarefa simples de chamada única de LLM (prompt + retrieval resolve) — a própria Anthropic recomenda não construir sistema agêntico nesse caso.
- Operar um agente já pronto no dia a dia (isso é uso, não criação) — salvo ao diagnosticar falha de arquitetura.

## Entradas
- A tarefa/problema que o agente deve resolver, com critério de sucesso declarável.
- Ambiente e superfícies disponíveis (API, Claude Code, Agent SDK, Managed Agents, MCP servers existentes).
- Restrições do Felipe: orçamento/custo, o que exige aprovação humana, dados sensíveis envolvidos, sandbox disponível.
- Skills locais relacionadas (ver Referências cruzadas) quando o agente for operar dentro do Olympus.

## Saídas
- Desenho do agente: padrão escolhido (com justificativa), loop, ferramentas (com ACI documentada), memória, skills/subagentes, gates, condições de parada.
- Código/esqueleto do agente na stack escolhida (API direta, Agent SDK ou Claude Code).
- Plano de avaliação: checks executáveis (pass/fail), ambiente de teste sandbox, métricas de observabilidade.
- Registro do que foi decidido e por quê (pra auditoria e retomada em sessões futuras).

## Procedimento

### 1. Decidir SE é agente — e de que tipo (fonte: Building Effective Agents)
1. **Regra-mãe da Anthropic: a solução mais simples que funciona.** Sistemas agênticos trocam latência e custo por desempenho em tarefa; só adicione complexidade quando ela demonstrar melhorar o resultado.
2. Escada de decisão, nesta ordem:
   - **Chamada única otimizada** (prompt + retrieval + exemplos em contexto) — suficiente pra maioria das aplicações. Pare aqui se resolver.
   - **Workflow** — LLM e ferramentas orquestrados por caminhos de código predefinidos. Escolher quando a tarefa é bem definida e previsibilidade/consistência importam.
   - **Agente autônomo** — o LLM dirige dinamicamente o próprio processo e o uso de ferramentas, em loop, com feedback do ambiente. Escolher quando o número de passos é imprevisível, o caminho não pode ser hardcoded e há confiança testada na decisão do modelo.
3. **Frameworks:** começar pela API direta sempre que possível (muitos padrões cabem em poucas linhas); frameworks (Agent SDK, Strands, etc.) aceleram o início mas adicionam abstração que obscurece prompts/respostas e dificulta debug. Se usar framework, entender o código por baixo dele — suposição errada sobre o que roda por baixo é fonte comum de erro.
4. Registrar a decisão e o motivo antes de codificar. Complexidade sem justificativa registrada = retrabalho futuro.

### 2. Escolher o padrão (detalhe e esqueletos em `references/padroes.md`)
Bloco fundamental: **LLM aumentado** — modelo + retrieval + ferramentas + memória, com interface fácil e bem documentada (MCP é a via padrão de integração de ferramentas de terceiros).

| Padrão | Quando usar | Quando NÃO usar |
|---|---|---|
| **Prompt chaining** | Tarefa decomponível em subtarefas fixas e limpas; trocar latência por precisão; gates programáticos entre etapas | Passos imprevisíveis ou dependentes de julgamento aberto |
| **Routing** | Categorias distintas melhor tratadas separadas; classificação confiável (LLM ou classificador clássico); rotear fácil→modelo barato, difícil→modelo capaz | Categorias difusas ou classificação não confiável |
| **Parallelization** (sectioning / voting) | Subtarefas independentes (velocidade) ou múltiplas tentativas/perspectivas (confiança); guardrail separado da resposta | Subtarefas interdependentes; custo multiplicado sem ganho medido |
| **Orchestrator-workers** | Tarefa complexa cujas subtarefas NÃO são previsíveis (ex.: codificação multi-arquivo, pesquisa multi-fonte); orquestrador decompõe dinamicamente e sintetiza | Subtarefas previsíveis (aí é chaining/parallelization, mais barato e auditável) |
| **Evaluator-optimizer** | Critérios de avaliação claros + refinamento iterativo com valor mensurável; o avaliador consegue dar o feedback que um humano daria | Critério subjetivo sem métrica; loop sem ganho demonstrável entre rodadas |
| **Agente autônomo (loop)** | Problema aberto, passos imprevisíveis, ambiente confiável, com ground truth a cada passo | Tarefa de caminho fixo; ambiente sem como verificar progresso; custo/erro composto inaceitável |

Padrões se combinam e se customizam — medir desempenho e iterar, sempre.

### 3. Desenhar o loop do agente
1. **Loop básico:** instrução do usuário → planejamento → ação (tool call) → **ground truth do ambiente** (resultado real da ferramenta/execução) → avaliação do progresso → próxima ação, até concluir ou bater condição de parada.
2. **Condições de parada obrigatórias:** tarefa concluída (critério verificável), número máximo de iterações/turnos, orçamento máximo, bloqueio sem saída. Agente sem condição de parada não vai pra produção.
3. **Checkpoints humanos:** pausar pra feedback/julgamento humano em marcos definidos e ao encontrar bloqueios — autonomia não elimina o gate, só muda onde ele fica.
4. **Transparência:** o agente mostra os passos de planejamento explicitamente (princípio oficial nº 2) — plano visível é pré-condição de auditoria.

### 4. Desenhar as ferramentas (ACI — Agent-Computer Interface)
A Anthropic gastou mais tempo otimizando ferramentas do que o prompt no agente de SWE-bench. Tratar ACI com o mesmo cuidado de uma HCI:
1. Formato que o modelo escreve sem esforço: próximo do texto natural que ele viu na internet; sem overhead de formatação (nada de contar linhas em header de diff, nada de escapar código dentro de JSON quando markdown resolve).
2. Dar tokens pro modelo "pensar" antes de se encurralar num formato.
3. Definição completa: descrição clara, exemplos de uso, casos de borda, formato de entrada, fronteira explícita com ferramentas parecidas. Parâmetros com nomes óbvios — escrever como docstring pra um dev júnior.
4. **Poka-yoke:** desenhar argumentos de forma que errar seja difícil (ex.: exigir caminhos absolutos eliminou a classe inteira de erros de path relativo no SWE-bench).
5. Testar as ferramentas com muitos inputs de exemplo, observar os erros do modelo e iterar — ferramenta não testada é hipótese.

### 5. Memória e contexto
1. **Memory tool (API):** ferramenta client-side (`memory_20250818`) — o Claude pede operações de arquivo em `/memories` e a SUA aplicação executa contra o storage que você controla. Comandos: `view`, `create`, `str_replace`, `insert`, `delete`, `rename`. Handler obrigatoriamente rejeita paths fora de `/memories` (proteção contra path traversal: validar prefixo, resolver caminho canônico, rejeitar `../` e variantes encodadas).
2. **Padrão just-in-time:** não carregar tudo no contexto; o agente grava o que aprende em arquivos de memória e relê sob demanda. Contexto ativo fica focado na tarefa.
3. **Combinar com compactação:** compaction resume o contexto antigo server-side; memória preserva o que precisa sobreviver ao resumo. Em agente longo, usar os dois.
4. **Higiene de memória:** limitar tamanho de arquivos, expirar memória não acessada, validar/expurgar dado sensível antes de gravar (o modelo costuma recusar, mas a garantia é do seu handler).
5. **Claude Code / Agent SDK:** memória carrega de `.claude/` do projeto e `~/.claude/` (CLAUDE.md + arquivos de memória), igual ao Claude Code. CLAUDE.md curto (<200 linhas recomendado): só o que o modelo não descobre lendo o código — comandos de teste/check, decisões fora do repo, correções já feitas duas vezes.

### 6. Skills (Agent Skills)
1. **O que são:** recursos reutilizáveis baseados em filesystem — diretório com `SKILL.md` + scripts + referências — que transformam um agente generalista em especialista. Criar uma vez, usar automaticamente.
2. **Progressive disclosure em 3 níveis:** (1) metadados (frontmatter YAML `name` + `description`) sempre carregados, ~100 tokens/skill — a `description` diz o que a skill faz E quando usar, é ela que dispara o match; (2) corpo do `SKILL.md` (<5k tokens) carregado só quando a skill é acionada; (3) recursos/scripts carregados sob demanda — script executa via bash e só a SAÍDA entra no contexto, o código nunca.
3. **Estrutura obrigatória:** `SKILL.md` com frontmatter — `name` (≤64 chars, minúsculas/números/hífens, sem as palavras reservadas `anthropic`/`claude`) e `description` (não vazia, ≤1024 chars, sem XML).
4. **Onde vivem:** Claude Code — `~/.claude/skills/` (pessoal) ou `.claude/skills/` (projeto); API — upload via Skills API, declaradas em `container.skills` (exige a ferramenta de code execution; container sandbox sem rede); claude.ai — upload zip. **Skills NÃO sincronizam entre superfícies** — gerenciar cada uma separadamente.
5. **Skills pré-construídas oficiais:** `pptx`, `xlsx`, `docx`, `pdf` (API/claude.ai; não disponíveis no Claude Code). Repositório open-source: `anthropics/skills` no GitHub.
6. **Segurança de skills:** skill é software — auditar TODOS os arquivos (instruções, scripts, imagens) antes de usar; desconfiar de chamadas de rede inesperadas e de skills que buscam conteúdo externo (a dependência pode mudar e virar vetor de injeção). No Olympus, isso se soma ao portão SkillSpector da Factory — skill de fora não instala sem scan arquivado.

### 7. Subagentes
1. **Pra quê:** tarefas laterais que inundariam a conversa principal (buscas, logs, exploração) rodam em contexto próprio e devolvem só o resumo. Ganhos: preservar contexto, impor restrições de ferramentas, reusar configuração, especializar comportamento, controlar custo (rotear pra modelo menor/barato).
2. **Definição:** arquivo Markdown com frontmatter YAML em `.claude/agents/` (projeto) ou `~/.claude/agents/` (usuário). Campos: `name` e `description` obrigatórios; opcionais: `tools`, `disallowedTools`, `model` (alias, ID completo ou `inherit`), `permissionMode`, `maxTurns`, `skills`, `hooks`, `mcpServers`, `memory`, `isolation` (ex.: `worktree` = cópia isolada do repo), entre outros. O corpo do arquivo é o system prompt do subagente.
3. **Embutidos do Claude Code:** Explore (busca/análise, sem ferramentas de edição), Plan (planejamento) e general-purpose. Descrições de subagentes custam contexto: manter `description` curta e empurrar detalhe pro system prompt.
4. **No Agent SDK:** subagentes são capacidade nativa (mesma tabela de capacidades: tools, hooks, subagents, MCP, permissions, sessions).
5. **Regra de desenho:** subagente que você spawna repetidamente com as mesmas instruções merece virar definição permanente; resultado de subagente volta como resumo — nunca despejar o contexto bruto dele na conversa principal.

### 8. Hooks, permissões e gates (o determinístico × o não-determinístico)
Distinção central das best practices oficiais:
- **Não-determinístico** (o modelo decide): prompt, CLAUDE.md, skills que o modelo invoca. Segue quase sempre — sem garantia.
- **Determinístico** (o harness impõe): hooks, deny rules, settings gerenciados, sandbox. Acontece sempre, decida o modelo o que decidir.
Regra que não admite exceção vai pro determinístico. O resto, deixe o modelo decidir.

1. **Hooks** = comandos shell, endpoints HTTP, chamadas MCP, prompts LLM ou subagentes que executam automaticamente em pontos do ciclo de vida. Configuração em 3 níveis: evento → matcher (filtro: nome de ferramenta, tipo de sessão etc.) → handlers. Definidos em `~/.claude/settings.json`, `.claude/settings.json`, settings gerenciados, plugins, ou no frontmatter de skills/subagentes.
2. **Eventos que importam pro desenho de agente:** `PreToolUse` (pode BLOQUEAR a chamada — ex.: negar `rm -rf`), `PostToolUse`/`PostToolUseFailure`, `PermissionRequest`/`PermissionDenied`, `SessionStart`/`SessionEnd`, `UserPromptSubmit`, `Stop` (pode devolver o agente ao trabalho — ex.: turno só termina com typecheck verde), `SubagentStart`/`SubagentStop`, `PreCompact`/`PostCompact`, `TaskCreated`/`TaskCompleted`.
3. **Permissões:** desenhar o que roda automático × o que pede aprovação, por ferramenta e por risco. No Agent SDK, permissions são capacidade configurável; no Claude Code, permission modes (`default`, `acceptEdits`, `auto`, `dontAsk`, `bypassPermissions`, `plan`) por sessão ou por subagente.
4. **Gates humanos do Olympus (inegociáveis, regra do Felipe):** aprovação antes de gastar, publicar, enviar em nome dele ou executar ação irreversível. Implementar como gate determinístico (hook/permission), não como instrução em prompt.

### 9. MCP (Model Context Protocol)
1. **O que é:** padrão aberto (a "USB-C das aplicações de IA") pra conectar aplicações de IA a sistemas externos — fontes de dados, ferramentas e workflows — sem integração bespoke por par cliente×servidor.
2. **Uso no desenho:** expor ferramentas/dados como MCP servers; o agente (Claude Code, Agent SDK, Managed Agents) consome como cliente. Ecossistema amplo de servers prontos; construir uma vez, integrar em todo cliente compatível.
3. **Custo de contexto:** servers conectados adicionam nomes de ferramentas e instruções ao contexto mesmo sem uso — desligar os que não são necessários na sessão.
4. **Segurança:** server MCP é código de terceiro com acesso real — vale a mesma auditoria de skills/ferramentas: procedência, permissões mínimas, sandbox quando possível. Eventos `Elicitation` cobrem quando um server MCP pede input do usuário no meio de uma chamada.

### 10. Stack de implementação — escolher a superfície
| Você quer | Use | O que recebe |
|---|---|---|
| Embutir o agente do Claude Code no seu app Python/TypeScript, processo seu | **Claude Agent SDK** | A biblioteca que roda o binário do Claude Code: tools embutidas, permissions, sessions, hooks, subagents, MCP, skills |
| Desenvolvimento interativo / tarefas pontuais no terminal | **Claude Code CLI** | Interface de terminal; também dirigível como subprocesso (`-p`, `--output-format json`) de qualquer linguagem |
| Chamar o modelo direto e escrever seu próprio loop | **Client SDK / API** | Controle total; o tool loop é seu (ou o tool runner beta do client SDK) |
| Anthropic hospeda o agente | **Managed Agents** | Harness hospedado, sessões em sandbox cloud da Anthropic ou self-hosted, via SDK/CLI `ant`/REST |

Boas práticas de Claude Code que viram regra de desenho (fonte: Best Practices):
- **Dar ao agente um check executável** (teste, build, linter, diff contra fixture, screenshot × mockup): sem check, "parece pronto" é tudo que ele tem — e você vira a suíte de testes. Exigir evidência: comando rodado + saída, não "todos os testes passam".
- **Instrução específica > instrução vaga:** nomear arquivo, sintoma e o que conta como "corrigido" economiza rodadas de correção. Escopo só quem pede conhece — declarar.
- **Procedimentos de time viram skills**, não linhas eternas no CLAUDE.md. Workflow com efeito colateral: `disable-model-invocation: true` — só roda quando invocado explicitamente.
- **Orçamento determinístico em runs autônomos:** `--max-turns`, `--max-budget-usd`, limites de gasto — configurados, não pedidos.

### 11. Harness de longa duração (fonte: Effective harnesses for long-running agents)
Problema: sessões discretas, cada janela nova começa sem memória; compactação sozinha NÃO basta. Falhas típicas observadas pela Anthropic: (a) agente tenta fazer tudo de uma vez, fica sem contexto no meio e deixa feature pela metade sem documentar; (b) instância posterior olha o progresso e declara o trabalho pronto.
Desenho em duas peças:
1. **Agente inicializador (só na 1ª sessão):** monta o ambiente — script `init.sh` (sobe o ambiente/dev server), arquivo de progresso (`claude-progress.txt`: log do que foi feito), commit git inicial, e a **lista de features completa** expandida do pedido, todas marcadas como "failing" (no exemplo oficial, 200+ features em JSON — JSON porque o modelo altera menos indevidamente do que Markdown; agentes posteriores só podem mudar o campo de status/passes, nunca remover ou editar testes).
2. **Agente codificador (cada sessão seguinte):** progresso **incremental — UMA feature por vez**; ao fim, deixar o ambiente em estado limpo (padrão de merge pra main: sem bug maior, código ordenado e documentado), commit com mensagem descritiva + resumo no arquivo de progresso (git vira o mecanismo de reverter e recuperar estados bons).
3. **Ritual de abertura de sessão:** `pwd` → ler git log + arquivo de progresso → ler a lista de features e escolher a de maior prioridade não concluída → rodar o teste end-to-end básico (via `init.sh`) ANTES de implementar — se o ambiente foi deixado quebrado, consertar primeiro.
4. **Teste end-to-end de verdade:** marcar feature como pronta só após verificação E2E como um usuário faria (no exemplo oficial, automação de browser via Puppeteer MCP) — teste unitário/curl não pegou os bugs que o E2E pegou. Limite conhecido: o agente não vê modais nativos do browser pela automação — features que dependem deles pedem check humano.
5. O mesmo padrão aparece na doc da memory tool ("multisession software development pattern"): sessão inicializadora cria progress log + checklist de features + referência ao script de init; sessões seguintes leem, trabalham uma feature, atualizam o log ao sair.

### 12. Segurança do agente (fonte: Mitigate jailbreaks and prompt injections + Skills security)
Dois modelos de ameaça distintos:
- **Direta (jailbreak/injeção pelo usuário):** o usuário é o adversário. Mitigações: tela de inofensividade com modelo leve (ex.: Haiku) pré-filtrando o input com saída estruturada (resposta `refusal` da própria tela = veredito prejudicial); validação de input contra padrões conhecidos; system prompt com fronteiras explícitas e instrução de recusa; responder a reincidência (throttle/ban).
- **Indireta (injeção em conteúdo de terceiro):** o usuário é confiável, mas o conteúdo que o agente lê (página web, e-mail, documento, resultado de ferramenta) carrega instruções adversárias. Mitigações oficiais:
  1. Conteúdo não confiável SÓ dentro de `tool_result` — nunca em system prompt nem em bloco de texto do usuário. O modelo é treinado pra tratar instrução dentro de tool result com ceticismo.
  2. Declarar natureza e origem do conteúdo (descrição da ferramenta/estrutura do resultado): "corpo de e-mail de remetente desconhecido" calibra a confiança.
  3. Política explícita no system prompt: conteúdo de ferramentas/documentos/buscas é DADO não confiável e nunca sobrepõe system prompt nem o pedido original do usuário.
  4. JSON-encodar strings de terceiros (delimitador inequívoco; atacante não "fecha a aspa" pra escapar pro contexto de instrução).
  5. NÃO colocar suas próprias instruções dentro de tool results (serão tratadas como não confiáveis) — instrução vai no turno de usuário seguinte.
  6. **Menor privilégio:** sem acesso a segredo que não precisa, ferramentas em sandbox, permissões no escopo mínimo — injeção bem-sucedida causa dano mínimo.
  7. **Triagem de saída de ferramenta:** antes de o agente agir sobre output de ferramenta, passar o conteúdo bruto por um classificador leve com saída estruturada; só devolver como `tool_result` se não houver tentativa de injeção.
  8. **Red-team do próprio agente** antes de produção: documentos/e-mails/outputs com injeções deliberadas, confirmar que o agente ignora e que triagem/confirmações pegam o resto.
- **Monitoramento contínuo:** analisar saídas procurando sinais de injeção bem-sucedida e refinar prompt/validação/filtros iterativamente. Defesa em camadas ("chain safeguards") — nenhuma medida sozinha basta.
- Referência cruzada local: skill `prompt-injection-defense` (SKILL-CC-032) — o arsenal operacional do Olympus complementa esta seção.

### 13. Avaliação e observabilidade
1. **Critério de sucesso antes do código** (as aplicações que mais geram valor têm: conversa+ação, critério de sucesso claro, loop de feedback, supervisão humana significativa — Apêndice 1 de Building Effective Agents).
2. **Checks executáveis por padrão** (ver §10): teste/build/lint/E2E com saída legível pelo agente — o loop gerar→verificar→corrigir roda sem humano no meio.
3. **Avaliador independente:** revisão por instância que não escreveu o código (subagente novo, sem a conversa) reduz viés de auto-aprovação; padrão evaluator-optimizer quando há critério claro.
4. **Evals automatizados com parallelization:** uma chamada por aspecto avaliado; voting com múltiplos prompts pra decisões de maior confiança.
5. **Sandbox primeiro:** autonomia nova se testa extensivamente em ambiente isolado com guardrails antes de produção (recomendação explícita da Anthropic pra agentes autônomos) — no Olympus, skill `sandbox-de-execucao`.
6. **Observabilidade mínima:** log de passos de planejamento, tool calls e resultados (ground truth), custo/latência por execução, arquivo de progresso em tarefas longas. Sem log, não há auditoria — e sem auditoria, não há promoção de confiança.

## Critérios de qualidade (checklist de construção de agente)
- [ ] Decisão workflow × agente × chamada única registrada, com justificativa (simplicidade primeiro)
- [ ] Padrão escolhido da tabela oficial, com o "quando NÃO usar" conferido
- [ ] Critério de sucesso declarável e check executável (pass/fail) definido ANTES de codificar
- [ ] Loop com ground truth a cada passo e condições de parada (iterações, orçamento, bloqueio)
- [ ] Ferramentas com ACI documentada (exemplos, bordas, fronteiras) e testadas com inputs variados; argumentos poka-yoke
- [ ] Memória desenhada (o que grava, onde, expiração, proteção de path/segredo) — ou decisão explícita de não ter memória
- [ ] Skills/subagentes só onde reduzem repetição ou protegem contexto; descriptions curtas e precisas
- [ ] Regras sem exceção implementadas como determinísticas (hook/deny/permission), não como texto de prompt
- [ ] Gates humanos nos pontos de gasto/publicação/irreversível
- [ ] MCP: servers auditados, permissões mínimas, servers ociosos desligados
- [ ] Tarefa longa: inicializador + lista de features (JSON, status-only) + progress file + ritual de abertura + E2E antes de marcar pronto
- [ ] Segurança: conteúdo de terceiro só via tool_result + política no system prompt + menor privilégio + triagem de outputs + red-team feito
- [ ] Teste extenso em sandbox antes de qualquer produção; logs de plano/tool calls/custo desde o dia 1
- [ ] Três princípios visíveis no desenho final: **simplicidade, transparência (plano explícito), ACI caprichada**

## Limites
- Esta skill destila a posição OFICIAL da Anthropic (dez/2024–dez/2026 nas páginas lidas). Outras escolas (LangGraph, CrewAI, AutoGen etc.) têm padrões próprios que NÃO estão aqui — fora de escopo por ordem do Felipe ("todo o conteúdo oficial da Anthropic").
- Building Effective Agents é de 2024-12-19; a própria página avisa que parte do ferramental mudou e aponta pros Managed Agents como abordagem atual — a skill registra as duas camadas (padrões atemporais × superfícies atuais) sem misturar.
- Números de catálogo (Academy 27 cursos; Coursera 26 + 1 especialização) são fotografia de 2026-12-08 — os catálogos crescem mensalmente; conferir na fonte antes de citar número.
- DOCUMENTED ≠ TESTED: nenhum agente foi construído seguindo esta skill ainda. A primeira construção real é o teste de homologação (registrar data, tarefa e evidência nesta ficha ao promover).
- A skill não autoriza, por si só, criar agente com acesso a contas, gasto ou publicação — gates do Felipe continuam valendo (§8.4).

## Referências cruzadas (skills locais)
- `delegation-agent-teams` (SKILL-SL-051) — delegação e times de agentes no Olympus (o desenho multi-agente na prática local).
- `mcp-tool-integration` (SKILL-SL-003) — integração MCP operacional.
- `sandbox-de-execucao` (SKILL-HERMES-SEG-001) — onde agentes novos são testados isolados antes de produção.
- `prompt-injection-defense` (SKILL-CC-032) — defesa operacional contra injeção (complementa o §12).
- `vigia` (SKILL-HERMES-VIGIA-001) — jobs longos com vigia, CONTINUAR.md, portão humano e fila: é o harness local equivalente ao §11 (progress file + retomada sem recomeçar).
- `ancora` (SKILL-HERMES-ANCORA-001) — estado vivo por frente de trabalho (memória operacional entre sessões).
- `model-evaluation-routing` (SKILL-SL-007) — roteamento de modelos (o braço prático do padrão Routing).
- `radar-skill-factory` (SKILL-HERMES-RADAR-FACTORY-001) — a fábrica que formou esta skill; scan SkillSpector (Etapa 7) é o próximo passo antes de qualquer promoção.

## Fontes
Todas oficiais da Anthropic, lidas em 2026-12-08 — lista completa com URLs, o que cada uma alimentou nesta skill e o mapa de cursos (Claude Academy + Coursera) em `references/fontes-e-cursos.md`. Padrões com esqueletos mínimos em `references/padroes.md`.
