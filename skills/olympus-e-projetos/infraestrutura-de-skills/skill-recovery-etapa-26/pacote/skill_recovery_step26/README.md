# Etapa 26/40 — RecoveryManager v0.1

Adiciona `recovery.py` ao protótipo local da etapa 25.

## Comportamento
- `RecoveryManager(store).sweep(now=None, batch_size=100)` executa em uma transação SQLite `BEGIN IMMEDIATE`.
- Operações RUNNING com lease vencido são reenfileiradas se ainda há tentativas disponíveis, ou marcadas FAILED e suas reservas liberadas ao esgotar tentativas.
- Reservas RESERVED de operações FAILED/CANCELLED são liberadas de forma idempotente.
- Workers antigos permanecem sujeitos a epoch fencing já implementado no Store.
- Operações QUEUED recuperadas não impedem alteração de ativação; o worker revalida ativação antes de executar.

## Testes
`python -m unittest discover -q` — 139 testes aprovados localmente, incluindo 10 novos testes.

## Limites e riscos
- A recuperação é sob demanda: o host precisa chamar `sweep` periodicamente; não há scheduler implantado.
- Não cancela subprocessos antigos nem garante exactly-once para efeitos externos. Somente skills locais confiáveis, sem efeitos externos.
- Um registro de reserva ausente causa rollback da varredura; exige reparo administrativo, não é ignorado silenciosamente.
- SQLite local, sem testes PostgreSQL/distribuídos, sem autenticação real, sem sandbox hostil, sem deploy comercial.
- Não migra automaticamente bancos antigos e não mede custos de provedores.
