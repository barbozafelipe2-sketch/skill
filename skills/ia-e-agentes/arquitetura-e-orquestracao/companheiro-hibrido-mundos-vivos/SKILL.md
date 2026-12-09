# SKILL-HERMES-HYBRID-001 — Companheiros Híbridos & Mundos Vivos em Python

- **ID:** SKILL-HERMES-HYBRID-001
- **Versão:** 1.1 (2026-11-28; auditoria 2026-12-03)
- **Status:** TESTED (2026-12-08 — Fases 0–2 homologadas com projeto real; Fases 3–5 seguem DOCUMENTED, ver evidência abaixo)
- **Fonte:** pedido do Felipe (2026-11-28) a partir do acervo dele: Rocky (prompt v4, 21 seções), Ilha Viva do Olympus, cidade de agentes do @not_nang (vetada em 2026-11-26), Jarvis do @dhaibuilds, agency-agents (msitarzewski) + pesquisa primária: Park et al. 2023 (Generative Agents/Smallville, arXiv:2304.03442), Altera 2024 (Project Sid/PIANO, arXiv:2411.00114), a16z-infra/ai-town (MIT).
- **Documento de referência:** `~/workspace/your_files/mundos-vivos-companheiros-hibridos.pdf` (e a fonte .md ao lado) — o dossiê completo desta skill.

## Objetivo
Dar ao construtor (humano ou IA) um procedimento repetível para projetar e implementar, em **Python**, um **projeto híbrido** em qualquer ponto do espectro:

**PET** (um companheiro, ex.: Rocky) → **ILHA/CASA** (um mundo pequeno com zonas) → **CIDADE** (dezenas de agentes sociais, ex.: Smallville, Ilha Viva, cidade do Nang) → **PLANETA-PLATAFORMA** (o Olympus: reinos como regiões, deuses como agentes-orquestradores, serviços reais plugados).

"Híbrido" tem definição precisa nesta skill: **o comportamento nasce de um núcleo próprio, barato e auditável (regras/FSM/SNN), e o LLM é um instrumento chamado sob demanda** (falar, pesquisar, criar, resumir) — nunca o contrário. LLM como cérebro único é o modo de falha documentado (cidade do Nang: 3,4 bilhões de tokens no dia 1, receita $0).

## Quando usar (gatilho)
- Ao projetar ou construir um pet virtual, companheiro com memória, NPC persistente, simulação social de agentes ou "mundo vivo" de um universo do Felipe (Olympus incluído).
- Ao avaliar a arquitetura de um projeto desse tipo enviado pelo Felipe (claim vs. demonstração).
- Ao decidir stack, fases e orçamento de tokens de um projeto assim.

## Entradas
- Brief do personagem/mundo: quem é, onde vive (zonas), o que pode fazer, o que NUNCA pode fazer.
- Escala alvo: 1 agente (pet), 10–30 (cidade pequena), 100+ (plataforma).
- Orçamento: teto de tokens/dia e de custo de infra; modelo(s) disponíveis.
- Superfície: web (canvas 2.5D), app, chat, voz.

## Arquitetura de referência — 7 sistemas
1. **Núcleo comportamental (autoridade).** Decide o que o agente faz a cada tick. Três implementações possíveis, em ordem crescente de ambição: (a) FSM + utilidade (utility AI); (b) regras + reforço tabular; (c) **SNN** (neurônios LIF + STDP com recompensa — o desenho do Rocky). O núcleo roda local, sem custo por tick, e é a ÚNICA autoridade: LLM não decide comportamento, só é consultado.
2. **LLM instrumento.** Chamadas delimitadas e nomeadas: `falar()`, `pesquisar()`, `criar()`, `resumir()`, `refletir()`. Cada chamada tem orçamento, modelo roteado por complexidade e saída validada (schema). Texto externo (web, mensagens) é DADO, nunca instrução.
3. **Memória episódica.** Log append-only de eventos (observação, ação, conversa, reflexão) com timestamp e escore de importância (1–10). Recuperação por **recência × importância × relevância** (fórmula de Park et al. 2023).
4. **Grafo semântico.** Entidades e relações (pessoas, lugares, objetos, preferências medidas) em NetworkX/Neo4j; é a "verdade estruturada" que corrige a deriva do LLM.
5. **Consolidação (sono).** Job periódico (offline) que: sintetiza reflexões de alto nível a partir dos episódios (reflection de Park), poda/decai memórias fracas, faz replay de recompensas atrasadas e — só aqui — permite crescimento estrutural do núcleo (novos neurônios/sinapses na SNN; novas arestas no grafo). Nada cresce com o agente "acordado".
6. **Mundo (simulação em ticks).** Relógio próprio, zonas com affordances, objetos com estado, outros agentes. Em Python: **Mesa** (agent-based modeling) ou engine própria com `asyncio`. Mundo persiste em SQLite/Postgres; cada tick é barato e determinístico fora das chamadas de LLM.
7. **Apresentação & consciência social.** A superfície onde o dono vê a vida acontecer: diorama 2.5D (canvas/PixiJS), feed de atividades (o "quem fez o quê"), painéis de estado (Jobs/Inspeções/Relatórios na Ilha Viva). Em escala cidade/planeta, vale o padrão **PIANO** (Project Sid): módulos cognitivos em paralelo (percepção, social, planejamento, fala, ação) em ritmos diferentes, com um **controlador cognitivo** que agrega e mantém coerência — no Olympus, esse papel é do Conselho/orbe.

## Stack Python (padrão desta skill)
| Camada | Escolha padrão | Alternativas |
|---|---|---|
| Linguagem/runtime | Python 3.12 + asyncio | — |
| Núcleo SNN | **Brian2** (clareza) ou **Norse** (PyTorch, GPU) | snnTorch, Lava (neuromórfico) |
| Mundo/ABM | **Mesa** (grid, scheduler, coleta de métricas) | engine própria asyncio |
| Grafo semântico | **NetworkX** + SQLite | Neo4j (escala) |
| Memória episódica | SQLite + **sqlite-vec** (embeddings locais) | Postgres + pgvector |
| Embeddings | modelo local pequeno (ex.: bge-small) | API do provedor |
| LLM | gateway próprio com roteamento por tarefa (barato ↔ fronteira) | LangGraph para orquestração |
| Personas | arquivos Markdown (padrão agency-agents: nome, papel, processo, entregáveis) | YAML/JSON |
| API/tempo real | **FastAPI + WebSocket** (feed ao vivo) | Flask + SSE |
| Apresentação | Canvas 2.5D no navegador (estado via WebSocket) | Pygame (desktop/protótipo, como o Smallville original) |
| Agendamento | cron do sistema / APScheduler (sono, ticks lentos) | Celery |

## Procedimento — construção em fases
### Fase 0 — Brief e cercas (antes de código)
1. Escrever o brief de 1 página: personagem, zonas, ações possíveis, proibições, tabela de recompensas inicial.
2. Definir o **experimento**: o que será medido (retenção de preferência, acurácia de memória, custo/dia) e o **gêmeo de controle congelado** (versão que não aprende) para comparação.
3. Fixar tetos: tokens/dia, chamadas de LLM por hora, custo máximo. Sem teto, não há Fase 1.

### Fase 1 — Mundo mínimo + núcleo sem LLM
4. Mundo em ticks com zonas e objetos; agente se move, age e dorme por FSM/utilidade. **Teste:** 24h simuladas sem uma única chamada de LLM, log completo.
5. Memória episódica gravando tudo; painel de leitura (o dono enxerga o log).

### Fase 2 — Memória de verdade
6. Embeddings + recuperação (recência × importância × relevância); reflexão automática quando a soma de importância recente cruza o limiar (Park: ~150 pontos, 2–3×/dia).
7. Grafo semântico alimentado por extrator simples (regras + LLM barato, validado por schema).

### Fase 3 — LLM instrumento
8. Ligar `falar()` (chat/voz com o dono), `pesquisar()` (navegador real, **somente leitura**, domínios listados, histórico auditável) e `criar()` (desenho/texto) — um de cada vez, cada um com orçamento e log de custo.
9. Superfícies do experimento: mural de criações, mural de perguntas sem resposta (aposentar após 3 investigações falhas; **recompensa 0 para pesquisa inconclusiva; nenhuma punição por pergunta sem resposta**).

### Fase 4 — Núcleo neural (se o brief pedir aprendizado real)
10. Trocar/aumentar o núcleo com SNN (LIF + STDP modulado por recompensa), mantendo a FSM como trava de segurança (ações proibidas continuam impossíveis).
11. Consolidação no sono: replay + crescimento estrutural **só no sono**, tudo logado no painel (antes/depois de neurônios e sinapses).

### Fase 5 — Escala cidade/planeta
12. Multiplicar agentes por persona (Markdown), cada um com seu núcleo barato; LLM compartilhado e roteado.
13. Adotar módulos paralelos tipo PIANO + controlador de coerência quando houver fala/ação simultâneas.
14. Feed social + métricas de civilização (especialização de papéis, regras coletivas, transmissão cultural — os benchmarks do Project Sid).

## Esqueletos de código (referência rápida)
```python
# Núcleo SNN mínimo — neurônio LIF (Brian2)
from brian2 import *
eqs = '''
dv/dt = (I - v) / tau : 1
I : 1
tau : second
'''
# STDP com recompensa: plasticidade só anda com sinal de recompensa r(t);
# crescimento estrutural (novas sinapses) apenas na consolidação (sono).

# Recuperação de memória (Park et al. 2023)
def score(m, now, cue_emb):
    recency    = 0.99 ** hours_between(m.last_access, now)
    importance = m.importance / 10.0
    relevance  = cosine(m.embedding, cue_emb)
    return recency + importance + relevance   # pesos ajustáveis por projeto

# Tick do mundo (Mesa)
class Mundo(Model):
    def step(self):
        self.schedule.step()        # cada agente: percebe → núcleo decide → age
        if self.clock.sleep_window: consolidate(self.agents)  # sono
```

## Governança de custo (obrigatória)
- Núcleo decide de graça; LLM só em eventos nomeados. Medir tokens/agente/dia desde a Fase 1 (mesmo que seja 0).
- Roteamento harness×modelo: avaliar o PAR (o mesmo modelo rende diferente em harnesses diferentes — lição Nate Herk 2026-11-26); modelo barato/local tocando arquivos só em cópia, com verificação depois.
- Tier gratuito é volátil: nunca arquitetar sobre gratuidade.
- Alarme automático ao cruzar 70% do teto diário; degradação graciosa (agente fica "quietinho", não falido).

## Limites e honestidade (não negociáveis)
- SNN pequena (dezenas/centenas de neurônios) é **autoridade comportamental experimental**, não "cérebro" nem aprendizado no sentido de ML moderno; dizer exatamente o que ela faz.
- Emergência social em simulação é **relato com métrica**, não claim de marketing: registrar o que foi medido, com o controle ao lado.
- Persona em Markdown (agency-agents) é descrição de cargo: quem executa é o runtime; persona sem núcleo/memória é só prompt.
- Claim de criador (views, receita, "funcionário que executa") nunca entra como fato: separar mostrado de alegado, como no Capítulo 0 do Radar.

## Critérios de aceite (por fase)
- Fase 1: 24h simuladas, 0 chamadas LLM, log íntegro, custo R$ 0.
- Fase 2: teste de memória — 10 fatos plantados, ≥8 recuperados corretamente após 7 dias simulados.
- Fase 3: custo/dia dentro do teto por 7 dias reais; 100% das chamadas de LLM logadas com finalidade.
- Fase 4: preferência medida pela SNN (não declarada) reproduzível no gêmeo experimental e ausente no controle congelado.
- Fase 5: ≥3 papéis especializados emergentes (não roteirizados) registrados com evidência no feed.

## Saídas
- Projeto em repositório próprio, com: brief, tabela de recompensas versionada, logs de experimento, painel de estado e este dossiê como referência.
- Registro do estado de evidência: DOCUMENTED ao nascer; TESTED só com os critérios de aceite cumpridos e evidência anexada.

---

## Auditoria Olympus — estrutura SKILL MODE (Auto-auditoria 2026-12-03)

- **ID:** SKILL-HERMES-HYBRID-001 · **Versão:** 1.1 · **Status:** DOCUMENTED (não promovida a TESTED nesta auditoria).
- **Quando NÃO usar:** para um chatbot/assistente comum sem mundo persistente nem núcleo próprio (aí o LLM-como-cérebro é a arquitetura certa e esta skill é excesso), para automação sem agente/personagem, nem para prometer aprendizado/emergência que o desenho não mede — claim sem métrica e sem gêmeo de controle está fora desta skill.
- **Ferramentas/permissões:** projeto em repositório próprio do usuário; chamadas de LLM só nos eventos nomeados da Fase 3, dentro do teto de tokens/custo fixado na Fase 0, com log de finalidade; navegador de pesquisa somente leitura, com domínios listados e histórico auditável; nenhuma publicação, gasto ou ativação de autonomia sem aprovação do Felipe.

### Changelog
- 2026-12-03 — Auto-auditoria lote 3: adicionadas as seções Quando NÃO usar e Ferramentas/permissões (únicas lacunas); demais seções conferidas e íntegras. Versão 1.0 → 1.1.

## Evidência de homologação — TESTED (2026-12-08)
- Programa horário de testes: projeto real "Pingo" (PET, Python) construído pelas Fases 0–2 desta skill — brief com tetos (0 tokens/dia) e gêmeo de controle congelado definidos antes do código; Fase 1: 144 ticks/24h simuladas, 0 chamadas LLM, log JSONL íntegro, zona proibida jamais visitada, custo R$ 0; Fase 2: 9/10 fatos recuperados após 7 dias simulados (critério ≥8), 17 reflexões de consolidação; controle congelado 0/10. QC por script 12/12.
- Falha real corrigida com regressão: soma crua da recuperação enterrava fatos antigos sob ruído recente (1/10) + colisões do embedding em 128 dims → calibração registrada (relevância peso 2×, 512 dims; pesos ajustáveis por projeto, como esta skill declara) → 9/10.
- Limite: Fases 3 (LLM instrumento), 4 (SNN) e 5 (cidade/PIANO) NÃO exercitadas — seguem DOCUMENTED.
- Relatório: ~/workspace/skill-testing/companheiro-hibrido-test/REPORT.md (entregáveis em deliver/).
