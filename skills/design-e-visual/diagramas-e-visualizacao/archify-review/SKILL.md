---
name: archify-review
description: Judge Archify issues, PRs, or code changes on value, cost, and impact to decide if work is worth doing now. Use for triage, change review, maintainability assessments, or evidence-based go/no-go. Triggers: review Archify, is this worth fixing, Archify PR review, maintenance decision.
metadata:
  internal: true
  version: "1.0.2"
---

# Archify Review

Judge whether a problem is worth addressing and an approach is worth maintaining over time.

- **Value**: Identify the real problem, who benefits, how often it occurs, its consequences, and whether it is worth addressing now.
- **Cost**: Consider implementation and verification effort, along with the future cost of understanding, changing, and maintaining the code. Prefer existing capabilities and keep the solution proportional to the problem.
- **Impact**: Identify affected behavior and modules, consequences for users and future development, and whether the change improves maintainability or adds coupling and constraints.

Consider maintainability, complexity, compatibility, performance, and other relevant concerns within these three dimensions, according to the specific problem.

Ground judgments in evidence: verify the target revision and relevant facts, distinguish direct verification from existing evidence and assumptions, and choose checks that resolve the key uncertainties.

Explain whether the work is worthwhile, the approach's cost and impact, any better alternatives, and unresolved questions that matter to the decision. Give reasons and scale the detail to the importance of each concern.

For repository-specific review and contribution requirements, consult [REVIEWING.md](../../../REVIEWING.md) and [CONTRIBUTING.md](../../../CONTRIBUTING.md) as needed.

## When to use / When NOT to use

- Use for Archify-specific issues, PRs, or code that need a value/cost/impact judgment.
- Do NOT use for generic code review outside Archify, or as a substitute for skill audits (use skill-auto-auditoria).

## Verification checklist

- [ ] Target revision/version verified from primary source.
- [ ] Facts separated from existing evidence and assumptions.
- [ ] Recommendation grounded in Value × Cost × Impact with proportional detail.
- [ ] Better alternatives and unresolved questions stated when material.
- [ ] No merge/push/release authority claimed.

---

## Auditoria Olympus — estrutura SKILL MODE (Auto-auditoria 2026-12-03)

- **ID:** archify-review · **Versão:** 1.0.2 · **Status:** TESTED (2026-12-08 — ver seção de evidências abaixo).
- **Entradas:** issue, PR ou trecho de código do Archify a julgar, com revisão/versão alvo identificada e evidência disponível (testes, diffs, relatos).
- **Saídas:** parecer estruturado em Valor × Custo × Impacto, com recomendação (vale/não vale agora), alternativas melhores quando houver e perguntas não resolvidas relevantes à decisão.
- **Quando NÃO usar:** para revisar código genérico fora do projeto Archify, nem como substituto da auditoria de uma skill (procedimento próprio em `skill-auto-auditoria/`).
- **Ferramentas/permissões:** somente leitura e análise; esta skill não concede autoridade de merge, push, release ou alteração de código.
- **Limites:** os arquivos `REVIEWING.md`/`CONTRIBUTING.md` referenciados via `../../../` **não existem neste ambiente local** — tratar como ponteiros externos do repositório de origem, não como fontes disponíveis; julgamento sem evidência verificável deve ser declarado como suposição.
- **Critérios de aceite:** revisão/versão alvo verificada; fatos diretos separados de evidência existente e de suposições; recomendação fundamentada nas três dimensões com escala proporcional à importância.

### Changelog
- 2026-12-15 — Poseidon daily: strengthened description with triggers, added explicit When to use / NOT to use and Verification checklist. Version 1.0.2.
- 2026-12-03 — Auto-auditoria lote 2: skill curta só com o critério Valor/Custo/Impacto; adicionadas Entradas/Saídas, Quando NÃO usar, Ferramentas/permissões, Limites, Critérios de aceite, Versão e Status; referências `../../../REVIEWING.md`/`CONTRIBUTING.md` sinalizadas como inexistentes localmente. Versão registrada 1.0.1.

### Evidências de homologação
- 2026-12-08 — TESTED em 2026-12-08 — parecer real sobre questão pendente do Archify neste ambiente (atualizar 3.2.0→3.3.5?): alvo verificado em fonte primária (instalado 3.2.0 em package.json/skill-release.json; manifesto oficial stable 3.3.5 de 2026-12-06, severity normal, treeSha daf4c4b8…; notas de release lidas), evidência existente separada de verificação direta e de suposições declaradas, recomendação NÃO atualizar agora fundamentada em Valor (benefício-cabeça macOS-only, ambiente Linux; roteamento +28% sem uso que o exerça) × Custo (revalidação completa por refactors estruturais #1602/#1603/#1607) × Impacto assimétrico, com 4 gatilhos de reabertura e 2 perguntas não resolvidas; ponteiros REVIEWING/CONTRIBUTING verificados ausentes localmente e tratados como externos — QC 3/3 critérios de aceite. Entregável: ~/workspace/skill-testing/archify-review-test/REVIEW.md, relatório: ~/workspace/skill-testing/archify-review-test/REPORT.md
