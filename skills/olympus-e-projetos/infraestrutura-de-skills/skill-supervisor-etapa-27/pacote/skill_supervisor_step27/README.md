# Etapa 27/40 — Supervisor operacional local v0.1

Novo módulo `supervisor.py` e `test_supervisor.py`, sobre a base da etapa 26.

## Uso

`Supervisor(worker, store, name='local-worker', config=SupervisorConfig()).run(max_ticks=10)`

`worker` deve ser um `UnifiedWorker` configurado com skills locais confiáveis. `store` deve ser um `UnifiedStore`. O supervisor roda no processo atual, sem daemon ou agendamento externo. `stop()` solicita parada cooperativa. `tick()` executa uma recuperação quando devida e no máximo um ciclo do worker.

## Métricas

`stats`: ticks, worked, idle, recoveries, requeued, failed, released, errors. `last_error` guarda o último erro local (pode conter dados sensíveis; não expor a clientes).

## Testes

`python -m unittest discover -q`: 151 testes locais aprovados (139 herdados e 12 novos).

## Limitações

- SQLite local; não há testes distribuídos nem migração PostgreSQL.
- Sem instalação como serviço, daemon ou cron; o host deve manter o processo rodando.
- Não encerra subprocessos em execução; `stop()` é cooperativo.
- Não implementa renovação automática de leases durante tarefas longas; TTL deve ser adequado e falhas devem ser tratadas pelo fencing.
- O supervisor deve ser usado sequencialmente em uma thread por instância/connection SQLite. Múltiplos processos exigem conexões separadas e testes específicos.
- Somente skills confiáveis, locais, sem efeitos externos e sem custos reais.
- Não há deploy comercial, autenticação real nem isolamento para código hostil.
