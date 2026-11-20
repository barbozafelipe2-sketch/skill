---
name: manual-174-zeus-proxy-trace-lab-t1-t2
description: "Manual interno Olympus: Zeus Proxy — Trace Lab T1 T2. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1-tERdTxIcIgzAPR19mkMJLkyPYQ_3FIMtsVjvpm8vZo/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

﻿ZEUS PROXY — MANUAL 174: Trace Lab T1 T2
CAPACIDADE: Envelope versionado e verificação determinística staged; não ingerindo produção.
ESTADO: documentação e código identificados; distinguir código isolado de produção.
ENTRADAS: run_id, project_id, owner, modelo/ferramenta, versão, contexto e limites.
MÉTODO: localizar execução; classificar evidência; validar identidade; comparar resultado com recibo servidor; deduplicar; registrar falhas; informar status.
SAÍDA: evidência confiável, classificação, limites, custo, próximos passos e rollback.
TESTES: caso real simulado; recibo falsificado deve ser rejeitado; repetição não duplica efeitos.
SEGURANÇA: não registrar prompts brutos, tokens ou PII; owner scope obrigatório.
FONTE: https://github.com/barbozafelipe2-sketch/zeus-proxy/blob/main/docs/TRACE_LAB_T1_T2_STAGE_4OF5.md




==============================================================
EXPANSÃO OPERACIONAL — ETAPA 14/20 (MANUAL_174)
==============================================================


1. PROPÓSITO E ESTADO REAL
Trace Lab deve correlacionar tarefas, agentes, modelos, custos, ferramentas e recibos para diagnosticar falhas e orientar melhorias verificáveis. Fonte docs/TRACE_LAB_T1_T2_STAGE_4OF5.md (14/11/2026): CODED IN ISOLATION, NOT INGESTING OR PERSISTING. Não é produto de auditoria paralelo nem interface ativa de aprendizado. Esta etapa é exclusivamente documental.


2. INVENTÁRIO T0
Já existem provider-observability.mjs (provedor/modelo/transporte, latência, categoria de falha, usage e estimativas, sem prompts/segredos), tool-execution-evidence.mjs (provas restritas de leituras e artefatos) e execution_attempts SQL (tentativas autorizadas). Nenhum deles equivale isoladamente a envelope completo do Trace Lab.


3. BLOQUEIO R0
O documento técnico relata requireUser() com owner hardcoded zeus-personal-owner sem sessão verificada. Antes de ativar ingestão, corrigir autenticação server-side e isolamento. A função requireEvidenceActor já exige principal.authenticated=true, identitySource='verified_session', ownerId e projectId autorizado, mas é contrato isolado e não resolve sozinha o auth existente.


4. T1 CONTRATO DE ENVELOPE
trace-evidence-contract.mjs define version=1; IDs UUID de evento, run, projeto e correlação; owner, agente, modelo, tarefa, origem, timestamp, claim_state, validation_status, claim_digest, proofs, refs, custo, sensibilidade e consentimento. Payload máximo 8192 bytes, 12 provas e 12 refs. Rejeita campos desconhecidos, tokens aparentes, enums inválidos e timestamp com diferença maior que sete dias.


5. T2 VERIFICAÇÃO DETERMINÍSTICA
deterministicEvidenceVerdict só aceita digest presente em trustedReceipts fornecidos pelo verificador server-side e prova com status verified. Sem correspondência retorna inconclusive. Um match valida somente o recibo, não sucesso da tarefa, deploy, certificação ou segurança. claim_state='certified' não é autorização nem prova.


6. T3 APRENDIZADO PROPOSTO
T3 pode registrar falhas, sucessos, padrões de custo e qualidade e produzir propostas supervisionadas para roteamento, prompts e skills. Não altera pesos do modelo, não faz fine-tuning automático, não habilita autonomia irrestrita e não absorve Intercom como verdade. Toda mudança de política exige avaliação offline, aprovação, feature flag e rollback.


7. CAMADAS DO PIPELINE
Entrada: pedido do Zeus e runId. Planejamento: Poseidon classifica objetivo, risco e orçamento. Execução: especialista/adapter produz outputs e receipts. Evidência: normalização, redaction, digest, verificador de origem. Persistência futura: ledger append-only por owner/projeto. Avaliação: métricas, comparação e auditoria independente. Aprendizado: recomendações humanas, não autotreino. UI: timeline com fonte, status, latência e custo.


8. ESTADOS DE EXECUÇÃO
Distinguir claimed, observed, tested, committed, published e certified como afirmações categorizadas, não progressão automática. validation_status separado: unverified, verified, rejected, inconclusive. Modelo-only não deve aparecer como tool executada. Execução externa incerta não deve ser marcada failed sem reconciliação.


9. FONTES E PROVAS
Sources permitidos: runtime, github, ci, artifact, intercom_manual, external_adapter. Proof kinds: tool_receipt, commit_sha, ci_result, artifact_hash, provider_telemetry, human_review. Refs: commit, workflow, artifact, trace, document. Cada prova requer digest SHA-256 e status reported/verified/failed. Fonte externa só com allowExternal e consent=true.


10. PLAYBOOK DE CAPTURA FUTURA
1 Validar sessão e owner. 2 Identificar projectId e runId. 3 Criar correlationId/eventId. 4 Registrar claim sem conteúdo bruto. 5 Executar adapter real. 6 Capturar recibo no servidor. 7 Validar origem e digest. 8 Associar refs e custos. 9 Persistir append-only com dedup. 10 Emitir status inconclusive quando não há prova. 11 Atualizar timeline. 12 Reconciliar eventos remotos atrasados. A sequência é desenho-alvo, não pipeline ativo.


11. CUSTO E TELEMETRIA
Separar input_tokens, output_tokens, estimated_usd_micros e actual_usd_micros (nulo quando desconhecido). Medir latência de roteamento, LLM, ferramenta, persistência e verificação. Evitar contagem dupla em retries. Não usar custo estimado como gasto cobrado; confirmar billing real quando disponível.


12. AVALIAÇÃO DE QUALIDADE
Score proposto com dimensões separadas: sucesso verificável, correção, segurança, custo, latência, cobertura de evidência, satisfação humana. Não produzir número único sem pesos aprovados e dados suficientes. Amostras pequenas ou viesadas não justificam troca automática de modelo. Registrar baseline, dataset, prompt revision, provider/model, período e incerteza.


13. EXPERIMENTOS CONTROLADOS
A/B ou shadow evaluation: mesmo conjunto de tarefas autorizadas, isolamento de dados, sem writes externos no shadow, custos limitados, avaliação cega de outputs, checks determinísticos e revisão humana. Comparar taxa de artefatos válidos, ferramentas realmente executadas, false claims, latência p50/p95 e custo por sucesso. Não usar ranking de marketing como prova de superioridade no Zeus.


14. AUDITORIA CRUZADA
N3/alto risco deve solicitar auditor de outra família quando conectado e permitido, evitando conflito de interesse. Pareceres aprova/ressalvas/rejeita devem citar evidência primária e limitações. A auditoria cruzada é planejada, não conectada no Trace Lab T1/T2. Intercom manual é fonte declarativa até validação.


15. PRIVACIDADE E RETENÇÃO
O envelope não permite raw prompt, resposta completa nem segredo. Sensibilidade: public, internal, commercial, personal, sensitive. Definir TTL por classe, consentimento externo, minimização, hash de payload quando seguro e exclusão/retention com trilha. Nunca sincronizar conversas privadas de IAs automaticamente sem consentimento.


16. IDEMPOTÊNCIA E CONCORRÊNCIA
Futura persistência exige unique(event_id), índices owner/project/run, transações, replay safe, controle de sequência e event timestamp versus receivedAt. Hash igual não implica evento igual; não fundir ações distintas com conteúdo idêntico. Leases/fencing para verificadores concorrentes e reconciliação de efeitos externos incertos.


17. PROPOSTAS DE API
trace.run.start({projectId,taskType}); trace.event.capture({runId,envelope}); trace.receipt.verify({eventId}); trace.run.inspect({runId}); trace.run.reconcile({runId}); trace.compare({baseline,candidate}); trace.metrics({projectId,window}); trace.audit.request({runId,risk}); trace.learning.propose({datasetId}); trace.learning.approve({proposalId}). Dez interfaces futuras, nenhuma declarada implementada.


18. MELHORIAS PRIORIZADAS
R0 auth real; migração isolada e ledger append-only; verificador de recibos GitHub/CI/Netlify/DB; ingestão externa com consentimento e allowlist; custo real versus estimado; dedup de eventos; UI timeline; detecção de claims falsas; métricas por modelo; avaliações offline; recomendações supervisionadas; auditoria independente; retenção e exportação. Não ativar flag apenas por existir contrato.


19. TESTES DE ACEITAÇÃO
T01 flag OFF padrão. T02 flag só aceita '1'. T03 sem principal falha. T04 identitySource client falha. T05 owner diferente falha. T06 projeto fora do Set falha. T07 unknown field rejeitado. T08 prompt bruto rejeitado. T09 envelope >8192 rejeitado. T10 timestamp antigo rejeitado. T11 UUID inválido rejeitado. T12 SHA inválido rejeitado. T13 enum inválido rejeitado. T14 secret-like string rejeitada. T15 refs >12 rejeitadas. T16 proofs >12 rejeitadas. T17 custo negativo rejeitado. T18 actual_usd_micros null preservado. T19 externo sem allowlist rejeitado. T20 externo sem consentimento rejeitado. T21 fingerprint estável. T22 fingerprint alterado falha. T23 claim certified sem receipt inconclusive. T24 digest errado inconclusive. T25 digest confiável verifica apenas recibo. T26 model-only não é artifact_saved. T27 commit sem SHA remoto não é committed validado. T28 CI failed não vira tested com sucesso. T29 deploy exige provider receipt. T30 retries não duplicam custo. T31 cross-project query bloqueada. T32 retention respeita sensibilidade. T33 auditoria externa não se autocertifica. T34 proposta T3 não altera produção automaticamente. T35 smoke E2E em staging só após R0/R3 e consentimento. Testes especificados, NÃO executados.


20. ROADMAP E ROLLBACK
Gate 0: corrigir R0 e proteger endpoints. Gate 1: Postgres isolado com RLS, migrações idempotentes, append-only e índices. Gate 2: adapters de prova e reconciliação. Gate 3: browser regressions, testes de auth, model probes. Gate 4: feature flag interna e shadow runs sem ações externas. Gate 5: painel e métricas. Gate 6: T3 recomendações supervisionadas. Gate 7: auditoria independente e rollout gradual. Rollback: flag OFF, interromper ingestão, preservar ledger existente e reverter módulo sem perda de evidências.


21. CONCLUSÃO
MANUAL_174 expandido com T0/T1/T2, T3 proposto, contratos, bloqueios de segurança, verificação de recibos, 10 interfaces propostas, 35 testes e roadmap. Somente edição documental; sem ingestão, persistência Trace Lab, teste runtime, commit ou deploy.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
MANUAL_174 | STATUS: DOCUMENTED / AUDITED. Nenhum teste de runtime ou certificação de produção executado nesta auditoria.
Contrato operacional complementar: Manter T0/T1/T2 em shadow/staging até autorização; trilha de eventos com consentimento, isolamento, pseudonimização e avaliação determinística; T3 supervisionado, não autoaprendizado.
Teste de aceite proposto (não executado): Trace externo sem consentimento não ingressa; rollback por flag preserva ledger.
Evidências obrigatórias antes de VERIFIED: fonte e versão atual do código, adapter real e permissões, schemas, receipts e logs sem dados sensíveis, testes de concorrência/falha, custos, rollback e revisão independente.
Estados: DOCUMENTED = especificação; HYPOTHESIS = não demonstrado; BLOCKED = dependência/autorização ausente; VERIFIED apenas com prova reproduzível. Manual não concede acesso nem instala skill. Separar preparado, implementado, testado, commitado, publicado e homologado.
