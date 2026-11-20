---
name: manual-182-zeus-proxy-automacao-externa-e-whatsapp
description: "Manual interno Olympus: Zeus Proxy — Automação externa e WhatsApp. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/17hgiaGlpUlrz8G_A4Odfr2ydvcRZXIoN_beSOj9QvrI/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

﻿ZEUS PROXY — MANUAL 182: Automação externa e WhatsApp
CAPACIDADE/PROBLEMA: Integrações planejadas; registry não significa serviço conectado, webhook verificado ou envio real.
ESTADO: NÃO HOMOLOGADO / STAGED. Não habilitar como operacional.
PRÉ-CONDIÇÕES: principal verificado no backend, autorização por projeto, consentimento, credenciais seguras e orçamento.
PROCEDIMENTO: identificar lacuna; inspecionar código e feature flags; construir contrato com validação; testar sessão inválida, cross-project, replay, rate limit e rollback; executar em staging; exigir evidência antes de produção.
SAÍDA: parecer, blockers, critérios de aceite, testes, custo e plano de rollout.
TESTES: positivos e negativos com usuários/projetos distintos; ausência de autorização deve falhar fechado.
SEGURANÇA: não ativar efeitos externos com owner fixo, webhook sem assinatura ou autorização apenas no cliente.
FONTE: https://github.com/barbozafelipe2-sketch/zeus-proxy/blob/main/docs/OLYMPUS_AUTOMATION_INTEGRATIONS.md




============================================================
EXPANSÃO OPERACIONAL — ETAPA 20/20 — MANUAL_182
============================================================


1. ESTADO VERIFICADO
C07 automações e C08 WhatsApp fazem parte do staging C01–C10, sem endpoints/dispatcher externos live comprovados. docs/C01_C10_SAFE_STAGE_3OF5.md determina NO-GO até R0 auth, testes, SQL staging e certificação. O presente manual é especificação, não criação de automação ativa.


2. CÓDIGO INSPECIONADO
jarvis-c07-policy.mjs e jarvis-c07-engine.mjs: contratos fail-closed, scheduler e transações por ports. O engine só agenda missão C05 na transação injetada; não chama modelo, webhook, fornecedor ou publicador. C08 WhatsApp deve ser homologado separadamente, sem afirmar envio funcional.


3. IDENTIDADE E ESCOPO
principalOwner requer sessão verificada. schedulerPrincipal requer identitySource trusted_scheduler, verified=true e audience jarvis-c07. Projeto deve pertencer ao owner. Nunca usar ID de owner recebido de evento externo como autenticação.


4. DRAFT VERSUS ACTIVE
draftAutomation valida requestId, capability, effect, payload, schedule, maxRuns e salva DRAFT com canRun:false. Criar rascunho não agenda execução, não concede gasto e não ativa efeitos. activateAutomation exige versão esperada, flags C07/C01/C04/C05/C06 prontas e recibo C01 persistido específico da regra.


5. AGENDA E FUSO
Intervalos permitidos 60–43200 minutos; daily/weekly com timezone IANA, horário HH:MM e weekdays 0–6. nextScheduledAt percorre wall-clock; DST inexistente é ignorado e horário repetido usa primeiro futuro elegível. Unique(ruleId,scheduledAt) evita disparo duplicado. Não prometer cadência de 5 minutos nesse contrato.


6. ADMISSÃO DE EXECUÇÃO
automationAdmission verifica ACTIVE/enabled, owner/projeto, run_count<max_runs, hash imutável do payload, certificação de capability, orçamento verificado, flags e aprovação exata para efeito não-read. Publish/spend/destructive exigem highRiskApproved. Reserva conservadora exige >=ceil(estimate*1.2) quando há custo.


7. PAYLOAD E SEGREDOS
canonicalJson limita 32KiB, profundidade 12, 3000 nós, arrays e objetos até 100 elementos; rejeita chaves authorization, cookie, apiKey, password, token, refresh/access token, privateKey, credentials e prototype pollution. Nunca incluir conteúdo bruto privado em notificações ou logs.


8. DISPATCH TRANSACIONAL
enqueueDueAutomation usa scheduler autenticado, lock de regra vencida, loadAuthorization, insertUniqueRun, enqueueC05InTransaction, linkRun, advanceRule e appendEvent no mesmo commit. Falha em qualquer etapa não pode avançar cursor nem criar execução parcial. Retorno enqueued:true só prova missão enfileirada.


9. COMPLETION
proofOfCompletion exige runId, missionId, receipt source persisted_c05_receipt verified=true e mission.status COMPLETED. Enqueue não prova execução; status COMPLETED não prova publicação/entrega de WhatsApp sem recibo do provedor externo.


10. FALHAS
TRANSIENT para timeout, rate_limit, network_temporary, provider_5xx; UNCERTAIN para charge/commit/publish/delivery result unknown; BLOCKED para auth, consent, budget, certification, scope, quota; demais PERMANENT. UNCERTAIN exige reconciliação, nunca retry cego que duplica envio ou cobrança.


11. WHATSAPP PROPOSTO
Para C08: verificação de assinatura de webhook e timestamp, opt-in explícito por destinatário e finalidade, STOP imediato, templates aprovados quando necessários, rate limits, retries idempotentes por messageId, proteção de número e conteúdo, política de retenção, recibos de accepted/sent/delivered/read distintos. Não presumir que token de API comprova envio.


12. CONSENTIMENTO E CONTROLES
Registrar consentId, channel, finalidade, destino, expiração e revogação. Separar consentimento de mensagens transacionais e marketing; verificar requisitos do provedor e legislação aplicável antes de ativar. Pausar regra imediatamente quando consentimento revogado ou credencial comprometida.


13. UX
Exibir DRAFT/ACTIVE/PAUSED/DISABLED, timezone, nextAt, lastRun, maxRuns, orçamento, effect, consentimento, aprovação e prova da última execução. Botão Pause deve ser idempotente e versionado. Não mostrar 'mensagem enviada' antes de recibo de provedor.


14. INTERFACES FUTURAS
automation.draft({schedule}); automation.activate({approvalId}); automation.pause({ruleId}); automation.inspect({ruleId}); automation.run.inspect({runId}); automation.reconcile({runId}); automation.consent.revoke({consentId}); whatsapp.webhook.verify({event}); whatsapp.delivery.inspect({messageId}); automation.audit({ruleId}). Dez interfaces propostas, não endpoints ativos.


15. 35 TESTES ESPECIFICADOS
A01 sem sessão rejeita. A02 scheduler não confiável rejeita. A03 projeto cruzado rejeita. A04 interval <60 rejeita. A05 interval >43200 rejeita. A06 timezone inválido rejeita. A07 daily HH:MM inválido rejeita. A08 weekday duplicado rejeita. A09 DST gap não inventa execução. A10 DST fold não duplica. A11 payload com token rejeita. A12 payload >32KiB rejeita. A13 prototype pollution rejeita. A14 maxRuns inválido rejeita. A15 draft não executa. A16 activation sem C01 bloqueia. A17 activation sem C05 bloqueia. A18 approval divergente bloqueia. A19 versão obsoleta bloqueia. A20 rule PAUSED não executa. A21 run_count limite bloqueia. A22 hash alterado bloqueia. A23 certificate expirado bloqueia. A24 budget insuficiente bloqueia. A25 high-risk sem aprovação bloqueia. A26 unique scheduledAt evita duplicidade. A27 falha C05 faz rollback do cursor. A28 enqueue não marca COMPLETED. A29 completion sem receipt rejeita. A30 uncertain delivery não reenvia cegamente. A31 webhook sem assinatura rejeita. A32 STOP revoga consentimento. A33 destinatário sem opt-in bloqueia. A34 logs não expõem número/token. A35 staging E2E com scheduler, C05, recibo, opt-out e rollback. Especificados, não executados.


16. ROADMAP
Gate 0 R0 auth. Gate 1 testes policy/DST. Gate 2 SQL C07 staging com rollback. Gate 3 C01/C04/C05/C06 certificados. Gate 4 scheduler com service identity e idempotência. Gate 5 consentimento e webhook C08. Gate 6 testes isolados de provedor. Gate 7 rollout opt-in, monitoramento e kill switch.


17. RESULTADO
MANUAL_182 ampliado. Automações externas e WhatsApp continuam staged; nenhum agendamento live, mensagem enviada, teste runtime, commit ou deploy.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
MANUAL_182 | STATUS: BLOCKED / STAGED / DOCUMENTED; não homologado. Nenhuma implementação ou teste de runtime executado nesta auditoria.
Contrato operacional complementar: Tratar registro de capability como não conectado; exigir scheduler durável com identidade de serviço, opt-in comprovado, assinatura de webhook, STOP/opt-out, idempotência, deduplicação de envio, rate limit, orçamento, política de janela e proteção de PII.
Testes de aceite propostos (não executados): Destinatário sem opt-in não recebe mensagem; STOP impede novos envios; timeout incerto não dispara reenvio cego; cron com DST não duplica execução.
Gate de liberação: exigir código atual e SHA, identidade e permissões verificadas, esquemas de entrada/saída, recibos e trilhas sem segredos, testes negativos e de concorrência, aprovação do proprietário, rollback e auditoria independente. Separar planejado, documentado, implementado, testado, commitado, publicado e homologado. Nenhuma descrição de skill concede autorização nem prova integração ativa.
