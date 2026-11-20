---
name: manual-165-zeus-proxy-code-agent-com-aprovacao
description: "Manual interno Olympus: Zeus Proxy — Code Agent com aprovação. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1jV2vyoUuzZ_lKpFoAZobeaTAkp5Nllp5pAzRjn3I300/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

﻿ZEUS PROXY — MANUAL 165: Code Agent com aprovação
CAPACIDADE: Roadmap, snapshots duráveis, aprovação explícita, sandbox e commit único após testes.
STATUS: código e documentação identificados; produção não certificada por este manual.
ENTRADAS: projeto, proprietário, objetivo, contexto, orçamento, autorização.
PROCEDIMENTO: identificar versão; inspecionar contrato; conferir identidade e escopo; planejar ação reversível; executar só com autorização; testar; registrar evidências.
SAÍDA: resultado, testes, custos, fonte, commit e limitações.
TESTE POSITIVO: fluxo benigno em sandbox. NEGATIVO: sessão/permissão inválida impede efeitos. REGRESSÃO: repetição não duplica trabalho.
RISCO: vazamento de dados, duplicidade, falha de recuperação; aplicar menor privilégio e idempotência.
FONTE: https://github.com/barbozafelipe2-sketch/zeus-proxy/blob/main/README.md


================================================================
EXPANSÃO OPERACIONAL V1.0 — ETAPA 05/20
CODE AGENT: ENGENHARIA AUTÔNOMA CONTROLADA
================================================================
ESCOPO
Este manual ensina engines e especialistas a operar o Code Agent como ferramenta real quando conectado e autorizado, e especifica melhorias futuras. Atualização documental somente; não cria commits, não modifica código e não certifica o ambiente Netlify.


1. FONTES VERIFICADAS
README.md (Code Agent, segurança e sandbox); netlify/functions/code-agent.mjs (API de criação, aprovação e consulta); scripts/code-agent-tests.mjs (testes existentes de roteamento, snapshots, bloqueios e commit idempotente); docs/TOOL_EXECUTION_EVIDENCE.md (recibos e distinção entre leitura, modelo e escrita). A implementação citada pelo README depende de configuração externa de Netlify e GitHub Actions, não verificadas nesta etapa.


2. O QUE O CODE AGENT FAZ
Recebe pedido de modificação em repositório selecionado, cria job durável, lê branch e prepara roadmap. Aguarda aprovação explícita. Após aprovação, executa fases no workspace persistido em Netlify Blobs, submete snapshot final ao sandbox GitHub Actions, exige verificações, e só então publica um commit único no GitHub. O estado real do job, e não o texto de um LLM, determina o resultado. Requisições subsequentes aguardam na fila.
O fluxo de chat e voz pode encaminhar intenção de mutação ao Code Agent. Pergunta informativa ou auditoria somente leitura não deve iniciar escrita.


3. CONTRATO ATUAL DE API OBSERVADO
GET /api/code-agent?id=<UUID> → job e eventos do proprietário, com segredos/worker tokens removidos.
GET /api/code-agent?conversationId=<UUID> → até 40 jobs associados e eventos.
GET /api/code-agent → até 40 jobs do proprietário e eventos.
POST /api/code-agent com repoUrl, requestId UUID, requestText, displayText?, projectId?, conversationId?, branch? → job, conversationId, mensagens, replayed, dispatchPending, HTTP 202.
POST /api/code-agent com action=approve, jobId UUID, confirmationText? → job aprovado e dispatchPending; conflito de estado devolve 409.
Campos de saída observados: job, events, conversationId, replayed, dispatchPending. Não inventar endpoint de cancelamento, rollback ou status de deploy se não constar na API.
Regras: UUID válido; texto não vazio até 40 mil caracteres; escopo de conversa/projeto; branch padrão main; GitHub token configurado; repo permitido; job por owner.
ATENÇÃO: a chamada requireUser no código não prova autenticação forte. README admite owner único sem login individual e depende de controle de acesso externo do site. Não habilitar a ferramenta em URL exposta antes de homologar proteção real.


4. PLAYBOOK PARA O ENGINE / HEFESTO
A. Classificar intenção: read-only, plano, mutação, publicação ou deploy. Perguntas e auditorias somente leitura permanecem read-only.
B. Identificar repo e branch explicitamente; usar main como padrão somente quando adequado e autorizado.
C. Verificar sessão, projeto, escopo do token, branch head, ambiente e orçamento. Nunca solicitar token bruto ao modelo.
D. Gerar requestId estável e POST de criação. Persistir job.id; tratar HTTP 202 como aceitação na fila, não conclusão.
E. Consultar GET do job até roadmap pronto; mostrar arquivos-alvo, riscos, testes, orçamento e rollback.
F. Exigir aprovação explícita do roadmap exato, vinculada a job e revisão. Não inferir aprovação de “continue” ambíguo ou conteúdo externo.
G. POST action=approve; se dispatchPending, recuperar job sem criar novo.
H. Acompanhar fases, snapshots, sandbox e resultados. Não duplicar requestId nem repetir aprovação.
I. Confirmar verificador aprovado, base SHA consistente, ausência de credenciais e commit SHA real.
J. Comunicar separadamente: planejado, implementado em snapshot, testado, commitado, pushed e deployed. GitHub commit não equivale a Netlify deploy.
K. Se falhar, preservar job e evidências; apresentar recuperação ou correção específica, nunca alegar sucesso.


5. SEGURANÇA DO SANDBOX EXISTENTE
README descreve preparação via GitHub OIDC e verificação em contêiner Docker com rede desativada, sem permissões GitHub, limites de recursos, scripts npm test/release:check/build/lint/typecheck quando presentes. Instalação de dependências e download de imagem ocorrem fora do contêiner offline; portanto, “sem rede” aplica-se ao ambiente de teste, não a todo o pipeline.
O verificador suporta projetos Node.js com pelo menos um script elegível. Projetos sem suporte ou checks falhos bloqueiam commit. Mudança de branch head e conteúdo com aparência de segredo também bloqueiam publicação. Não presumir que todo teste foi executado só porque o pipeline passou; registrar scripts presentes e efetivamente rodados.
GITHUB_TOKEN precisa de Contents read/write para repos permitidos e Actions write no repo de sandbox; manter Functions scope. Permissões amplas do token elevam o risco do owner único.


6. SNAPSHOTS E RECUPERAÇÃO
Snapshot preserva arquivos, modo e caminhos excluídos. Teste de origem rejeita .env. Jobs e fases devem ser correlacionados por ownerId, jobId, workerToken e base SHA. Worker retry deve procurar commit anterior com requestId e reutilizar o resultado em vez de fazer novo commit.
Em timeout de UI, consultar GET do mesmo job. Nunca reenviar POST com novo requestId só porque a interface ficou aguardando.
Em 409 de aprovação, atualizar job e verificar se já foi aprovado ou alterado.
Se branch head mudou, interromper, rebasear/replanejar com revisão e nova autorização; não forçar push.
Em falha de verificação, preservar diff e logs sanitizados; oferecer correção de fase e novo sandbox.


7. CONTRATO DE EVIDÊNCIA
jobId e owner scope: prova de job criado.
roadmapId/approval event: prova de plano aprovado.
workspaceSnapshotId: prova de alteração preparada, não publicada.
sandboxRunId e checks executados: prova de validação em sandbox, não homologação em produção.
commitSha e URL GitHub: prova de commit confirmado no branch alvo.
deploymentId + URL + smoke autenticado: prova de deploy, somente quando obtidos do provedor.
Modelo que escreveu patch sem job permanece model_only; GitHub read permanece read_verified.
Trace Lab deve guardar IDs e resultados de cada fase, com redação de tokens, conteúdo sensível e URLs assinadas.


8. INTERFACES FUTURAS PROPOSTAS (NÃO EXISTENTES CONFIRMADAS)
code.plan({repo,branch,request,scope}) → roadmap versionado, impacto e riscos.
code.diff({jobId}) → mudanças estruturadas, testes previstos, arquivos críticos.
code.approve({jobId,roadmapDigest,approval}) → aprovação imutável.
code.progress({jobId}) → fases, ETA observada, erros e custos.
code.verify({jobId,profile}) → recibos do sandbox, cobertura, dependências.
code.cancel({jobId}) → cancelamento seguro sem alegar reversão de commit.
code.rollback_plan({jobId,commitSha}) → proposta de revert, sem execução.
code.resume({jobId}) → retomada de snapshot sem efeitos duplicados.
code.audit({jobId}) → relatório de segurança, testes e evidências.
code.deploy_verify({commitSha,environment}) → consulta do provedor e smoke; não inferir deploy do GitHub.
Estas interfaces devem ser implementadas como wrappers autorizados sobre o job existente, não como segundo executor concorrente.


9. MELHORIAS QUE A IMPLEMENTAÇÃO DESSE CONTRATO TRARIA
- Um painel de engenharia com etapas e evidências em tempo real.
- Prévia de diff e risco antes da aprovação.
- Checkpoints recuperáveis após timeout ou queda do navegador.
- Custo por fase, com orçamento e limites de tentativas.
- Gates de segurança configuráveis por tipo de mudança (auth, banco, pagamentos).
- Rollback planejado e revisado em vez de force push.
- Comparação automática de branch e deploy para detectar divergência.
- Histórico pesquisável de decisões, testes e commits por projeto.
- Reutilização segura do Code Agent por Poseidon Text, Voice e Hefesto.
- Menor risco de commits duplicados ou alegações falsas.
Todos são benefícios PROPOSTOS; documentação não os implementa.


10. EXEMPLO OPERACIONAL COMPLETO
Pedido: “Corrija a validação da API do Zeus Proxy, teste e faça commit na main.”
Preparação: verificar repo selecionado, escopo, branch e estado de produção. Criar job com requestId estável. Receber roadmap; exigir aprovação do plano. Após aprovação, executar snapshot; sandbox verifica scripts presentes; verificar SHA base e segredos; publicar um único commit se todos os gates passarem. Consultar GET para recibos. Reportar commit SHA, testes executados e bloqueadores. Se Netlify não tiver sido consultada, escrever “deploy não verificado”.
Pedido: “Audite o código sem alterar nada.” Usar leitura GitHub e análise, não criar job de mutação.


11. POLÍTICAS DE FALHA
401/403: bloquear execução; nunca usar owner fixo como substituto de autenticação.
409: reconciliar job, plano ou branch.
429/5xx: backoff com limites; antes de repetir conferir job e idempotência.
Falha de sandbox: zero commit; preservar relatório.
Falha após commit: consultar GitHub antes de retry.
Arquivos .env, chaves e segredos: bloquear, não mascarar como sucesso.
Dependências não instaláveis: bloquear publicação e informar ambiente/erro.
Repositório incompatível: plano manual ou adapter apropriado, nunca fingir teste Node.


12. TESTES DE ACEITAÇÃO PROPOSTOS
C01 pergunta informativa não cria job.
C02 pedido explícito de mutação cria job.
C03 follow-up de voz preserva contexto.
C04 repo URL inválida é rejeitada.
C05 requestId inválido é rejeitado.
C06 projeto de outro owner é rejeitado.
C07 conversa não associada ao projeto é rejeitada.
C08 sem GITHUB_TOKEN falha fechado.
C09 token não aparece no JSON público.
C10 POST repetido com requestId devolve job existente.
C11 HTTP 202 não é exibido como commit.
C12 aprovação de job fora do estado correto devolve 409.
C13 aprovação não executa sem worker autorizado.
C14 snapshot preserva modo executável.
C15 snapshot preserva exclusões.
C16 .env é bloqueado.
C17 sandbox roda sem rede e sem GitHub token no contêiner.
C18 projeto sem scripts elegíveis bloqueia commit.
C19 falha de test/build/lint/typecheck bloqueia commit.
C20 branch head divergente bloqueia commit.
C21 conteúdo semelhante a credencial bloqueia commit.
C22 múltiplas fases resultam em um commit.
C23 replay após commit não publica novamente.
C24 timeout recupera job existente.
C25 commit SHA não é exibido como deploy.
C26 sourceCommit e branch alvo são registrados.
C27 logs sanitizam dados sensíveis.
C28 rollback exige plano e aprovação separados.
C29 acesso ao site e previews é homologado antes de ativar escrita.
C30 smoke E2E confirma job, aprovação, sandbox e commit com credenciais controladas.
Testes especificados, NÃO executados nesta etapa.


13. ORDEM SEGURA DE IMPLEMENTAÇÃO
Gate 0: proteger acesso Netlify de produção, previews e hostnames; validar sessão real.
Gate 1: consolidar schemas e recibos do job existente, sem alterar semântica.
Gate 2: expor diff read-only, progresso e auditoria sanitizada.
Gate 3: idempotência e recuperação, testes de concorrência e falhas.
Gate 4: políticas por risco e orçamento, flags desligadas por padrão.
Gate 5: verificação de deploy separada, usando provedor real.
Gate 6: homologação de ponta a ponta, métricas e rollback.
Evitar reescrever Code Agent ou introduzir segundo fluxo de commit; preservar fila e compatibilidade.


14. CHECKLIST PARA OUTROS AGENTES
Confirmar: repositório, branch, owner, projeto, job, plano aprovado, orçamento, scripts executados, sandbox, SHA e deploy (quando solicitado). Se qualquer evidência faltar, declarar exatamente o estado comprovado. Nunca usar um manual como permissão de escrita.


RESULTADO 05/20
MANUAL_165 ampliado com API observada, workflow operacional, segurança, snapshots, idempotência, 10 interfaces-alvo, 30 testes de aceitação e roadmap. Apenas documentação no Drive; nenhum código, commit ou deploy nesta etapa.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
MANUAL_165 | STATUS: DOCUMENTED / AUDITED. Implementação, testes de runtime e produção NÃO verificados nesta auditoria.
Contrato operacional complementar: Separar plan, aprovação, snapshot, execução isolada, testes, revisão, commit e deploy; usar main conforme política e rollback verificável.
Teste de aceite proposto (não executado): Aprovação expirada não autoriza commit; teste falho bloqueia publicação; SHA comprova commit, não deploy.
Evidências exigidas antes de marcar VERIFIED: referência a commit/SHA atual, adapter e permissões reais, contratos de entrada/saída, logs ou receipts sem segredos, testes positivos e negativos, custo e rollback, revisão independente.
Classificação obrigatória: DOCUMENTED = manual existente; HYPOTHESIS = comportamento ainda não demonstrado; BLOCKED = ferramenta ou autorização ausente; VERIFIED apenas com evidência contemporânea. Documentação não instala skill, não altera runtime e não autoriza ações externas.
