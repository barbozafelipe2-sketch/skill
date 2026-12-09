---
name: find-skills
description: Helps users discover and install agent skills when they ask questions like "how do I do X", "find a skill for X", "is there a skill that can...", or express interest in extending capabilities. This skill should be used when the user is looking for functionality that might exist as an installable skill.
---

> **Ficha Olympus (camada local — o conteúdo abaixo é o SKILL.md original, sem edição)**
> - **ID (catálogo):** find-skills · grupo GH
> - **Fonte primária:** GitHub vercel-labs/skills — `skills/find-skills/SKILL.md` @ commit e7fd0e9 (2026-11-27)
> - **Versão:** original do repositório (main, 2026-11-27)
> - **Status:** TESTED (homologada em 2026-12-08 — ver evidências no fim deste arquivo)
> - **Selo Library:** APROVADO (disponível na Skill Library em 2026-11-27, via Radar Skill Factory — Etapa 7)
> - **include_in_prompt:** false
> - **Nota:** já existia no catálogo/Drive a versão de manual SKILL-CC-001 (MANUAL_001), derivada do Conhecimento Compartilhado; esta é a instalação do original GitHub na Library, sem sobrescrever a versão CC.
> - **Scan:** SkillSpector — ver relatório em `~/workspace/tools/skillspector-reports/find-skills.json`.

# Find Skills

This skill helps you discover and install skills from the open agent skills ecosystem.

## When to Use This Skill

Use this skill when the user:

- Asks "how do I do X" where X might be a common task with an existing skill
- Says "find a skill for X" or "is there a skill for X"
- Asks "can you do X" where X is a specialized capability
- Expresses interest in extending agent capabilities
- Wants to search for tools, templates, or workflows
- Mentions they wish they had help with a specific domain (design, testing, deployment, etc.)

## What is the Skills CLI?

The Skills CLI (`npx skills`) is the package manager for the open agent skills ecosystem. Skills are modular packages that extend agent capabilities with specialized knowledge, workflows, and tools.

**Key commands:**

- `npx skills find [query] [--owner <owner>]` - Search for skills interactively or by keyword, optionally scoped to a GitHub owner
- `npx skills add <package>` - Install a skill from GitHub or other sources
- `npx skills update` - Update all installed skills

**Browse skills at:** https://skills.sh/

## How to Help Users Find Skills

### Step 1: Understand What They Need

When a user asks for help with something, identify:

1. The domain (e.g., React, testing, design, deployment)
2. The specific task (e.g., writing tests, creating animations, reviewing PRs)
3. Whether this is a common enough task that a skill likely exists

### Step 2: Check the Leaderboard First

Before running a CLI search, check the [skills.sh leaderboard](https://skills.sh/) to see if a well-known skill already exists for the domain. The leaderboard ranks skills by total installs, surfacing the most popular and battle-tested options.

For example, top skills for web development include:
- `vercel-labs/agent-skills` — React, Next.js, web design (100K+ installs each)
- `anthropics/skills` — Frontend design, document processing (100K+ installs)

### Step 3: Search for Skills

If the leaderboard doesn't cover the user's need, run the find command:

```bash
npx skills find [query] [--owner <owner>]
```

For example:

- User asks "how do I make my React app faster?" → `npx skills find react performance`
- User asks "can you help me with PR reviews?" → `npx skills find pr review`
- User asks "I need to create a changelog" → `npx skills find changelog`

### Step 4: Verify Quality Before Recommending

**Do not recommend a skill based solely on search results.** Always verify:

1. **Install count** — Prefer skills with 1K+ installs. Be cautious with anything under 100.
2. **Source reputation** — Official sources (`vercel-labs`, `anthropics`, `microsoft`) are more trustworthy than unknown authors.
3. **GitHub stars** — Check the source repository. A skill from a repo with <100 stars should be treated with skepticism.

### Step 5: Present Options to the User

When you find relevant skills, present them to the user with:

1. The skill name and what it does
2. The install count and source
3. The install command they can run
4. A link to learn more at skills.sh

Example response:

```
I found a skill that might help! The "react-best-practices" skill provides
React and Next.js performance optimization guidelines from Vercel Engineering.
(185K installs)

To install it:
npx skills add vercel-labs/agent-skills@react-best-practices

Learn more: https://skills.sh/vercel-labs/agent-skills/react-best-practices
```

### Step 6: Offer to Install

If the user wants to proceed, you can install the skill for them:

```bash
npx skills add <owner/repo@skill> -g -y
```

The `-g` flag installs globally (user-level) and `-y` skips confirmation prompts.

## Common Skill Categories

When searching, consider these common categories:

| Category        | Example Queries                          |
| --------------- | ---------------------------------------- |
| Web Development | react, nextjs, typescript, css, tailwind |
| Testing         | testing, jest, playwright, e2e           |
| DevOps          | deploy, docker, kubernetes, ci-cd        |
| Documentation   | docs, readme, changelog, api-docs        |
| Code Quality    | review, lint, refactor, best-practices   |
| Design          | ui, ux, design-system, accessibility     |
| Productivity    | workflow, automation, git                |

## Tips for Effective Searches

1. **Use specific keywords**: "react testing" is better than just "testing"
2. **Try alternative terms**: If "deploy" doesn't work, try "deployment" or "ci-cd"
3. **Check popular sources**: Many skills come from `vercel-labs/agent-skills` or `ComposioHQ/awesome-claude-skills`

## When No Skills Are Found

If no relevant skills exist:

1. Acknowledge that no existing skill was found
2. Offer to help with the task directly using your general capabilities
3. Suggest the user could create their own skill with `npx skills init`

Example:

```
I searched for skills related to "xyz" but didn't find any matches.
I can still help you with this task directly! Would you like me to proceed?

If this is something you do often, you could create your own skill:
npx skills init my-xyz-skill
```

---

## Adendo Olympus — auditoria estrutural (2026-12-03, lote 6)

> Camada local adicionada na auditoria; o corpo original acima (vercel-labs/skills) permanece sem edição, com atribuição preservada.

- **Entradas:** o pedido do usuário (tarefa/domínio procurado) e, se houver, restrições de fonte ou de ambiente.
- **Saídas:** lista curta de skills candidatas com nome, fonte, instalações/popularidade quando verificáveis, comando de instalação e link no skills.sh — ou a declaração de que nada adequado foi encontrado, com a oferta de ajudar direto ou de criar uma skill nova.
- **Quando NÃO usar:** quando a capacidade já existe numa skill instalada localmente (consultar o catálogo local primeiro), quando o pedido é executar a tarefa em si (não descobrir skill), ou para instalar/executar código de terceiros sem a verificação de qualidade do Step 4 e sem aprovação do Felipe.
- **Ferramentas e permissões:** usa a Skills CLI (`npx skills find`) e a leitura pública de skills.sh/GitHub para pesquisar. **Instalar é executar código de terceiros:** `npx skills add` só roda com aprovação explícita do Felipe para aquele pacote concreto, preferindo fontes oficiais e passando pelo scan local (SkillSpector) quando disponível. Nenhuma instalação automática.
- **Limites:** contagens de instalações e estrelas mudam e valem na data da consulta; o leaderboard não é garantia de qualidade nem de segurança; skills encontradas podem não seguir o padrão Olympus (SKILL MODE, status honesto) e exigem auditoria própria após a instalação.
- **Critérios de aceite:** candidato recomendado só com fonte e sinal de qualidade verificados (não só o resultado da busca); comando de instalação exato; se nada servir, isso é dito sem inventar opção.
- **Status/Versão:** TESTED (homologada em 2026-12-08 pelo programa horário de testes; original do repositório, main 2026-11-27, commit e7fd0e9).

**Changelog:** 2026-12-03 — auditoria estrutural (lote 6): adicionado este adendo Olympus com Entradas/Saídas, Quando NÃO usar, Ferramentas e permissões (instalação de terceiros só com aprovação + scan), Limites, Critérios de aceite e Status/Versão; corpo original preservado sem edição. Ficha local 1.0.1.



## Evidências de homologação (2026-12-08)

- TESTED em 2026-12-08 pelo programa horário — busca real 'changelog': catálogo local conferido antes (nenhuma instalada), leaderboard skills.sh ao vivo sem changelog no topo, `npx skills find changelog` executado, verificação Step 4 via API GitHub (stars: wshobson 43.363, composiohq 81.271, google-gemini 109.793) reprovando os nº 1 e nº 3 da busca por <100 stars (riekelt 50, samber 21) — recomendação NÃO seguiu o ranking; apresentação completa com comando exato + link, instalação NÃO executada (aprovação do Felipe), caso negativo 'No skills found' tratado no formato da skill; QC script 11/11 — ~/workspace/skill-testing/find-skills-test/REPORT.md + SEARCH.md
