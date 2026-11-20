---
name: manual-166-zeus-proxy-sandbox-github-actions-offline
description: "Manual interno Olympus: Zeus Proxy — Sandbox GitHub Actions offline. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1oVS5s9iKXyGdAiCyXNajyj6oyIkgdnN_vNo1AHhTzxo/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

﻿ZEUS PROXY — MANUAL 166: Sandbox GitHub Actions offline
CAPACIDADE: Testes de código em contêiner sem rede e sem credenciais; bloqueio em falha.
STATUS: código e documentação identificados; produção não certificada por este manual.
ENTRADAS: projeto, proprietário, objetivo, contexto, orçamento, autorização.
PROCEDIMENTO: identificar versão; inspecionar contrato; conferir identidade e escopo; planejar ação reversível; executar só com autorização; testar; registrar evidências.
SAÍDA: resultado, testes, custos, fonte, commit e limitações.
TESTE POSITIVO: fluxo benigno em sandbox. NEGATIVO: sessão/permissão inválida impede efeitos. REGRESSÃO: repetição não duplica trabalho.
RISCO: vazamento de dados, duplicidade, falha de recuperação; aplicar menor privilégio e idempotência.
FONTE: https://github.com/barbozafelipe2-sketch/zeus-proxy/blob/main/README.md


================================================================
EXPANSÃO OPERACIONAL V1.0 — ETAPA 06/20
SANDBOX GITHUB ACTIONS — ISOLAMENTO, TESTES E SUPPLY CHAIN
================================================================
OBJETIVO
Ensinar Hefesto, Poseidon e qualquer engine autorizada a usar o verificador do Code Agent como ferramenta com resultado verificável, limites claros, política de segurança e tratamento de falhas. Este manual documenta código existente e propõe evoluções; NÃO altera workflow, repositório, secrets ou produção.


1. INVENTÁRIO TÉCNICO VERIFICADO
Arquivo: .github/workflows/code-agent-sandbox.yml
Workflow: OlyHub Code Agent Sandbox; acionamento workflow_dispatch com job_id obrigatório.
permissions: {} no workflow; prepare possui contents:read, id-token:write, actions:write; verify tem permissions:{}.
prepare: ubuntu-latest, timeout 3 minutos, checkout main com persist-credentials:false, Node 22, script scripts/code-agent-sandbox-download.mjs, upload-artifact com retention-days:1.
verify: depende de prepare, timeout 10 minutos, download-artifact, descompacta snapshot, instala dependências Node com --ignore-scripts, depois docker pull node:22-bookworm.
docker run: --network none; --cpus=2; --memory=3g; --pids-limit=256; --cap-drop=ALL; --security-opt=no-new-privileges; --read-only; tmpfs /tmp de 256m; usuário não-root derivado do runner; workspace montado /workspace:rw.
Dentro do contêiner: valida package.json, executa scripts presentes dentre test, release:check, build, lint, typecheck. Se nenhum existir, falha.
Arquivo: netlify/functions/_shared/code-agent-workspace.mjs
Snapshots: máximo 200 arquivos; 12 MiB totais; 2 MiB por arquivo; apenas modos 100644 e 100755; sha256 por arquivo; rejeição de paths perigosos, duplicados e exclusões inválidas; identidade owner/job, lease e verificação de integridade.
README.md: o job aprovado publica um único commit apenas após validação e checagens de branch head e segredos. Sem evidência de CI em execução real nesta etapa.


2. FRONTEIRAS DE CONFIANÇA
ZONA A — Poseidon/usuário: pedido e roadmap; conteúdo não é código confiável.
ZONA B — backend Netlify: autenticação, aprovação, snapshot, credenciais e job; não enviar secrets ao modelo.
ZONA C — GitHub Actions prepare: permissões limitadas, rede disponível, OIDC para recuperar workspace; deve tratar ZIP como não confiável.
ZONA D — GitHub Actions verify host: descompactação e npm install executados no runner ANTES do contêiner offline; superfície de risco maior.
ZONA E — Docker offline: execução dos scripts do projeto sem rede, capabilities removidas e limites; ainda não equivale a VM totalmente isolada.
ZONA F — GitHub write: publicação posterior pelo backend autorizado; o contêiner de testes não recebe GitHub token.
Não confundir “Docker sem rede” com “pipeline inteiro sem rede” nem “sem lifecycle scripts” com “instalação livre de risco”.


3. CONTRATO DE ENTRADA PROPOSTO
sandbox.submit({jobId,ownerId,workspaceSnapshotId,manifestDigest,sourceCommit,baseSha,projectType,requestedChecks,resourceProfile,deadlineAt,approvalDigest}) → {sandboxRunId,status,workflowRunRef}.
IDs de owner e approval devem ser validados no backend, não aceitos como autoridade do cliente. Snapshot deve ser imutável durante uma execução.
sandbox.status({sandboxRunId}) → {status,phase,checks,startedAt,finishedAt,receiptRefs,errors}.
sandbox.verify({sandboxRunId,expectedManifestDigest}) → {verified,checks,artifactDigest,runnerMetadata,sourceCommit}.
sandbox.cancel({sandboxRunId}) → {cancelRequested,terminalState}.
sandbox.replay_safe({jobId,manifestDigest}) → resultado existente quando snapshot e política coincidirem.
Interfaces propostas; não são endpoints atualmente confirmados.


4. ESTADOS E REGRAS
created → dispatching → preparing → prepared → installing → verifying → passed | failed | timed_out | cancelled | infrastructure_error.
Aprovado no roadmap não significa passed no sandbox. Ação workflow_dispatch aceita não significa que o workflow concluiu.
Somente passed com recibo de checks, digest do snapshot e base SHA consistente pode liberar etapa de commit. Se infraestrutura falhar, retornar infrastructure_error; não classificar como falha de testes do código.
Registrar eventos append-only com jobId, runId, SHA, digest, scripts, tempos, status e motivo.


5. PLAYBOOK OPERACIONAL PARA ENGINES
1. Validar autorização, repo/branch e job aprovado.
2. Obter snapshot e manifest com sha256, paths e modos; rejeitar segredo e path perigoso.
3. Calcular digest do manifest e congelar versão do job.
4. Acionar workflow_dispatch do sandbox pelo mecanismo existente.
5. Acompanhar prepare e verify; não declarar êxito pelo HTTP 202.
6. Conferir que prepare usou o jobId esperado e baixou snapshot autorizado.
7. Conferir instalação de dependências e scripts efetivamente detectados.
8. Capturar resultado individual de test/release:check/build/lint/typecheck, sem inferir checks ausentes.
9. Verificar digest do workspace e que resultado pertence ao snapshot aprovado.
10. Bloquear commit em qualquer falha, timeout, mismatch, script ausente ou runner sem recibo.
11. Após passed, verificar branch head, segredo, diff e autorização; publicar um único commit via Code Agent.
12. Registrar recibos; relatar commit e deploy separadamente.
13. Em timeout de UI, consultar job existente antes de reenviar dispatch.


6. CHECKS DE SEGURANÇA OBRIGATÓRIOS
Path traversal: rejeitar ../, caminhos absolutos, nomes perigosos, duplicatas e symlinks inesperados.
ZIP bombs: limitar tamanho descompactado, quantidade de arquivos, profundidade e taxa de expansão ANTES de unzip.
Supply chain: exigir lockfile quando viável; fixar versão de Node, action e imagem por digest; evitar npm install sem lock em projetos sensíveis.
Instalação: --ignore-scripts reduz scripts npm lifecycle, mas dependências ainda são código/dados não confiáveis; isolar instalação em runner descartável com permissões mínimas e egress controlado.
Runner: manter checkout sem persistir credenciais, evitar expor OIDC token a conteúdo do snapshot e usar permissions:{} no verify.
Docker: sem rede, sem privilégios, non-root, limites; considerar filesystem /workspace:rw como necessário para build, mas monitorar saídas e limitar escrita.
Segredos: nunca colocar GITHUB_TOKEN, chaves Netlify ou URLs assinadas em logs/artefatos de verificação.
Não confiar em resultados de testes criados pelo próprio código sem validação do runner e workflow.


7. RISCOS RESIDUAIS IDENTIFICADOS NO WORKFLOW ATUAL
R1 npm install/npm ci acontece no host do GitHub runner, fora do contêiner offline. Mitigação proposta: containerizar instalação em ambiente separado, sem credenciais, com egress allowlist e cache controlado.
R2 npm install sem lockfile permite resolução não determinística. Mitigação: exigir lockfile ou modo de risco explícito aprovado.
R3 actions/checkout@v4, setup-node@v4, upload-artifact@v4 e download-artifact@v4 usam tags, não SHA imutável. Mitigação: pinning por SHA revisado.
R4 node:22-bookworm é tag mutável. Mitigação: pin por digest e política de atualização.
R5 unzip -q direto no runner pode processar ZIP malicioso. Mitigação: inspeção de entradas, limites e extração segura.
R6 o diretório /workspace é montado rw, e scripts podem alterar fontes. Mitigação: digest pré/pós e política de outputs permitidos.
R7 verify timeout de 10 min e prepare de 3 min podem não bastar a projetos grandes. Mitigação: perfis explícitos e limites de custo, não timeout ilimitado.
R8 retention-days:1 reduz exposição, mas também reduz janela de auditoria. Mitigação: armazenar recibos/digests duráveis e logs sanitizados, não código sensível.
R9 a proteção real do app Netlify não é comprovada pelo workflow. Mitigação: homologar auth/visitor access antes de permitir dispatch privilegiado.
R10 testes locais/CI não provam comportamento no deploy. Mitigação: smoke autenticado e gate de release separado.
R11 suporte Node.js apenas. Mitigação: adapters futuros por stack, com isolamento equivalente e rollout separado.
Estes riscos são análise de código; não afirmam exploração ou incidente.


8. MATRIZ DE FALHAS E RECUPERAÇÃO
Snapshot ausente ou corrompido: fail closed; reconstruir a partir de versão aprovada, sem alterar digest silenciosamente.
Job expirado: não reutilizar token de worker; recuperar pelo estado persistido.
403/404 do GitHub Actions: verificar permissões/configuração; não criar token alternativo automaticamente.
429: backoff limitado e observável; não duplicar jobs.
Prepare falhou: distinguir OIDC/artefato/rede de falha do código.
Install falhou: dependências/lockfile/registry; não pular instalação.
Verify falhou: registrar script e exit code; bloquear commit.
Timeout: recuperar runId e verificar status real antes de retry.
Base SHA mudou: replanejar e reaprovar; nunca force push.
Resultado parcial: preservar logs sanitizados e estado, sem alegar passed.
Cancelamento: interromper novas fases; não desfaz commits já publicados.


9. NOVAS FUNÇÕES PROPOSTAS PARA O ZEUS PROXY
A. sandbox.plan: verificar compatibilidade da stack e estimar recursos sem dispatch.
B. sandbox.inspect: exibir scripts elegíveis e riscos de dependências.
C. sandbox.run: executar workflow com snapshot congelado e idempotência.
D. sandbox.attest: emitir recibo assinado/digest do runner com checks e imagem.
E. sandbox.compare: comparar dois snapshots em ambiente equivalente.
F. sandbox.cache_policy: gerenciar caches confiáveis por lockfile e versão.
G. sandbox.cancel: cancelar workflow com autorização e estado terminal.
H. sandbox.quarantine: isolar snapshot suspeito para revisão sem commit.
I. sandbox.profiles: Node básico, segurança reforçada, projeto grande, futuras stacks.
J. sandbox.release_gate: bloquear commit/deploy sem evidência e aprovação.
Interfaces futuras, NÃO implementadas por este manual.


10. BENEFÍCIOS DE ENGENHARIA
Menos commits quebrados; rastreabilidade por job; recuperação de timeouts; redução de custos por cache seguro; proteção contra vazamento de tokens; testes reproduzíveis por digest; seleção de checks por stack; separação entre CI e homologação de produção; relatórios de risco de dependências; melhor UX de progresso.
Não afirmar ganhos quantitativos sem benchmarks.


11. EXEMPLO PRÁTICO
Pedido: “Hefesto, corrija o bug e teste sem publicar até eu aprovar.”
Hefesto prepara roadmap e snapshot, registra sourceCommit, solicita aprovação para execução do job. Após aprovação do roadmap, o sandbox executa scripts presentes. Se npm test passa mas npm run build falha, resultado failed; nenhum commit. Se todos passam, publicar somente quando a autorização de commit prevista no fluxo estiver válida. Reportar scripts executados, runId, SHA e estado de deploy não verificado.
Pedido: “Audite dependências sem mudar código.” Produzir relatório read-only e proposta de sandbox; não disparar pipeline de escrita automaticamente.


12. TESTES DE ACEITAÇÃO ESPECIFICADOS
S01 workflow_dispatch exige job_id.
S02 permissions:{} por padrão no workflow.
S03 prepare usa checkout sem credenciais persistidas.
S04 verify tem permissions:{}.
S05 snapshot errado ou owner errado falha.
S06 manifest sha256 divergente falha.
S07 mais de 200 arquivos falha.
S08 mais de 12 MiB totais falha.
S09 arquivo acima de 2 MiB falha.
S10 .env e path traversal falham.
S11 modo de arquivo inválido falha.
S12 ZIP com entrada ../ é bloqueado antes de extração.
S13 ZIP bomb excede limites e é bloqueado.
S14 instalação usa --ignore-scripts.
S15 sem package.json falha.
S16 sem scripts elegíveis falha.
S17 scripts test/release:check/build/lint/typecheck existentes são executados.
S18 falha de qualquer script bloqueia commit.
S19 container usa --network none.
S20 container sem capabilities e sem new privileges.
S21 container aplica CPU/memória/PIDs.
S22 secrets não entram no verify.
S23 actions e imagem pinadas por SHA/digest após endurecimento.
S24 ausência de lockfile aplica política de risco.
S25 workspace alterado fora da política falha no attestation.
S26 timeout preserva runId e não duplica execução.
S27 erro de infraestrutura não é marcado como falha de código.
S28 resultado passed não equivale a deploy.
S29 branch head divergente bloqueia commit.
S30 um job gera no máximo um commit.
S31 artifact retention respeita prazo e recibos duráveis.
S32 cancelamento preserva trilha de auditoria.
S33 projetos não Node são recusados com motivo.
S34 relatório não expõe token, URL assinada ou segredo.
S35 smoke real com job autorizado confirma fluxo antes de status operational.
Esses 35 testes são requisitos futuros, não foram executados nesta etapa.


13. ORDEM DE IMPLEMENTAÇÃO SEGURA
Gate 0: proteção de acesso Netlify e escopo GitHub verificados.
Gate 1: preservar workflow existente; adicionar testes estáticos de segurança e verificação de ZIP.
Gate 2: pinning de Actions e imagem; política de lockfile e SBOM.
Gate 3: endurecer instalação de dependências, reduzir egress e privilégios.
Gate 4: attestation de snapshot, scripts e outputs; recibos duráveis.
Gate 5: recuperação idempotente e cancelamento observável.
Gate 6: smoke autenticado de ponta a ponta, monitoramento de custo e rollback.
Cada gate deve ser testado em staging; mudanças no workflow podem bloquear projetos existentes e precisam de plano de reversão.


14. INSTRUÇÕES PARA AGENTES EXTERNOS
Usar sandbox apenas quando existir job real e autorização válida. Confirmar snapshot, branch, scripts, runner, runId e recibos. Não alegar “sandbox offline” para o npm install no host. Não executar código não confiável em máquina com secrets. Se não houver ferramenta de dispatch, preparar plano de teste e declarar execução indisponível. O documento não concede acesso ao GitHub Actions.


RESULTADO DA ETAPA 06/20
MANUAL_166 ampliado com inventário do workflow real, fronteiras de confiança, playbook, riscos residuais, 10 interfaces futuras, 35 testes especificados e gates de implementação. Nenhum teste, commit, alteração de workflow ou deploy foi realizado.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
MANUAL_166 | STATUS: DOCUMENTED / AUDITED. Implementação, testes de runtime e produção NÃO verificados nesta auditoria.
Contrato operacional complementar: Comprovar isolamento real do runner, ausência de segredos, egress restrito, artefatos de teste, proveniência e limitação de npm install fora do sandbox.
Teste de aceite proposto (não executado): Job com token privilegiado ou rede não é classificado offline; falha de suite bloqueia merge.
Evidências exigidas antes de marcar VERIFIED: referência a commit/SHA atual, adapter e permissões reais, contratos de entrada/saída, logs ou receipts sem segredos, testes positivos e negativos, custo e rollback, revisão independente.
Classificação obrigatória: DOCUMENTED = manual existente; HYPOTHESIS = comportamento ainda não demonstrado; BLOCKED = ferramenta ou autorização ausente; VERIFIED apenas com evidência contemporânea. Documentação não instala skill, não altera runtime e não autoriza ações externas.
