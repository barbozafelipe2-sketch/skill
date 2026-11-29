# SKILL-CC-PKG-26 — Skill Recovery: RecoveryManager (Etapa 26)

- **ID:** SKILL-CC-PKG-26
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_RECOVERY_ETAPA_26.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita recuperar o protótipo local de execução de skills após crashes: `recovery.py` adiciona o `RecoveryManager`, cuja varredura transacional reenfileira operações `RUNNING` com lease vencido (ou as marca `FAILED` ao esgotar tentativas, liberando reservas) e libera de forma idempotente reservas `RESERVED` de operações já terminais (`FAILED`/`CANCELLED`).

## Quando usar (gatilho)
- Periodicamente, a partir do host, para recolher operações órfãs de workers mortos e reservas presas.
- Após reinicialização do sistema, antes de retomar o processamento da fila unificada (etapa 25).

## Quando NÃO usar
- Como serviço de recuperação de produção: é um protótipo local (etapa 26 de um pipeline de 40), sem scheduler implantado — sem o host chamar `sweep`, não há recuperação.
- Para garantir exactly-once de efeitos externos ou cancelar subprocessos antigos: a varredura só reconcilia fila e reservas no SQLite local.
- Sobre bancos antigos sem reparo administrativo: um registro de reserva ausente causa rollback da varredura inteira, nunca é ignorado silenciosamente.

## Entradas
- Store unificado SQLite do pacote (com `budget_reservations` e `_settle_in_transaction`), herdado das etapas anteriores (catálogo, orçamento, fencing, pinning).
- Parâmetros do sweep: `now` opcional (relógio) e `batch_size` entre 1 e 10000 (default 100).
- Python 3.11+, SQLite local; somente skills locais confiáveis, sem efeitos externos.

## Procedimento
1. Trabalhar em `skill_recovery_step26/`; instanciar `RecoveryManager(store)`.
2. Chamar `sweep(now=None, batch_size=100)` periodicamente a partir do host — não há scheduler implantado; sem chamada, não há recuperação.
3. Na transação `BEGIN IMMEDIATE` do sweep: primeiro, localizar reservas `RESERVED` de operações `FAILED`/`CANCELLED` e liquidá-las via `_settle_in_transaction(op, None)` (liberação idempotente).
4. Em seguida, localizar operações `RUNNING` com `lease_until <= now`: se `attempts >= max_attempts`, marcar `FAILED` com erro `lease expired after max attempts` e liquidar a reserva; senão, voltar a `QUEUED` com `available_at=now` e erro `lease expired; retry queued`.
5. Confirmar o retorno `{'expired_requeued', 'expired_failed', 'terminal_reservations_released'}`; em qualquer exceção, a varredura inteira sofre rollback — um registro de reserva ausente causa rollback e exige reparo administrativo, nunca é ignorado silenciosamente.
6. Deixar o worker revalidar a ativação antes de executar operações `QUEUED` recuperadas; workers antigos seguem sujeitos ao epoch fencing do Store.
7. Rodar: `python -m unittest discover -q` — README registra 139 testes aprovados localmente na origem, incluindo 10 novos (`test_recovery26.py`).

## Saídas
- Contadores do sweep (reenfileiradas, falhadas, reservas liberadas) e a fila/reservas reconciliadas no SQLite.

## Ferramentas/permissões
- Python 3.11+, SQLite local; arquivo central: `recovery.py`, sobre `unified_store.py`, `durable_store.py`, `budget.py`/`budget_pipeline.py`, `catalog.py` e demais módulos herdados do pacote.

## Limites e riscos
- Origem é um pacote de código já-skill — ETAPA 26 de um pipeline de 40 — adiciona apenas `recovery.py` ao protótipo da etapa 25; não é um serviço de recuperação de produção.
- Recuperação sob demanda: depende do host chamar `sweep`; não cancela subprocessos antigos nem garante exactly-once para efeitos externos.
- SQLite local, sem testes PostgreSQL/distribuídos, sem autenticação real, sem sandbox hostil, sem deploy comercial.
- Não migra automaticamente bancos antigos e não mede custos de provedores.

## Critérios de aceite
- `python -m unittest discover -q` passa integralmente (139 testes registrados no README, 10 deles de `test_recovery26.py`).
- Sweep sobre lease vencido reenfileira com tentativas restantes e falha+libera reserva ao esgotá-las; reservas de operações terminais são liberadas uma única vez (idempotente).

## Evidências e testes
- Status DOCUMENTED: os 139 testes aprovados (10 novos de `test_recovery26.py`) são o registro do README da origem, não uma reexecução nesta auditoria (2026-11-29). Nenhuma evidência de teste local foi produzida aqui.
