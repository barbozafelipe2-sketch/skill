# SKILL-CC-182 — Zeus Proxy — Automação externa e WhatsApp

- **ID:** SKILL-CC-182
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_182 — Zeus Proxy — Automação externa e WhatsApp (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Especificar automações externas (C07) e WhatsApp (C08) do Zeus Proxy de forma fail-closed — rascunho sem efeito, ativação condicionada a aprovações e certificações, agendamento com identidade de scheduler confiável, dispatch transacional para missões C05, consentimento/opt-in e webhook assinado — sem tratar registry ou rascunho como serviço conectado ou envio real.

## Quando usar (gatilho)
- Ao criar, ativar, pausar ou inspecionar uma regra de automação do Zeus Proxy.
- Ao avaliar agendamento (intervalo, daily/weekly, timezone, DST) e admissão de uma execução.
- Ao projetar a integração WhatsApp: webhook, opt-in, STOP, templates, recibos de entrega.
- Ao classificar falhas de automação (TRANSIENT, UNCERTAIN, BLOCKED, PERMANENT) e decidir reconciliação vs. retry.

## Quando NÃO usar
- Para afirmar agendamento live, webhook verificado ou mensagem de WhatsApp enviada: o estado é STAGED / NÃO HOMOLOGADO — registry e rascunho não são serviço conectado nem envio real.
- Para ativar efeitos externos sem recibo C01 persistido específico da regra, sem consentimento/opt-in válido ou com webhook sem assinatura: a admissão é fail-closed nesses casos.

## Entradas
- Principal verificado no backend, autorização por projeto, consentimento registrado, credenciais seguras e orçamento.
- Para ativação: recibo C01 persistido específico da regra e flags C07/C01/C04/C05/C06 prontas.
- Para WhatsApp: consentId com canal, finalidade, destino, expiração e revogação; assinatura de webhook do provedor.
- Scheduler com `identitySource=trusted_scheduler`, `verified=true` e audience `jarvis-c07`.

## Procedimento
1. Registrar o estado verificado: C07/C08 fazem parte do staging C01–C10, sem endpoints/dispatcher externos live comprovados; NO-GO até R0 auth, testes, SQL staging e certificação. O engine inspecionado (`jarvis-c07-engine.mjs`) só agenda missão C05 na transação injetada — não chama modelo, webhook, fornecedor ou publicador. C08 é homologado separadamente, sem afirmar envio funcional.
2. Exigir identidade e escopo: `principalOwner` requer sessão verificada; `schedulerPrincipal` requer identidade de scheduler confiável; o projeto deve pertencer ao owner. Nunca usar ID de owner vindo de evento externo como autenticação.
3. Criar apenas rascunho com `draftAutomation`: validar requestId, capability, effect, payload, schedule e maxRuns, salvando DRAFT com `canRun:false` — rascunho não agenda execução, não concede gasto e não ativa efeitos.
4. Validar payload e segredos: `canonicalJson` limita 32KiB, profundidade 12, 3000 nós e arrays/objetos até 100 elementos; rejeitar chaves authorization, cookie, apiKey, password, token, refresh/access token, privateKey, credentials e prototype pollution. Nunca incluir conteúdo bruto privado em notificações ou logs.
5. Validar agenda e fuso: intervalos de 60–43200 minutos; daily/weekly com timezone IANA, horário HH:MM e weekdays 0–6; `nextScheduledAt` percorre wall-clock — horário inexistente por DST é ignorado e horário repetido usa o primeiro futuro elegível; `Unique(ruleId, scheduledAt)` evita disparo duplicado. Não prometer cadência de 5 minutos neste contrato.
6. Ativar com `activateAutomation` somente com versão esperada, flags C07/C01/C04/C05/C06 prontas e recibo C01 persistido específico da regra.
7. Admitir cada execução com `automationAdmission`: regra ACTIVE/enabled, owner/projeto, `run_count < max_runs`, hash imutável do payload, certificação da capability, orçamento verificado, flags e aprovação exata para efeito não-read; publish/spend/destructive exigem `highRiskApproved`; reserva conservadora >= `ceil(estimate*1.2)` quando há custo.
8. Despachar transacionalmente com `enqueueDueAutomation`: scheduler autenticado, lock da regra vencida, loadAuthorization, insertUniqueRun, enqueueC05InTransaction, linkRun, advanceRule e appendEvent no mesmo commit — falha em qualquer etapa não avança o cursor nem cria execução parcial. Retorno `enqueued:true` só prova missão enfileirada.
9. Exigir prova de conclusão: `proofOfCompletion` requer runId, missionId, receipt com source `persisted_c05_receipt` e `verified=true` e `mission.status=COMPLETED`. Enqueue não prova execução; COMPLETED não prova publicação/entrega de WhatsApp sem recibo do provedor externo.
10. Classificar falhas: TRANSIENT (timeout, rate_limit, network_temporary, provider_5xx); UNCERTAIN (charge/commit/publish/delivery com resultado desconhecido); BLOCKED (auth, consent, budget, certification, scope, quota); demais PERMANENT. UNCERTAIN exige reconciliação — nunca retry cego que duplique envio ou cobrança.
11. Para WhatsApp (C08, proposto): verificar assinatura de webhook e timestamp; opt-in explícito por destinatário e finalidade; STOP imediato; templates aprovados quando necessários; rate limits; retries idempotentes por messageId; proteção de número e conteúdo; política de retenção; recibos accepted/sent/delivered/read distintos. Token de API não comprova envio.
12. Gerir consentimento: registrar consentId, channel, finalidade, destino, expiração e revogação; separar transacional de marketing; verificar requisitos do provedor e da legislação antes de ativar; pausar a regra imediatamente se o consentimento for revogado ou a credencial comprometida.
13. Na UX, exibir DRAFT/ACTIVE/PAUSED/DISABLED, timezone, nextAt, lastRun, maxRuns, orçamento, effect, consentimento, aprovação e prova da última execução; Pause idempotente e versionado; nunca mostrar "mensagem enviada" antes do recibo do provedor.

## Saídas
- Regra de automação em DRAFT ou ACTIVE com agenda, orçamento, consentimento e aprovações registrados — ou bloqueio documentado.
- Parecer com blockers, critérios de aceite, testes, custo e plano de rollout; status de execução apenas com recibo verificável.

## Ferramentas/permissões
- Código inspecionado: `jarvis-c07-policy.mjs`, `jarvis-c07-engine.mjs` (contratos fail-closed, scheduler e transações por ports) e `docs/OLYMPUS_AUTOMATION_INTEGRATIONS.md` / `docs/C01_C10_SAFE_STAGE_3OF5.md`.
- As 10 interfaces `automation.*`/`whatsapp.*` são propostas, não endpoints ativos.

## Limites e riscos
- Estado NÃO HOMOLOGADO / STAGED: integrações planejadas; registry não significa serviço conectado, webhook verificado ou envio real. Não habilitar como operacional.
- Não ativar efeitos externos com owner fixo, webhook sem assinatura ou autorização apenas no cliente.
- O manual é especificação: nenhum agendamento live, mensagem enviada, teste de runtime, commit ou deploy.
- Gate de liberação exige: código atual e SHA, identidade e permissões verificadas, schemas, recibos e trilhas sem segredos, testes negativos e de concorrência, aprovação do proprietário, rollback e auditoria independente.

## Critérios de aceite
- Testes especificados A01–A35 (não executados no manual), incluindo: sem sessão, scheduler não confiável e projeto cruzado rejeitados; intervalo <60 ou >43200, timezone inválido, HH:MM inválido e weekday duplicado rejeitados; DST gap não inventa execução e DST fold não duplica; payload com token, >32KiB ou prototype pollution rejeitado; maxRuns inválido rejeitado; draft não executa; ativação sem C01 ou sem C05 bloqueia; approval divergente e versão obsoleta bloqueiam; regra PAUSED não executa; limite de run_count, hash alterado, certificado expirado, budget insuficiente e high-risk sem aprovação bloqueiam; unique scheduledAt evita duplicidade; falha no C05 faz rollback do cursor; enqueue não marca COMPLETED e completion sem receipt é rejeitada; delivery incerta não reenvia cegamente; webhook sem assinatura rejeitado; STOP revoga consentimento; destinatário sem opt-in bloqueado; logs não expõem número/token; E2E de staging com scheduler, C05, recibo, opt-out e rollback.
- Testes de aceite da auditoria: destinatário sem opt-in não recebe mensagem; STOP impede novos envios; timeout incerto não dispara reenvio cego; cron com DST não duplica execução.
- Roadmap: Gate 0 R0 auth → Gate 1 testes de policy/DST → Gate 2 SQL C07 staging com rollback → Gate 3 C01/C04/C05/C06 certificados → Gate 4 scheduler com service identity e idempotência → Gate 5 consentimento e webhook C08 → Gate 6 testes isolados de provedor → Gate 7 rollout opt-in, monitoramento e kill switch.

## Evidências e testes
- Status DOCUMENTED: os testes A01–A35 estão especificados no manual e não foram executados; nenhum teste foi reexecutado nesta auditoria (2026-11-29).
