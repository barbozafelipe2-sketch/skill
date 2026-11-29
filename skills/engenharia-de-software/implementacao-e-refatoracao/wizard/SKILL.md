---
name: wizard
description: Generate an interactive bash wizard that walks a human through steps only they can perform. Use when provisioning infrastructure, setting up credentials or CI secrets, walking an unfamiliar third-party dashboard, or running a one-off migration or cutover. Don't invoke this for steps the agent can perform itself.
---

> **Identification (SKILL-HERMES standard)**
> - **Name / ID:** wizard
> - **Origin:** Imported from GitHub: mattpocock/skills — per `skill.yaml` in this folder
> - **Version:** 1.0
> - **Status:** DOCUMENTED (not tested — documented knowledge, not a certified capability)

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

## Quando usar

- Provisioning infrastructure, setting up credentials or CI secrets, walking an unfamiliar third-party dashboard, or running a one-off migration or cutover — steps only the human can perform (see the frontmatter description).

## Quando NÃO usar

- For steps the agent can perform itself — a wizard exists only for the manual steps a human must take.
- As a general automation or scripting tool for repeatable agent-side work; a wizard is ephemeral by default and is deleted when the job is done, unless the user wants a repeatable setup path committed to the repo.

## Entradas

- The manual procedure to scope: every step only the human can take and every value captured along the way.
- The repo's own evidence, read first: `.env`, `.env.example`, `.env.*`, `README`, `docker-compose*`, framework config, and `.github/workflows/*` (every `secrets.*` / `vars.*` reference is a value the wizard must produce); for a migration, the current state, the target state, and the irreversible actions between them.
- [template.sh](template.sh), copied unchanged above the `STAGES` marker — the library is identical in every wizard and is never hand-edited.

## Saídas

- A wizard script at a scratch or `scripts/` path (committed only when the user wants a repeatable setup path), with one `stage` per step in dependency order and `TOTAL_STAGES` set to match.
- Captured values written where step 1 said they belong: `.env` via `write_env`, GitHub secrets/variables via `set_secret`/`set_var`, or nowhere for pure-action stages.
- Instructions to the user on how to run the wizard.

## Limites e riscos

- Secrets are handled by design, so the template's discipline is mandatory: `ask_secret` (hidden entry) for anything secret, `.env` created at mode 0600 by `write_env`, and `set_secret` only for the values CI actually needs.
- `confirm` before any irreversible action; never invent dashboard steps or commands that may not exist — where the current UI or exact command is unknown, say so and ask the user or check the docs.
- Do not run the wizard end-to-end as the agent: it opens browsers and blocks on human input. Verify statically instead (`bash -n`, `shellcheck` if available, trace every captured value to its destination).

## Critérios de aceite

- Every stage is named in order, and for each captured value: (a) where the human gets it, (b) where it is written, and (c) whether it is secret or public are all known (step 1 "Done when").
- Every stage traces to concrete instructions a stranger could follow (step 2 "Done when").
- The library above the `STAGES` marker is untouched; `bash -n` passes and the script is executable (`chmod +x`).
- Every `set_secret` name exactly matches a `secrets.*` reference in CI.

## Evidências e testes

No test was executed in this audit; the status remains DOCUMENTED. The criteria in "Critérios de aceite" above are the acceptance test to run before any promotion of this skill's status.
