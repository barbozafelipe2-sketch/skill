---
name: manual-178-zeus-proxy-system-doctor-e-release-gates
description: "Manual interno Olympus: Zeus Proxy — System Doctor e release gates. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1hChEHrCA-GGvnnlh0wTHqEyVVEUIfE4GlBYT1i4bI2E/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

﻿ZEUS PROXY — MANUAL 178: System Doctor e release gates
CAPACIDADE: Diagnóstico, build, testes, smoke e verificação de publicação.
ESTADO: conforme auditoria do repositório; não presumir operação real.
PRÉ-CONDIÇÕES: owner autenticado, escopo de projeto, limites, fontes e aprovação.
PROCEDIMENTO: conferir implementação e feature flags; identificar dependências; revisar política; testar fluxo isolado; registrar evidência; somente então considerar ativação.
SAÍDA: status documentado, evidências, bloqueadores, custo, rollback e plano de homologação.
TESTES: positivo controlado; negativo com credencial/permissão ausente; regressão e reversão.
SEGURANÇA: nunca habilitar flags, automações ou gastos sem validação e autorização.
FONTE: https://github.com/barbozafelipe2-sketch/zeus-proxy/blob/main/docs/SYSTEM_DOCTOR_AND_DEVELOPMENT_TOOLS.md




==============================================================
EXPANSÃO OPERACIONAL — ETAPA 18/20 (MANUAL_178)
==============================================================


1. ESCOPO E FONTES
System Doctor é diagnóstico observacional e release gates são critérios de homologação, não autorreparo. Inspecionados na main: netlify/functions/_shared/system-doctor.mjs, netlify/functions/health.mjs, scripts/doctor.mjs e docs/SYSTEM_DOCTOR_AND_DEVELOPMENT_TOOLS.md. Somente documentação foi editada nesta etapa.


2. CONTRATO REAL
systemDoctor(health,now) retorna {version:1,checkedAt,status,providerRequests:0,checks}. Não chama provedores, não reinicia workers e não altera políticas. Status global é blocked se algum check está failed/unavailable; caso contrário attention, mesmo quando vários checks estão observed. Não há estado global certified/ready neste contrato.


3. SEIS CHECKS
IDs: database, storage, providers, queue, costs, deployment. Cada check contém id,label,status,detail. database observed quando goLive.database===true, mas não prova todos os writes. storage observed pela manutenção sem falhas, mas não prova upload/download. providers dependem de evidência recente; queue detecta leases expirados; costs examina cobertura; deployment permanece unverified.


4. PROVEDORES
Provider readiness usa execuções das últimas 24 horas (até 80 linhas), tentativas sanitizadas e circuito do runtime atual. Distingue not_configured, configured_unverified, observed_healthy, recent_failure e degraded. Uma chamada bem-sucedida recente não homologa todos os modelos ou funcionalidades. Circuit breaker pode ser local à instância Netlify, não cluster-wide.


5. TRANSPORTES
Gateway, OpenAI direto e Gemini direto possuem evidência separada. O estado de gateway observado não significa que fallback direto esteja pronto. Falha gateway seguida de sucesso direto prova recuperação naquela execução, não SLA geral. Não promover configuração de token a execução validada.


6. BANCO E STORAGE
/api/health exige requireUser e obtém DB. Consulta storageMaintenance por opportunisticDrainBlobGc com limite 5 e timeout 3 s. Isso pode realizar limpeza oportunista existente: portanto 'Doctor não modifica dados' se aplica à função systemDoctor e ao refresh como intenção de diagnóstico, mas o endpoint health pode acionar GC de blobs. Não prometer leitura estritamente pura do endpoint sem refatoração.


7. FILA
health consulta execuções não terminais das últimas 24 horas, limita 101 registros e exibe amostra de 100 com truncated. executionLeaseExpired identifica expired. A amostra não prova ausência de jobs presos mais antigos, Code Agent em tabela separada ou tarefas fora da janela. Doctor não recupera automaticamente fila.


8. CUSTOS
health soma estimatedUsd de traces deste mês e marca pricedExecutionCount, unpricedExecutionCount, unknownCostExecutionCount, imagens, web e ferramentas. monthlyTarget padrão de fallback 60 USD é advisory_only, coverage partial_text_only e mediaIncluded=false. Não usar targetReached como bloqueio real de faturamento nem afirmar que representa invoice.


9. DEPLOY E ACESSO
Doctor sempre marca deployment unverified: para homologar, confirmar site Netlify exato, domínio, commit SHA publicado, autenticação real, DB migrations, rotas e smoke. goLive.ready em health é sinal heurístico de provedores configurados, não aprovação de produção. Verificar ambiente antes de executar operações que gravem.


10. CLI
scripts/doctor.mjs recebe ZEUS_PROXY_SMOKE_BASE_URL ou OLYHUB_SMOKE_BASE_URL, exige URL http(s) sem credenciais/query/hash, GET /api/health sem redirects, timeout 30 s e Content-Type JSON. --json imprime objeto. Exit 0: relatório obtido com pendências; 1: blocked; 2: indisponível/mal configurado. Exit 0 NÃO significa produção homologada.


11. UX SETTINGS
Settings → Doctor resume dados de health, permite refresh e apresenta checks com timestamp. Status devem ser claros: observado, não verificado, desconhecido, parcial, falha. Evitar badge verde global quando deployment permanece unverified. Mostrar amostra limitada, dados antigos e custos não cobertos. Não incluir botões de restart/deploy sem autorização.


12. RELEASE GATES
Gate R0 identidade server-side, isolamento owner/projeto e proteção CSRF. R1 migrations e DB com teste read/write seguro. R2 storage upload/download e GC. R3 providers com chamada real autorizada e recibo. R4 artifacts por formato. R5 background queue/lease/recovery. R6 GitHub read/commit só se explicitamente autorizado. R7 smoke de site/commit/deploy. R8 observabilidade e custos. R9 rollback. Cada gate precisa de evidência e data.


13. MATRIZ DE EVIDÊNCIA
Configured: variável/credencial presente. Observed: execução recente registrada. Tested: teste rodado com resultado. Committed: SHA confirmado no remoto. Published: deployId e versão publicados. Certified: gates aprovados pelo responsável. Não misturar essas categorias em status global. Mensagens de modelo não são recibos de teste.


14. FALHAS E TRIAGEM
DB unknown: verificar erro sanitizado, conexão e migrations. Storage failed: inspecionar GC e blob read/write. Providers failed: autenticação, 429, quota, modelo, gateway e circuito. Queue expired: verificar lease, token, idempotência e efeito remoto. Costs partial: falta de usage/preço/web fees. Deployment unverified: identificar site e smoke. Registrar hipótese, evidência e próximo teste, sem reiniciar tudo.


15. AUTORREPARO PROPOSTO
Doctor atual não deve executar reparos. Um futuro repair.plan pode sugerir operações reversíveis, estimar risco e solicitar aprovação explícita para mudanças de banco, credenciais, workers, commits e deploy. Separar diagnose, plan, approve, execute e verify; logs com idempotência e rollback. Não criar 'self-healing' silencioso que apague evidências.


16. PRIVACIDADE
/api/health é autenticado e usa dados owner-scoped. safeDbError mascara padrões de segredos e limita mensagem; ainda assim evitar retornar mensagens de erro internas detalhadas ao navegador. Não registrar prompts, tokens, cookies ou arquivos em checks. Acessos e exportações devem respeitar isolamento, retenção e auditoria.


17. TESTES EXISTENTES E LIMITES
docs/SYSTEM_DOCTOR_AND_DEVELOPMENT_TOOLS.md menciona scripts/system-doctor-tests.mjs e testes browser diagnostics.spec.mjs com APIs mockadas e writes proibidos. A existência de testes no repo não prova execução neste turno nem homologação de Postgres, provedores reais ou Safari. npm run build e Playwright Chromium são pré-requisitos de browser tests segundo documento.


18. INTERFACES FUTURAS
doctor.inspect({projectId}); doctor.evidence({checkId}); doctor.diff({runA,runB}); doctor.release_gates({deployId}); doctor.smoke_plan({site}); doctor.queue_diagnose({runId}); doctor.cost_coverage({window}); doctor.repair_plan({checkId}); doctor.repair_approve({planId}); doctor.audit_export({runId}). Dez propostas, não endpoints existentes.


19. MELHORIAS
A Endpoint Doctor estritamente read-only sem GC oportunista. B Check de Code Agent separado. C Janelas de amostragem configuráveis. D Verificação de site e commit remoto. E Histórico de checks e incidentes. F Baselines p95 e SLO. G Smoke E2E de artefatos. H Cobertura de invoice. I Diagnóstico de auth e RLS. J Testes mobile/Safari. K Alertas de queue expired. L Runbooks por failureClass. Nenhuma destas melhorias foi implementada aqui.


20. 35 TESTES ESPECIFICADOS
D01 sem health retorna unknown. D02 DB true observed. D03 DB true não certifica writes. D04 storage skipped unknown. D05 storage failed failed. D06 provider configured_unverified não vira observed. D07 provider observed_healthy é observed. D08 provider ausente unavailable. D09 queue ausente unknown. D10 queue expired>0 failed. D11 queue truncated visível. D12 queue não reinicia worker. D13 costs unavailable unknown. D14 costs partial quando faltam preços. D15 deployment sempre unverified. D16 doctor.providerRequests=0. D17 blocked quando check failed. D18 attention sem failed. D19 warnings degradam seção. D20 health exige auth. D21 safeDbError mascara segredo. D22 readiness 24h não prova passado distante. D23 circuito local não prova estado global. D24 monthly target advisory_only. D25 mediaIncluded=false. D26 CLI rejeita URL com senha. D27 CLI rejeita redirects. D28 CLI rejeita HTML de login. D29 CLI timeout 30s. D30 CLI exit 0 não homologa produção. D31 CLI exit 1 blocked. D32 CLI exit 2 indisponível. D33 UI mostra timestamp. D34 refresh não dispara chamadas de IA pagas. D35 smoke em staging verifica identidade, DB, storage, queue, providers e commit publicado. Especificados; NÃO executados.


21. ROADMAP
Fase 0 preservar health existente e confirmar auth. Fase 1 separar diagnóstico puro de manutenção GC. Fase 2 ampliar checks e testes determinísticos. Fase 3 registrar evidências por deploy e commit. Fase 4 smoke real protegido e rollback. Fase 5 dashboard histórico e alertas. Fase 6 repair plans com aprovação. Fase 7 homologação independente e rollout. Não implantar reparos autônomos sem decisão do Zeus.


22. CONCLUSÃO
MANUAL_178 expandido com contrato real Doctor, health, CLI, readiness, release gates, 10 interfaces propostas, 35 testes e roadmap. Apenas documentação Google Drive; nenhum teste runtime, alteração de código, commit ou deploy.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
MANUAL_178 | STATUS: DOCUMENTED / AUDITED. Nenhum teste de runtime ou certificação de produção executado nesta auditoria.
Contrato operacional complementar: Distinguir diagnóstico read-only de reparo; checar versão, build, testes, migração, auth, deploy, smoke e rollback; usar recibos e SHA.
Teste de aceite proposto (não executado): Doctor detecta falha sem alterar estado; build falho bloqueia release.
Evidências obrigatórias antes de VERIFIED: fonte e versão atual do código, adapter real e permissões, schemas, receipts e logs sem dados sensíveis, testes de concorrência/falha, custos, rollback e revisão independente.
Estados: DOCUMENTED = especificação; HYPOTHESIS = não demonstrado; BLOCKED = dependência/autorização ausente; VERIFIED apenas com prova reproduzível. Manual não concede acesso nem instala skill. Separar preparado, implementado, testado, commitado, publicado e homologado.

## Revisão Athena — 2026-12-08
Este é o manual de origem. Para aplicar a revisão v1.1.0 de critérios e testes de auditoria, consultar a [skill canônica](../../../skills/olympus-e-projetos/zeus-proxy/zeus-proxy-system-doctor-e-release-gates/SKILL.md) no mesmo commit da biblioteca. Se não estiver disponível, declarar a versão limitada e não alegar aplicação da revisão. Status DOCUMENTED; sem teste runtime.
