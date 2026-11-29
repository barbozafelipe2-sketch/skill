# SKILL-CC-PKG-15 — Admission Gateway v0.1 (Etapa 15)

- **ID:** SKILL-CC-PKG-15
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_ADMISSION_GATEWAY_ETAPA_15.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a admitir requisições de execução de skills por um gateway local que nega por padrão: `admission_gateway.py` integra policy, contrato de execução e store durável, valida identidade (via callback de host confiável), manifesto, input, permissões, realm/tenant, orçamento declarado, timeout e retries — e só então enfileira a operação em SQLite, com idempotência.

## Quando usar
- Como porta de entrada única para submissões de skills no pipeline local (etapas 10–14 convergem aqui).
- Para testar cenários de admissão: payload válido, manifesto/input inválidos, sem permissão, conflito de chave de idempotência, skill com efeitos externos.

## Quando NÃO usar
- Quando a skill tem efeitos externos — o gateway só aceita skills locais sem efeitos externos, mesmo com aprovação.
- Quando não há host confiável capaz de implementar e proteger o callback `trusted_identity`.
- Para executar a skill — o gateway apenas enfileira a operação; a execução é do worker da etapa 14.

## Entradas
- Store durável e catálogo local confiável (objetos Python locais, não registry remoto).
- Callback `trusted_identity` fornecido por um host confiável, que devolve o `Principal` a partir da sessão.
- `skill_id`, `Request` e `idempotency_key` da submissão; aprovação quando a policy exigir.
- Componentes herdados no pacote: `policy.py`, `execution_contract.py`, `durable_store.py`, `registry.py`, `validate_manifest.py`, contrato v0.1, worker/executor das etapas anteriores.

## Saídas
- Operação enfileirada no store durável (objeto `Enqueued`) ou rejeição explícita (`AdmissionRejected`) com os motivos.
- Nenhum efeito externo: apenas skills locais sem efeitos externos são aceitas, mesmo com aprovação.

## Procedimento
1. Extrair o pacote, ler o `README.md` de `skill_admission_step15/` e instanciar `AdmissionGateway(store, catalog, trusted_identity=...)`.
2. Submeter com `AdmissionGateway.submit(session, skill_id, request, idempotency_key=...)` (assinatura completa inclui `approval=None` e `locked_versions=None`).
3. O gateway obtém o `Principal` exclusivamente do callback de identidade confiável — nunca expor esse callback ao usuário nem aceitar identidade declarada pelo chamador.
4. O gateway consulta o catálogo confiável e valida, nesta ordem lógica: manifesto, input, permissões, realm/tenant, orçamento declarado, timeout e retries. Qualquer falha levanta `AdmissionRejected` com os erros.
5. Somente após todas as validações, insere a operação no SQLite em uma transação.
6. Respeitar a idempotência: repetir a mesma chave com o mesmo payload retorna a operação anterior; reutilizar a chave com dados diferentes gera conflito.
7. Deixar a execução da operação enfileirada para o worker da etapa 14 — o gateway não executa a skill.

## Ferramentas/permissões
- Python + SQLite local; `jsonschema` para validação de manifesto/input (via contrato v0.1 e `validate_manifest.py`).
- Permissão crítica do host: implementar e proteger o callback `trusted_identity` no servidor.

## Limites e riscos
- Origem é um pacote de código já-skill, ETAPA 15 de um pipeline de 40 etapas; sem deploy comercial.
- Não há implementação de autenticação: `trusted_identity` é fronteira de confiança injetada e precisa ser implementada pelo servidor.
- Não há reserva transacional de orçamento real (só chega na etapa 18), verificação criptográfica de aprovações, rate limiting, isolamento de rede ou sandbox de código não confiável.
- Catálogo é objeto local confiável, sem atestação remota; SQLite é protótipo local e não substitui PostgreSQL multi-instância.
- A leitura evidenciou pacote cumulativo: inclui módulos e testes das etapas anteriores (worker, integrated_executor, skill_crash, skill_slow, skill_unit_economics), não só o gateway novo.

## Critérios de aceite
- `python -m unittest -v test_admission_gateway.py` — 16 cenários de admissão aprovados, conforme o README.
- Repetição idempotente retorna a mesma operação e reuso de chave com payload diferente gera conflito, ambos demonstrados em teste.

## Evidências e testes
Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED. O resultado de 16 cenários aprovados registrado em Critérios de aceite é conforme o README do pacote de origem, não uma execução verificada nesta auditoria.
