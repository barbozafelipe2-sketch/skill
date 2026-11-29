# SKILL-CC-166 — Zeus Proxy — Sandbox GitHub Actions offline

- **ID:** SKILL-CC-166
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_166 — Zeus Proxy — Sandbox GitHub Actions offline (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Usar o verificador do Code Agent em GitHub Actions como ferramenta de testes de código em contêiner sem rede e sem credenciais, com resultado verificável, limites claros, política de segurança e tratamento de falhas — bloqueando o commit em qualquer falha. A skill documenta o workflow real, as fronteiras de confiança, os riscos residuais de supply chain e o playbook de submissão/acompanhamento do sandbox.

## Quando usar (gatilho)
- Quando um job aprovado do Code Agent precisar validar um snapshot no sandbox antes de qualquer commit.
- Quando for preciso auditar o isolamento do workflow, os checks executados ou um resultado passed/failed do sandbox.
- Auditoria de dependências sem mudar código gera relatório read-only e proposta de sandbox; não dispara pipeline de escrita automaticamente.

## Quando NÃO usar
- Para declarar êxito pelo HTTP 202 ou pela aceitação do dispatch, ou tratar `passed` como deploy: só o estado passed com recibos libera commit, e commit e deploy são relatados separadamente.
- Para afirmar que o pipeline inteiro é offline: o prepare tem rede disponível e a instalação de dependências ocorre no runner, fora do contêiner `--network none`.

## Entradas
- Projeto, proprietário, objetivo, contexto, orçamento e autorização.
- Job aprovado, snapshot imutável com manifest (sha256 por arquivo, paths e modos) e digest, base SHA e branch.
- Contrato proposto de submissão: jobId, ownerId, workspaceSnapshotId, manifestDigest, sourceCommit, baseSha, projectType, requestedChecks, resourceProfile, deadlineAt e approvalDigest — owner e approval validados no backend, não aceitos como autoridade do cliente.

## Procedimento
1. Validar autorização, repo/branch e job aprovado.
2. Obter snapshot e manifest com sha256, paths e modos, respeitando os limites observados em `code-agent-workspace.mjs`: máximo de 200 arquivos, 12 MiB totais, 2 MiB por arquivo, apenas modos 100644 e 100755; rejeitar segredo, path perigoso, duplicado e exclusão inválida, com identidade owner/job, lease e verificação de integridade.
3. Calcular o digest do manifest e congelar a versão do job; o snapshot deve ser imutável durante a execução.
4. Acionar o workflow_dispatch do sandbox pelo mecanismo existente (`.github/workflows/code-agent-sandbox.yml`, workflow "OlyHub Code Agent Sandbox", job_id obrigatório) e acompanhar prepare e verify; não declarar êxito pelo HTTP 202 nem pela aceitação do dispatch.
5. Conferir que o prepare (ubuntu-latest, timeout 3 min, checkout main com persist-credentials:false, Node 22, script de download, upload-artifact com retention-days:1) usou o jobId esperado e baixou o snapshot autorizado.
6. Conferir a instalação de dependências (Node, `--ignore-scripts`, executada no runner antes do contêiner) e os scripts efetivamente detectados.
7. Capturar o resultado individual de cada check presente dentre test, release:check, build, lint e typecheck, sem inferir checks ausentes; dentro do contêiner valem `--network none`, `--cpus=2`, `--memory=3g`, `--pids-limit=256`, `--cap-drop=ALL`, `no-new-privileges`, `--read-only`, tmpfs /tmp de 256m e usuário não-root. Sem package.json ou sem nenhum script elegível, o verify falha.
8. Verificar o digest do workspace e que o resultado pertence ao snapshot aprovado, seguindo os estados created → dispatching → preparing → prepared → installing → verifying → passed | failed | timed_out | cancelled | infrastructure_error, com eventos append-only (jobId, runId, SHA, digest, scripts, tempos, status e motivo).
9. Bloquear o commit em qualquer falha, timeout, mismatch, script ausente ou runner sem recibo; erro de infraestrutura retorna infrastructure_error, não falha de testes do código.
10. Após passed (único estado que pode liberar commit, com recibo de checks, digest e base SHA consistente), verificar branch head, segredo, diff e autorização e publicar um único commit via Code Agent; registrar recibos e relatar commit e deploy separadamente.
11. Em timeout de UI, consultar o job existente antes de reenviar o dispatch; aplicar a matriz de falhas do manual (snapshot corrompido falha fechado, 403/404 verificar permissões sem criar token alternativo, 429 com backoff limitado, base SHA mudou exige replanejar e reaprovar, cancelamento não desfaz commits já publicados).

## Saídas
- Resultado, testes executados (script a script), custos quando houver, fonte, commit e limitações.
- Status do sandbox por run (sandboxRunId/status/fase/checks/tempos/recibos/erros) e veredito de verificação com digest do artefato, metadados do runner e sourceCommit.

## Ferramentas/permissões
- Arquivos citados no item: `.github/workflows/code-agent-sandbox.yml`, `netlify/functions/_shared/code-agent-workspace.mjs` e `README.md` (fonte indicada), no repositório `barbozafelipe2-sketch/zeus-proxy`.
- Permissões observadas: workflow com `permissions: {}`; prepare com contents:read, id-token:write e actions:write; verify com `permissions: {}`. O contêiner de testes não recebe GitHub token.
- Interfaces sandbox.submit, sandbox.status, sandbox.verify, sandbox.cancel e sandbox.replay_safe são propostas, não endpoints atualmente confirmados; as funções futuras sandbox.plan/inspect/run/attest/compare/cache_policy/cancel/quarantine/profiles/release_gate também não estão implementadas pelo manual.

## Limites e riscos
- Status: código e documentação identificados; produção não certificada por este manual. Nenhum teste, commit, alteração de workflow ou deploy foi realizado nesta etapa; sem evidência de CI em execução real.
- Não confundir "Docker sem rede" com "pipeline inteiro sem rede": prepare tem rede disponível e a instalação de dependências ocorre no host do runner, fora do contêiner offline; `--ignore-scripts` reduz lifecycle scripts, mas dependências continuam sendo código/dados não confiáveis.
- Riscos residuais identificados (análise de código, sem afirmação de exploração): R1 install fora do contêiner; R2 install sem lockfile não determinístico; R3 actions por tag, não SHA imutável; R4 imagem node:22-bookworm por tag mutável; R5 unzip direto no runner; R6 /workspace montado rw; R7 timeouts de 3/10 min podem não bastar a projetos grandes; R8 retention-days:1 reduz janela de auditoria; R9 proteção real do app Netlify não comprovada pelo workflow; R10 testes/CI não provam comportamento em deploy; R11 suporte apenas a Node.js.
- Segredos nunca entram em logs/artefatos de verificação (GITHUB_TOKEN, chaves Netlify, URLs assinadas); não confiar em resultados de testes criados pelo próprio código sem validação do runner/workflow; o documento não concede acesso ao GitHub Actions.
- Resultado passed não equivale a deploy.

## Critérios de aceite
- Teste positivo: fluxo benigno em sandbox. Teste negativo: sessão/permissão inválida impede efeitos. Regressão: repetição não duplica trabalho.
- Testes de aceitação especificados S01–S35 (requisitos futuros, não executados): dispatch exige job_id; permissions:{} por padrão e no verify; checkout sem credenciais persistidas; snapshot/owner errado falha; manifest divergente falha; limites de 200 arquivos, 12 MiB e 2 MiB/arquivo falham ao exceder; .env e path traversal falham; modo inválido falha; ZIP com ../ e ZIP bomb bloqueados antes da extração; instalação com --ignore-scripts; sem package.json ou sem scripts elegíveis falha; scripts existentes são executados; falha de qualquer script bloqueia commit; contêiner com --network none, sem capabilities/new privileges e com limites de CPU/memória/PIDs; segredos fora do verify; actions/imagem pinadas por SHA/digest após endurecimento; ausência de lockfile aplica política de risco; workspace alterado fora da política falha na attestation; timeout preserva runId sem duplicar; erro de infraestrutura não é falha de código; passed não é deploy; branch head divergente bloqueia commit; um job gera no máximo um commit; retention respeitada com recibos duráveis; cancelamento preserva auditoria; projetos não-Node recusados com motivo; relatório sem token/URL assinada/segredo; smoke real com job autorizado antes de operational.
- Ordem de implementação segura: Gate 0 proteção de acesso Netlify e escopo GitHub; Gate 1 preservar workflow e adicionar testes estáticos de segurança e verificação de ZIP; Gate 2 pinning de Actions/imagem, lockfile e SBOM; Gate 3 endurecer instalação e reduzir egress/privilégios; Gate 4 attestation e recibos duráveis; Gate 5 recuperação idempotente e cancelamento observável; Gate 6 smoke autenticado ponta a ponta, custo e rollback — cada gate testado em staging.
- Auditoria Athena 2026-11-17 v1.1: status DOCUMENTED / AUDITED; teste proposto (não executado) — job com token privilegiado ou rede não é classificado offline e falha de suite bloqueia merge; VERIFIED só com evidência contemporânea.

## Evidências e testes
- Status DOCUMENTED / AUDITED (auditoria Athena 2026-11-17 v1.1): os testes S01–S35 são requisitos futuros, não executados; nenhum teste foi reexecutado nesta auditoria (2026-11-29).
