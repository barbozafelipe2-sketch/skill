# SKILL-SL-075 — JavaScript for Automation

- **ID:** SKILL-SL-075
- **Fonte:** Skills Library (Hermes) — manual local `JavaScript for Automation`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Write and maintain JavaScript automations (Netlify Functions, backend services, glue scripts) that are small, idempotent, observable, and safe to rerun unattended — with secrets only in environment variables and every write verified by read-back.

## Quando usar (gatilho)
- Building a Netlify Function, scheduled job, or API-calling script in Felipe's stack (e.g., Mundo do Lorenzo chat, zeus-proxy services, report assembly)
- Automating any job that sends, deletes, publishes, charges, or runs on a schedule
- Reviewing an existing automation for safety before trusting it

## Quando NÃO usar
- One-off manual tasks that will not repeat and will not run unattended — this skill targets automations that are safe to rerun unattended
- The job's verification step cannot be described — per step 1 of the Procedimento, the job is not ready to automate
- The job needs a credential scope it does not yet have — that is a Felipe decision, not an implementation detail (see step 2 of the Procedimento)

## Entradas
- Job definition: trigger, inputs, transformation, output, and verification step
- List of credentials needed, as environment variable names only, with required scopes
- Host environment (e.g., Netlify site env settings) and the GitHub repo as source of truth

## Saídas
- Deployed automation function/script with env vars set in the host only
- Structured run logs including created/changed record IDs
- Runbook line: purpose, host, failure surface, disable method
- Verification evidence from read-back checks and observed first runs

## Procedimento
1. Define the job as trigger → inputs → transformation → output → verification. If the verification step cannot be described, the job is not ready to automate.
2. List the credentials the job needs and where each lives (environment variable names only — never values in code or docs). If the job needs a scope it does not yet have, that is a Felipe decision, not an implementation detail.
3. Build the smallest function that does the job: validate inputs, call the API, check the response shape, then act. Validate response shapes, not assumptions — fail loudly on shape mismatch rather than writing garbage downstream.
4. Add timeouts to every network call and bounded retries with backoff for transient failures only (network errors, 5xx). Never retry a 4xx blindly; a 429 is a hard stop for that run.
5. Make writes idempotent: use natural keys, upserts, or existence checks so a rerun updates instead of duplicating.
6. Log structured lines: job name, timestamp, inputs summary, result, and the ID of anything created.
7. Test locally with harmless fixtures, then in dry-run mode against the real account, then live on one item before the batch. Verify the one-item live test by read-back before allowing the batch.
8. Deploy with the env vars set in the host (for Netlify Functions, in the site's environment settings); confirm GitHub holds the exact code that is running.
9. Schedule it, then watch the first real runs. A job is "done" after observed successful runs, not after deployment.
10. Write the runbook line: what the job does, where it runs, how its failure surfaces, and how to disable it.

## Ferramentas/permissões
- Node.js, Fetch API (MDN/Node docs), Netlify Functions (environment variables, scheduled functions, timeouts)
- Provider APIs (e.g., GitHub REST) with least-privilege tokens per job
- Secrets only via environment variables / host env settings — never in package files, repos, or logs

## Limites e riscos
- Secrets in files are forbidden absolutely: they leak in git history and Netlify secrets scanning can block production deploys
- Time is explicit: servers think in UTC, Felipe lives in America/New_York; schedules and timestamps state their timezone
- Every loop, retry, queue, and payload has a stated maximum; unbounded anything is a defect
- One job, one responsibility, one file where practical — monolith automations fail in untested combinations
- Fail loudly: an automation that swallows errors and returns success is worse than no automation
- Long jobs belong in a background/scheduled pattern the host supports, not in a request-shaped function hoping to finish in time

## Critérios de aceite
- Job defined as trigger, inputs, output, and verification step
- Credentials referenced by env var name only; nothing secret in code or repo; scopes are least-privilege
- Timeouts set on all network calls; loops and payloads bounded
- Retries bounded, backoff applied, 4xx not retried blindly
- Writes idempotent (upsert, natural key, or existence check)
- Response shapes validated before acting on them
- Dry-run mode available for destructive or public actions
- One-item live test verified by read-back before any batch
- Structured logs include created/changed record IDs
- Result read back and verified after the run
- Runbook line written: purpose, host, failure surface, disable method

## Evidências e testes
- The checks above are specified in the origin skill; they were not re-executed in this audit — status remains DOCUMENTED, not a certified capability
- Evidence a run of this skill produces: read-back verification of the one-item live test before any batch (step 7), observed successful first real runs after scheduling (step 9), and the structured run logs with created/changed record IDs listed in Saídas
