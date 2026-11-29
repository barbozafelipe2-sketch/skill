# Etapa 15/40 — Admission Gateway v0.1

Integra `policy.py`, `execution_contract.py` e `durable_store.py` em um fluxo de admissão local que nega por padrão.

## Operação

`AdmissionGateway.submit(session, skill_id, request, idempotency_key=...)` obtém o `Principal` de um callback de identidade **fornecido por um host confiável**, consulta o catálogo confiável, valida manifesto, input, permissões, realm/tenant, orçamento declarado, timeout e retries; somente então insere uma operação SQLite por transação. Repetir a mesma chave e payload retorna a operação anterior. Reutilizar a chave com dados diferentes gera conflito.

## Testes

`python -m unittest -v test_admission_gateway.py` — 16 cenários de admissão.

## Limites de segurança e próximos passos

- Não há implementação de autenticação: `trusted_identity` é uma fronteira de confiança injetada e precisa ser implementada pelo servidor; não exponha o callback ao usuário.
- Não há reserva transacional de orçamento real, verificação criptográfica de aprovações, rate limiting, isolamento de rede ou sandbox de código não confiável.
- O catálogo é um objeto local confiável, não um registry remoto com atestação.
- Apenas skills locais sem efeitos externos são aceitas, mesmo com aprovação.
- SQLite é protótipo local, não substitui PostgreSQL multi-instância.
- A execução da operação enfileirada é feita separadamente pelo worker da etapa 14; não há deploy comercial.
