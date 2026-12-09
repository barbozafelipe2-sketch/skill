# Fontes oficiais e mapa de cursos — skill `criacao-de-agentes`
Referência da SKILL-HERMES-AGENT-001. Todas as fontes são primárias (Anthropic ou o catálogo oficial na plataforma), lidas em 2026-12-08. O conteúdo da skill é DESTILADO destas páginas — nada foi copiado; cada seção da SKILL.md aponta pra sua fonte aqui.

## 1. Documentação e posts oficiais lidos

| # | Fonte | URL | Lida | Alimenta na skill |
|---|---|---|---|---|
| 1 | **Building Effective Agents** (Anthropic Research, 2024-12-19; atualizado 2026-10-09) | https://www.anthropic.com/research/building-effective-agents | Integral (295 linhas) | §1 (workflow × agente, simplicidade), §2 (os 5 padrões + LLM aumentado), §3 (loop, ground truth, paradas), §4 (ACI/poka-yoke — Apêndice 2), §13 (critérios das aplicações que geram valor — Apêndice 1) |
| 2 | **Effective harnesses for long-running agents** (Anthropic Engineering, 2025-11-26) | https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents | Integral (129 linhas) | §11 inteiro (inicializador × codificador, feature list JSON, init.sh, progress file, E2E) |
| 3 | **Agent SDK overview** (Claude Platform Docs) | https://platform.claude.com/docs/en/agent-sdk/overview | Integral | §7.4, §10 (tabela de superfícies: Agent SDK × CLI × Client SDK × Managed Agents; capacidades: tools, hooks, subagents, MCP, permissions, sessions, skills) |
| 4 | **Agent Skills overview** (Claude Platform Docs) | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview | Parcial ampla (linhas 0–299 de 334; o restante é cauda de limitações/disponibilidade) | §6 (progressive disclosure 3 níveis, estrutura do SKILL.md, regras de name/description, superfícies, skills pré-construídas, segurança de skills) |
| 5 | **Best Practices for Claude Code** (Claude Code Docs) | https://code.claude.com/docs/en/best-practices | Parcial (linhas 0–232 de 577 — núcleo: determinístico × não-determinístico, CLAUDE.md, checks, skills, MCP) | §5.5, §8 (a distinção central), §10 (check executável, especificidade, orçamento determinístico) |
| 6 | **Create custom subagents** (Claude Code Docs) | https://code.claude.com/docs/en/sub-agents | Parcial (linhas 0–204 de 1137 — definição, escopos, frontmatter essencial) | §7 (pra quê, onde vivem, campos, embutidos Explore/Plan/general-purpose) |
| 7 | **Hooks reference** (Claude Code Docs) | https://code.claude.com/docs/en/hooks | Parcial (linhas 0–256 de 3637 — tabela de eventos e modelo de configuração) | §8.1–8.2 (eventos, matcher, 3 níveis de config, PreToolUse bloqueante, Stop) |
| 8 | **Memory tool** (Claude Platform Docs) | https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool | Integral (325 linhas) | §5 (comandos, handler client-side, path traversal, just-in-time, padrão multisessão) |
| 9 | **What is the Model Context Protocol (MCP)?** (modelcontextprotocol.io — site oficial do protocolo, criado pela Anthropic) | https://modelcontextprotocol.io/docs/getting-started/intro | Integral | §9 (definição, ecossistema, build once/integrate everywhere) |
| 10 | **Mitigate jailbreaks and prompt injections** (Claude Platform Docs) | https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks | Integral | §12 inteiro (ameaça direta × indireta, tool_result como fronteira, JSON-encode, menor privilégio, triagem com modelo leve, red-team) |

### Fontes oficiais relacionadas (citadas na skill, NÃO lidas nesta formação)
- **Claude Managed Agents** — apontado pela própria página de Building Effective Agents como a abordagem atual que sucede parte do ferramental de 2024: https://platform.claude.com/docs/en/managed-agents/overview (a skill cita a existência e a tabela do Agent SDK overview, fonte 3 — sem destilar conteúdo não lido).
- **Effective context engineering for AI agents** (Anthropic Engineering) — referenciado pela doc da memory tool (fonte 8) como o padrão mais amplo de contexto just-in-time.
- **Cookbook de agentes / Agent Skills Cookbook** — referenciado nas fontes 1 e 4 como exemplos de implementação.
- Repositório open-source de skills: https://github.com/anthropics/skills (citado na fonte 4).

## 2. Mapa de cursos — Claude Academy (academy.claude.com)
Catálogo gratuito oficial da Anthropic. Fotografia: **27 cursos** no índice do catálogo lido em out/2026 (a Academy cresce — um levantamento de nov/2026 já contava 29; conferir na fonte antes de citar número). Cursos relevantes a CRIAÇÃO DE AGENTES, com a seção da skill que cada um aprofunda:

| Curso (Academy) | Formato (índice do catálogo) | Alimenta |
|---|---|---|
| **Claude Code 101** | 12 lições · 1 quiz · 1,5 h | §10 (superfície Claude Code) |
| **Claude Code in Action** | 9 lições · 1 quiz · 1 h | §10 (fluxo diário, checks, contexto) |
| **Claude Platform 101** | 13 lições · 1 quiz · 1,5 h | §10 (superfície API/SDK) |
| **Building with the Claude API** | 67 lições · 8 quizzes · 9 h | §3, §4, §10 (loop e ferramentas na API — o curso-fonte mais profundo) |
| **Introduction to Agent Skills** | 6 lições · 1 h | §6 |
| **Introduction to Subagents** | 4 lições · 45 min | §7 |
| **Introduction to Model Context Protocol** | 10 lições · 1 quiz · 1 h | §9 |
| **Model Context Protocol: Advanced Topics** | 11 lições · 1 quiz · 1,5 h | §9 (servers, tópicos avançados) |
| **AI Capabilities and Limitations** | 13 lições · 1 quiz · 3,5 h | §1 (modelo mental do que LLM faz/não faz — pré-condição da decisão workflow × agente) |
| **Building Effective Human-Agent Teams** (beta) | 5 lições · 1 quiz | §3, §7 (de single-player pra multi-agente) |
| **The AI-native SDLC Playbook** | 14 lições · 1 h | §11, §13 (ciclo de desenvolvimento com agentes) |
| **Claude 101** | 13 lições · 1 quiz · 2,5 h | Base geral (pré-requisito dos demais) |

URL do catálogo: https://academy.claude.com/courses — URLs individuais seguem o padrão `academy.claude.com/courses/<slug>` (slugs confirmados em fonte secundária pros cursos 101/API; os demais devem ser abertos a partir do catálogo, não chutados).

## 3. Mapa de cursos — Coursera × Anthropic
Página oficial do parceiro: https://www.coursera.org/partners/anthropic — fotografia de 2026-12-08: **26 cursos, 1 especialização, ~185–202 mil alunos, avaliação média 4,6** (os contadores de alunos variam entre crawls da própria página: 185.625 / 198.063 / 202.149 — tratar como "≈200 mil", nunca número exato).
Observação importante: o catálogo do Coursera **espelha em grande parte** o da Academy (mesmos títulos e trilhas de AI Fluency) — é o mesmo conteúdo oficial em outra prateleira, com certificado da plataforma. NÃO abrir curso a curso: o mapa abaixo é o subconjunto relevante a agentes.

| Curso/especialização (Coursera) | Nota | Alimenta |
|---|---|---|
| **Real-World AI with Claude** (Especialização — 3 cursos: AI Fundamentals with Claude · AI Collaboration with Claude · AI Automation with Claude) | 4,6 · patrocinada por Anthropic + 1Password; cobre prompts, memória, Connectors, Projects, Skills e plug-ins | §5, §6, §9 (visão aplicada) |
| **AI Automation with Claude** | 4,7 · curso da especialização | §2, §3 (workflows aplicados) |
| **AI Collaboration with Claude** | 4,6 · curso da especialização | §3 (trabalho humano-agente) |
| **AI Capabilities and Limitations** | Mesmo título da Academy | §1 |
| **AI Fluency for Builders** | Trilha de fluência pra quem constrói | §1, §10 |

## 4. Como as fontes se combinam (mapa seção → fonte)
- **Decisão e padrões (§1–§2):** fonte 1 (Building Effective Agents) + curso AI Capabilities and Limitations.
- **Loop e ferramentas (§3–§4):** fonte 1 (+ Apêndice 2) + curso Building with the Claude API.
- **Memória (§5):** fonte 8 (memory tool) + fonte 5 (CLAUDE.md/contexto).
- **Skills (§6):** fonte 4 + curso Introduction to Agent Skills.
- **Subagentes (§7):** fonte 6 + curso Introduction to Subagents.
- **Hooks/permissões/gates (§8):** fonte 7 + fonte 5 (determinístico × não-determinístico).
- **MCP (§9):** fonte 9 + cursos de MCP (intro + advanced).
- **Superfícies (§10):** fonte 3 (Agent SDK overview) + fonte 5 + cursos 101 (Code/Platform).
- **Harness longo (§11):** fonte 2 + fonte 8 (padrão multisessão).
- **Segurança (§12):** fonte 10 + seção de segurança da fonte 4.
- **Avaliação (§13):** fonte 1 (Apêndice 1 + princípio do check) + fonte 5 (give Claude a check to run).

## 5. Verificação — o que foi conferido e o que não foi
- **Conferido na fonte primária:** todos os conceitos, definições, campos, eventos e números citados nas fontes 1–10 acima (lidas diretamente). Contagens de catálogo (Academy 27; Coursera 26 + 1) conferidas no índice do catálogo e na página do parceiro, respectivamente.
- **NÃO verificado curso a curso:** por desenho da tarefa, nenhum curso foi aberto individualmente — o mapa é de catálogo (título, formato, tema), não de conteúdo interno de cada curso.
- **Leituras parciais declaradas:** fontes 4, 5, 6 e 7 foram lidas nas porções que sustentam o que a skill afirma; as caudas (referências completas de campos de frontmatter de subagentes, schemas de todos os ~40 eventos de hooks, guia completo de best practices além da linha 232) NÃO foram destiladas — quem precisar de um campo/evento específico deve consultar a página oficial, não esta skill.
- **Divergência registrada:** a contagem da Academy varia por data da fotografia (27 no índice de out/2026 × 29 num levantamento de nov/2026) — a skill usa 27 com a data, sem esconder a divergência.
