---
name: manual-180-zeus-proxy-mural-e-missoes-duraveis
description: "Manual interno Olympus: Zeus Proxy — Mural e missões duráveis. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1XzWzwAiHMltafIcpxV_owWrgYyLl7ISyd3b4cu6L7yk/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

﻿ZEUS PROXY — MANUAL 180: Mural e missões duráveis
CAPACIDADE: Missões, histórico, recuperação, cancelamento e escopo: novos contratos staged.
ESTADO: conforme auditoria do repositório; não presumir operação real.
PRÉ-CONDIÇÕES: owner autenticado, escopo de projeto, limites, fontes e aprovação.
PROCEDIMENTO: conferir implementação e feature flags; identificar dependências; revisar política; testar fluxo isolado; registrar evidência; somente então considerar ativação.
SAÍDA: status documentado, evidências, bloqueadores, custo, rollback e plano de homologação.
TESTES: positivo controlado; negativo com credencial/permissão ausente; regressão e reversão.
SEGURANÇA: nunca habilitar flags, automações ou gastos sem validação e autorização.
FONTE: https://github.com/barbozafelipe2-sketch/zeus-proxy/blob/main/docs/ZEUS_PROXY_FINAL_AUDIT_5OF5_2026-11-14.md




============================================================
EXPANSÃO OPERACIONAL — ETAPA 19/20 — MANUAL_180 MURAL E MISSÕES DURÁVEIS
============================================================


1. OBJETIVO E ESTADO
C06 Mural verificado é serviço staged sem endpoints; side effects só por server ports injetados. Não confundir UI atual de artefatos com este contrato novo, nem assumir que entrega, notificação e aceite estejam ativos na produção.


2. FONTES INSPECIONADAS
netlify/functions/_shared/jarvis-c06-policy.mjs, jarvis-c06-mural.mjs, docs/C01_C10_SAFE_STAGE_3OF5.md. C05 missões duráveis fornece tentativas de produtor confiáveis no desenho, mas a ligação runtime C05→C06 não está ativa.


3. PRINCIPAL E ESCOPO
requireMuralPrincipal exige authenticated=true, identitySource='verified_session' e ownerId válido. Operações verificam owner do artefato e projectId; listMural valida projectId UUID, limit 1–100 e cursor. Nunca confiar em ownerId ou producer recebidos do browser.


4. ESTADOS
C06_DELIVERY_STATES: GENERATING, VERIFYING, READY, UNAVAILABLE, FAILED, CANCELLED. READY só após persistência e verificação; artefato ausente deve ser apresentado como UNAVAILABLE. Aceite é estado do usuário e não substitui READY ou publicação externa.


5. PROVA DE ARTEFATO
publishVerifiedDelivery exige artifactId, requestId, producer.attemptId UUID. Transação bloqueia linha de artefato owner-scoped, lê blob real, confere tamanho e sha256 dos bytes, versão, blob_key com prefixo owner. verifyArtifactReadback aceita Uint8Array não vazio até 128MiB e exige size exato.


6. PROVA DE AUTORIA
loadTrustedProducer busca tentativa C05/C04 persistida no backend, nunca dados de producer do cliente. requireTrustedProducer exige serverVerified, identitySource backend_execution_receipt, realm, attemptId, outputHash SHA-256, provider e modelId. Hash de output do produtor é distinto de checksum do artefato final.


7. IDEMPOTÊNCIA
upsertDelivery usa requestId e provas; replay com mesmo artefato/digest retorna replayed:true. Reutilizar idempotencyKey com outro artifactId, sha256 ou sourceOutputHash gera C06_IDEMPOTENCY_CONFLICT. Notificação in-app é enfileirada só quando não replay; persistência e enqueue na transação.


8. NOTIFICAÇÃO
dispatchReadyInAppNotification verifica delivery READY, evento pendente, blob novamente, checksum e autorização owner/projeto; só então marca DELIVERED_IN_APP. Não envia push de terceiros, email, WhatsApp ou SMS. Evento commitado no DB é a notificação in-app no contrato, não prova de leitura pelo usuário.


9. ACEITE DO USUÁRIO
acceptDelivery exige deliveryId, artifactVersion e requestId, lock owner, estado READY, artifactId presente e versão atual. Retorna accepted:true, acceptedAt, externalEffect:false. Aceitar artefato NÃO aprova publicar, enviar, gastar, commitar ou fazer deploy.


10. AÇÕES PERMITIDAS
VIEW, ACCEPT_DELIVERY, REQUEST_REVIEW, COMPARE, COMBINE, REVISE, DOWNLOAD, SAVE_TO_PROJECT. COMBINE exige versões reais A e B. Ações externas PUBLISH, SEND_MESSAGE, SPEND, COMMIT, DEPLOY, DELETE_REMOTE são bloqueadas por C06_EXTERNAL_ACTION_REQUIRES_ZEUS. Os botões só devem aparecer ativos quando há backend real e autorização.


11. DOWNLOAD E INTEGRIDADE
presentDelivery expõe /api/artifact-download?id=... quando artifactId existe. Esse link exige autenticação e autorização no endpoint real; link não prova bytes disponíveis nem QA de arquivo. Validar formato, tamanho, checksum, renderização e readback antes de chamar entregue.


12. MISSÕES DURÁVEIS
C05 deve relacionar jobId, attemptId, outputHash, owner/projeto, checkpoint e recibo de ferramenta. C06 consome tentativa verificada e artefato. Uma missão com saída apenas textual ou falha de persistência não vira READY. Retomada deve reconciliar tentativas antes de recriar artefatos.


13. UX MURAL
Cards por projeto, título, executor/realm, provider/modelId, versão, estado, acceptedAt e persistedAt; diferenciar gerar, verificar, pronto, indisponível. Ações Compare/Combine somente com versões reais. Mostrar quem executou com prova backend, não com assinatura do texto. Filtro pessoal/comercial preserva escopo.


14. SEGURANÇA
Evitar TOCTOU com row lock e readback dentro de transação; proteger storage e downloads; não expor blobKey, token ou conteúdo privado em cards; evitar replay de evento e publicação implícita. Retenção e GC devem preservar entregas referenciadas até política explícita. Nunca permitir side effect externo via Mural sem aprovação separada.


15. INTEGRAÇÕES FUTURAS
C04 delegação, C05 missões, artifacts/Blobs, C01 aprovações, C07 notificações, Trace Lab, projetos e histórico. C06 staged não prova essas integrações. Antes de live, R0 identidade real, R1 testes, R2 migrações staging, R3 recibos C05 e storage, R4 UI e smoke.


16. INTERFACES FUTURAS
mural.publish_verified({artifactId,attemptId}); mural.list({projectId,cursor}); mural.inspect({deliveryId}); mural.accept({deliveryId,version}); mural.compare({a,b}); mural.combine_request({a,b}); mural.revise_request({deliveryId}); mural.notification.dispatch({deliveryId}); mural.download_verify({deliveryId}); mural.audit({deliveryId}). Dez propostas, não endpoints ativos.


17. FALHAS
C06_AUTH_REQUIRED, C06_ARTIFACT_NOT_FOUND, C06_BLOB_INVALID, C06_ARTIFACT_READBACK_MISMATCH, C06_PRODUCER_RECEIPT_REQUIRED, C06_IDEMPOTENCY_CONFLICT, C06_VERSION_CONFLICT, C06_EXTERNAL_ACTION_REQUIRES_ZEUS, C06_MURAL_SCOPE_MISMATCH e STORAGE_UNVERIFIED devem bloquear avanço e preservar evidências.


18. 35 TESTES ESPECIFICADOS
U01 principal não verificado rejeitado. U02 owner divergente rejeitado. U03 artifactId inválido rejeitado. U04 requestId inválido rejeitado. U05 producer attemptId inválido rejeitado. U06 artifact row ausente rejeitado. U07 blob_key fora owner rejeitado. U08 blob vazio rejeitado. U09 blob >128MiB rejeitado. U10 bytes size diferente rejeitado. U11 hash calculado dos bytes. U12 version inválida rejeitada. U13 producer não serverVerified rejeitado. U14 producer sem backend receipt rejeitado. U15 outputHash inválido rejeitado. U16 provider/model ausente rejeitado. U17 transação bloqueia row. U18 replay igual não duplica delivery. U19 replay com hash distinto conflita. U20 notification enqueued após persistência. U21 delivery sem blob bloqueia notificação. U22 notificação só IN_APP. U23 READY exige persistedAt. U24 aceitação exige READY. U25 versão antiga rejeitada. U26 aceite não publica. U27 publish/send/spend/commit/deploy bloqueados. U28 combine sem A/B reais rejeitado. U29 lista owner-scoped. U30 limit >100 rejeitado. U31 projeto inválido rejeitado. U32 download exige auth. U33 artefato removido vira UNAVAILABLE. U34 Mural não inventa executor. U35 staging E2E C05→artifact→C06 com falha de blob, retry e aceite. Especificados, não executados.


19. ROADMAP
Gate 0 autenticação verificada. Gate 1 testar contrato e SQL staging. Gate 2 conectar C05 receipts. Gate 3 persistir deliveries e in-app events. Gate 4 validar readback e downloads. Gate 5 UI Mural com status estritos. Gate 6 comparar/combinar/revisar com autorização. Gate 7 smoke protegido, rollback e auditoria de privacidade.


20. RESULTADO
MANUAL_180 ampliado com provas de autoria e bytes, estados, idempotência, notificações internas, aceite, 10 interfaces propostas, 35 testes e roadmap. Apenas documentação; nenhum teste runtime, código, commit ou deploy.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
MANUAL_180 | STATUS: DOCUMENTED / AUDITED. Nenhum teste de runtime ou certificação de produção executado nesta auditoria.
Contrato operacional complementar: Versionar missão, owner, estado, entregas, recibos, idempotência, cancelamento e visibilidade; nunca marcar concluído sem readback de artefato.
Teste de aceite proposto (não executado): Missão cancelada não publica; entrega sem bytes verificáveis permanece pendente.
Evidências obrigatórias antes de VERIFIED: fonte e versão atual do código, adapter real e permissões, schemas, receipts e logs sem dados sensíveis, testes de concorrência/falha, custos, rollback e revisão independente.
Estados: DOCUMENTED = especificação; HYPOTHESIS = não demonstrado; BLOCKED = dependência/autorização ausente; VERIFIED apenas com prova reproduzível. Manual não concede acesso nem instala skill. Separar preparado, implementado, testado, commitado, publicado e homologado.
