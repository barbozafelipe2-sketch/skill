---
name: manual-179-zeus-proxy-skill-forge-governado
description: "Manual interno Olympus: Zeus Proxy — Skill Forge governado. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1OX8T4ZAndDNkU2n3uxJFX29b9IPDIZ8-wzzuWs6rGLg/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

﻿ZEUS PROXY — MANUAL 179: Skill Forge governado
CAPACIDADE: Descoberta, licença, sandbox, aprovação, instalação e revogação: staged, não ativo.
ESTADO: conforme auditoria do repositório; não presumir operação real.
PRÉ-CONDIÇÕES: owner autenticado, escopo de projeto, limites, fontes e aprovação.
PROCEDIMENTO: conferir implementação e feature flags; identificar dependências; revisar política; testar fluxo isolado; registrar evidência; somente então considerar ativação.
SAÍDA: status documentado, evidências, bloqueadores, custo, rollback e plano de homologação.
TESTES: positivo controlado; negativo com credencial/permissão ausente; regressão e reversão.
SEGURANÇA: nunca habilitar flags, automações ou gastos sem validação e autorização.
FONTE: https://github.com/barbozafelipe2-sketch/zeus-proxy/blob/main/docs/ZEUS_PROXY_FINAL_AUDIT_5OF5_2026-11-14.md




============================================================
EXPANSÃO OPERACIONAL — ETAPA 19/20 — MANUAL_179 SKILL FORGE
============================================================


1. OBJETIVO E ESTADO
C09 Zeus Command Center / Skill Forge é staging isolado de metadados, sem plugins executáveis, chamadas remotas, execução de código, LLM ou integração de endpoints. docs/C01_C10_SAFE_STAGE_3OF5.md indica NO-GO para ativação live. Não declarar instalação operacional.


2. CÓDIGO INSPECIONADO
netlify/functions/_shared/jarvis-c09-policy.mjs, jarvis-c09-service.mjs, docs/C01_C10_SAFE_STAGE_3OF5.md. Contratos dependem de ports server-side transacionais, identitySource verified_session e escopo server_db. requireOwner exige role owner; requireScope exige owner e projeto iguais.


3. MANIFESTO CANÔNICO
validateManifest exige skillId, version semver, realmId, capability, operation, effect, privacyClass, license, inputSchemaHash, outputSchemaHash, maxCostCents e source. stableJson limita 32 KiB, profundidade 9, nós 2048, remove campos perigosos e rejeita chaves de segredo. ManifestHash SHA-256 sobre JSON canônico; não autentica por si a origem.


4. FONTES CONFIÁVEIS
Github exige repository e commitSha de 40 hex em allowlist do servidor; official_registry exige registryId e packageDigest; internal exige internalId e sourceHash. trustedSources nunca pode vir do JSON do cliente. Revogação de emergência pode ignorar allowlist, mas não dispensa hash do manifesto já persistido.


5. OPERAÇÕES E EFEITOS
OPS read/create/update/delete/send/publish/financial/install/assign/revoke. EFFECTS read_only/artifact/external_write/spend/destructive. Validação impede combinações contraditórias; custos positivos em read_only exigem política específica. Permissão declarada não concede execução automática.


6. REALMS
Lista de C09: athena, hefesto, apollo, hestia, mnemosine, dionisio, peitho, demeter, hermes, hades. canonicalRealm('artemis') mapeia para peitho no código inspecionado: divergência potencial com nomenclatura Olympus atual. Não alterar silenciosamente; requer decisão e migração compatível. Poseidon não aparece como target de skill neste contrato.


7. CICLO DE VIDA
NONE→DRAFT→ASSESSED→PACKAGED→TESTED→AWAITING_APPROVAL→INSTALLED→REVOKED. assign e rollback preservam estado INSTALLED, mas associações ficam active:false no staging. Rejeitar saltos e versões cujo manifesto/source hash mudou. Instalar metadado não significa runtimeConnected.


8. PROVAS OBRIGATÓRIAS
verifyEvidence requer origin server_db, status passed, manifestHash, packageHash, sourceHash, testReceiptHash, ciRunHash, testCount>=1, isolatedBuild, sandboxVerified e licenseReviewed. Recibo informado pelo modelo/cliente não substitui testes executados. Licenças PROPRIETARY e UNLICENSED exigem revisão.


9. APROVAÇÃO E CERTIFICAÇÃO
install/assign/rollback requerem feature flag JARVIS_C09_SKILL_FORGE_ENABLED='1', evidência, aprovação exata ACTIVE no banco, hash de payload, owner, projeto, operação, target, expiração e usos; certificação OPERATIONAL válida para ambiente e manifesto. Aprovação consumida na transação. Revogação de emergência não deve depender da flag.


10. IDEMPOTÊNCIA
forgeCommand exige requestId UUID, calcula commandHash, claimRequest e replay seguro; requestId reutilizado com payload diferente gera conflito. Persistência de versão, eventos e finishRequest ocorre na mesma transação. Retorno inclui runtimeConnected:false e capabilityExecutable:false, impedindo falsa promessa.


11. SEGURANÇA
Nenhuma skill executa JavaScript remoto, subprocesso, rede, instalação de dependência ou acesso a secrets nesta fase. Antes de execução real, exigir sandbox com limites, assinatura de pacote, permissions least-privilege, scanning, egress allowlist, orçamento e rollback. Prompt injection de README/package é dado não confiável.


12. PLAYBOOK
1 Descobrir fonte allowlisted. 2 Fixar SHA/digest. 3 Validar manifesto. 4 Avaliar licença/risco. 5 Empacotar isoladamente. 6 Executar testes em sandbox. 7 Registrar receipts. 8 Solicitar aprovação exata. 9 Certificar ambiente. 10 Instalar metadados. 11 Atribuir sem ativar até integração. 12 Monitorar/revogar. Etapas de runtime futuras não estão implementadas.


13. UX COMMAND CENTER
Exibir skillId/version, fonte pinada, licença, effect, maxCost, estado, evidência, aprovação, certificação e motivo de bloqueio. Mostrar 'metadados instalados — execução indisponível' onde applicable. Evitar botão Execute se capabilityExecutable=false. Realm mapping deve ser explícito.


14. INTEGRAÇÕES
C01 ledger de aprovações, C04 delegação, C05 jobs, C06 Mural, C10 readiness e Trace Lab são integrações planejadas, não conexões ativas neste C09. Habilitar somente após R0 auth, testes, migrações isoladas, certificação de provedores e smoke.


15. API FUTURA
forge.discover({source}); forge.assess({manifest}); forge.package({skillId,version}); forge.test({packageHash}); forge.approval.request({manifestHash}); forge.certify({environment}); forge.install({approvalId}); forge.assign({realmId}); forge.revoke({skillId,version}); forge.audit({skillId}). Interfaces propostas, não endpoints existentes.


16. FALHAS
C09_VERIFIED_OWNER_REQUIRED, C09_SCOPE_UNVERIFIED, C09_SOURCE_NOT_ALLOWLISTED, C09_MANIFEST_ID_INVALID, C09_EFFECT_OPERATION_CONFLICT, C09_VERIFIED_PACKAGE_REQUIRED, C09_EXACT_APPROVAL_REQUIRED, C09_CERTIFICATION_REQUIRED, C09_FEATURE_DISABLED, C09_VERSION_HASH_CONFLICT e C09_REQUEST_PAYLOAD_CONFLICT devem falhar fechados; nenhuma exceção de conveniência.


17. 35 TESTES ESPECIFICADOS
F01 owner não autenticado rejeitado. F02 identidade não verificada rejeitada. F03 projeto cruzado rejeitado. F04 requestId inválido rejeitado. F05 source sem pin rejeitada. F06 repo fora allowlist rejeitado. F07 registry fora allowlist rejeitado. F08 internal hash ausente rejeitado. F09 semver inválido rejeitado. F10 licença inválida rejeitada. F11 effect/operação conflitantes rejeitados. F12 maxCost negativo rejeitado. F13 JSON com segredo rejeitado. F14 prototype pollution rejeitado. F15 JSON >32KiB rejeitado. F16 SHA canônico estável. F17 versão imutável por hash. F18 salto de lifecycle rejeitado. F19 package sem source assessment rejeitado. F20 evidence de cliente rejeitada. F21 testCount zero rejeitado. F22 sandbox não verificado rejeitado. F23 licenseReviewed falso rejeitado. F24 flag OFF bloqueia install. F25 aprovação expirada rejeitada. F26 aprovação usada rejeitada. F27 certificação de outro ambiente rejeitada. F28 target Realm incompatível rejeitado. F29 replay mesmo requestId retorna recibo. F30 replay payload diferente falha. F31 assign mantém active:false. F32 revoke remove assignments. F33 revogação de emergência funciona flag OFF. F34 retorno não declara runtime conectado. F35 staging E2E com auth, SQL isolado, aprovação e rollback. Testes definidos, não executados.


18. ROADMAP
R0 sessão verificada. R1 testes unitários e browser. R2 SQL staging dry-run/rollback. R3 sandbox e assinatura de pacote. R4 política de custos/licenças. R5 aprovação e certificação. R6 runtime adapter limitado por capacidade. R7 rollout owner-only com kill switch e auditoria independente. Nunca ativar por flag isoladamente.


19. RESULTADO
MANUAL_179 ampliado, sem código executável novo, endpoint, migração, commit ou deploy. Distinção entre staging de metadados e skill operacional preservada.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
MANUAL_179 | STATUS: DOCUMENTED / AUDITED. Nenhum teste de runtime ou certificação de produção executado nesta auditoria.
Contrato operacional complementar: Separar skill documental de adapter operacional; avaliar licença, origem, assinatura, escopos, sandbox, aprovação, instalação e revogação; flag não certifica.
Teste de aceite proposto (não executado): Pacote sem licença ou assinatura verificável não instala; revogação desativa execução.
Evidências obrigatórias antes de VERIFIED: fonte e versão atual do código, adapter real e permissões, schemas, receipts e logs sem dados sensíveis, testes de concorrência/falha, custos, rollback e revisão independente.
Estados: DOCUMENTED = especificação; HYPOTHESIS = não demonstrado; BLOCKED = dependência/autorização ausente; VERIFIED apenas com prova reproduzível. Manual não concede acesso nem instala skill. Separar preparado, implementado, testado, commitado, publicado e homologado.
