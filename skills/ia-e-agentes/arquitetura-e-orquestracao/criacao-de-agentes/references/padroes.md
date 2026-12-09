# Padrões de arquitetura de agentes — destilado oficial Anthropic
Referência da skill `criacao-de-agentes` (SKILL-HERMES-AGENT-001). Cada padrão: o que é, quando usar, quando NÃO usar, esqueleto mínimo. Fontes de cada bloco citadas ao final de cada seção; lista completa em `fontes-e-cursos.md`.

> Regra que governa todos: **comece pelo mais simples; complexidade só entra quando demonstra melhorar o resultado.** Medir desempenho e iterar é parte do padrão, não etapa opcional. (Building Effective Agents)

---

## 0. Bloco fundamental — LLM aumentado (augmented LLM)
**O que é:** um LLM equipado com retrieval, ferramentas e memória, capaz de gerar as próprias consultas, escolher ferramentas e decidir o que reter. Todos os padrões abaixo assumem esse bloco.
**Quando usar:** sempre — é o átomo de qualquer sistema agêntico.
**Quando NÃO basta:** quando a tarefa exige múltiplos passos coordenados, decomposição ou autonomia — aí entram os padrões 1–6.
**Esqueleto mínimo:**
```
modelo + system prompt enxuto
  + ferramentas (ACI documentada — ver SKILL.md §4)
  + retrieval (busca/consulta sob demanda, não despejo de contexto)
  + memória (arquivos lidos/gravados sob demanda — padrão just-in-time)
integração de ferramentas de terceiros → via MCP
```
Fonte: Building Effective Agents, "Building block: The augmented LLM".

---

## 1. Prompt chaining (workflow)
**O que é:** decompor a tarefa numa sequência fixa de chamadas, cada uma processando a saída da anterior, com **gates programáticos** entre etapas pra conferir se o processo segue no trilho.
**Quando usar:** tarefa decomponível de forma fácil e limpa em subtarefas fixas; vale trocar latência por precisão (cada chamada resolve um problema menor). Ex.: gerar copy de marketing → traduzir; escrever outline → checar critérios → escrever o documento.
**Quando NÃO usar:** subtarefas imprevisíveis ou que dependem de descoberta no meio do caminho (use orchestrator-workers ou agente).
**Esqueleto mínimo:**
```
saida = passo1(entrada)
assert gate1(saida)            # check programático; falhou → parar/retentar com feedback
saida = passo2(saida)
assert gate2(saida)
return passo3(saida)
```
Fonte: Building Effective Agents, "Workflow: Prompt chaining".

---

## 2. Routing (workflow)
**O que é:** classificar a entrada e direcionar pra tarefa/prompt/ferramenta especializada. Separação de interesses: otimizar pra um tipo de entrada não degrada os outros.
**Quando usar:** categorias distintas, melhor tratadas separadamente, E classificação confiável (LLM ou classificador tradicional). Ex.: atendimento (dúvida geral × reembolso × suporte técnico → fluxos diferentes); fácil/comum → modelo barato e rápido (Haiku), difícil/incomum → modelo capaz (Sonnet).
**Quando NÃO usar:** categorias difusas, classificação errática, ou quando um prompt único bem escrito já cobre tudo (routing errado custa mais que generalista).
**Esqueleto mínimo:**
```
categoria = classificar(entrada)          # LLM ou classificador; medir a acurácia dele
return manipuladores[categoria](entrada)  # prompt + ferramentas especializados por rota
# rota padrão obrigatória pra "não sei classificar"
```
Fonte: Building Effective Agents, "Workflow: Routing".

---

## 3. Parallelization (workflow) — sectioning e voting
**O que é:** LLMs trabalhando ao mesmo tempo sobre a tarefa, com saídas agregadas programaticamente.
- **Sectioning:** quebrar em subtarefas independentes e rodar em paralelo.
- **Voting:** rodar a MESMA tarefa várias vezes e agregar (maioria/limiar) pra elevar confiança.
**Quando usar:** sectioning — subtarefas independentes (velocidade) e considerações que merecem foco separado (ex.: um modelo responde, OUTRO faz o guardrail — melhor que a mesma chamada fazer os dois; evals com um aspecto por chamada). Voting — revisão de código por vulnerabilidades com vários prompts; moderação de conteúdo com limiares de voto balanceando falso positivo/negativo.
**Quando NÃO usar:** subtarefas interdependentes (paralelizar vira retrabalho de reconciliação); quando o custo multiplicado não compra velocidade nem confiança mensurável.
**Esqueleto mínimo:**
```
# sectioning
resultados = paralelo([subtarefa_A(x), subtarefa_B(x), subtarefa_C(x)])
return agregar(resultados)
# voting
votos = paralelo([revisar(x, prompt_i) for i in 1..N])
return decisao_por_limiar(votos)   # limiar definido ANTES, conforme custo de FP × FN
```
Fonte: Building Effective Agents, "Workflow: Parallelization".

---

## 4. Orchestrator-workers (workflow)
**O que é:** um LLM central decompõe a tarefa dinamicamente, delega a LLMs trabalhadores e sintetiza os resultados. Diferença-chave pro parallelization: as subtarefas NÃO são pré-definidas — nascem da análise do input pelo orquestrador.
**Quando usar:** tarefa complexa em que as subtarefas não são previsíveis — ex.: codificação que toca número desconhecido de arquivos, cada um de um jeito; pesquisa que reúne e analisa múltiplas fontes.
**Quando NÃO usar:** subtarefas previsíveis (chaining/parallelization dão o mesmo resultado com menos custo e mais auditabilidade); quando a síntese do orquestrador vira gargalo de qualidade sem check.
**Esqueleto mínimo:**
```
plano = orquestrador.decompor(tarefa)        # subtarefas geradas do input real
resultados = [worker.executar(st) for st in plano]
return orquestrador.sintetizar(resultados)   # síntese conferida contra o critério de sucesso
```
Fonte: Building Effective Agents, "Workflow: Orchestrator-workers".

---

## 5. Evaluator-optimizer (workflow)
**O que é:** um LLM gera; outro avalia e devolve feedback; loop até o critério ser atingido ou o ganho acabar.
**Quando usar:** critérios de avaliação CLAROS + refinamento iterativo com valor mensurável. Os dois sinais de encaixe: (1) a resposta melhora de forma demonstrável quando um humano articula o feedback; (2) o LLM consegue produzir esse feedback. Ex.: tradução literária (avaliador pega nuance que o tradutor perdeu); busca complexa em várias rodadas (avaliador decide se precisa buscar mais).
**Quando NÃO usar:** critério subjetivo sem métrica (loop vira gosto infinito); avaliador da mesma "família de erros" do gerador sem diversidade; sem teto de rodadas.
**Esqueleto mínimo:**
```
rascunho = gerador(tarefa)
for rodada in 1..MAX:
    veredito, feedback = avaliador(rascunho, criterios)
    if veredito == aprovado: break
    rascunho = gerador(tarefa, rascunho, feedback)
return rascunho   # registrar nº de rodadas e ganho por rodada
```
Fonte: Building Effective Agents, "Workflow: Evaluator-optimizer".

---

## 6. Agente autônomo (loop)
**O que é:** o LLM usa ferramentas em loop, dirigido pelo feedback do ambiente (ground truth a cada passo), planejando e operando de forma independente a partir de um comando ou discussão inicial com o humano. Implementação tipicamente simples: é o loop — o trabalho está no desenho das ferramentas e dos guardrails.
**Quando usar:** problema aberto, número de passos impossível de prever, caminho não-hardcodável, ambiente confiável e testado, supervisão em checkpoints. Ex. oficiais: agente de código resolvendo tarefas SWE-bench (edições multi-arquivo a partir da descrição); computer use.
**Quando NÃO usar:** caminho fixo conhecido (workflow é mais barato e previsível); sem como obter ground truth; sem sandbox pra testar; quando erro composto × custo por turno é inaceitável.
**Esqueleto mínimo:**
```
contexto = instrucao + ambiente
while not concluido and turnos < MAX_TURNOS and custo < ORCAMENTO:
    plano = modelo.pensar(contexto)            # plano EXPLÍCITO (transparência)
    acao = modelo.escolher_ferramenta(plano)
    if acao in GATES_HUMANOS: aguardar_aprovacao()
    resultado = executar(acao)                 # ground truth real do ambiente
    contexto += resultado
    if bloqueado: pausar_e_pedir_julgamento()
return relatorio_final + evidencias
```
**Guardrails inseparáveis:** condições de parada, checkpoints humanos, teste extenso em sandbox, custo maior assumido e monitorado.
Fonte: Building Effective Agents, "Agents".

---

## 7. Harness de longa duração (multi-sessão)
**O que é:** estrutura pra trabalho que atravessa muitas janelas de contexto: um agente inicializador monta o ambiente uma única vez; agentes seguintes fazem progresso incremental, uma feature por vez, deixando estado limpo e rastro legível.
**Quando usar:** tarefa de horas/dias, várias sessões, projeto que não cabe numa janela (apps completos, migrações, pesquisas longas).
**Quando NÃO usar:** tarefa de uma sessão (o overhead do harness vira burocracia); sem git/arquivo de progresso disponível.
**Esqueleto mínimo:**
```
# SESSÃO 0 — inicializador (prompt diferente das demais)
init.sh                 # sobe ambiente/dev server
features.json           # TODAS as features, status "failing" — agentes só mudam o status
progress.txt            # log do que foi feito (claude-progress.txt no exemplo oficial)
git commit inicial

# SESSÕES 1..N — codificador
1. pwd; ler git log + progress.txt
2. ler features.json → maior prioridade não concluída
3. rodar init.sh + teste E2E básico (ambiente quebrado? consertar ANTES de feature nova)
4. implementar UMA feature
5. verificar E2E como usuário (automação de browser quando aplicável)
6. commit descritivo + atualizar progress.txt + status da feature SÓ após E2E passar
```
**Falhas que o harness existe pra matar:** one-shot gigante que morre no meio do contexto; instância nova que declara "pronto" olhando o progresso; feature marcada pronta sem teste E2E.
Fonte: Effective harnesses for long-running agents (Anthropic Engineering, 2025-11-26) + memory tool, "Multisession software development pattern". Equivalente local: skill `vigia` (CONTINUAR.md + portão + fila).

---

## 8. Memória persistente (padrão just-in-time)
**O que é:** o agente grava o que aprende em arquivos de memória fora do contexto e relê sob demanda — contexto ativo enxuto, conhecimento acumulado entre sessões.
**Quando usar:** sessões recorrentes sobre o mesmo projeto/usuário; conhecimento que cresce com o tempo; combinado com compactação em conversas longas.
**Quando NÃO usar:** tarefa descartável sem amanhã; dados que não podem ser persistidos (aí a ausência de memória é o desenho).
**Esqueleto mínimo (API — memory tool):**
```
tools += {"type": "memory_20250818", "name": "memory"}     # client-side: SUA app executa
handler(cmd, path):                                        # view/create/str_replace/insert/delete/rename
    exigir path sob /memories (canônico, sem ../ nem encoding de traversal)
    validar dado sensível antes de gravar; limitar tamanho; expirar o velho
início de tarefa: view /memories → ler só o relevante
durante: gravar decisões, fatos e lições — organizado, sem lixo
```
Fonte: Memory tool (Claude Platform Docs).

---

## 9. Skills como capacidade empacotada
**O que é:** diretório com `SKILL.md` (frontmatter `name`+`description`) + scripts + referências; carrega por progressive disclosure (metadado ~100 tokens sempre; corpo <5k ao acionar; recursos sob demanda, scripts executam sem entrar no contexto).
**Quando usar:** procedimento/conhecimento que se repete entre conversas e agentes; especialização de domínio; procedimento de time que não deve pesar em toda sessão.
**Quando NÃO usar:** instrução de uso único (vai no prompt); regra sem exceção (vai pra hook/deny — determinístico); segredo (nunca dentro de skill).
**Esqueleto mínimo:**
```
minha-skill/
  SKILL.md        # frontmatter: name (≤64, minúsculas/hífens) + description (o quê + quando, ≤1024)
                  # corpo: procedimento, limites, critérios — <5k tokens
  references/     # material factual carregado só quando citado
  scripts/        # operações determinísticas; só a saída entra no contexto
```
Fonte: Agent Skills overview (Claude Platform Docs) + Best Practices for Claude Code ("Put team procedures in skills").

---

## 10. Subagentes e MCP (padrões de composição)
**Subagentes — quando usar:** tarefa lateral volumosa (exploração, busca, logs) que devolveria lixo pro contexto principal; especialização com ferramentas restritas; custo roteado pra modelo menor. **Quando NÃO:** tarefa curta que o agente principal resolve sem poluir o contexto; quando o resumo perderia informação essencial. Definição: `.claude/agents/<nome>.md` (frontmatter: `name`, `description`, `tools`, `model`, `permissionMode`, `maxTurns`, `isolation`…; corpo = system prompt). Fonte: Create custom subagents (Claude Code Docs).
**MCP — quando usar:** conectar o agente a sistemas externos (dados, ferramentas, workflows) por protocolo padrão em vez de integração bespoke; aproveitar servers existentes do ecossistema. **Quando NÃO:** integração única e simples que uma função local resolve; server de procedência duvidosa com acesso amplo (auditar antes, permissões mínimas, desligar servers ociosos — eles custam contexto). Fonte: What is MCP (modelcontextprotocol.io) + Best Practices for Claude Code.

---

## Árvore de decisão rápida
1. Uma chamada de LLM com bom prompt + retrieval resolve? → **não construa sistema agêntico.**
2. Passos fixos e conhecidos? → **chaining** (com gates). Entradas de tipos distintos? → **routing** antes.
3. Subtarefas independentes ou decisão que pede votação? → **parallelization**.
4. Subtarefas imprevisíveis, decomposição dinâmica? → **orchestrator-workers**.
5. Critério claro + refinamento que melhora de verdade? → **evaluator-optimizer** (pode envolver qualquer padrão acima).
6. Problema aberto, passos incertos, ambiente confiável e verificável? → **agente autônomo** — com parada, gates, sandbox e log.
7. Atravessa sessões? → envolva o padrão escolhido no **harness de longa duração** (§7) + **memória** (§8).
