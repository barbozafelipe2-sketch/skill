# SKILL-CC-PKG-27 — Supervisor operacional local (Etapa 27)

- **ID:** SKILL-CC-PKG-27
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_SUPERVISOR_ETAPA_27.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Manter um `UnifiedWorker` (etapa 25) trabalhando de forma contínua e recuperável dentro do processo atual: o `Supervisor` executa ticks que, periodicamente, rodam a recuperação de leases expirados (`RecoveryManager`, etapa 26) e, a cada tick, no máximo um ciclo de trabalho do worker — com métricas observáveis e parada cooperativa. Sem daemon, sem agendamento externo.

## Quando usar (gatilho)
- Ao precisar de um loop operacional local que consuma a fila do pipeline unificado sem escrever um escalonador próprio.
- Quando operações presas em `RUNNING` com lease vencido precisam ser reenfileiradas/falhadas e reservas terminais liberadas de forma periódica e automática.
- Ao querer visibilidade simples do loop: ticks, trabalho feito, ociosidade, recuperações e erros.

## Quando NÃO usar
- Quando a tarefa exige renovação de lease durante execuções longas: isso só chega nas etapas 28/29 — aqui o TTL precisa ser dimensionado e as falhas tratadas pelo fencing.
- Como serviço/daemon/cron ou em ambiente distribuído/multi-host: o supervisor é um loop local de processo único sobre SQLite, sem instalação como serviço.
- Para encerrar subprocessos em execução: `stop()` é cooperativo e não mata subprocessos.

## Entradas
- Um `UnifiedWorker` configurado com skills locais confiáveis sobre um `UnifiedStore` (base das etapas 24–25, incluída no pacote cumulativo).
- `SupervisorConfig` opcional: `poll_seconds` (padrão 0.25), `recovery_seconds` (5.0), `lease_seconds` (30, deve ser inteiro ≥1) e `batch_size` da varredura de recuperação (100; 1–10000). Valores fora das faixas são rejeitados.
- Nome do worker (padrão `local-worker`) e, opcionalmente, um relógio injetável para testes.
- Python + `jsonschema`; banco SQLite local.

## Procedimento
1. Construir o supervisor: `Supervisor(worker, store, name='local-worker', config=SupervisorConfig())` (`supervisor.py`). Uma instância = uma conexão SQLite; ticks devem ser serializados numa única thread por instância.
2. Rodar o loop bloqueante: `run(max_ticks=10)` (ou sem `max_ticks` para rodar até `stop()`). O host mantém o processo vivo — não há tarefa de fundo criada.
3. Em cada `tick()`:
   - Se `stop()` foi solicitado, retorna `False` sem fazer nada.
   - Se a recuperação está devida (primeiro tick ou `recovery_seconds` decorridos), executa `RecoveryManager(store).sweep(batch_size=...)` e acumula `recoveries`, `requeued`, `failed` e `released`. Se a recuperação falhar, registra `errors`/`last_error`, agenda nova tentativa no próximo poll e **não** processa trabalho novo naquele tick.
   - Caso contrário/em seguida, chama `worker.work_once(name, ttl=lease_seconds)` uma única vez e contabiliza `ticks` + `worked` ou `idle`. Exceções do worker viram `errors`/`last_error`, sem derrubar o loop.
4. Parar de outra thread com `stop()`: parada cooperativa — a execução síncrona em andamento termina primeiro; subprocessos em execução **não** são encerrados pelo supervisor.
5. Acompanhar `stats` (ticks, worked, idle, recoveries, requeued, failed, released, errors) e `last_error` — este último pode conter dados sensíveis e não deve ser exposto a clientes.
6. Rodar a suíte do pacote: `python -m unittest discover -q` (README registra 151 testes locais aprovados: 139 herdados + 12 novos da etapa).

## Saídas
- Fila processada continuamente pelo worker, com recuperação periódica de leases expirados (reenfileirar/falhar) e liberação de reservas terminais.
- Ao fim de `run(...)`, um dict com as estatísticas acumuladas do supervisor.

## Ferramentas/permissões
- Python 3 + SQLite local, `jsonschema`; processo local único, sem rede, sem credenciais, sem instalação como serviço.

## Limites e riscos
- Origem é um pacote de código já-skill — ETAPA 27 de um pipeline de 40 etapas; o delta da etapa é `supervisor.py` + `test_supervisor.py` sobre a base cumulativa até a etapa 26 (que inclui recovery, unified worker/store, pipelines, catálogo, registro e validador).
- SQLite local: sem testes distribuídos nem migração PostgreSQL. Múltiplos processos exigem conexões separadas e testes específicos.
- Sem instalação como serviço/daemon/cron; `stop()` é cooperativo e não encerra subprocessos em execução.
- Não há renovação automática de leases durante tarefas longas (isso chega nas etapas 28/29): o TTL deve ser dimensionado e as falhas tratadas pelo fencing.
- Somente skills confiáveis, locais, sem efeitos externos e sem custos reais. Sem deploy comercial, autenticação real ou isolamento para código hostil.

## Critérios de aceite
- [ ] `python -m unittest discover -q` passa (151 testes registrados no README da etapa).
- [ ] `run(max_ticks=N)` processa operações enfileiradas e retorna `stats` com `worked` > 0.
- [ ] Com uma operação `RUNNING` de lease expirado, um tick com recuperação devida a reenfileira ou falha e libera a reserva terminal.
- [ ] Se a recuperação lançar erro, o tick não executa trabalho novo e `last_error` registra a falha.
- [ ] `stop()` chamado de outra thread encerra o loop após o tick corrente.

## Evidências e testes
- Status DOCUMENTED: os 151 testes citados no corpo são registros do README do pacote de origem; nenhum teste foi reexecutado nesta auditoria (2026-11-29).
