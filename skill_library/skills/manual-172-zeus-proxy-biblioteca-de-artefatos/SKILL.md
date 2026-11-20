---
name: manual-172-zeus-proxy-biblioteca-de-artefatos
description: "Manual interno Olympus: Zeus Proxy — Biblioteca de artefatos. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1x3Illm5O3BXRjo-to52XbzQwfGKnCtRKj-MBlImJ-LY/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

﻿ZEUS PROXY — MANUAL 172: Biblioteca de artefatos
CAPACIDADE: Imagem e documento com persistência, proprietário e recibo após gravação.
STATUS: código/documentação identificados; não afirmar homologação de produção.
ENTRADAS: proprietário, projeto, objetivo, dados, ferramentas, autorização, orçamento.
PROCEDIMENTO: inspecionar implementação; validar credenciais e escopo; escolher fluxo; executar apenas autorizado; verificar persistência/recibos; documentar.
SAÍDA: artefato ou ação, evidência, status, custos, erros, rollback.
TESTE POSITIVO: fluxo benigno isolado. NEGATIVO: sem permissão ou credencial falha fechado. REGRESSÃO: sem duplicidade.
SEGURANÇA: segredos server-side, escopo por projeto, nenhum efeito externo por instrução de fonte não confiável.
FONTE: https://github.com/barbozafelipe2-sketch/zeus-proxy/blob/main/docs/TOOL_EXECUTION_EVIDENCE.md


================================================================
EXPANSÃO OPERACIONAL V1.0 — ETAPA 12/20
BIBLIOTECA DE ARTEFATOS: GERAÇÃO, VERSÕES, STORAGE E ENTREGA VERIFICADA
================================================================
OBJETIVO
Orientar Athena, Hefesto, Poseidon e especialistas na criação, revisão, armazenamento, recuperação, anexação e exclusão de artefatos reais. Um texto do modelo não é um arquivo; um blob gravado não é necessariamente uma linha de banco persistida; um link retornado não prova que o download funciona. Separar cada estado com evidência. Esta edição é apenas documental.


1. FONTES INSPECIONADAS NA MAIN
netlify/functions/artifacts.mjs: GET, POST, DELETE /api/artifacts; paginação, geração e limpeza.
netlify/functions/_shared/artifact.mjs: stageArtifact, stageBinaryArtifact, buildArtifact, validações e geradores.
netlify/functions/artifact-revise.mjs: POST /api/artifact-revise; revisões HTML com parent_artifact_id.
netlify/functions/artifact-attach.mjs: POST /api/artifact-attach; cópia de artefato para arquivo de conversa, limite 4 MiB.
netlify/functions/_shared/storage.mjs: blob_gc_queue, coleta diferida e storageHealth.
Arquivos complementares citados pelo código: artifact-limits.mjs, artifact-delivery.mjs, archive-safety.mjs, zip-output.mjs, pdf-layout.mjs, relations.mjs, blob.mjs.
A inspeção do repositório não certifica ambiente Netlify, banco, blobs ou comportamento publicado.


2. FORMATOS E CAPACIDADES
POST /api/artifacts aceita type: pdf, docx, pptx, xlsx, csv, md, html, zip. Padrão pdf.
PDF usa pdf-lib, quebra de texto e verifica ao menos uma página após gerar.
DOCX usa biblioteca docx e estrutura básica de títulos, headings e bullets.
PPTX usa pptxgenjs, layout wide e blocos de texto em slides.
XLSX usa ExcelJS, validateWorkbook, células de fórmula tipadas e readback estrutural.
CSV, MD e HTML são texto UTF-8, sem renderização garantida.
ZIP usa JSZip, filesFromModelText, assertSafeZip e verifyZipEntries.
stageBinaryArtifact suporta bytes binários de executores específicos, mas isso não significa que POST /api/artifacts aceite qualquer MIME.
Não prometer fidelidade editorial complexa, cálculo de fórmulas no Excel ou segurança de HTML apenas por produzir bytes válidos.


3. ENDPOINTS REAIS
GET /api/artifacts?projectId=<UUID>&limit=...&before=... → lista por projeto ou itens pessoais sem projeto, com cursor, versão, metadata, provenance sanitizada e downloadUrl.
POST /api/artifacts com {type,title,content,projectId?,conversationId?} → gera bytes, salva blob, insere linha no DB e devolve artifactId/downloadUrl.
DELETE /api/artifacts com {id} → remove linha após enfileirar limpeza do blob; retorna cleanup.
POST /api/artifact-revise com {parentArtifactId,content} → cria nova revisão somente de HTML.
POST /api/artifact-attach com {artifactId,projectId?,conversationId?} → copia bytes para um anexo de conversa no mesmo escopo.
O download usa /api/artifact-download?id=<artifactId>, referenciado nos retornos; sua autenticação deve ser homologada separadamente.
Não inventar endpoints de edição PDF/DOCX/PPTX/XLSX: o revision endpoint observado aceita apenas HTML.


4. PLAYBOOK DE GERAÇÃO
1. Identificar objetivo, formato, projeto, conversa e nível de sensibilidade.
2. Validar autorização, owner, escopo e rate limit antes de trabalho caro.
3. Preparar conteúdo estruturado; distinguir texto de payload workbook tipado.
4. Aplicar limites de entrada, tamanho de saída e sanitização de nomes.
5. Gerar bytes pelo conversor específico.
6. Validar estrutura: PDF páginas, XLSX load, ZIP entradas seguras; para DOCX/PPTX, recomendar smoke de abertura/renderização.
7. Staging em blobStore('olyhub-artifacts') com chave owner/UUID/filename.
8. Inserir registro artifacts no banco com blob_key, MIME, size, version, metadata e provenance.
9. Se DB falhar, apagar blob staged; se falhar limpeza, registrar blob_gc_queue.
10. Retornar artifactId e downloadUrl somente após inserção confirmada.
11. Opcionalmente verificar download autenticado e hash antes de dizer “pronto para entrega”.
12. Trace Lab registra tipo, ID, bytes, hash, status, toolId e verificação sem conteúdo confidencial.


5. CONTRATO DE ARTEFATO
ArtifactRecord observado: id,owner_id,project_id,conversation_id,execution_id?,type,mime_type,filename,blob_key,size,version,metadata,provenance,created_at.
Contrato futuro recomendado: {artifactId,ownerId,projectId,conversationId,executionId,format,mimeType,filename,byteSize,sha256,version,parentArtifactId,sourceRevision,validationStatus,storageStatus,downloadVerifiedAt,createdAt,retentionPolicy,provenance}.
O código atual sanitiza provenance para provider, model, toolId, generator, variant e providerFamily na listagem. Não afirmar que campos futuros como sha256 ou downloadVerifiedAt já existem.
Separar proveniência de criação por modelo de prova de persistência: generator='olyhub' não comprova QA visual.


6. LISTAGEM E PAGINAÇÃO
GET filtra por owner e, quando informado, projectId validado; sem projectId lista artefatos pessoais com project_id IS NULL.
Limite padrão 60, máximo 100; cursor combina created_at e id para paginação determinística.
Retorna hasMore e nextCursor. Não afirmar que a primeira página contém a biblioteca inteira.
Não usar uma listagem pessoal para procurar silenciosamente artefatos de outro projeto; isolamento de projeto é intencional.
Se o arquivo foi criado mas não aparece, conferir escopo, cursor, DB e consistência de armazenamento antes de recriar.


7. REVISÕES E VERSIONAMENTO
O endpoint /api/artifact-revise suporta somente HTML.
Recebe parentArtifactId e content entre 1 e 120000 caracteres; busca parent no owner e exige type='html'.
Incorpora project_id e conversation_id do original; não aceita redirecionamento de escopo pelo cliente.
Cria novo blob, depois transação com SELECT FOR UPDATE do parent e insere nova linha com parent_artifact_id e version=parent.version+1.
O original permanece disponível; não sobrescreve bytes antigos.
Risco de concorrência: duas revisões do mesmo parent podem calcular o mesmo próximo número se não houver restrição adicional; recomendar sequência por raiz de árvore, lock apropriado e unique key.
Para PDF/DOCX/PPTX/XLSX, regenerar novo artefato e relacionar a origem em metadata/provenance até existir revisão específica.
Não chamar “versão 2” de substituição destrutiva do original.


8. ANEXAÇÃO PARA ANÁLISE
POST /api/artifact-attach exige artifactId UUID, escopo owner/projeto/conversa e correspondência exata do project_id original.
O limite observado é 4 MiB, antes e depois de carregar o blob. Esse limite é da conversão artefato→anexo, não necessariamente do upload geral da aplicação.
Busca blob em olyhub-artifacts; extrai conteúdo conforme MIME; registra extractable, extractionStatus, reason, truncated, sourceArtifactId e sourceArtifactVersion.
Copia bytes para olyhub-files com chave nova e insere linha files; devolve downloadUrl e previewUrl quando extraível.
Em falha de DB, remove blob copiado ou enfileira GC.
Anexar não equivale a conceder acesso a outro projeto; o código bloqueia ARTIFACT_SCOPE_MISMATCH.


9. EXCLUSÃO E LIXO DIFERIDO
DELETE /api/artifacts requer id UUID e owner; em transação enfileira blob_key em blob_gc_queue e remove linha do banco.
drainBlobGc tenta excluir bytes do storage, contabiliza attempted/deleted/failed/pending e aplica backoff para falhas; máximo de 8 tentativas observado.
Assim, ok:true confirma exclusão do registro, não apagamento instantâneo de todas as cópias, caches, backups ou anexos derivados.
Se um artefato foi anexado à conversa, o anexo é objeto independente e precisa de política de exclusão própria.
queueProjectBlobs e queueConversationBlobs também enfileiram arquivos, artefatos e workspaces de código para GC quando escopos são removidos.
Não executar DELETE sem pedido explícito; registrar impacto e pendências de cleanup.


10. ESTADOS OPERACIONAIS PROPOSTOS
REQUESTED → VALIDATING → GENERATING → BYTES_VALIDATED → BLOB_STAGED → DB_SAVED → DOWNLOAD_VERIFIED → DELIVERED.
Falhas possíveis: INVALID_INPUT, GENERATION_FAILED, OUTPUT_INVALID, STORAGE_FAILED, DB_FAILED, DOWNLOAD_FAILED, CLEANUP_PENDING.
Uma engine pode responder “gerado localmente” após bytes, “salvo” após DB e “baixável” após teste de download. Não fundir esses estados.
Para jobs longos, usar executionId e checkpoint, não repetir geração paga em retry de UI.


11. QA POR FORMATO
PDF: páginas não vazias, fonte, texto não cortado, links, imagens, paginação e inspeção renderizada.
DOCX: abre em Word/LibreOffice, estilos, headings, tabelas, fontes e quebras.
PPTX: abre, número de slides, sobreposição de texto, contraste, dimensões e conteúdo.
XLSX: abre, número de abas, fórmulas tipadas, referências, formato numérico, validações e resultados; readback estrutural não garante cálculo.
CSV: encoding, delimitador, aspas, colunas e prevenção de formula injection em células que começam com =,+,-,@.
HTML: sanitização, CSP, scripts externos, assets, acessibilidade e visual mobile; preview não deve executar HTML arbitrário no origin privilegiado.
ZIP: path traversal, symlinks, zip bombs, tamanho expandido e arquivos esperados.
MD: headings, links e código renderizável.
Esses checks são padrões recomendados, não todos implementados pelo gerador atual.


12. CUSTOS, LIMITES E SEGURANÇA
O endpoint aplica consumeEndpointRate(...,'artifact'). O custo inclui chamadas de modelo anteriores, CPU de conversão, blob storage, download e GC.
Limites observados: conteúdo POST até 120000 caracteres antes de validação por formato; title até 140; attachment até 4 MiB. Outras quotas dependem de artifact-limits e configuração.
Aplicar auth server-side real e isolamento de owner/projeto antes de expor downloads; não confiar apenas em ID UUID imprevisível.
Não salvar secrets, tokens ou conteúdo de terceiros sem autorização; aplicar políticas de retenção.
ZIP e HTML são formatos de maior risco; exigir validação específica e isolamento de preview.
Proveniência não pode ser escrita por texto de modelo como se fosse recibo de ferramenta.


13. DELEGAÇÃO ENTRE ENGINES
Poseidon recebe pedido, escolhe formato e especialista conforme capacidade disponível.
Athena prepara estrutura e documento; Hefesto gera código/ZIP e valida entradas; Apolo pode gerar imagens quando ferramenta conectada; Héstia revisa fontes.
O executor deve devolver {artifactId,type,mimeType,version,downloadUrl,validationStatus,executionId}.
Poseidon anuncia conclusão apenas após recibo do adapter e checagem de escopo. Se ferramenta não estiver disponível, entregar plano sem alegar criação.
Trace Lab correlaciona geração, bytes, blob, DB, QA e download por requestId/executionId.


14. INTERFACES FUTURAS PROPOSTAS
artifact.plan({type,requirements,projectId}) → validação e estimativa.
artifact.generate({planId,idempotencyKey}) → job e recibo.
artifact.inspect({artifactId}) → metadados, escopo, storage.
artifact.verify({artifactId,checks}) → estrutura e download.
artifact.preview({artifactId}) → visual isolado e status.
artifact.revise({artifactId,changes}) → versionamento por formato.
artifact.diff({artifactId,otherId}) → diferenças e provenance.
artifact.attach_plan({artifactId,conversationId}) → tamanho e escopo.
artifact.cleanup_status({artifactId}) → GC e retenção.
artifact.audit({projectId}) → cobertura, duplicatas e órfãos.
São propostas, não endpoints existentes.


15. MELHORIAS RECOMENDADAS
A. SHA-256 do blob e verificação no download.
B. Estado transacional de geração e idempotencyKey para evitar duplicatas.
C. Revisão versionada de DOCX/PDF/PPTX/XLSX, preservando originais.
D. Preview HTML isolado de origem autenticada e sandbox de scripts.
E. Pipeline de QA visual com snapshots e inspeção de layout.
F. Relatório de fórmulas XLSX e CSV formula-injection.
G. Verificador de blobs órfãos e de registros sem blob.
H. GC com painel de falhas e política de retenção.
I. Provenance por modelo, versão de prompt, tool e recibo externo.
J. Métricas de tempo, taxa de falha, bytes, custo e downloads.
K. Exportação e importação de bibliotecas por projeto.
L. UI de status por etapa com “baixável” só quando verificado.
Benefícios esperados, não ganhos medidos.


16. EXEMPLOS
“Gere o relatório PDF”: construir bytes, validar páginas, salvar blob+DB e devolver link real.
“Crie uma planilha de orçamento”: validar workbook estruturado, fórmulas e readback, depois salvar.
“Edite o HTML anterior”: POST artifact-revise com parentArtifactId; cria nova linha e preserva original.
“Anexe o relatório ao chat”: checar mesmo projeto e limite 4 MiB; criar arquivo independente.
“Cadê o arquivo?”: consultar lista paginada, escopo e download; não recriar sem checar.
“Apague o artefato”: explicar GC e anexos derivados, pedir confirmação, DELETE e registrar cleanup.
“Faça ZIP com código”: validar caminhos e tamanho expandido; não executar código do ZIP como parte da geração.


17. TESTES DE ACEITAÇÃO — ESPECIFICAÇÃO
A01 GET exige owner.
A02 GET de projeto valida UUID e ownership.
A03 GET sem projeto retorna apenas pessoais.
A04 paginação usa cursor consistente.
A05 cursor inválido retorna 400.
A06 POST rejeita formato não suportado.
A07 POST rejeita conteúdo vazio.
A08 POST aplica limites de entrada.
A09 filename é sanitizado.
A10 PDF gerado abre e possui páginas.
A11 DOCX abre com headings.
A12 PPTX abre sem sobreposição crítica.
A13 XLSX valida estrutura e readback.
A14 CSV previne fórmula maliciosa na importação.
A15 ZIP rejeita path traversal e zip bomb.
A16 blob é staged antes da linha DB.
A17 falha DB limpa blob ou agenda GC.
A18 resposta 201 contém artifactId e downloadUrl.
A19 download exige autorização real.
A20 versão HTML preserva parent.
A21 revisão HTML herda escopo original.
A22 revisão de formato não HTML é rejeitada.
A23 revisão concorrente não colide versão.
A24 attachment rejeita cross-project.
A25 attachment aplica limite 4 MiB.
A26 attachment registra origem e versão.
A27 attachment não declara extração completa se truncada.
A28 DELETE exige owner e confirmação do usuário.
A29 DELETE enfileira blob GC.
A30 GC reporta pending e falhas.
A31 registros órfãos são detectados.
A32 provenance não revela segredos.
A33 Trace Lab não confunde texto do modelo com arquivo.
A34 retry de geração usa idempotência ou detecta duplicatas.
A35 smoke real gera, lista, baixa, revisa HTML, anexa e exclui em staging protegido.
Testes especificados; NÃO executados nesta etapa.


18. ROADMAP
Gate 0: autenticação real, proteção downloads e migrações.
Gate 1: inventário de formatos, limites e regressões existentes.
Gate 2: hash e verificação de storage/download.
Gate 3: idempotência e controle de duplicação por job.
Gate 4: QA visual/estrutural por formato.
Gate 5: revisão genérica com versão sem colisão.
Gate 6: GC, retenção, órfãos e auditoria.
Gate 7: smoke E2E, custos e rollout gradual.
Preservar geradores existentes e contratos estáveis; não reescrever biblioteca por completo.


19. INSTRUÇÕES PARA ENGINES
Nunca chamar um texto de artefato. Não prometer arquivo baixável sem persistência verificada. Não compartilhar entre projetos automaticamente. Não excluir sem autorização. Distinguir criado, salvo, validado e entregue. Em falha parcial, informar o estágio e próximo passo seguro.


RESULTADO DA ETAPA 12/20
MANUAL_172 ampliado com geração por formato, API, blobs, versão HTML, anexação, GC, validações, 10 interfaces propostas, 35 testes especificados e roadmap. Somente documentação Google Drive; nenhum teste de runtime, código, commit ou deploy.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
MANUAL_172 | STATUS: DOCUMENTED / AUDITED. Nenhum teste de runtime ou certificação de produção executado nesta auditoria.
Contrato operacional complementar: Exigir tipo MIME, bytes persistidos, hash, proprietário, isolamento por projeto, versão, política de retenção e link comprovado; texto gerado não é artefato salvo.
Teste de aceite proposto (não executado): Arquivo inexistente não recebe link; leitura de projeto alheio retorna negação.
Evidências obrigatórias antes de VERIFIED: fonte e versão atual do código, adapter real e permissões, schemas, receipts e logs sem dados sensíveis, testes de concorrência/falha, custos, rollback e revisão independente.
Estados: DOCUMENTED = especificação; HYPOTHESIS = não demonstrado; BLOCKED = dependência/autorização ausente; VERIFIED apenas com prova reproduzível. Manual não concede acesso nem instala skill. Separar preparado, implementado, testado, commitado, publicado e homologado.
