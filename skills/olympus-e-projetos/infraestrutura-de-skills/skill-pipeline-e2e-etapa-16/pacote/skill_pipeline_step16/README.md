# Etapa 16/40 — Pipeline ponta a ponta local

Integra AdmissionGateway (etapa 15), Store SQLite (11), IntegratedExecutor (14) e isolated_runner (13).

## Execução

`python -m unittest discover -p 'test_*.py' -q`

`Pipeline.submit` valida e enfileira; `Pipeline.work_once` reivindica a operação, recupera o payload persistido e executa o módulo local confiável; `Pipeline.result` filtra por tenant e realm de um Principal verificado pelo host.

## Correção de persistência

A tabela `operations` inclui `payload_json` para permitir retomada após reinicialização. Banco legado recebe `ALTER TABLE` idempotente, mas operações antigas sem payload ficam indisponíveis para execução e terminam em falha controlada.

## Limites e pendências

- Testes locais com SQLite, não PostgreSQL multi-instância.
- Identidade é fornecida por callback de host confiável; não existe autenticação HTTP real.
- `result` recebe Principal verificado do host; nunca aceitar identidade diretamente do cliente.
- Subprocesso não é sandbox para código hostil; sem isolamento de rede ou filesystem.
- O executor suporta somente módulos locais confiáveis e sem efeitos externos.
- Não há reserva financeira transacional, tracing distribuído, criptografia de payloads em repouso ou integração com Stripe/IA remota.
- A checagem inicial de lease antes da chamada externa não evita que ele expire durante execução; finalização usa fencing, mas reexecuções podem ocorrer após crash.
- Os testes não provam segurança de produção nem garantias exactly-once.
