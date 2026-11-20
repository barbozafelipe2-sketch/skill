---
name: manual-176-zeus-proxy-filas-e-recuperacao-de-trabalhos
description: "Manual interno Olympus: Zeus Proxy — Filas e recuperação de trabalhos. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1Iwzz4ZQAZOoPXGGZ9EMYK_IwWg7YBPiBs4_2PRsXih4/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

﻿ZEUS PROXY — MANUAL 176: Filas e recuperação de trabalhos
CAPACIDADE: Jobs, snapshots, progresso, worker leases, retomada e idempotência.
ESTADO: documentação e código identificados; distinguir código isolado de produção.
ENTRADAS: run_id, project_id, owner, modelo/ferramenta, versão, contexto e limites.
MÉTODO: localizar execução; classificar evidência; validar identidade; comparar resultado com recibo servidor; deduplicar; registrar falhas; informar status.
SAÍDA: evidência confiável, classificação, limites, custo, próximos passos e rollback.
TESTES: caso real simulado; recibo falsificado deve ser rejeitado; repetição não duplica efeitos.
SEGURANÇA: não registrar prompts brutos, tokens ou PII; owner scope obrigatório.
FONTE: https://github.com/barbozafelipe2-sketch/zeus-proxy/blob/main/README.md




==============================================================
EXPANSÃO OPERACIONAL — ETAPA 16/20 (MANUAL_176)
==============================================================


1. ESCOPO E ESTADO
Este manual especifica filas, execução em segundo plano, checkpoints, leases, fencing, retomada e idempotência do Zeus Proxy. Evidências inspecionadas na main: netlify/functions/olympus-background.mjs, netlify/functions/_shared/background-recovery.mjs, netlify/functions/_shared/code-agent-jobs.mjs, netlify/functions/code-agent-background.mjs. O sistema possui caminhos diferentes para chat Olympus e Code Agent; não afirmar que compartilham uma fila única. Esta etapa atualiza apenas documentação.


2. DUAS ARQUITETURAS DIFERENTES
Olympus background: endpoint /api/olympus-background marcado background:true encaminha POST a runChatRequest com header x-olympus-execute=1; o 202 significa aceitação do dispatcher, não conclusão da tarefa. Code Agent: code_agent_jobs em Postgres com FIFO por owner, dispatch_token, worker_token, lease e eventos; planeja repositório, espera aprovação e executa fases. Não reutilizar status do Code Agent como se fosse status de todas as conversas.


3. CRIAÇÃO IDEMPOTENTE DO CODE AGENT
createCodeAgentJob valida owner, requestId UUID, repositório, branch, requestText até 40000 caracteres e escopo de projeto/conversa. Transação adquire pg_advisory_xact_lock por owner e insere job QUEUED. Unique(owner_id,request_id) evita duplicar submissões do navegador; ON CONFLICT retorna job existente e replayed:true. requestId não é autorização; requer autenticação e ownership antes do insert.


4. FIFO E DISPATCH
claimNextCodeAgentJob verifica dispatchToken, lock por owner e recupera leases vencidos; impede segunda execução ativa do mesmo owner. Seleciona QUEUED por queue_sequence ASC com FOR UPDATE SKIP LOCKED. Ao reclamar job, gera workerToken UUID, incrementa attempt_count, define status PLANNING e lease_expires_at. FIFO é por owner; não prometer fairness global entre owners nem SLA sem medição.


5. LEASE E FENCING
CODE_AGENT_LEASE_MS=240000 (4 min), configurável entre 30000 e 900000 ms. renewCodeAgentJobLease só atualiza job cujo workerToken corresponde e lease não expirou. checkpointCodeAgentJob verifica lease e token na mesma transação que salva plano, workspace_blob_key, workspace_manifest e evento. Worker antigo recebe CODE_AGENT_LEASE_CONFLICT; não pode sobrescrever estado novo. Lease não garante que efeito externo anterior não aconteceu.


6. MÁQUINA DE ESTADOS
Code Agent: QUEUED→PLANNING→AWAITING_APPROVAL→QUEUED→PLANNING/RUNNING→COMMITTING→COMPLETED. Transições alternativas FAILED/CANCELLED são limitadas pelo mapa TRANSITIONS do código. Em AWAITING_APPROVAL não há workerToken nem lease ativo; aprovação explícita reencaminha. COMMITTING expirado volta QUEUED com commit_recovery=true. Não equiparar COMPLETED a deploy: pode significar trabalho de código finalizado.


7. PLANEJAMENTO E APROVAÇÃO
code-agent-background lê repositório GitHub permitido, registra base_commit_sha, salva snapshot de workspace em Blobs, constrói contexto limitado e pede roadmap JSON a modelo elegível. parsePlan exige fases com tarefas, limita a 12 fases, até 10 tarefas e 6 verificações por fase. checkpoint AWAITING_APPROVAL salva plano e manifest antes de liberar worker. O executor não deve começar alterações de código sem aprovação do plano quando a política exigir.


8. SNAPSHOTS E CONTINUIDADE
workspace_blob_key e workspace_manifest são checkpoints recuperáveis, não simples mensagens de chat. Para retomar, verificar integridade de snapshot, repo, branch, baseSha, revisão do plano e lease vigente. Evitar reaproveitar snapshot antigo após mudanças externas na main sem comparar commit base. Não colocar tokens GitHub no snapshot; arquivos de repositório são dados não confiáveis.


9. BACKGROUND DO CHAT
olympus-background.mjs é Netlify background function; sua invocação retorna 202 antes da conclusão. O código encaminha body e headers e seta x-olympus-execute. backgroundPayload permite somente campos específicos, sem headers, cookies ou credenciais; backgroundRecovery só devolve token de dispatch de execução QUEUED com lease expirado e token válido, quando há payload salvo. GET de recuperação é read-only e não deve disparar provider.


10. RECUPERAÇÃO E DUPLICIDADE
Uma resposta 202 ou timeout do browser não autoriza nova execução. Consultar executionId/jobId, state, dispatch token, lease e eventos antes de reenfileirar. Falhas de rede podem ocorrer depois de uma escrita GitHub ou criação de artefato: primeiro reconciliar efeito remoto por commit SHA, artifactId ou idempotencyKey. commit_recovery deve buscar resultado existente antes de repetir commit. Não prometer exactly-once distribuído.


11. DESPACHO ENTRE FUNÇÕES
code-agent-background faz fetch interno para /api/code-agent-background com ownerId e dispatchToken, timeout de 4 segundos; aceita HTTP 202. Um 202 apenas confirma que a invocação foi aceita, não que claim ocorreu. Falha de dispatch precisa de mecanismo de recuperação explícito; não presumir cron ou worker permanente se não verificado. O endpoint recebe ownerId no corpo, mas claim efetivo depende do dispatchToken e transação; autenticação de perímetro ainda deve ser homologada.


12. ERROS E CLASSIFICAÇÃO
CODE_AGENT_LEASE_CONFLICT: worker obsoleto, não sobrescrever. CODE_AGENT_STATE_CONFLICT: transição inválida. CODE_AGENT_SCOPE_MISMATCH: conversa não pertence ao projeto. CODE_AGENT_PLAN_INVALID: roadmap ilegível, falha antes da aprovação. GITHUB_TIMEOUT: verificar se operação de leitura foi parcial; no handler observado recebe tratamento diferenciado na finalização. AI_PROVIDERS_FAILED: nenhum modelo elegível configurado. Erros de upstream, 429, quota, DB, Blob e GitHub devem ter retry policy distinta e limite de tentativas.


13. ORÇAMENTO E TEMPO
A geração de roadmap usa createExecutionBudget({maxCalls:4}), timeout de chamada 26000 ms, maxOutputTokens 2400; leitura de repo com AbortController 115000 ms. O endpoint background não remove limites de execução do provedor ou da Netlify. Registrar custo de cada tentativa, latência e chamadas de fallback. Jobs longos devem ser quebrados em fases com checkpoints duráveis, não uma única requisição ilimitada.


14. POLÍTICA DE CANCELAMENTO
Cancelamento é estado de job e precisa de checagem server-side de owner e fase. Cancelar job em fila é diferente de interromper processo já executando; durante COMMITTING ou efeito externo incerto, reconciliar antes de dizer cancelado. Não apagar snapshot, eventos e provas automaticamente sem política de retenção. Solicitar confirmação para ações destrutivas fora do escopo original.


15. UX DE PROGRESSO
Exibir QUEUED, PLANNING, AWAITING_APPROVAL, RUNNING, COMMITTING, COMPLETED, FAILED, CANCELLED e estado incerto quando necessário. Mostrar última fase, timestamp de checkpoint, attempt_count, progresso comprovado e próximo passo. Não usar spinner infinito como substituto de recuperação. Mensagem 'ainda processando' deve corresponder a job realmente ativo; caso contrário mostrar retomar/diagnosticar.


16. AUDITORIA E TRACE LAB
Cada transição deve registrar jobId, ownerId, projectId, requestId, phase, workerToken apenas internamente, status anterior/novo, event type, correlationId e recibos sem segredos. Eventos de Code Agent ficam em code_agent_job_events; isso não significa que o Trace Lab T1/T2 já esteja ingerindo esses eventos. Integração futura exige envelope validado, autenticação e política de retenção.


17. RISCO DE SEGURANÇA
O fluxo depende de autenticação real em endpoints e workers; ownerId do payload não é prova de identidade. Antes de abrir acesso público, homologar requireUser, isolamento multiusuário, assinatura/escopo de dispatch interno, CSRF para ações de aprovação e escrita, RLS quando aplicável, proteção de logs, limites por owner e proteção contra replay. Evitar usar o header x-olympus-execute como única barreira de autorização.


18. INTERFACES FUTURAS PROPOSTAS
queue.submit({ownerId,projectId,requestId,payload}); queue.inspect({jobId}); queue.events({jobId,cursor}); queue.cancel_plan({jobId}); queue.lease.health({jobId}); queue.recover({jobId}); queue.reconcile_external({jobId}); queue.checkpoint.verify({jobId}); queue.metrics({window,ownerId}); queue.audit({jobId}). Dez interfaces propostas, não endpoints existentes.


19. MELHORIAS PRIORIZADAS
A Unificar semântica de status entre chat e Code Agent sem forçar mesmo armazenamento. B Heartbeat e recuperação de dispatch falho. C IdempotencyKey de ferramentas externas. D Reconciliação de commits e artefatos após timeout. E Alertas de leases vencidos e filas paradas. F Backoff com jitter e limite de tentativas. G DLQ ou estado NEEDS_REVIEW para falhas persistentes. H Fairness e quotas por owner. I UI de checkpoints e retomada. J Trace Lab e custos por fase. K Testes de concorrência com worker antigo. L Runbook de rollback e limpeza segura. Nenhum ganho medido nesta edição.


20. TESTES DE ACEITAÇÃO
Q01 requestId inválido rejeitado. Q02 replay de requestId retorna mesmo job. Q03 owner distinto não compartilha job. Q04 conversa fora de projeto rejeitada. Q05 branch malformada rejeitada. Q06 requestText vazio rejeitado. Q07 fila por owner preserva sequence. Q08 lock impede dois ativos por owner. Q09 dispatchToken inválido não reclama job. Q10 claim gera workerToken. Q11 claim incrementa attempt_count. Q12 lease padrão é 240000 ms. Q13 renovação de lease exige token correto. Q14 lease expirado não permite checkpoint. Q15 worker antigo não grava progresso. Q16 estado inválido rejeitado. Q17 checkpoint salva plan e snapshot. Q18 evento persiste com checkpoint. Q19 AWAITING_APPROVAL libera lease. Q20 aprovação exige estado correto. Q21 aprovação reencaminha job. Q22 plano JSON inválido falha. Q23 plano limita fases. Q24 COMMITTING expirado marca commit_recovery. Q25 recuperação verifica commit remoto antes de duplicar. Q26 GET recovery não dispara provedor. Q27 backgroundPayload exclui cookies e tokens. Q28 202 não vira COMPLETED. Q29 falha de dispatch tem recuperação. Q30 cancelamento não declara rollback externo inexistente. Q31 falha de Blob não declara checkpoint salvo. Q32 retry respeita orçamento. Q33 isolamento por owner na listagem. Q34 Trace Lab não confunde evento com prova de deploy. Q35 smoke E2E em staging com falha de worker, lease expirado, retry e aprovação. Testes especificados; NÃO executados.


21. ROADMAP
Gate 0 validar auth e proteção de worker. Gate 1 testar idempotência/locks/transições. Gate 2 robustecer dispatch recovery e heartbeat. Gate 3 reconciliar efeitos externos e commits. Gate 4 instrumentar métricas, filas e checkpoints. Gate 5 implementar DLQ e UI de revisão. Gate 6 conectar Trace Lab com recibos. Gate 7 executar chaos tests e smoke E2E com rollback. Preservar APIs e banco existentes; migrações seguras e idempotentes.


22. CONCLUSÃO
MANUAL_176 expandido com duas arquiteturas background, FIFO por owner, leases, fencing, checkpoints, aprovação, recuperação de commit, 10 interfaces propostas, 35 testes e roadmap. Somente documentação Google Drive; sem código, testes runtime, commit ou deploy.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
MANUAL_176 | STATUS: DOCUMENTED / AUDITED. Nenhum teste de runtime ou certificação de produção executado nesta auditoria.
Contrato operacional complementar: Formalizar job idempotente, lease, epoch fencing, checkpoints, retry com backoff, DLQ, reconciliação de efeitos externos e estados terminais controlados.
Teste de aceite proposto (não executado): Worker zumbi não finaliza após perder lease; crash entre efeito e persistência não duplica cobrança.
Evidências obrigatórias antes de VERIFIED: fonte e versão atual do código, adapter real e permissões, schemas, receipts e logs sem dados sensíveis, testes de concorrência/falha, custos, rollback e revisão independente.
Estados: DOCUMENTED = especificação; HYPOTHESIS = não demonstrado; BLOCKED = dependência/autorização ausente; VERIFIED apenas com prova reproduzível. Manual não concede acesso nem instala skill. Separar preparado, implementado, testado, commitado, publicado e homologado.
