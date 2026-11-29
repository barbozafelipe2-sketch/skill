# SKILL-CC-PKG-16 — Skill Pipeline Ponta a Ponta Local (Etapa 16)

- **ID:** SKILL-CC-PKG-16
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_PIPELINE_E2E_ETAPA_16.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita operar o pipeline local completo de skills confiáveis sem efeitos externos, integrando AdmissionGateway (etapa 15), Store SQLite (11), IntegratedExecutor (14) e isolated_runner (13) atrás de uma fachada única: `Pipeline.submit` valida e enfileira, `Pipeline.work_once` reivindica, recupera o payload persistido e executa, e `Pipeline.result` devolve o resultado filtrado por tenant/realm de um Principal verificado pelo host.

## Quando usar
- Quando se quer submeter, executar e consultar uma skill local confiável de ponta a ponta num único componente.
- Quando a retomada após reinicialização importa: a tabela `operations` inclui `payload_json` para a operação ser executável após restart.

## Quando NÃO usar
- Não usar como sandbox para código hostil: o subprocesso não tem isolamento de rede/filesystem; apenas módulos locais confiáveis e sem efeitos externos.
- Não usar aceitando identidade vinda do cliente: a identidade deve vir do callback `trusted_identity` do host — esta camada não faz autenticação HTTP real.
- Não usar em produção multi-instância (PostgreSQL) nem esperando garantia exactly-once: reexecuções podem ocorrer após crash.

## Entradas
- Store SQLite, catálogo `skill_id -> (manifesto, módulo confiável)` e callback `trusted_identity` do host (identidade nunca vem do cliente).
- Sessão, `Request` da política (etapa 9), `idempotency_key` obrigatória e aprovação quando exigida.
- Python 3.11+, `jsonschema`; somente módulos locais confiáveis, sem efeitos externos.

## Procedimento
1. Trabalhar em `skill_pipeline_step16/`; construir `Pipeline(store, catalog, trusted_identity=..., limits=None)`.
2. `submit(session, skill_id, request, idempotency_key=..., approval=None)`: o `AdmissionGateway` resolve o Principal via `trusted_identity(session)` (rejeita `UNAUTHORIZED` se não verificado), confere a skill no catálogo e a chave de idempotência, roda a admissão do contrato de execução e enfileira com o payload persistido em `payload_json`.
3. `work_once(worker, ttl=30)`: reivindica a próxima operação, lê o `payload_json` gravado (payload ausente → `fail` controlado) e chama `IntegratedExecutor.execute_claimed(...)`; erros de validação/catálogo falham fechados se a operação ainda estiver `RUNNING`.
4. `result(op, principal=...)`: só retorna status/resultado/erro se o Principal verificado pelo host tiver o mesmo tenant e realm da operação; caso contrário retorna `None`.
5. Bancos legados: a migração `ALTER TABLE` idempotente adiciona `payload_json`, mas operações antigas sem payload ficam indisponíveis para execução e terminam em falha controlada.
6. Rodar: `python -m unittest discover -p 'test_*.py' -q` (testes de pipeline, integração e admission gateway).

## Saídas
- Operação enfileirada/executada com resultado consultável por tenant/realm: `{'status', 'result', 'error'}`.

## Ferramentas/permissões
- Python 3.11+, `jsonschema`, SQLite local, subprocessos POSIX; arquivos centrais: `pipeline.py`, `admission_gateway.py`, `integrated_executor.py`, `durable_store.py`, `isolated_runner.py`, `execution_contract.py`, `policy.py`, `registry.py`, `validate_manifest.py`.

## Limites e riscos
- Origem é um pacote de código já-skill — ETAPA 16 de um pipeline de 40 — protótipo local, não serviço de produção.
- Testes locais com SQLite, não PostgreSQL multi-instância; identidade é callback de host confiável, sem autenticação HTTP real — nunca aceitar identidade diretamente do cliente.
- Subprocesso não é sandbox para código hostil (sem isolamento de rede/filesystem); executor só suporta módulos locais confiáveis e sem efeitos externos.
- Sem reserva financeira transacional, tracing distribuído, criptografia de payloads em repouso ou integração com Stripe/IA remota.
- A checagem inicial de lease não evita expiração durante a execução; a finalização usa fencing, mas reexecuções podem ocorrer após crash — sem garantia exactly-once, e os testes não provam segurança de produção.

## Critérios de aceite
- `python -m unittest discover -p 'test_*.py' -q` passa integralmente.
- Submissão idempotente, execução via `work_once` e consulta via `result` funcionam após reinicialização do store (payload persistido), e `result` nega acesso a tenant/realm diferentes.

## Evidências e testes
- Suíte do pacote de origem: `python -m unittest discover -p 'test_*.py' -q` (testes de pipeline, integração e admission gateway).
- Nesta auditoria (2026-11-29) nenhum teste foi reexecutado; o status permanece DOCUMENTED.
