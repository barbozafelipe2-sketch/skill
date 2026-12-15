---
name: setup-pre-commit
description: Set up Husky pre-commit hooks with lint-staged (Prettier), type checking, and tests in the current repo. Use when user wants to add pre-commit hooks, set up Husky, configure lint-staged, or add commit-time formatting/typechecking/testing.
---

# Setup Pre-Commit Hooks

## What This Sets Up

- **Husky** pre-commit hook
- **lint-staged** running Prettier on all staged files
- **Prettier** config (if missing)
- **typecheck** and **test** scripts in the pre-commit hook

## Steps

### 1. Detect package manager

Check for `package-lock.json` (npm), `pnpm-lock.yaml` (pnpm), `yarn.lock` (yarn), `bun.lockb` (bun). Use whichever is present. Default to npm if unclear.

### 2. Install dependencies

Install as devDependencies:

```
husky lint-staged prettier
```

### 3. Initialize Husky

```bash
npx husky init
```

This creates `.husky/` dir and adds `prepare: "husky"` to package.json.

### 4. Create `.husky/pre-commit`

Write this file (no shebang needed for Husky v9+):

```
npx lint-staged
npm run typecheck
npm run test
```

**Adapt**: Replace `npm` with detected package manager. If repo has no `typecheck` or `test` script in package.json, omit those lines and tell the user.

### 5. Create `.lintstagedrc`

```json
{
  "*": "prettier --ignore-unknown --write"
}
```

### 6. Create `.prettierrc` (if missing)

Only create if no Prettier config exists. Use these defaults:

```json
{
  "useTabs": false,
  "tabWidth": 2,
  "printWidth": 80,
  "singleQuote": false,
  "trailingComma": "es5",
  "semi": true,
  "arrowParens": "always"
}
```

### 7. Verify

- [ ] `.husky/pre-commit` exists and is executable
- [ ] `.lintstagedrc` exists
- [ ] `prepare` script in package.json is `"husky"`
- [ ] `prettier` config exists
- [ ] Run `npx lint-staged` to verify it works

### 8. Commit

Stage all changed/created files and commit with message: `Add pre-commit hooks (husky + lint-staged + prettier)`

This will run through the new pre-commit hooks: a good smoke test that everything works.

## Notes

- Husky v9+ doesn't need shebangs in hook files
- `prettier --ignore-unknown` skips files Prettier can't parse (images, etc.)
- The pre-commit runs lint-staged first (fast, staged-only), then full typecheck and tests

---

## Adendo Olympus — ficha SKILL MODE (auditoria 2026-12-03, lote 10)

- **Ficha local:** v1.0.1 · **Status:** TESTED (2026-12-09, programa horário de testes — ver seção de evidências abaixo; importada de mattpocock/skills; corpo preservado sem alteração de método).
- **Quando NÃO usar:** repo sem `package.json` ou fora do ecossistema JS/TS (Husky/lint-staged/Prettier não se aplicam); repo que já tem hooks próprios equivalentes (mesclar, não sobrescrever); ou quando o usuário pediu só diagnóstico/conselho, sem instalação.
- **Entradas:** o repo-alvo + o gerenciador de pacotes detectável pelos lockfiles (passo 1 do corpo).
- **Saídas:** `.husky/pre-commit`, `.lintstagedrc`, config do Prettier (se faltava), script `prepare` no `package.json` e as linhas de typecheck/teste quando os scripts existem.
- **Ferramentas/permissões:** instalar devDependencies (husky, lint-staged, prettier) e editar arquivos de config do repo — só no repo e no escopo pedidos. **Ressalva ao passo 8 do corpo:** o commit final é um smoke test útil, mas commit é ato do dono do repo — só executar com pedido/aprovação explícita de commitar; sem ela, parar no passo 7 (Verify) e reportar.
- **Limites:** sem scripts `typecheck`/`test` no `package.json`, as linhas correspondentes são omitidas e o usuário é avisado (já previsto no corpo); a skill não cria suíte de testes nem muda regras de lint além do Prettier padrão quando falta config.
- **Critérios de aceite:** checklist do passo 7 conferido item a item, `npx lint-staged` executado com sucesso e, se o commit for autorizado, ele atravessar os hooks recém-criados.

## Evidências de homologação (2026-12-09)
- TESTED pelo programa horário: repo sandbox fictício com typecheck/test reais, passos 1–7 executados (husky 9.1.7, lint-staged 17.7.0, prettier 3.10.2, npm por padrão sem lockfile); QC 12/12 — checklist do passo 7 completa por script (7/7) e funcional 5/5 pela entrada real do Husky (`.husky/_/pre-commit`): lint-staged reformatou arquivo staged, positivo exit 0, erro de tipo bloqueado (exit 2), teste falhando bloqueado (exit 1), arquivo imparseável bloqueado no lint-staged (exit 1). Achado: rodar o hook com `sh` puro mascara falhas do meio — a proteção é o `sh -e` do shim do Husky. Ressalva de ambiente: o wrapper git desta VM força `core.hooksPath=/dev/null` e remove a config do Husky, então commit real aqui não dispara hooks (verificado por sondagem); passo 8 não executado como entrega pelo adendo (commit é do dono). Relatório: ~/workspace/skill-testing/setup-pre-commit-test/REPORT.md.

## Changelog da auditoria (2026-12-03)
- 2026-12-03 — Auto-auditoria lote 10: adicionado este Adendo Olympus com ficha SKILL MODE e a ressalva de aprovação para o commit do passo 8. Corpo importado preservado. Nenhuma promoção a TESTED.
