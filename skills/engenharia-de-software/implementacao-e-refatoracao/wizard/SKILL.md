---
name: wizard
description: Generate an interactive bash wizard that walks a human through steps only they can perform. Use when provisioning infrastructure, setting up credentials or CI secrets, walking an unfamiliar third-party dashboard, or running a one-off migration or cutover. Don't invoke this for steps the agent can perform itself.
---

# Wizard

A **wizard** is a bash script that walks a human, step by step, through a manual procedure that's tedious to do by hand and tedious to re-explain to an AI every time. It opens each URL, says exactly what to click and copy, captures the values, writes them where they belong (`.env`, GitHub secrets), confirms at every stage, and shows how many stages are left. It might configure third-party services, run a one-off migration, or move the project from one state to another.

The delightful UX is already solved by [template.sh](template.sh): stage-by-stage progress, confirmation gates, cross-platform URL opening (including WSL), hidden secret entry, idempotent `.env` upserts, `gh secret`/`gh variable` writes, and a closing summary. **Your job is only to scope the procedure and author its stages.** The library above the `STAGES` marker is identical in every wizard; that consistency is the point: never hand-edit it.

A wizard is ephemeral by default: built for one run, saved to a scratch or `scripts/` path, deleted when the job's done. Commit it only when the user wants a repeatable setup path that should live in the repo.

## Process

### 1. Scope the procedure

Work out every manual step the human must take and every value that gets captured along the way. Read the repo first, don't ask cold:

- For setup: `.env`, `.env.example`, `.env.*`, `README`, `docker-compose*`, framework config, and `.github/workflows/*` (every `secrets.*` / `vars.*` reference is a value the wizard must produce).
- For a migration or transition: the current state, the target state, and the irreversible actions between them.

Then show the user the ordered list of stages and the values each produces, and confirm: they may add, drop, or reorder.

**Done when:** every stage is named in order, and for each captured value you know (a) where the human gets it, (b) where it's written (`.env`, a GitHub secret, both, or nowhere; some stages are pure actions), and (c) whether it's secret (hidden entry) or public.

### 2. Map each stage's journey

For each stage, write the precise path a human follows: which URL to open, what to do there, where a value is shown, which variable it fills: e.g. "Dashboard → Developers → API keys → Reveal test key → copy". Where you don't actually know the current UI or the exact command, say so and ask the user or check the docs: never invent steps that may not exist.

**Done when:** every stage traces to concrete instructions a stranger could follow.

### 3. Author the wizard

Copy `template.sh` to the target path. Replace the example stage with one `stage` per step, in dependency order. Use the library helpers: `stage`, `say`/`step`, `open_url`, `ask`/`ask_secret`, `write_env`, `set_secret`/`set_var`, `pause`/`confirm`. Set `TOTAL_STAGES` to the number of stages you wrote.

Hold the bar the template sets: open the URL before asking for its value, use `ask_secret` for anything secret, `write_env` every persisted value, `set_secret` only the values CI actually needs, and `confirm` before any irreversible action. Each `stage` clears the screen so only the current step is visible: keep a stage to one focused task so nothing the human needs scrolls away. Don't touch the library above the marker.

### 4. Verify and hand off

- `bash -n <script>`; run `shellcheck` if available.
- `chmod +x <script>`.
- Don't run it end-to-end yourself: it opens browsers and blocks on human input. Trace it statically instead: every value from step 1 is captured and lands where step 1 said, and every `set_secret` name exactly matches a `secrets.*` reference in CI.
- Tell the user how to run it. If it's a repeatable setup path, commit it and link it from the README so the next person runs the script instead of asking an AI.
---

## Adendo Olympus — ficha SKILL MODE (auditoria 2026-12-03, lote 12)

- **Ficha local:** v1.0.1 · **Status:** TESTED (2026-12-09, pelo programa horário de testes — ver "Evidência de homologação" no fim deste adendo). Escopo por estágios com pronto por etapa, autoria sobre o template e verificação estática já estavam completos no corpo; `template.sh` presente e íntegro (9.498 bytes) e `agents/openai.yaml` presente.
- **Quando NÃO usar:** passos que o próprio agente pode executar (a descrição do corpo já veda), procedimentos sem etapa humana real, ou quando o usuário quer a configuração feita agora em vez de um roteiro reutilizável/executável por ele.
- **Entradas:** o procedimento manual a roteirizar (provisionamento, credenciais/segredos de CI, dashboard de terceiros, migração/cutover) + a leitura prévia do repo que o Passo 1 exige (`.env*`, README, compose, workflows) e a confirmação do usuário sobre estágios e valores.
- **Saídas:** o script wizard gerado a partir de `template.sh` (caminho scratch/`scripts/`, efêmero por padrão; commit só se o usuário quiser o caminho repetível no repo) + as instruções de como rodá-lo.
- **Ferramentas/permissões:** leitura do repo; **escrita** do script gerado (`bash -n`/`shellcheck` e `chmod +x` na verificação). O script **gerado**, quando o humano o roda, abre URLs no navegador dele, captura valores (segredos com entrada oculta), escreve `.env` e segredos/variáveis do GitHub via `gh` e pede confirmação antes de ato irreversível — essas permissões são do script em execução pelo humano, não da skill: a skill **não roda o wizard de ponta a ponta** (Passo 4 do corpo), só o verifica estaticamente.
- **Critérios de aceite:** todo valor do Passo 1 é capturado e pousa onde o Passo 1 disse, todo `set_secret` casa exatamente com um `secrets.*` do CI, a biblioteca acima do marcador `STAGES` está intacta, `TOTAL_STAGES` confere com os estágios escritos e nenhum passo de UI/comando foi inventado (Passo 2: declarar e perguntar quando não souber).

## Changelog da auditoria (2026-12-03)
- 2026-12-03 — Auto-auditoria lote 12: adicionado este Adendo Olympus com a ficha SKILL MODE que faltava (Quando NÃO usar, Entradas, Saídas, Ferramentas/permissões — distinguindo a escrita da skill das ações do script rodado pelo humano —, Critérios). Corpo importado preservado. Nenhuma promoção a TESTED.

## Evidência de homologação
- TESTED em 2026-12-09 pelo programa horário — procedimento completo sobre repo sandbox "Atlas Notes" (fixture .env.example/README/workflow CI): Passo 1 lendo o repo primeiro (todo secrets.*/vars.* do CI virou valor), Passo 2 sem nenhum passo de UI inventado (segredos compartilhados gerados pelo operador com `openssl rand -hex 32`, comando real verificado), Passo 3 autorando sobre template.sh com a biblioteca acima do marcador STAGES byte-idêntica, Passo 4 estático como a skill manda (bash -n PASS, chmod +x, wizard NÃO rodado de ponta a ponta); QC por script 20/20 — TOTAL_STAGES=3 == 3 stages, write_env pros 3 valores, set_secret casando exatamente com os secrets.* do CI, set_var com vars.*, segredos só via ask_secret, confirm antes do 1º set_secret com aborto limpo na recusa; falha real do harness de QC (regex casou o TOTAL_STAGES=0 da biblioteca) corrigida com regressão. Limites: shellcheck ausente nesta VM (declarado); lista de estágios aguarda confirmação do Felipe antes de uso real; sem espelho em skill-repo (verificado). Entregáveis: ~/workspace/skill-testing/wizard-test/repo/scripts/setup-wizard.sh + STAGES.md; relatório: ~/workspace/skill-testing/wizard-test/REPORT.md
