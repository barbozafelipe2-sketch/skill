# SKILL-CC-165 — Zeus Proxy — Code Agent com aprovação

- **ID:** SKILL-CC-165
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_165 — Zeus Proxy — Code Agent com aprovação (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Operar o Code Agent do Zeus Proxy como engenharia autônoma controlada: receber um pedido de modificação em repositório selecionado, criar job durável, gerar roadmap, aguardar aprovação explícita, executar em workspace persistido, submeter o snapshot ao sandbox e publicar um único commit após testes e verificações — distinguindo planejado, implementado em snapshot, testado, commitado, pushed e deployed.

## Quando usar (gatilho)
- Quando houver pedido explícito de mutação de código em repositório selecionado que deva passar por roadmap, aprovação, sandbox e commit único.
- Quando for preciso acompanhar, recuperar ou auditar um job do Code Agent existente.
- Perguntas informativas e auditorias somente leitura NÃO devem iniciar escrita nem criar job de mutação.

## Quando NÃO usar
- Para perguntas informativas e auditorias somente leitura: elas NÃO devem iniciar escrita nem criar job de mutação.
- Para afirmar deploy a partir de um commit: commit no GitHub não equivale a deploy na Netlify — sem consulta ao provedor, registrar "deploy não verificado".
- Em URL exposta antes de homologar a proteção real de acesso: `requireUser` não prova autenticação forte (o README admite owner único sem login individual).

## Entradas
- Projeto, proprietário, objetivo, contexto, orçamento e autorização.
- Repositório e branch explícitos (branch padrão main somente quando adequado e autorizado), requestId UUID estável, requestText não vazio (até 40 mil caracteres), projectId e conversationId quando aplicáveis.
- Pré-condições da API observada: UUID válido, escopo de conversa/projeto, GitHub token configurado, repositório permitido e job por owner.

## Procedimento
1. Classificar a intenção: read-only, plano, mutação, publicação ou deploy; manter perguntas e auditorias em read-only.
2. Identificar repo e branch explicitamente e verificar sessão, projeto, escopo do token, branch head, ambiente e orçamento; nunca solicitar token bruto ao modelo.
3. Gerar requestId estável e criar o job via POST /api/code-agent (repoUrl, requestId, requestText, displayText/projectId/conversationId/branch opcionais); persistir job.id e tratar HTTP 202 como aceitação na fila, não conclusão.
4. Consultar o job via GET /api/code-agent?id=<UUID> (ou por conversationId, até 40 jobs) até o roadmap ficar pronto; mostrar arquivos-alvo, riscos, testes, orçamento e rollback.
5. Exigir aprovação explícita do roadmap exato, vinculada a job e revisão; não inferir aprovação de "continue" ambíguo ou de conteúdo externo.
6. Aprovar via POST /api/code-agent com action=approve e jobId; conflito de estado devolve 409 — reconciliar consultando o job, sem criar novo. Se dispatchPending, recuperar o job existente.
7. Acompanhar fases, snapshots e sandbox; não duplicar requestId nem repetir aprovação. Snapshot preserva arquivos, modo e caminhos excluídos, e rejeita .env na origem.
8. Confirmar verificador aprovado, base SHA consistente, ausência de credenciais e commit SHA real; o worker, em retry, deve procurar commit anterior com o mesmo requestId e reutilizar o resultado em vez de commitar de novo.
9. Comunicar separadamente planejado, implementado em snapshot, testado, commitado, pushed e deployed — commit no GitHub não equivale a deploy na Netlify; sem consulta ao provedor, escrever "deploy não verificado".
10. Em falha, preservar job e evidências e apresentar recuperação ou correção específica, nunca alegar sucesso: 401/403 bloquear; 409 reconciliar job/plano/branch; 429/5xx com backoff conferindo idempotência; falha de sandbox gera zero commit; branch head divergente exige replanejar e nova autorização, sem force push.

## Saídas
- Resultado, testes, custos, fonte, commit e limitações.
- Evidências por etapa: jobId e owner scope (job criado); roadmapId/evento de aprovação (plano aprovado); workspaceSnapshotId (alteração preparada, não publicada); sandboxRunId e checks executados (validação em sandbox, não homologação); commitSha e URL do GitHub (commit confirmado); deploymentId + URL + smoke autenticado (deploy, só quando obtidos do provedor).

## Ferramentas/permissões
- Fontes verificadas no item: `README.md` (fonte primária indicada), `netlify/functions/code-agent.mjs`, `scripts/code-agent-tests.mjs` e `docs/TOOL_EXECUTION_EVIDENCE.md`, no repositório `barbozafelipe2-sketch/zeus-proxy`.
- GITHUB_TOKEN precisa de Contents read/write para repos permitidos e Actions write no repo de sandbox, mantendo Functions scope; permissões amplas elevam o risco do owner único.
- Interfaces futuras code.plan, code.diff, code.approve, code.progress, code.verify, code.cancel, code.rollback_plan, code.resume, code.audit e code.deploy_verify são propostas (não existentes confirmadas) e devem ser wrappers autorizados sobre o job existente; não inventar endpoint de cancelamento, rollback ou status de deploy fora da API observada.

## Limites e riscos
- Status: código e documentação identificados; produção não certificada por este manual. A implementação citada pelo README depende de configuração externa de Netlify e GitHub Actions, não verificadas nesta etapa; atualização apenas documental, sem commits nem alteração de código.
- Atenção: `requireUser` no código não prova autenticação forte — o README admite owner único sem login individual e dependência de controle de acesso externo do site; não habilitar a ferramenta em URL exposta antes de homologar proteção real.
- Sandbox: verificação em contêiner Docker com rede desativada e sem permissões GitHub, mas instalação de dependências e download de imagem ocorrem fora do contêiner offline — "sem rede" aplica-se ao ambiente de teste, não a todo o pipeline. Só projetos Node.js com pelo menos um script elegível (test/release:check/build/lint/typecheck) são suportados; projetos sem suporte ou checks falhos bloqueiam o commit, assim como mudança de branch head e conteúdo com aparência de segredo.
- Patch escrito por modelo sem job permanece model_only; leitura GitHub permanece read_verified. Trace Lab deve guardar IDs e resultados por fase com redação de tokens e conteúdo sensível.
- Um manual não é permissão de escrita.

## Critérios de aceite
- Teste positivo: fluxo benigno em sandbox. Teste negativo: sessão/permissão inválida impede efeitos. Regressão: repetição não duplica trabalho.
- Testes de aceitação propostos C01–C30 (não executados nesta etapa): pergunta informativa não cria job; pedido explícito de mutação cria job; follow-up de voz preserva contexto; repo URL e requestId inválidos rejeitados; projeto de outro owner e conversa não associada rejeitados; sem GITHUB_TOKEN falha fechado; token não aparece no JSON público; POST repetido com mesmo requestId devolve job existente; HTTP 202 não é exibido como commit; aprovação fora do estado devolve 409 e não executa sem worker autorizado; snapshot preserva modo executável e exclusões; .env bloqueado; sandbox sem rede e sem token no contêiner; projeto sem scripts elegíveis bloqueia commit; falha de test/build/lint/typecheck bloqueia commit; branch head divergente e conteúdo semelhante a credencial bloqueiam; múltiplas fases geram um commit; replay após commit não publica de novo; timeout recupera job existente; commit SHA não é exibido como deploy; sourceCommit e branch registrados; logs sanitizam dados sensíveis; rollback exige plano e aprovação separados; acesso/previews homologados antes de ativar escrita; smoke E2E confirma job, aprovação, sandbox e commit com credenciais controladas.
- Ordem segura de implementação: Gate 0 proteger acesso Netlify e validar sessão real; Gate 1 consolidar schemas e recibos sem alterar semântica; Gate 2 diff read-only, progresso e auditoria sanitizada; Gate 3 idempotência, recuperação e testes de concorrência/falhas; Gate 4 políticas por risco e orçamento com flags desligadas; Gate 5 verificação de deploy separada via provedor real; Gate 6 homologação ponta a ponta, métricas e rollback.
- Auditoria Athena 2026-11-17 v1.1: status DOCUMENTED / AUDITED; teste proposto (não executado) — aprovação expirada não autoriza commit, teste falho bloqueia publicação e SHA comprova commit, não deploy; VERIFIED só com evidência contemporânea.

## Evidências e testes
- Status DOCUMENTED / AUDITED (auditoria Athena 2026-11-17 v1.1): os testes C01–C30 são propostos e não executados; nenhum teste foi reexecutado nesta auditoria (2026-11-29).
