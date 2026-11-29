# SKILL-CC-181 — Zeus Proxy — Sessão de proprietário e isolamento

- **ID:** SKILL-CC-181
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_181 — Zeus Proxy — Sessão de proprietário e isolamento (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Tratar o bloqueador R0 do Zeus Proxy — `requireUser` legado com owner fixo (hardcoded) sem sessão verificável — especificando o contrato de identidade/sessão, autorização por projeto, isolamento de dados, política de efeitos e rollout seguro necessários antes de ativar qualquer efeito privilegiado (C01–C14).

## Quando usar (gatilho)
- Ao avaliar se alguma capacidade privilegiada do Zeus Proxy pode ser ativada.
- Ao projetar/implementar login, emissor de sessão, verificação JWT, refresh, revogação ou recuperação de conta.
- Ao revisar autorização owner/projeto, RLS, CSRF, replay/idempotência ou identidade de worker/webhook.
- Ao planejar o cutover do owner legado sem lockout.

## Quando NÃO usar
- Para ativar qualquer capacidade privilegiada C01–C14 enquanto o R0 estiver aberto: o verificador JWT preparado não está ligado às rotas live e o estado é NO-GO / NÃO HOMOLOGADO.
- Para tratar reserva do ledger C01 como sucesso externo ou liberar reserva após timeout sem reconciliação: reserva é `RESERVATION_ONLY`, e UNCERTAIN mantém a reserva.

## Entradas
- Código e flags atuais inspecionados, incluindo `docs/R0_VERIFIED_OWNER_SESSION_ROLLOUT.md` e o ledger dormente `jarvis-c01-ledger.mjs`.
- Segredo de assinatura server-only aleatório >= 32 bytes, issuer e audience definidos.
- Provedor de identidade ou login protegido a selecionar; ambiente de staging isolado.
- Aprovação do proprietário para rollout/cutover.

## Procedimento
1. Registrar o estado verificado: R0 é bloqueador de segurança — o verificador JWT HS256 estrito foi preparado mas NÃO está ligado às rotas live; não há emissor/login, renovação, revogação e recuperação homologados. Não ativar C01–C14 nem declarar isolamento real; manter NO-GO.
2. Aplicar o contrato de identidade: JWT HS256 com segredo server-only >= 32 bytes, issuer e audience exatos, role owner, project UUIDs, session UUID, iat/exp e validade máxima de 1h. Rejeitar assinatura inválida, alg none, expiração, iat futuro, projetos duplicados, owner incorreto e ausência de Authorization. Token de teste nunca é login público.
3. Projetar o ciclo de sessão proposto: selecionar provedor de identidade ou login protegido; autenticar; emitir sessão no servidor; expiração/refresh; revogação por sessionId; logout; recuperação de conta; rotação de chave; migração segura do owner legado sem lockout; smoke específico em iOS e web.
4. Separar autenticação (quem é) de autorização (o que pode fazer): cada API valida ownerId e projectId no banco; frontend, querystring, body, cookies sem assinatura e nomes de agentes não são autoridades. Worker interno e webhook usam identidade de serviço distinta da sessão humana.
5. Tratar o C01 ledger como dormente: `reserveAuthorizedAction` exige principal, certificação, flags, aprovação e caps, trava por owner em transação, verifica escopo e grava `RESERVATION_ONLY` — reserva não é sucesso externo e replay retorna `execute:false`. `settleAuthorizedAction` requer reconciliador verificado, recibo de provedor e custo; UNCERTAIN mantém a reserva.
6. Prevenir replay: chave de idempotência = requestId + payloadHash + capability + operation + owner. Após timeout em send/commit/charge, reconciliar o recibo externo antes de repetir; nunca liberar reserva sem prova de não cobrança; mesmo requestId com payload alterado é conflito, não atualização silenciosa.
7. Aplicar a política de efeitos: read_only pode ser permitido com sessão e escopo; external_write, send, publish, financial, install, assign, revoke e destructive exigem certificação, autorização exata (destino, valor, versão, expiração) e orçamento conforme o risco. Nenhum LLM pode autoemitir aprovação.
8. Garantir isolamento de dados: `owner_id` em consultas e mutations, RLS no Postgres onde aplicável, índices por owner/projeto, storage keys owner-scoped, downloads autorizados e logs minimizados; testar escalada horizontal de privilégio, cross-project, acesso por URL e acesso entre pessoal/comercial.
9. Proteger sessão e tokens: cookies com Secure, HttpOnly, SameSite apropriado e CSRF para writes; Bearer exige proteção contra XSS e lifecycle seguro; não colocar refresh tokens em localStorage sem análise; webhooks usam assinatura HMAC e timestamp, nunca cookies humanos.
10. Padronizar falhas e observabilidade: 401 sessão ausente/inválida; 403 escopo/ação não permitida; 409 replay conflitante; 429 abuso; 503 gate não homologado. Logs com correlationId, owner pseudonimizado, capability, decisão e reasonCode — nunca JWT, segredo, cookie ou payload pessoal.
11. Executar o rollout seguro na ordem: 0 criar login/issuer → 1 homologar verifier → 2 middleware em todas as rotas privilegiadas → 3 worker identity → 4 testar DB/Blobs/Drive/GitHub → 5 staging isolado e migrações → 6 shadow/flag owner-only → 7 cutover controlado com recovery → 8 auditoria e rollback. Não fazer hard fail nas rotas existentes antes de prover login real.

## Saídas
- Parecer sobre o R0 com blockers, critérios de aceite, testes, custo e plano de rollout.
- Contrato de sessão/autorização documentado e status por etapa (planejado, documentado, implementado, testado, commitado, publicado, homologado — sem confundir os estados).

## Ferramentas/permissões
- Documentos e código citados: `docs/R0_VERIFIED_OWNER_SESSION_ROLLOUT.md`, `docs/ZEUS_PROXY_FINAL_AUDIT_5OF5_2026-11-14.md`, `jarvis-c01-ledger.mjs`; Postgres com RLS, storage owner-scoped.
- As 10 interfaces `session.*`/`authz.*`/`approval.*`/`budget.reconcile`/`security.audit` são propostas, não endpoints operacionais.

## Limites e riscos
- Estado NÃO HOMOLOGADO / STAGED: não habilitar como operacional e não ativar efeitos externos com owner fixo, webhook sem assinatura ou autorização apenas no cliente.
- O manual é especificação e parecer; nenhum cutover, teste de runtime, commit ou deploy foi executado nele.
- R0 permanece NO-GO até: sessão autenticada verificável, principal por owner, autorização por projeto, RLS, revogação, CSRF em escrita, proteção contra replay e separação de identidades humanas e de workers.
- Nenhuma descrição de skill concede autorização nem prova integração ativa.

## Critérios de aceite
- Testes especificados S01–S35 (não executados no manual), incluindo: sem Authorization, alg none, HS256 inválido, segredo curto, issuer/audience errados, role não-owner, token expirado, iat futuro, sessão >1h, sessionId inválido, projeto UUID inválido ou duplicado — todos rejeitados; projectId do body não autoriza; cross-owner no DB, cross-project no storage e download sem owner rejeitados; cookie sem CSRF em write rejeitado; logout revoga e refresh revogado rejeita; worker não usa sessão humana; webhook sem assinatura rejeitado; replay da mesma ação não reexecuta e replay com payload distinto rejeita; cap, approval (ausente/expirado) e certification ausentes bloqueiam; recibo de reserva não vira published; UNCERTAIN não libera reserva; reconciliador não verificado rejeitado; logs sem JWT; flag OFF bloqueia; rollback preserva acesso legítimo; E2E de staging iOS/web com sessão, revogação e isolamento.
- Testes de aceite da auditoria: usuário A não lê B; sessão expirada, JWT inválido, approval vencida e owner fixo são rejeitados; rollback mantém acesso legítimo.
- Gate de liberação: código atual e SHA, identidade e permissões verificadas, schemas de entrada/saída, recibos e trilhas sem segredos, testes negativos e de concorrência, aprovação do proprietário, rollback e auditoria independente.

## Evidências e testes
- Status DOCUMENTED: os testes S01–S35 estão especificados no manual e não foram executados; nenhum teste foi reexecutado nesta auditoria (2026-11-29).
