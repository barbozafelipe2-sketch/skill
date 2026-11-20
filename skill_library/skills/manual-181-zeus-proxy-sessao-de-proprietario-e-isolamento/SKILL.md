---
name: manual-181-zeus-proxy-sessao-de-proprietario-e-isolamento
description: "Manual interno Olympus: Zeus Proxy — Sessão de proprietário e isolamento. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/11lGCQ9OVLWYtM3j-LsbzjHF-9QjKc_5MnhnXsf-kLqU/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

﻿ZEUS PROXY — MANUAL 181: Sessão de proprietário e isolamento
CAPACIDADE/PROBLEMA: Bloqueador R0: requireUser com owner fixo sem sessão verificável; não ativar efeitos privilegiados.
ESTADO: NÃO HOMOLOGADO / STAGED. Não habilitar como operacional.
PRÉ-CONDIÇÕES: principal verificado no backend, autorização por projeto, consentimento, credenciais seguras e orçamento.
PROCEDIMENTO: identificar lacuna; inspecionar código e feature flags; construir contrato com validação; testar sessão inválida, cross-project, replay, rate limit e rollback; executar em staging; exigir evidência antes de produção.
SAÍDA: parecer, blockers, critérios de aceite, testes, custo e plano de rollout.
TESTES: positivos e negativos com usuários/projetos distintos; ausência de autorização deve falhar fechado.
SEGURANÇA: não ativar efeitos externos com owner fixo, webhook sem assinatura ou autorização apenas no cliente.
FONTE: https://github.com/barbozafelipe2-sketch/zeus-proxy/blob/main/docs/ZEUS_PROXY_FINAL_AUDIT_5OF5_2026-11-14.md




============================================================
EXPANSÃO OPERACIONAL — ETAPA 20/20 — MANUAL_181
============================================================


1. ESTADO VERIFICADO
R0 é bloqueador de segurança. docs/R0_VERIFIED_OWNER_SESSION_ROLLOUT.md relata requireUser legado com owner hardcoded sem autenticação real. Um verificador JWT HS256 estrito foi preparado mas NÃO ligado às rotas live; não há emissor/login, renovação, revogação e recuperação homologados. Não ativar C01–C14 ou declarar isolamento real.


2. CONTRATO DE IDENTIDADE
JWT assinado HS256 com segredo aleatório server-only >=32 bytes, issuer e audience exatos, role owner, project UUIDs, session UUID, iat/exp, validade máxima 1h. Rejeitar assinatura inválida, alg none, expiração, iat futuro, projetos duplicados, owner incorreto e ausência de Authorization. Token de teste nunca é login público.


3. CICLO DE SESSÃO PROPOSTO
Selecionar provedor de identidade ou login protegido; autenticar usuário; emitir sessão no servidor; estabelecer expiração/refresh; revogar por sessionId; logout; recuperação de conta; rotacionar chave; permitir migração segura do owner legado sem lockout. iOS e web exigem smoke específico.


4. AUTORIZAÇÃO
Separar autenticação (quem é) de autorização (o que pode fazer). Cada API valida ownerId e projectId no banco. O frontend, querystring, body, cookies sem assinatura e nomes de agentes não são autoridades. Worker interno e webhook precisam de identidade de serviço distinta de sessão humana.


5. C01 LEDGER
jarvis-c01-ledger.mjs está dormente. reserveAuthorizedAction exige principal, certificação, flags, aprovação e caps; transação trava por owner, verifica escopo e grava RESERVATION_ONLY. Replay retorna execute:false. Reserva não é sucesso externo. settleAuthorizedAction requer reconciliador verificado, recibo de provedor e custo; UNCERTAIN mantém reserva.


6. RISCO DE REPLAY
requestId + payloadHash + capability + operation e owner devem formar chave de idempotência. Se timeout após send/commit/charge, reconciliar recibo externo antes de repetir. Nunca liberar reserva sem prova de não cobrança. Alterar payload com mesmo requestId é conflito, não atualização silenciosa.


7. POLÍTICA DE EFEITOS
read_only pode ser permitido com sessão e escopo; external_write, send, publish, financial, install, assign, revoke e destructive exigem certificação, autorização e orçamento conforme risco. Aprovação deve ser exata para destino, valor, versão e expiração. Nenhum LLM pode autoemitir aprovação.


8. ISOLAMENTO DE DADOS
Exigir owner_id em consultas e mutations; RLS no Postgres onde aplicável, índices por owner/projeto, storage keys owner-scoped, downloads autorizados, logs minimizados. Testar horizontal privilege escalation, cross-project, acesso por URL e acesso entre pessoal/comercial.


9. CSRF E TOKENS
Cookies de sessão requerem Secure, HttpOnly, SameSite apropriado e CSRF para writes; Bearer Authorization requer proteção contra XSS e lifecycle seguro. Não colocar refresh tokens em localStorage sem análise. Webhooks usam assinatura HMAC e timestamp, nunca cookies humanos.


10. FALHAS E OBSERVABILIDADE
401 para sessão ausente/inválida; 403 para escopo/ação não permitida; 409 para replay conflitante; 429 para abuso; 503 para gate não homologado. Logs: correlationId, owner pseudonimizado, capability, decisão, reasonCode; nunca JWT, segredo, cookie ou payload pessoal.


11. ROLL OUT SEGURO
0 Criar login/issuer. 1 Homologar verifier. 2 Middleware em todas as rotas privilegiadas. 3 Worker identity. 4 Testar DB/Blobs/Drive/GitHub. 5 Staging isolado e migrações. 6 Shadow/flag owner-only. 7 Cutover controlado com recovery. 8 Auditoria e rollback. Não fazer hard fail nas rotas existentes antes de prover login real.


12. INTERFACES FUTURAS
session.issue({identityProof}); session.inspect({sessionId}); session.renew({sessionId}); session.revoke({sessionId}); authz.project.check({projectId}); authz.capability.check({action}); approval.request({intent}); approval.consume({approvalId}); budget.reconcile({attemptId}); security.audit({ownerId}). Dez interfaces propostas, não endpoints operacionais.


13. 35 TESTES ESPECIFICADOS
S01 sem Authorization rejeita. S02 alg none rejeita. S03 HS256 inválido rejeita. S04 segredo curto rejeita. S05 issuer errado rejeita. S06 audience errado rejeita. S07 role não owner rejeita. S08 token expirado rejeita. S09 iat futuro rejeita. S10 sessão >1h rejeita. S11 sessionId inválido rejeita. S12 projeto UUID inválido rejeita. S13 projetos duplicados rejeita. S14 projectId do body não autoriza. S15 cross-owner DB rejeita. S16 cross-project storage rejeita. S17 download sem owner rejeita. S18 cookie sem CSRF em write rejeita. S19 logout revoga. S20 refresh revogado rejeita. S21 worker não usa sessão humana. S22 webhook sem assinatura rejeita. S23 replay mesma ação não reexecuta. S24 replay payload distinto rejeita. S25 cap ausente bloqueia. S26 approval ausente bloqueia. S27 approval expirado bloqueia. S28 certification ausente bloqueia. S29 receipt de reserva não vira published. S30 UNCERTAIN não libera reserva. S31 reconciler não verificado rejeita. S32 logs não contêm JWT. S33 feature flag OFF bloqueia. S34 rollback preserva acesso legítimo. S35 staging E2E iOS/web com sessão, revogação e isolamento. Testes especificados, não executados.


14. RESULTADO
MANUAL_181 ampliado. R0 permanece NO-GO. Nenhum cutover, teste runtime, commit ou deploy.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
MANUAL_181 | STATUS: BLOCKED / STAGED / DOCUMENTED; não homologado. Nenhuma implementação ou teste de runtime executado nesta auditoria.
Contrato operacional complementar: Manter R0 como NO-GO até sessão autenticada verificável, principal por owner, autorização por projeto, RLS, revogação, CSRF em escrita, proteção contra replay e separação de identidades humanas e workers.
Testes de aceite propostos (não executados): Usuário A não lê B; sessão expirada, JWT inválido, approval vencida e owner fixo são rejeitados; rollback mantém acesso legítimo.
Gate de liberação: exigir código atual e SHA, identidade e permissões verificadas, esquemas de entrada/saída, recibos e trilhas sem segredos, testes negativos e de concorrência, aprovação do proprietário, rollback e auditoria independente. Separar planejado, documentado, implementado, testado, commitado, publicado e homologado. Nenhuma descrição de skill concede autorização nem prova integração ativa.
