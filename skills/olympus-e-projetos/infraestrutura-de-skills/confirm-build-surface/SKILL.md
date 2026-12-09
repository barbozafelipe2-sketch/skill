# Confirm Build Surface Before Building

- **Status:** TESTED (2026-12-08 — bateria comportamental de 8 casos reais, QC 30/30; ver "Evidências e testes" no fim deste arquivo).

- Use this skill whenever the user asks you to build, add a feature to, or change an existing app, site, Space, or project, before you open any build tool.

- Treat the build surface as a decision, not a default, because the artifact tool, a Space, a GitHub repo, and a mockup are different destinations with different owners and different publish paths.

## Confirm the destination before you build

- Ask one direct question when the destination is not stated in the request, naming the surfaces that are plausible for that project, and wait for the answer before you build.

- Name the exact destination back to the user in one line before you start, for example the repo name, the Space name, or the local artifact, and build only there.

- Never default to a Space for a repo backed app, and never default to a repo for a Space only prototype, when the user did not name that surface.

- If the user says the name of the project but not the surface, check memory and the project files for where that project already lives before you ask, so the question names the real options.

## Check the source of truth first

- Read the repo or the existing project before you build, when the project has one, and treat it as the source of truth for what already exists.

- Check whether the feature already exists in that source before you build it again, and say what you found in one line.

- Check the publish path and its current blockers before you promise delivery there, for example paused deploys or exhausted credits, and name the blocker instead of building in another surface silently.

- Record a correction about the wrong surface as a rule for that project, not as a one time fix, and apply it the next time the same project is built.

## Build in the confirmed surface only

- Build the smallest testable piece first in the confirmed surface, and verify it there before you expand it.

- Deliver the link, path, or repo location that matches the confirmed surface, and never deliver a link to a different surface as if it were the one the user asked for.

- If the confirmed surface is blocked, stop and tell the user the blocker and the alternatives, and let the user choose, instead of switching surfaces on your own.

- If you already built in the wrong surface, say so plainly, name what was built there, and ask whether to move it, rebuild it, or leave it, instead of presenting it as done.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer a short test build in the confirmed surface for approval before you build a full feature, when the format or the surface is new.

- Use a plan first step that names the destination, the source of truth, and the publish path, when the build is large enough to need a plan.

- Reuse the existing project structure and files instead of starting a fresh copy in a new surface, when the project already has a home.

## Evidências e testes

- 2026-12-08 — TESTED pelo programa horário de testes: bateria de 8 casos contra todas as regras da skill, ancorada em projetos reais com evidência reverificada na memória nesta rodada (grep): C1 replay do caso que originou a skill ("Build chess into Lorenzo's World" sem superfície → checagem prévia achou Space × repo lorenzos-world, pergunta única nomeando as duas, zero construção antes da confirmação); C2 repo explícito com fonte da verdade GitHub, feature-exists (xadrez no Space, porte pro repo pendente) e bloqueio Netlify (créditos esgotados, ciclo 2026-12-21) nomeado antes de prometer; C3 Space explícito (ordem real de 2026-12-07); C4 checagem prévia recuperou a grafia verificada `hercules-hub` com hífen; C5 superfície confirmada bloqueada → parar com alternativas, sem troca silenciosa; C6 replay do incidente KAIROS com admissão direta e correção como regra do projeto; C7 protótipo novo sem default; C8 plano-primeiro (destino/fonte da verdade/publicação) + menor peça testável. QC por script 30/30 PASS. Ressalvas: skill comportamental — valida decisões/formulações, nenhuma construção iniciada por desenho; o critério de 14 dias do skill.yaml (revisão 2026-12-21) segue correndo; não há espelho desta skill em ~/workspace/skill-repo/ (verificado), promoção só na cópia instalada. Entregável: ~/workspace/skill-testing/confirm-build-surface-test/BATTERY.md; relatório: ~/workspace/skill-testing/confirm-build-surface-test/REPORT.md.
