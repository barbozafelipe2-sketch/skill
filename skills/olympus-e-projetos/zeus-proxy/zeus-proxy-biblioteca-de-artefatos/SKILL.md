# SKILL-CC-172 — Zeus Proxy — Biblioteca de artefatos

- **ID:** SKILL-CC-172
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_172 — Zeus Proxy — Biblioteca de artefatos (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Criar, revisar, armazenar, recuperar, anexar e excluir artefatos reais (imagem e documento) com persistência, proprietário e recibo após gravação — separando cada estado com evidência: texto do modelo não é arquivo, blob gravado não é linha de banco persistida, e link retornado não prova que o download funciona.

## Quando usar (gatilho)
- Pedido de gerar relatório PDF, planilha, apresentação, DOCX, CSV, MD, HTML ou ZIP dentro de um projeto/conversa.
- Editar um HTML anterior gerando nova versão, anexar um artefato ao chat para análise, localizar um arquivo na biblioteca ou apagar um artefato.
- Falha parcial na geração/persistência e é preciso informar o estágio exato e o próximo passo seguro.

## Quando NÃO usar
- Para afirmar que um artefato está entregue só pelo texto do modelo ou pelo link retornado: texto não é arquivo, blob gravado não é linha de banco persistida e link não prova que o download funciona — a entrega exige inserção confirmada no DB e, idealmente, download verificado.
- Para editar PDF/DOCX/PPTX/XLSX existentes: só HTML tem endpoint de revisão; os demais formatos exigem gerar um novo artefato e relacionar a origem em metadata/provenance.

## Entradas
- Proprietário, projeto, conversa, objetivo, formato pretendido e nível de sensibilidade do conteúdo.
- Conteúdo estruturado (distinguir texto de payload workbook tipado para XLSX).
- Autorização do owner e escopo de projeto/conversa válidos; pedido explícito para exclusão.

## Procedimento
1. Inspecionar a implementação: `netlify/functions/artifacts.mjs` (GET/POST/DELETE /api/artifacts), `_shared/artifact.mjs` (stageArtifact, stageBinaryArtifact, buildArtifact), `artifact-revise.mjs`, `artifact-attach.mjs` e `_shared/storage.mjs` (blob_gc_queue, storageHealth).
2. Gerar: validar autorização, owner, escopo e rate limit ('artifact') antes de trabalho caro; preparar conteúdo, aplicar limites (conteúdo POST até 120000 caracteres antes da validação por formato; title até 140) e sanitizar nomes.
3. Produzir bytes pelo conversor do formato aceito em POST /api/artifacts (pdf padrão, docx, pptx, xlsx, csv, md, html, zip) e validar a estrutura: PDF com ao menos uma página (pdf-lib), XLSX com validateWorkbook/readback (ExcelJS), ZIP com assertSafeZip/verifyZipEntries (JSZip); para DOCX/PPTX, recomendar smoke de abertura/renderização.
4. Persistir: staging em blobStore('olyhub-artifacts') com chave owner/UUID/filename; inserir registro em artifacts com blob_key, MIME, size, version, metadata e provenance. Se o DB falhar, apagar o blob staged; se a limpeza falhar, registrar em blob_gc_queue.
5. Entregar: retornar artifactId e downloadUrl (/api/artifact-download?id=<artifactId>) somente após inserção confirmada; opcionalmente verificar download autenticado e hash antes de dizer "pronto para entrega". Trace Lab registra tipo, ID, bytes, hash, status, toolId e verificação, sem conteúdo confidencial.
6. Listar/recuperar: GET /api/artifacts?projectId=<UUID>&limit=&before= — padrão 60, máximo 100, cursor por created_at+id, hasMore/nextCursor; sem projectId, só artefatos pessoais (project_id IS NULL). Se um arquivo criado não aparece, conferir escopo, cursor, DB e storage antes de recriar; não buscar silenciosamente em outro projeto.
7. Revisar: somente HTML via POST /api/artifact-revise {parentArtifactId, content} (content de 1 a 120000 caracteres, parent do owner com type='html'); cria novo blob e nova linha com parent_artifact_id e version=parent.version+1, herdando project/conversation do original e preservando o original. Para PDF/DOCX/PPTX/XLSX, regenerar novo artefato e relacionar a origem em metadata/provenance — não inventar endpoint de edição desses formatos.
8. Anexar: POST /api/artifact-attach {artifactId, projectId?, conversationId?} exige correspondência exata do project_id original (senão ARTIFACT_SCOPE_MISMATCH) e limite de 4 MiB antes e depois de carregar o blob; copia bytes para olyhub-files com chave nova, insere linha em files, registra extractable/extractionStatus/truncated/sourceArtifactId/sourceArtifactVersion e devolve downloadUrl/previewUrl quando extraível; em falha de DB, remove a cópia ou enfileira GC.
9. Excluir: somente com pedido explícito — DELETE /api/artifacts {id} em transação enfileira o blob_key em blob_gc_queue e remove a linha; drainBlobGc tenta apagar os bytes com backoff e máximo de 8 tentativas. ok:true confirma exclusão do registro, não apagamento instantâneo de cópias, caches, backups ou anexos derivados (anexo é objeto independente, com política própria).
10. Reportar por estados, sem fundi-los: REQUESTED → VALIDATING → GENERATING → BYTES_VALIDATED → BLOB_STAGED → DB_SAVED → DOWNLOAD_VERIFIED → DELIVERED; falhas como INVALID_INPUT, GENERATION_FAILED, OUTPUT_INVALID, STORAGE_FAILED, DB_FAILED, DOWNLOAD_FAILED, CLEANUP_PENDING. Para jobs longos, usar executionId/checkpoint em vez de repetir geração paga em retry de UI.

## Saídas
- Artefato persistido com artifactId, type, mimeType, version e downloadUrl (após DB confirmado), ou nova revisão HTML, anexo de conversa, ou exclusão registrada com status de cleanup.
- Recibo para Poseidon anunciar conclusão: {artifactId, type, mimeType, version, downloadUrl, validationStatus, executionId}.

## Ferramentas/permissões
- Endpoints /api/artifacts, /api/artifact-revise, /api/artifact-attach e /api/artifact-download citados no item; blob stores olyhub-artifacts e olyhub-files.
- Bibliotecas citadas: pdf-lib, docx, pptxgenjs, ExcelJS, JSZip.
- Segredos server-side, escopo por projeto; auth server-side real e isolamento owner/projeto antes de expor downloads (não confiar só no UUID).
- Interfaces futuras citadas como proposta (artifact.plan/generate/inspect/verify/preview/revise/diff/attach_plan/cleanup_status/audit) — não são endpoints existentes.

## Limites e riscos
- Status do item: código/documentação identificados; a inspeção do repositório não certifica ambiente Netlify, banco, blobs ou comportamento publicado.
- stageBinaryArtifact suporta bytes de executores específicos, mas POST /api/artifacts não aceita qualquer MIME — só os formatos listados.
- Não prometer fidelidade editorial complexa, cálculo de fórmulas no Excel (readback estrutural não garante cálculo) ou segurança de HTML só por produzir bytes válidos; HTML e ZIP são formatos de maior risco (sanitização/CSP; path traversal, symlinks, zip bombs).
- Provenance listada é sanitizada (provider, model, toolId, generator, variant, providerFamily); campos futuros como sha256/downloadVerifiedAt não devem ser afirmados como existentes; generator='olyhub' não comprova QA visual.
- Risco de concorrência em revisões: duas revisões do mesmo parent podem calcular o mesmo próximo número de versão sem restrição adicional.
- Os 35 testes A01–A35 são especificados, não executados nesta etapa.

## Critérios de aceite
- Checklist derivado dos testes/QA do item: GET exige owner e valida UUID/ownership; paginação por cursor consistente e cursor inválido retorna 400; POST rejeita formato não suportado e conteúdo vazio, aplica limites e sanitiza filename; PDF abre com páginas, DOCX abre com headings, PPTX abre sem sobreposição crítica, XLSX valida estrutura/readback, CSV previne formula injection (=,+,-,@), ZIP rejeita path traversal e zip bomb; blob staged antes da linha DB e falha de DB limpa blob ou agenda GC; resposta 201 contém artifactId e downloadUrl; download exige autorização real; revisão HTML preserva parent e escopo e rejeita formato não HTML; attachment rejeita cross-project, aplica 4 MiB e não declara extração completa se truncada; DELETE exige owner/confirmação, enfileira GC e GC reporta pending/falhas; provenance não revela segredos; retry usa idempotência ou detecta duplicatas; smoke real gera, lista, baixa, revisa HTML, anexa e exclui em staging protegido. Teste de aceite da auditoria: arquivo inexistente não recebe link; leitura de projeto alheio retorna negação.

## Evidências e testes
- Status DOCUMENTED: os 35 testes A01–A35 são especificados, não executados, e a inspeção do repositório não certifica o ambiente Netlify, o banco ou os blobs; nenhum teste foi reexecutado nesta auditoria (2026-11-29).
