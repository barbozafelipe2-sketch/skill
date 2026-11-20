---
name: manual-173-zeus-proxy-evidencias-de-execucao
description: "Manual interno Olympus: Zeus Proxy — Evidências de execução. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1risvnJ-9YDqeAG_2n2IC-viYHTm6g2VR89HfBXLynYU/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

﻿ZEUS PROXY — MANUAL 173: Evidências de execução
CAPACIDADE: Distingue model_only, read_verified e artifact_saved com recibos backend.
ESTADO: documentação e código identificados; distinguir código isolado de produção.
ENTRADAS: run_id, project_id, owner, modelo/ferramenta, versão, contexto e limites.
MÉTODO: localizar execução; classificar evidência; validar identidade; comparar resultado com recibo servidor; deduplicar; registrar falhas; informar status.
SAÍDA: evidência confiável, classificação, limites, custo, próximos passos e rollback.
TESTES: caso real simulado; recibo falsificado deve ser rejeitado; repetição não duplica efeitos.
SEGURANÇA: não registrar prompts brutos, tokens ou PII; owner scope obrigatório.
FONTE: https://github.com/barbozafelipe2-sketch/zeus-proxy/blob/main/docs/TOOL_EXECUTION_EVIDENCE.md




================================================================
EXPANSÃO OPERACIONAL — ETAPA 13/30 (MANUAL_173)
================================================================


1. OBJETIVO E ESCOPO
Este manual especifica evidências verificáveis de operações no Zeus Proxy: o que foi pedido, modelado, lido, persistido, testado, commitado ou publicado. Evidência deve vir de recibo server-side ou fonte externa validada; fala de modelo, escolha de Realm e intenção do usuário não comprovam execução. Expansão exclusivamente documental.


2. FONTES REAIS INSPECIONADAS
docs/TOOL_EXECUTION_EVIDENCE.md; netlify/functions/_shared/tool-execution-evidence.mjs; netlify/functions/_shared/trace-evidence-contract.mjs. O documento de evidências declara implementação em source pendente de deploy Netlify e validação live; o contrato Trace Lab T1/T2 é dormente, não endpoint de ingestão. Não presumir habilitação em produção.


3. QUATRO ESTADOS ATUAIS
not_executed: nenhum recibo válido e nenhum estágio especialista contado; model_only: estágios de modelo concluídos sem operação externa comprovada; read_verified: web search ou leitura GitHub server-side com recibo limitado; artifact_saved: imagem/documento inserido na tabela artifacts na mesma transação de sucesso da mensagem. Nenhum destes estados comprova commit ou deploy.


4. MATRIZ POR ESPECIALISTA
Athena Research web: requestId e sourceCount>0 comprovam leitura, não correção. Hefesto code: leitura GitHub exige repository e fileCount>0; escrita exige job dedicado, testes, aprovação, SHA e estado externo. Apolo images: artefato persistido com ID e size>0. Athena Documents: mesmo princípio para PDF, DOCX, PPTX, XLSX, CSV, HTML, ZIP. Héstia analysis: revisão textual permanece model_only, salvo leitura verificada. Poseidon deve sintetizar sem elevar grau de prova.


5. VALIDADOR DE RECIBOS ATUAL
verifiedCapabilityReceipt aceita web_search apenas com toolId=web, status completed, requestId de até 160 caracteres e sourceCount positivo, limitado a 12. github_read apenas para code/analysis, repository no formato owner/repo, fileCount positivo limitado a 260. artifact_saved exige toolId images/documents, 1–12 artifacts, UUID válido e size positivo, com tipos apropriados. Recibo arbitrário não é evidência.


6. ORIGEM DA VERDADE
toolExecutionEvidence usa completedStages limitado a 3 para model_only, mas só eleva status quando identifica capability válida. Artefatos só são aceitos a partir de registros de persistência na mesma transação, não de callback. Callback pode atestar leitura verificada com esquema restrito, jamais persistência de artefato. Metadata salva: skillId, skillGod, skillStagesCompleted, skillExecutionStatus, skillExecutionEvidence, skillCapabilityExecuted. Legacy skillExecuted passa a significar capacidade verificada.


7. TRACE EVIDENCE T1/T2 — CONTRATO DORMENTE
trace-evidence-contract.mjs define TRACE_EVIDENCE_SCHEMA_VERSION=1 e flag TRACE_EVIDENCE_T1_ENABLED. Validação é pura e local, sem banco/rede. A flag não prova que exista endpoint de ingestão. Campos: version,event_id,run_id,project_id,owner_id,agent,model,task_type,source,timestamp,correlation_id,claim_state,validation_status,claim_digest,evidence,refs,cost,sensitivity,consent. Limite total 8192 bytes; no máximo 12 refs e 12 proofs.


8. AUTENTICAÇÃO E ESCOPO
requireEvidenceActor exige principal.authenticated=true, identitySource='verified_session', ownerId igual e projectId em Set autorizado. Dados externos ou Intercom manual requerem allowExternal e consent=true. A validação não deve aceitar owner fixo como substituto de sessão verificada em implantação pública. Todos os recibos devem estar vinculados a owner, projeto, run e correlationId.


9. ESTADOS DE CLAIM E VEREDITO
claim_state pode ser claimed, observed, tested, committed, published, certified. validation_status: unverified, verified, rejected, inconclusive. O campo claimed='published' não torna o deploy real. deterministicEvidenceVerdict retorna inconclusive sem digest de recibo confiável; só verifica correspondência com trustedReceipts. Mesmo verified prova apenas o recibo correspondente, não toda a tarefa ou publicação.


10. HASH E INTEGRIDADE
evidenceFingerprint serializa campos em ordem canônica e calcula SHA-256; verifyEvidenceFingerprint usa comparação timing-safe. Hash prova integridade do envelope apresentado em relação ao digest esperado, não autenticidade da fonte. Para autenticidade, adicionar assinatura server-side, controle de origem e checagem do recibo com GitHub/CI/Netlify/DB. Não colocar segredos nos campos, identificadores ou hashes de texto sensível previsível.


11. PLAYBOOK DE EXECUÇÃO
1 Classificar operação read, generate, write, commit, deploy. 2 Identificar owner e projeto. 3 Gerar runId/correlationId. 4 Selecionar executor conectado e escopo. 5 Registrar intenção como claimed. 6 Executar apenas operação autorizada. 7 Capturar recibo direto do adapter. 8 Validar tipo, ID, estado e origem. 9 Confirmar persistência/estado externo. 10 Emitir status estrito. 11 Registrar custo estimado versus observado. 12 Responder ao usuário com prova e pendências.


12. EVIDÊNCIA DE CÓDIGO E PUBLICAÇÃO
Para leitura de repo: owner/repo, ref e fileCount. Para alteração: diff aplicado, testes efetivamente executados, jobId, commit SHA consultado no remoto e branch. Para deploy: deploymentId, site, status ready e smoke de endpoint; commit não equivale a publicação. Não inferir deploy porque main está conectada ao Netlify. Se commit/CI/deploy não foram consultados, usar 'não verificado'.


13. EVIDÊNCIA DE ARTEFATOS
Geração de bytes, blob staged, registro DB, URL e download testado são estados distintos. artifact_saved no contrato atual comprova persistência na tabela artifacts dentro da transação, não QA visual nem download E2E. Para imagem, conferir ID, MIME e bytes; para documentos, integridade estrutural e renderização; para ZIP, segurança de caminhos; para planilhas, fórmulas e readback.


14. FALHAS E RETRIES
Timeout de ferramenta não significa falha do efeito externo. Guardar requestId, executionId, jobId, artifactId, commitSha e tentativa. Antes de repetir POST/commit/deploy, consultar estado real e idempotencyKey. Em resultado incerto, retornar inconclusive e plano de reconciliação. Nunca promover erro de rede a 'não executado' se pode haver efeito remoto.


15. INTERCOM E OUTRAS IAS
Relatórios de Artemis, Apolo, Poseidon ou Hades são declarações de agente até validação. Uma cópia de mensagem no Drive não é recibo de GitHub. Para incorporar ao Trace Lab, exigir consentimento, escopo, origem, digest, timestamp e verificação independente. Nenhum agente altera o status do outro sem consultar evidência primária.


16. PRIVACIDADE E CUSTOS
Envelopes não devem conter tokens, chaves, emails completos, texto privado ou payloads de ferramentas. O contrato filtra identificadores e strings com padrões de segredo, limita valores monetários em micros e diferencia actual_usd_micros nulo de zero. Registrar estimativas e custos observados separadamente. Regras de retenção, redaction, exportação e deleção precisam ser definidas antes de ingestão persistente.


17. INTERFACES FUTURAS PROPOSTAS
evidence.capture({runId,receipt}); evidence.verify({evidenceId}); evidence.reconcile({runId}); evidence.query({projectId,status}); evidence.diff({runIdA,runIdB}); evidence.attest({evidenceId,source}); evidence.cost_audit({runId}); evidence.export({projectId}); evidence.redact({evidenceId}); evidence.rollback_plan({executionId}). Estas dez interfaces são propostas, não APIs existentes.


18. MELHORIAS RECOMENDADAS
Criar trilha append-only com proveniência e assinatura de origem; reconciliador de jobs; ligação bidirecional Trace Lab↔artefatos; verificador remoto de commits e deploys; dashboard de evidência por etapa; retenção e redaction; correlação de custos; métricas de falsos positivos; suporte a receipts de provedores com schema versionado; capability gating. Implantar sem permitir que modelos assinem a própria prova.


19. TESTES DE ACEITAÇÃO
E01 modelo sem ferramenta fica not_executed. E02 três estágios modelo ficam model_only. E03 web sem requestId não valida. E04 web com sourceCount zero não valida. E05 web com recibo válido é read_verified. E06 GitHub sem repo válido não valida. E07 GitHub fileCount positivo valida leitura. E08 leitura não é commit. E09 callback artifact_saved é ignorado. E10 artefato sem UUID falha. E11 artefato size zero falha. E12 artifact_saved exige DB confirmado. E13 rollback não produz artifact_saved. E14 receipts >12 rejeitados. E15 envelope >8192 bytes rejeitado. E16 timestamp fora de sete dias rejeitado. E17 owner sem verified_session rejeitado. E18 projeto não autorizado rejeitado. E19 externo sem consentimento rejeitado. E20 enum inválido rejeitado. E21 SHA inválido rejeitado. E22 fingerprint canônico estável. E23 fingerprint alterado falha. E24 digest não confiável dá inconclusive. E25 receipt confiável valida só sua afirmação. E26 claim published não equivale deploy. E27 CI falha não vira tested com sucesso. E28 commit exige SHA remoto. E29 deploy exige ID e status. E30 timeout incerto exige reconciliação. E31 custo estimado não vira observado. E32 segredo não aparece em logs. E33 artefato não baixável não vira entregue. E34 Intercom sem prova é unverified. E35 smoke E2E em staging valida leitura, artefato, code job e ausência de falsa publicação. Todos especificados, não executados.


20. ROADMAP
Gate 0 homologar auth e limites. Gate 1 estabilizar toolExecutionEvidence e regressões. Gate 2 receipts versionados de todos os adapters. Gate 3 persistência append-only com provenance e retenção. Gate 4 verificação de GitHub/CI/Netlify e artefatos. Gate 5 reconciliação e idempotência. Gate 6 painel Trace Lab e custos. Gate 7 smoke real, threat modeling e rollback. Não habilitar ingestão externa antes de controle de sessão e consentimento.


21. CONCLUSÃO
MANUAL_173 ampliado com contratos reais de evidência, 4 estados, envelope T1/T2 dormente, integridade, 10 interfaces propostas, 35 testes e roadmap. Apenas documentação Google Drive; sem testes runtime, commit ou deploy.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
MANUAL_173 | STATUS: DOCUMENTED / AUDITED. Nenhum teste de runtime ou certificação de produção executado nesta auditoria.
Contrato operacional complementar: Definir taxonomia model_only/read_verified/artifact_saved/external_effect_verified com recibo imutável, correlação e provenance; não equiparar texto de modelo a efeito.
Teste de aceite proposto (não executado): Resposta afirma commit mas sem SHA verificável => NOT VERIFIED; recibo duplicado é deduplicado.
Evidências obrigatórias antes de VERIFIED: fonte e versão atual do código, adapter real e permissões, schemas, receipts e logs sem dados sensíveis, testes de concorrência/falha, custos, rollback e revisão independente.
Estados: DOCUMENTED = especificação; HYPOTHESIS = não demonstrado; BLOCKED = dependência/autorização ausente; VERIFIED apenas com prova reproduzível. Manual não concede acesso nem instala skill. Separar preparado, implementado, testado, commitado, publicado e homologado.
