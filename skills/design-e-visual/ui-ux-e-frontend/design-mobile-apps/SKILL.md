---
name: design-mobile-apps
description: Design mobile app screens with Sleek, edit Sleek projects, and implement their designs in React Native or HTML.
metadata:
  requires-env: SLEEK_API_KEY
---

> **Ficha Olympus (camada local — o conteúdo abaixo é o SKILL.md original, sem edição)**
> - **ID (catálogo):** design-mobile-apps · grupo GH
> - **Fonte primária:** GitHub designed-by-ai/skills — `skills/design-mobile-apps/SKILL.md` @ commit 03c20ae (2026-10-05)
> - **Versão:** original do repositório (main, 2026-11-27)
> - **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)
> - **Selo Library:** APROVADO (disponível na Skill Library em 2026-11-27, via Radar Skill Factory — Etapa 7)
> - **include_in_prompt:** false
> - **Nota:** Repo e skill VERIFICADOS como existentes (o ranking sugeria dúvida). Ressalva: é a skill do produto Sleek — exige SLEEK_API_KEY e conta no serviço; não é design mobile genérico. Arquivos auxiliares (designing.md, endpoints.md, implementing.md, styling/) NÃO importados — só o SKILL.md.
> - **Scan:** SkillSpector — ver relatório em `~/workspace/tools/skillspector-reports/design-mobile-apps.json`.

# Designing with Sleek

[![Design mobile apps in minutes](https://raw.githubusercontent.com/sleekdotdesign/agent-skills/main/assets/hero.png)](https://sleek.design)

## Overview

[sleek.design](https://sleek.design) provides a REST API at `/api/v1/*` to create projects, design screens from a brief, and fetch their HTML and renders.

**Base URL**: `https://sleek.design`
**Auth**: `Authorization: Bearer $SLEEK_API_KEY`, except the public device start/poll endpoints
**Content-Type**: send `application/json` for JSON request bodies.
**CORS**: Enabled on all `/api/v1/*` endpoints
**Envelope**: check HTTP status first. Successful JSON wraps its payload in `data`; lists also include sibling `pagination`. Errors use top-level `code`, `status` and `message`, with optional `data.url`. Successful screenshots and share cards return image bytes; `204` has no body.
**Ids**: opaque 11-character tokens like `V1StGXR8Z5j`, with no type prefix. Nothing about an id says whether it names a project, screen, component, version or theme, so track each one by the response field it arrived in.
**Parsing responses**: write the body to a file (`curl -o run.json`) and parse the file. Piping JSON through `echo` corrupts it: zsh expands the escaped `\n` inside string values into real newlines, which makes the body invalid JSON.
**API docs**: OpenAPI spec at `https://sleek.design/api/v1/spec.json`; browsable docs at `https://sleek.design/api/v1/docs`. Fetch the spec for any contract detail not covered here.

---

## Designing or implementing

A single run can take both directions — "design me a fitness app and build it in Expo" is a design pass followed by an implementation pass. Gate each pointer on the artefact in front of you rather than on a one-time reading of the request:

**Designing** — you are about to send a chat message to Sleek. Read [designing.md](designing.md) first; it carries the create → chat → screenshot loop, how to author a style direction, and when to seed one from a reference instead.

**Implementing.** Before writing code from a Sleek design, read [implementing.md](implementing.md) for version selection, native conversion, working features, and acceptance checks.

## User shot and review shot

Screenshots come in two framings, and each file below asks for one by name:

- A **user shot** is the default render: viewport height, phone-shaped. This is the one you show the user.
- A **review shot** adds `fullHeight: true`, one component per request. This is the one you judge your own work against.

---

## Prerequisites: API Key

If `SLEEK_API_KEY` is not set, use the device flow so the user never handles the raw key:

1. `POST https://sleek.design/api/v1/device/start` (no auth) with body `{"source": "your-tool-slug"}`. The response contains a `verificationUrl`, a human-checkable `userCode`, a secret `deviceCode`, and a poll `interval` in seconds.
2. Show the user the `verificationUrl` and the `userCode`, and tell them to confirm the code matches before approving.
3. Poll `POST https://sleek.design/api/v1/device/poll` with `{"deviceCode": "..."}` every `interval` seconds. On `pending`, keep waiting. On `approved`, store `data.key` privately as `SLEEK_API_KEY` on that first read: the key is handed over once. On `expired` or `404 NOT_FOUND`, start a new flow. See [Device: Poll](endpoints.md#device-poll) for the response contract.

Fallback: send the user to **https://sleek.design/agents/setup**, which handles sign-in, plan upgrade, and key creation in one place, and ask them to paste the key back to you. Keys can also be managed at **https://sleek.design/dashboard/api-keys**. The full key value is shown only once at creation, and a free account holds one active key at a time.

**Plans**: free accounts can try the API with their one-time trial credits (about one design run), so a new user can see their first design before any payment decision. Sustained use requires the Pro plan or higher. This file carries no figures on purpose — read the current price, billing periods and credit allowance from **https://sleek.design/agents.md**, which is generated from Sleek's live pricing, and quote them from there. When cost becomes relevant (the user asks, an upgrade is needed to continue, or you're about to send them to a payment page), state that pricing plainly, including the yearly option, so the user sees a payment step coming before they reach it.

---

## Quick Reference: All Endpoints

Every endpoint the API exposes:

| Method   | Path                                           | Scope             |
| -------- | ---------------------------------------------- | ----------------- |
| `GET`    | `/api/v1/projects`                             | `projects:read`   |
| `POST`   | `/api/v1/projects`                             | `projects:write`  |
| `GET`    | `/api/v1/projects/:id`                         | `projects:read`   |
| `DELETE` | `/api/v1/projects/:id`                         | `projects:write`  |
| `GET`    | `/api/v1/projects/:id/components`              | `components:read` |
| `GET`    | `/api/v1/projects/:id/components/:componentId` | `components:read` |
| `GET`    | `/api/v1/references`                           | any valid key     |
| `POST`   | `/api/v1/projects/:id/chat/messages`           | `chats:write`     |
| `GET`    | `/api/v1/projects/:id/chat/runs/:runId`        | `chats:read`      |
| `POST`   | `/api/v1/projects/:id/chat/runs/:runId/cancel` | `chats:write`     |
| `POST`   | `/api/v1/screenshots`                          | `screenshots`     |
| `POST`   | `/api/v1/share-cards`                          | `screenshots`     |
| `POST`   | `/api/v1/device/start`                         | public, no auth   |
| `POST`   | `/api/v1/device/poll`                          | public, no auth   |

Create a key holding only the scopes the task uses.

Every row above is specified in full — request body, response shape, field defaults, status codes — in [endpoints.md](endpoints.md). This table is enough to pick an endpoint; read the reference when you need a contract detail it doesn't carry.

---

## Error Shapes

```json
{
  "defined": true,
  "code": "FORBIDDEN",
  "status": 403,
  "message": "...",
  "data": { "url": "https://sleek.design/..." }
}
```

| HTTP | Code                    | When                                                                     |
| ---- | ----------------------- | ------------------------------------------------------------------------ |
| 401  | `UNAUTHORIZED`          | Missing/invalid/expired API key                                          |
| 403  | `FORBIDDEN`             | Valid key, wrong scope or plan                                           |
| 404  | `NOT_FOUND`             | Resource doesn't exist                                                   |
| 400  | `BAD_REQUEST`           | Validation failure                                                       |
| 409  | `CONFLICT`              | Another run is active for this project                                   |
| 429  | `TOO_MANY_REQUESTS`     | Render cap: 1000 screenshots + share cards per hour per org, counted on API-key requests only |
| 500  | `INTERNAL_SERVER_ERROR` | Server error                                                             |

`401`, `403` and `429` bodies may include `data.url`: a page where the user can fix the condition (create a key, upgrade the plan). Share it as-is.

Chat run-level errors (inside `data.error`):

| Code                              | Meaning                                                    |
| --------------------------------- | ---------------------------------------------------------- |
| `out_of_credits`                  | Organization has no credits left                           |
| `execution_failed`                | AI execution error                                         |
| `cancelled`                       | Run cancelled via the cancel endpoint                      |
| `request_message_persist_failed`  | The run failed before reaching the AI; the message was never stored |

For `out_of_credits`, relay `error.url` and wait for the user to resolve it. Follow [Safe retries](designing.md#2-send-a-chat-message) for replay versus a new attempt after either recoverable failure.

---

## Auditoria Olympus — complementos estruturais (2026-12-03)

> Camada local adicionada pela auto-auditoria (lote 4). O conteúdo original acima não foi alterado; a ficha Olympus no topo continua valendo.

### Quando NÃO usar

- Design mobile genérico sem o produto Sleek: esta skill é a API do Sleek, não um método geral de design de apps — sem conta e sem `SLEEK_API_KEY`, ela não entrega nada.
- Implementação a partir de um design que não veio do Sleek (Figma, código existente): o fluxo de conversão descrito pressupõe os projetos/telas do Sleek.
- Saber preço/plano atual sem consultar a fonte viva: os valores mudam e este arquivo deliberadamente não os carrega; ler `https://sleek.design/agents.md` na hora.

### Entradas e Saídas

- **Entradas:** `SLEEK_API_KEY` válida com os escopos mínimos da tarefa; para desenhar, um brief da tela/app (e, quando houver, uma referência de estilo); para implementar, o projeto/tela do Sleek escolhido.
- **Saídas:** projeto e telas criados/editados no Sleek, screenshots (user shot para mostrar, review shot para julgar) e, na passada de implementação, código React Native ou HTML derivado do design.

### Ferramentas e permissões

Chamadas à API REST do Sleek (`https://sleek.design/api/v1/*`) com a chave do usuário. No Olympus, a chave entra pelo fluxo seguro de conexão/armazenamento — **não** pelo fallback do texto original de colar a chave no chat; o device flow descrito no corpo é o caminho preferido. Criar/editar projetos consome créditos da conta: uso sustentado ou qualquer passo de pagamento exige decisão explícita do Felipe antes.

### Limites

- **Referências quebradas localmente:** o corpo manda ler `designing.md`, `endpoints.md` e `implementing.md`, mas esses arquivos auxiliares **não foram importados** (a ficha no topo já registrava isso) — só o SKILL.md e esta camada existem nesta pasta. Contratos de endpoint além da tabela-resumo exigem a spec viva (`https://sleek.design/api/v1/spec.json`).
- Depende de serviço externo pago (trial de ~1 design; Pro para uso contínuo) e de rede; sem `SLEEK_API_KEY` configurada, a skill está bloqueada, não degradada.
- IDs do Sleek são opacos e sem prefixo de tipo: um ID guardado sem o campo de origem é um ID perdido.

### Critérios de aceite

- [ ] Chave válida com apenas os escopos que a tarefa usa.
- [ ] Cada ID registrado junto ao campo/resposta de onde veio.
- [ ] User shot mostrado ao usuário; review shot (`fullHeight: true`) usado no julgamento próprio.
- [ ] Preço/plano, quando relevante, citado da página viva do Sleek, nunca deste arquivo.
- [ ] Erros 401/403/429 tratados pela tabela do corpo, com `data.url` repassado quando presente.

### Status e Versão

- **Status:** DOCUMENTED (importada de designed-by-ai/skills; não testada no ambiente do Felipe — auditar o texto não é usar a skill). Selo Library APROVADO da ficha refere-se à disponibilidade na biblioteca, não a teste de uso.
- **Versão:** ficha original preservada; camada de auditoria v1.0.1 (2026-12-03).
- **Changelog:** 2026-12-03 — auditoria estrutural (lote 4): adicionados Quando NÃO usar, Entradas/Saídas, Ferramentas/permissões (com a regra Olympus de não colar a chave no chat), Limites (referências auxiliares não importadas sinalizadas) e Critérios de aceite. Conteúdo original preservado sem edição.
