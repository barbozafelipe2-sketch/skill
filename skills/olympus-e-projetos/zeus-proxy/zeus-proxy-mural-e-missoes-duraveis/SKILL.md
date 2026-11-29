# SKILL-CC-180 — Zeus Proxy — Mural e missões duráveis

- **ID:** SKILL-CC-180
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_180 — Zeus Proxy — Mural e missões duráveis (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Publicar entregas no Mural do Zeus Proxy (C06) somente com prova verificável — artefato persistido e relido com checksum, autoria de produtor confiável vinda de recibo backend (C05/C04) e idempotência — e gerir estados, notificação in-app e aceite do usuário sem jamais transformar aceite ou Mural em autorização para efeitos externos.

## Quando usar (gatilho)
- Ao publicar uma entrega de missão durável (C05) no Mural e marcá-la READY.
- Ao listar, inspecionar, aceitar, comparar, combinar, revisar ou baixar um artefato do Mural.
- Ao despachar a notificação in-app de entrega pronta.
- Ao diagnosticar bloqueios `C06_*` (blob inválido, readback mismatch, producer sem recibo, conflito de idempotência/versão).

## Quando NÃO usar
- Para usar o aceite do usuário como autorização de efeito externo (publicar, enviar, gastar, commitar, deploy): aceite é estado do usuário, e ações externas são bloqueadas com `C06_EXTERNAL_ACTION_REQUIRES_ZEUS`.
- Para presumir endpoints, entrega ou notificação ativos em produção: o C06 é contrato staged, sem endpoints; a notificação é apenas in-app — não é push, email, WhatsApp ou SMS, nem prova de leitura.

## Entradas
- Principal verificado: `authenticated=true`, `identitySource='verified_session'` e ownerId válido; projectId UUID do projeto.
- Artefato persistido com artifactId, versão e `blob_key` com prefixo do owner.
- Tentativa de produtor confiável persistida no backend (C05/C04) com attemptId UUID, serverVerified, `identitySource=backend_execution_receipt`, realm, outputHash SHA-256, provider e modelId.
- requestId válido para publicação, notificação e aceite.

## Procedimento
1. Confirmar o estado staged: C06 é serviço sem endpoints; side effects só por server ports injetados; a ligação runtime C05→C06 não está ativa. Não confundir a UI atual de artefatos com este contrato, nem presumir entrega/notificação/aceite ativos em produção.
2. Validar principal e escopo com `requireMuralPrincipal` e em cada operação (owner do artefato e projectId); `listMural` valida projectId UUID, limit 1–100 e cursor. Nunca confiar em ownerId ou producer recebidos do browser.
3. Publicar com `publishVerifiedDelivery` (artifactId, requestId, producer.attemptId UUID): em transação, bloquear a linha do artefato owner-scoped, ler o blob real, conferir tamanho e sha256 dos bytes, versão e `blob_key` com prefixo owner. `verifyArtifactReadback` aceita Uint8Array não vazio até 128MiB e exige size exato.
4. Provar autoria com `loadTrustedProducer`/`requireTrustedProducer` a partir da tentativa persistida no backend — nunca de dados do cliente — distinguindo o outputHash do produtor do checksum do artefato final.
5. Respeitar os estados `C06_DELIVERY_STATES` (GENERATING, VERIFYING, READY, UNAVAILABLE, FAILED, CANCELLED): READY só após persistência e verificação; artefato ausente é UNAVAILABLE. Missão com saída apenas textual ou falha de persistência não vira READY; retomada reconcilia tentativas antes de recriar artefatos.
6. Garantir idempotência em `upsertDelivery`: replay com mesmo artefato/digest retorna `replayed:true`; reutilizar idempotencyKey com outro artifactId, sha256 ou sourceOutputHash gera `C06_IDEMPOTENCY_CONFLICT`. Persistência e enqueue da notificação ocorrem na mesma transação, e a notificação só é enfileirada quando não é replay.
7. Despachar a notificação com `dispatchReadyInAppNotification` somente com delivery READY, evento pendente, blob relido, checksum e autorização owner/projeto conferidos; só então marcar `DELIVERED_IN_APP`. É apenas notificação in-app (evento commitado no DB) — não é push, email, WhatsApp ou SMS, nem prova de leitura.
8. Aceitar com `acceptDelivery` (deliveryId, artifactVersion, requestId): lock owner, estado READY, artifactId presente e versão atual; retorna `accepted:true`, `acceptedAt` e `externalEffect:false`. Aceite NÃO aprova publicar, enviar, gastar, commitar ou deploy.
9. Permitir apenas as ações VIEW, ACCEPT_DELIVERY, REQUEST_REVIEW, COMPARE, COMBINE, REVISE, DOWNLOAD, SAVE_TO_PROJECT (COMBINE exige versões reais A e B). Bloquear PUBLISH, SEND_MESSAGE, SPEND, COMMIT, DEPLOY e DELETE_REMOTE com `C06_EXTERNAL_ACTION_REQUIRES_ZEUS`; botões só ativos com backend real e autorização.
10. Para download, `presentDelivery` expõe `/api/artifact-download?id=...` quando há artifactId; o link exige autenticação/autorização no endpoint real e não prova bytes nem QA — validar formato, tamanho, checksum, renderização e readback antes de chamar de entregue.
11. Na UX do Mural, mostrar cards por projeto com título, executor/realm, provider/modelId, versão, estado, acceptedAt e persistedAt, diferenciando gerar/verificar/pronto/indisponível e exibindo executor apenas com prova backend. Evitar TOCTOU com row lock e readback em transação; não expor blobKey, token ou conteúdo privado; retenção/GC preserva entregas referenciadas até política explícita.

## Saídas
- Delivery no Mural com estado verificado, prova de bytes (size + sha256), prova de autoria, persistedAt e, quando aplicável, notificação in-app e aceite registrado.
- Status documentado, evidências, bloqueadores, custo, rollback e plano de homologação.

## Ferramentas/permissões
- Código inspecionado: `netlify/functions/_shared/jarvis-c06-policy.mjs`, `jarvis-c06-mural.mjs` e `docs/C01_C10_SAFE_STAGE_3OF5.md`; storage de artefatos/Blobs e endpoint de download autenticado.
- Integrações futuras (não provadas pelo C06 staged): C04 delegação, C05 missões, C01 aprovações, C07 notificações, Trace Lab, projetos e histórico.

## Limites e riscos
- Contrato staged sem endpoints ativos; não presumir operação real nem que as integrações estejam conectadas.
- Aceite do usuário é estado do usuário: não substitui READY nem publicação externa.
- As 10 interfaces `mural.*` são propostas, não endpoints ativos.
- Antes de ir a live: R0 identidade real, testes, migrações em staging, recibos C05 e storage, UI e smoke. Nunca permitir side effect externo via Mural sem aprovação separada de Zeus.
- Erros `C06_*` e `STORAGE_UNVERIFIED` devem bloquear o avanço e preservar evidências.

## Critérios de aceite
- Testes especificados U01–U35 (não executados no manual), incluindo: principal não verificado e owner divergente rejeitados; artifactId/requestId/attemptId inválidos rejeitados; blob_key fora do owner, blob vazio ou >128MiB rejeitados; size divergente rejeitado e hash calculado dos bytes; producer sem serverVerified/backend receipt/outputHash/provider/model rejeitado; transação bloqueia a row; replay igual não duplica delivery e replay com hash distinto conflita; notificação enfileirada após persistência, bloqueada sem blob e apenas IN_APP; READY exige persistedAt; aceite exige READY e versão atual e não publica; publish/send/spend/commit/deploy bloqueados; combine sem A/B reais rejeitado; lista owner-scoped com limit >100 rejeitado; download exige auth; artefato removido vira UNAVAILABLE; Mural não inventa executor; E2E de staging C05→artifact→C06 com falha de blob, retry e aceite.
- Teste de aceite da auditoria: missão cancelada não publica; entrega sem bytes verificáveis permanece pendente — nunca marcar concluído sem readback do artefato.
- Roadmap: Gate 0 autenticação verificada → Gate 1 contrato e SQL staging → Gate 2 recibos C05 → Gate 3 deliveries e eventos in-app → Gate 4 readback/downloads → Gate 5 UI com status estritos → Gate 6 comparar/combinar/revisar com autorização → Gate 7 smoke protegido, rollback e auditoria de privacidade.

## Evidências e testes
- Status DOCUMENTED: os testes U01–U35 estão especificados no manual e não foram executados; nenhum teste foi reexecutado nesta auditoria (2026-11-29).
