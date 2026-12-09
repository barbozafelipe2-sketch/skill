# SKILL-CC-178 — Zeus Proxy — System Doctor e release gates

- **ID:** SKILL-CC-178
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_178 — Zeus Proxy — System Doctor e release gates (Athena)`
- **Versão:** 1.1.0 (2026-12-08 — revisão Athena; histórico anterior preservado nos commits)
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Diagnosticar a saúde do Zeus Proxy com o System Doctor (diagnóstico observacional, sem autorreparo) e homologar releases por gates de evidência, distinguindo rigorosamente configured, observed, tested, committed, published e certified, sem tratar sinal heurístico como aprovação de produção.

## Quando usar (gatilho)
- Ao verificar saúde de banco, storage, provedores, fila, custos e deployment antes de uma operação ou release.
- Ao rodar a CLI `scripts/doctor.mjs` contra um ambiente e interpretar seus exit codes.
- Ao decidir se um deploy pode avançar pelos release gates R0–R9.
- Ao triar falhas (DB unknown, storage failed, provider failed, queue expired, costs partial, deployment unverified).

## Quando NÃO usar
- Para executar reparo, restart ou deploy a partir do Doctor: ele é diagnóstico observacional, sem autorreparo; reparo futuro exige plano separado e aprovação explícita.
- Para tratar exit 0 da CLI, `goLive.ready` ou check `observed` como produção homologada: deployment permanece sempre unverified no Doctor, e a homologação se dá pelos release gates R0–R9 com evidência.

## Entradas
- Owner autenticado e escopo de projeto; acesso ao endpoint `/api/health` autenticado.
- Fontes da main: `netlify/functions/_shared/system-doctor.mjs`, `netlify/functions/health.mjs`, `scripts/doctor.mjs` e `docs/SYSTEM_DOCTOR_AND_DEVELOPMENT_TOOLS.md`.
- Para a CLI: `ZEUS_PROXY_SMOKE_BASE_URL` ou `OLYHUB_SMOKE_BASE_URL` com URL http(s) sem credenciais/query/hash.
- Para homologação de deploy: site Netlify exato, domínio, commit SHA publicado, migrations, rotas e smoke.

## Procedimento
1. Chamar `systemDoctor(health, now)`, que retorna `{version:1, checkedAt, status, providerRequests:0, checks}` — ele não chama provedores, não reinicia workers e não altera políticas. Status global: `blocked` se algum check está failed/unavailable; caso contrário `attention`. Não existe estado global certified/ready neste contrato.
2. Avaliar os seis checks (database, storage, providers, queue, costs, deployment), cada um com id, label, status e detail: database observed quando `goLive.database===true` (não prova todos os writes); storage observed pela manutenção sem falhas (não prova upload/download); queue detecta leases expirados; costs examina cobertura; deployment permanece sempre unverified no Doctor.
3. Interpretar provider readiness com evidência das últimas 24 horas (até 80 linhas), distinguindo `not_configured`, `configured_unverified`, `observed_healthy`, `recent_failure` e `degraded`, com evidência separada por transporte (gateway, OpenAI direto, Gemini direto). Sucesso recente não homologa todos os modelos; circuit breaker pode ser local à instância Netlify.
4. Considerar os limites das amostras: fila consulta execuções não terminais das últimas 24h (limite 101, amostra de 100 com truncated) — não prova ausência de jobs presos mais antigos nem cobre Code Agent em tabela separada. Custos somam `estimatedUsd` de traces do mês; `monthlyTarget` (fallback 60 USD) é `advisory_only`, coverage `partial_text_only`, `mediaIncluded=false` — nunca usar como bloqueio real de faturamento nem como invoice.
5. Registrar a ressalva de leitura: o endpoint `/api/health` exige `requireUser`, obtém DB e consulta `storageMaintenance` por `opportunisticDrainBlobGc` (limite 5, timeout 3s), podendo acionar GC oportunista de blobs — a pureza read-only vale para a função `systemDoctor`, não necessariamente para o endpoint.
6. Rodar a CLI quando aplicável: `GET /api/health` sem redirects, timeout 30s, Content-Type JSON; `--json` imprime o objeto. Exit 0 = relatório obtido com pendências (NÃO é produção homologada); exit 1 = blocked; exit 2 = indisponível/mal configurado.
7. Na UX (Settings → Doctor), apresentar checks com timestamp e status claros (observado, não verificado, desconhecido, parcial, falha), sem badge verde global enquanto deployment estiver unverified, sem botões de restart/deploy sem autorização, e exibindo amostra limitada, dados antigos e custos não cobertos.
8. Aplicar os release gates com evidência e data por gate: R0 identidade server-side, isolamento owner/projeto e CSRF; R1 migrations e DB com teste read/write seguro; R2 storage upload/download e GC; R3 providers com chamada real autorizada e recibo; R4 artifacts por formato; R5 background queue/lease/recovery; R6 GitHub read/commit só se explicitamente autorizado; R7 smoke de site/commit/deploy; R8 observabilidade e custos; R9 rollback.
9. Em falha, triar sem reiniciar tudo: registrar hipótese, evidência e próximo teste por classe (DB: erro sanitizado/conexão/migrations; storage: GC e blob read/write; providers: autenticação, 429, quota, modelo, gateway, circuito; queue: lease, token, idempotência, efeito remoto; costs: usage/preço/web fees ausentes; deployment: identificar site e smoke).
10. Nunca executar reparos a partir do Doctor: um futuro `repair.plan` deve separar diagnose, plan, approve, execute e verify, com aprovação explícita, idempotência e rollback — sem "self-healing" silencioso.

## Saídas
- Relatório do Doctor com os seis checks, status global (blocked/attention), timestamp e `providerRequests:0`.
- Status documentado por gate de release, evidências, bloqueadores, custo, rollback e plano de homologação.

## Ferramentas/permissões
- `netlify/functions/_shared/system-doctor.mjs`, `netlify/functions/health.mjs`, `scripts/doctor.mjs`, `docs/SYSTEM_DOCTOR_AND_DEVELOPMENT_TOOLS.md`; endpoint autenticado `/api/health` com dados owner-scoped e `safeDbError` mascarando segredos.
- Testes citados no repo (não executados nesta documentação): `scripts/system-doctor-tests.mjs` e browser diagnostics com APIs mockadas e writes proibidos; `npm run build` e Playwright Chromium como pré-requisitos de browser tests.

## Limites e riscos
- System Doctor é diagnóstico observacional; release gates são critérios de homologação — nenhum dos dois é autorreparo, restart ou deploy.
- `goLive.ready` é sinal heurístico de provedores configurados, não aprovação de produção; exit 0 da CLI não homologa produção; mensagens de modelo não são recibos de teste.
- Privacidade: não registrar prompts, tokens, cookies ou arquivos nos checks; evitar devolver erros internos detalhados ao navegador.
- As 10 interfaces `doctor.*` são propostas, não endpoints existentes; as melhorias listadas (endpoint estritamente read-only, check de Code Agent separado, histórico, SLOs etc.) não foram implementadas.
- Estado conforme auditoria do repositório; não presumir operação real. Nunca habilitar flags, automações ou gastos sem validação e autorização.

## Critérios de aceite
- Testes especificados D01–D35 (não executados no manual), incluindo: sem health retorna unknown; DB true é observed mas não certifica writes; provider `configured_unverified` não vira observed; queue expired > 0 é failed e queue não reinicia worker; costs partial quando faltam preços; deployment sempre unverified; `doctor.providerRequests=0`; blocked quando há check failed e attention sem failed; health exige auth; `safeDbError` mascara segredo; circuito local não prova estado global; monthly target advisory_only e mediaIncluded=false; CLI rejeita URL com senha, redirects e HTML de login, com timeout de 30s e exits 0/1/2 corretos; refresh não dispara chamadas de IA pagas; smoke em staging verifica identidade, DB, storage, queue, providers e commit publicado.
- Teste de aceite da auditoria: Doctor detecta falha sem alterar estado; build falho bloqueia release.
- Roadmap: preservar health e confirmar auth → separar diagnóstico puro de GC → ampliar checks e testes determinísticos → evidências por deploy/commit → smoke real protegido e rollback → dashboard histórico/alertas → repair plans com aprovação → homologação independente e rollout.

## Evidências e testes
- Status DOCUMENTED: os testes D01–D35 estão especificados no manual e não foram executados; nenhum teste foi reexecutado nesta auditoria (2026-11-29).
## Revisão Athena — 2026-12-08
Status da revisão: DOCUMENTED. Procedimento ampliado; nenhum teste de runtime ou homologação independente executado nesta revisão. Preservar o conteúdo anterior e aplicar este adendo como refinamento de critérios, sem ampliar permissões.

### Auditoria de ponta a ponta e regressão de release v1.1
- Antes de usar contratos antigos, fixar SHA atual do Zeus Proxy e confirmar caminhos/rotas no código; discrepância vira achado e não suposição. Criar matriz requisito → implementação → teste → recibo → ambiente → estado.
- Cobrir jornada autenticada de chat texto, Live Talk, Code Agent, ferramentas e agentes, projetos/memória, inbox, rotinas/Pegasus, artefatos e persistência com app fechado. Validar mobile iOS/Safari e desktop, erro/retry/cancelamento, carregamento, permissões e feedback real. Só afirmar integração se o fluxo chega ao adaptador real e retorna recibo válido; mock é teste de contrato, não produção.
- Para cada gate R0–R9, registrar PASS/FAIL/NOT_RUN/N/A (justificar N/A), SHA, deploy ID, data, ambiente, evidência redigida, risco e ação. Qualquer gate obrigatório FAIL ou NOT_RUN impede certificação; build verde isolado não equivale a smoke real.
- Exercitar perda de worker, lease expirado, retry após persistência, duplicação de webhook, quota/429, timeout, sessão expirada e restauração de backup em sandbox/staging autorizados. Medir custo, latência p50/p95, idade da fila e recuperação com amostra e janela explícitas. Não simular falha destrutiva em produção.
- Protocolo de correção separado: reproduzir → hipótese → patch mínimo → regressão → verificação independente → release autorizado/rollback. Sem progresso após duas tentativas equivalentes, mudar hipótese ou registrar bloqueio; não reiniciar em loop. Os cenários adicionais são NOT_RUN nesta revisão documental.
