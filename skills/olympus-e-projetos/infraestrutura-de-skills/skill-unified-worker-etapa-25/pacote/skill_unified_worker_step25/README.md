# Etapa 25/40 — Unified Worker v0.1

Integra o UnifiedStore da etapa 24 com reivindicação transacional de operações, conferência de ativação (versão + SHA-256), reserva de custo zero, fencing por epoch e execução local de módulos confiáveis em subprocesso.

## Testes

`python -m unittest discover -q` — 129 testes aprovados no ambiente local.

## Escopo e limites

- SQLite local; sem PostgreSQL, autenticação real ou deploy comercial.
- Não executar código de terceiros não confiável; subprocesso não é sandbox de segurança.
- Somente custo zero e módulos locais confiáveis, sem efeitos externos.
- A admissão unificada e o worker estão disponíveis como componentes; a migração de bancos antigos não foi implementada.
- Execuções com lease expirado e tentativas esgotadas precisam de reconciliação explícita de reservas. Não há scheduler integrado.
- A ativação é bloqueada enquanto houver operação RUNNING, inclusive lease vencido até recuperação; exige rotina operacional para liberar estados terminais.
- A integridade SHA-256 não substitui assinatura de publicador.
- Testes de concorrência distribuída e de segurança hostil não foram executados.
