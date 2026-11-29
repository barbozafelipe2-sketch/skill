---
name: setup-pre-commit
description: Set up Husky pre-commit hooks with lint-staged (Prettier), type checking, and tests in the current repo. Use when user wants to add pre-commit hooks, set up Husky, configure lint-staged, or add commit-time formatting/typechecking/testing.
---

# Setup Pre-Commit Hooks

- **Nome:** setup-pre-commit
- **Fonte:** Importada do GitHub — mattpocock/skills (conforme `skill.yaml` da pasta); sem ID SKILL-CC/HERMES no original
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Configurar hooks de pre-commit com Husky e lint-staged (Prettier), incluindo checagem de tipos e testes, no repositório atual.

## Quando usar
- Quando o usuário quer adicionar hooks de pre-commit, configurar Husky ou lint-staged, ou incluir formatação/typecheck/testes no momento do commit.

## Quando NÃO usar
- Em projetos fora do ecossistema Node: Husky, lint-staged e Prettier pressupõem `package.json` e um gerenciador de pacotes (npm, pnpm, yarn ou bun).
- Para apenas formatar arquivos pontualmente, sem instalar hooks: esta skill instala dependências, cria arquivos de configuração e termina com um commit.

## Entradas
- Repositório alvo com `package.json`.
- Gerenciador de pacotes, detectado pelo lockfile (`package-lock.json`, `pnpm-lock.yaml`, `yarn.lock` ou `bun.lockb`); padrão npm se incerto.
- Scripts `typecheck` e `test` existentes no `package.json` (linhas correspondentes são omitidas do hook se ausentes).

## Saídas
- `.husky/pre-commit` executável, `.lintstagedrc` e `.prettierrc` (este só se não houver configuração do Prettier).
- Script `prepare: "husky"` no `package.json` e dependências `husky`, `lint-staged` e `prettier` como devDependencies.
- Commit inicial `Add pre-commit hooks (husky + lint-staged + prettier)`, que funciona como smoke test dos hooks.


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

## Limites e riscos
- A etapa 8 cria um commit real no repositório: executar somente no repositório indicado pelo usuário e dentro da autorização dada.
- A instalação altera `package.json` e o lockfile e baixa dependências (husky, lint-staged, prettier) da rede.
- O hook roda typecheck e a suíte de testes completa a cada commit (depois do lint-staged, que é rápido e só nos arquivos staged) — em repos grandes, isso torna cada commit mais lento.
- Status DOCUMENTED: procedimento documentado, não testado nem certificado neste ambiente.

## Critérios de aceite
- Checklist da etapa 7 toda marcada: `.husky/pre-commit` existe e é executável, `.lintstagedrc` existe, `prepare` é `"husky"`, configuração do Prettier existe e `npx lint-staged` roda sem erro.
- O commit da etapa 8 passa pelos hooks recém-criados (smoke test).

## Evidências e testes
- Evidência prevista pela própria skill: a checklist da etapa 7 e o commit da etapa 8 atravessando os hooks.
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
