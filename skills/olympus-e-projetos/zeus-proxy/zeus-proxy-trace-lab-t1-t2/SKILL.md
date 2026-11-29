# SKILL-CC-174 — Zeus Proxy — Trace Lab T1 T2

- **ID:** SKILL-CC-174
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_174 — Zeus Proxy — Trace Lab T1 T2 (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Usar o contrato Trace Lab T1 (envelope de evidência versionado) e T2 (verificação determinística) do Zeus Proxy para correlacionar tarefas, agentes, modelos, custos, ferramentas e recibos e diagnosticar falhas — sabendo que T1/T2 estão codificados em isolamento, sem ingestão nem persistência em produção, e que T3 (aprendizado) é apenas proposta supervisionada.

## Quando usar (gatilho)
- É preciso montar, validar ou verificar um envelope de evidência de uma execução (run) com claims e provas.
- Diagnóstico de uma tarefa exige separar o que foi claimed, observed, tested, committed, published ou certified do que está verified.
- Alguém propõe ativar a flag de ingestão, ingerir traces externos/Intercom ou usar o Trace Lab para "aprender" e ajustar roteamento/prompts/skills.
- Auditoria cruzada de uma execução de alto risco (N3).

## Quando NÃO usar
- Para ativar a ingestão T1/T2 em produção enquanto o R0 estiver aberto: T1/T2 estão codificados em isolamento, sem ingestão nem persistência, e a flag não se ativa só porque o contrato existe.
- Para tratar claim_state `certified` ou match de digest como prova de sucesso da tarefa ou de deploy: o T2 verifica apenas o recibo correspondente; sem correspondência, o veredito é inconclusive.
- Para usar o T3 como aprendizado automático: é proposta supervisionada — nenhuma mudança de política sem avaliação offline, aprovação, feature flag e rollback.

## Entradas
- run_id, project_id, owner, modelo/ferramenta, versão, contexto e limites.
- Sessão verificada (requireEvidenceActor): principal.authenticated=true, identitySource='verified_session', ownerId igual e projectId em Set autorizado.
- Recibos confiáveis server-side (trustedReceipts) para a verificação determinística; fonte externa exige allowExternal e consent=true.

## Procedimento
1. Situar o estado real antes de qualquer uso: T0 já existente = provider-observability.mjs (provedor/modelo/transporte, latência, categoria de falha, usage, estimativas, sem prompts/segredos), tool-execution-evidence.mjs (provas restritas de leituras e artefatos) e execution_attempts SQL — nenhum deles, isolado, é o envelope completo do Trace Lab.
2. Respeitar o bloqueio R0: o requireUser() relatado usa owner hardcoded zeus-personal-owner sem sessão verificada; não ativar ingestão antes de corrigir autenticação server-side e isolamento. Manter T0/T1/T2 em shadow/staging até autorização.
3. Montar o envelope T1 conforme trace-evidence-contract.mjs: version=1; IDs UUID de evento, run, projeto e correlação; owner, agente, modelo, tarefa, origem (runtime, github, ci, artifact, intercom_manual, external_adapter), timestamp, claim_state, validation_status, claim_digest, proofs (tool_receipt, commit_sha, ci_result, artifact_hash, provider_telemetry, human_review — cada uma com digest SHA-256 e status reported/verified/failed), refs (commit, workflow, artifact, trace, document — máx. 12), custo, sensibilidade e consentimento. Payload máximo 8192 bytes e 12 proofs; rejeitar campos desconhecidos, tokens aparentes, enums inválidos e timestamp com diferença maior que sete dias. Nunca incluir prompt bruto ou resposta completa.
4. Verificar com T2: deterministicEvidenceVerdict só aceita digest presente nos trustedReceipts fornecidos pelo verificador server-side e prova com status verified; sem correspondência, retornar inconclusive. Um match valida somente o recibo — não o sucesso da tarefa, deploy, certificação ou segurança; claim_state='certified' não é autorização nem prova.
5. Seguir o playbook de captura (desenho-alvo, não pipeline ativo): validar sessão/owner → identificar projectId/runId → criar correlationId/eventId → registrar claim sem conteúdo bruto → executar adapter real → capturar recibo no servidor → validar origem e digest → associar refs e custos → persistir append-only com dedup → emitir inconclusive quando não há prova → atualizar timeline → reconciliar eventos remotos atrasados.
6. Registrar custo/tele­metria sem confundir: separar input_tokens, output_tokens, estimated_usd_micros e actual_usd_micros (nulo quando desconhecido); medir latência de roteamento, LLM, ferramenta, persistência e verificação; evitar contagem dupla em retries; fatura real prevalece sobre estimativa.
7. Avaliar qualidade por dimensões separadas (sucesso verificável, correção, segurança, custo, latência, cobertura de evidência, satisfação humana) — sem número único sem pesos aprovados e dados suficientes; experimentos A/B ou shadow com tarefas autorizadas, sem writes externos no shadow, avaliação cega, checks determinísticos e revisão humana.
8. Tratar T3 apenas como proposta: pode registrar padrões e produzir propostas supervisionadas para roteamento, prompts e skills; não altera pesos, não faz fine-tuning automático, não habilita autonomia irrestrita e não absorve Intercom como verdade. Toda mudança de política exige avaliação offline, aprovação, feature flag e rollback.
9. Em auditoria cruzada N3/alto risco, solicitar auditor de outra família quando conectado e permitido, com parecer (aprova/ressalvas/rejeita) citando evidência primária e limitações — auditoria cruzada é planejada, não conectada ao T1/T2; Intercom manual é fonte declarativa até validação.

## Saídas
- Envelope T1 validado e veredito T2 (verified apenas para o recibo correspondente, ou inconclusive/rejected), com classificação, limites, custo, próximos passos e rollback.
- Em ativação futura: timeline por run com fonte, status, latência e custo; rollback = flag OFF, interromper ingestão, preservar o ledger existente e reverter o módulo sem perda de evidências.

## Ferramentas/permissões
- Fontes do item: `docs/TRACE_LAB_T1_T2_STAGE_4OF5.md`, `_shared/trace-evidence-contract.mjs` (TRACE_EVIDENCE_SCHEMA_VERSION=1, flag TRACE_EVIDENCE_T1_ENABLED), provider-observability.mjs e tool-execution-evidence.mjs.
- Não registrar prompts brutos, tokens ou PII; owner scope obrigatório; segredos server-side.
- APIs citadas como proposta (trace.run.start, trace.event.capture, trace.receipt.verify, trace.run.inspect/reconcile, trace.compare, trace.metrics, trace.audit.request, trace.learning.propose/approve) — nenhuma declarada implementada.

## Limites e riscos
- Estado do item (fonte de 14/11/2026): CODED IN ISOLATION, NOT INGESTING OR PERSISTING — não é produto de auditoria paralelo nem interface ativa de aprendizado; não ativar a flag só porque o contrato existe.
- claim_state (claimed/observed/tested/committed/published/certified) é categorização de afirmações, não progressão automática; validation_status é separado (unverified/verified/rejected/inconclusive). Modelo-only não é tool executada; execução externa incerta não é failed sem reconciliação.
- Hash igual não implica evento igual — persistência futura exige unique(event_id), índices owner/project/run, transações, replay safe e controle de sequência (event timestamp vs receivedAt), além de leases/fencing para verificadores concorrentes.
- Privacidade: sensibilidade public/internal/commercial/personal/sensitive, TTL por classe, minimização e consentimento; nunca sincronizar conversas privadas de IAs automaticamente sem consentimento.
- Os 35 testes T01–T35 são especificados, não executados.

## Critérios de aceite
- Checklist derivado dos testes do item: flag OFF por padrão e só aceita '1'; sem principal, com identitySource client, owner diferente ou projeto fora do Set, falha; campo desconhecido, prompt bruto, envelope >8192 bytes, timestamp antigo, UUID/SHA inválidos, enum inválido e string secret-like são rejeitados; refs/proofs >12 rejeitados; custo negativo rejeitado e actual_usd_micros null preservado; externo sem allowlist ou sem consentimento rejeitado; fingerprint estável e alterado falha; claim certified sem receipt e digest errado dão inconclusive, digest confiável verifica apenas o recibo; model-only não é artifact_saved; commit sem SHA remoto não é committed validado, CI falho não vira tested, deploy exige provider receipt; retries não duplicam custo; consulta cross-project bloqueada; retenção respeita sensibilidade; auditoria externa não se autocertifica; proposta T3 não altera produção automaticamente; smoke E2E em staging só após R0/R3 e consentimento. Teste de aceite da auditoria: trace externo sem consentimento não ingressa; rollback por flag preserva o ledger.

## Evidências e testes
- Status DOCUMENTED: os testes T01–T35 estão especificados no manual e não foram executados; nenhum teste foi reexecutado nesta auditoria (2026-11-29).
