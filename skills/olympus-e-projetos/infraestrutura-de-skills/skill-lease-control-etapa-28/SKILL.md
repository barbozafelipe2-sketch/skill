# SKILL-CC-PKG-28 — Skill Lease Control: Renovação de Leases e Cancelamento Cooperativo (Etapa 28)

- **ID:** SKILL-CC-PKG-28
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_LEASE_CONTROL_ETAPA_28.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita controlar o ciclo de vida de leases de operações em execução no store unificado: `lease_control.py` introduz `LeaseStore(UnifiedStore)` — com renovação transacional de lease, cancelamento cooperativo e liquidação de reservas — e `Heartbeat`, que renova o lease em thread auxiliar numa conexão SQLite separada enquanto o host executa.

## Quando usar
- Quando uma execução pode durar mais que o lease e precisa renová-lo sem perder a operação para outro worker.
- Quando um cancelamento precisa cancelar operações `QUEUED` na hora (liberando orçamento) ou marcar operações `RUNNING` para cancelamento cooperativo, rejeitando resultados tardios.

## Quando NÃO usar
- Não usar como parada forçada de subprocessos: o cancelamento de operação `RUNNING` não mata o processo em execução — apenas o resultado deixa de ser aceito.
- Não usar em produção sem integração de lifecycle (o `Heartbeat` ainda não está integrado ao `UnifiedWorker`/`Supervisor`), testes de falhas e supervisão do subprocesso.
- Não usar em cenários multi-host ou PostgreSQL: a implementação é SQLite local, sem testes nesses ambientes.

## Entradas
- Banco SQLite do `UnifiedStore` (pacote herdado da etapa 27, pasta `skill_supervisor_step27/`); a migração aditiva cria a coluna `cancel_requested` se ausente.
- Identificação da operação (worker, epoch), escopo tenant/realm do servidor autenticado para `request_cancel`, e `ttl` de renovação (inteiro ≥ 1, default 30).
- Python 3.11+, SQLite local; apenas módulos confiáveis sem efeitos externos.

## Procedimento
1. Trabalhar em `skill_supervisor_step27/` usando `LeaseStore` no lugar do store base.
2. Renovar com `renew(op, worker, epoch, ttl=30)`: a atualização só vale se a operação estiver `RUNNING` sob aquele worker/epoch, com lease ainda válido e sem cancelamento pedido; retorna `True`/`False`.
3. Cancelar com `request_cancel(op, realm, tenant)`: operação inexistente → `NOT_FOUND`; `QUEUED` → cancela transacionalmente e liquida a reserva (`CANCELLED`); `RUNNING` → marca `cancel_requested=1` (`REQUESTED`); terminal → `ALREADY_TERMINAL`.
4. Finalizar com o `finalize()` desta classe: rejeita resultado após cancelamento (exige `cancel_requested=0` e lease válido) e liquida a reserva (settle zero) na mesma transação; usar `settle_cancelled()`/`reconcile_cancellations()` para encerrar e liberar reservas de operações canceladas.
5. Durante execuções longas, manter um `Heartbeat` ativo ao redor da execução (iniciar/parar pelo host): ele renova em thread auxiliar via conexão separada e marca `lost=True` ao perder o lease ou receber cancelamento — o host deve verificar `lost` antes de confiar no resultado.
6. Rodar: `cd skill_supervisor_step27 && python -m unittest discover -q` — README registra 165/165 aprovados localmente na origem (151 anteriores + 14 novos de `test_lease28.py`).

## Saídas
- Leases renovados, cancelamentos com desfecho explícito (`CANCELLED`/`REQUESTED`/`NOT_FOUND`/`ALREADY_TERMINAL`), resultados pós-cancelamento rejeitados e reservas liquidadas/liberadas na mesma transação.

## Ferramentas/permissões
- Python 3.11+, SQLite local, threads; arquivo central: `lease_control.py`, sobre `unified_store.py`, `supervisor.py`, `integrated_executor.py` e o restante do pacote herdado.

## Limites e riscos
- Origem é um pacote de código já-skill — ETAPA 28 de um pipeline de 40 — e o zip reutiliza a pasta da etapa 27 (`skill_supervisor_step27/`), acrescentando `lease_control.py` e `test_lease28.py`.
- Cancelamento de operação `RUNNING` **não mata** subprocessos: a função em execução pode continuar até o timeout; apenas o resultado deixa de ser aceito.
- Heartbeat é componente disponível, **ainda não integrado automaticamente** ao `UnifiedWorker` nem ao `Supervisor` da etapa 27 na leitura feita; renovação não interrompe código antigo nem protege efeitos externos.
- SQLite local, sem testes PostgreSQL/múltiplos hosts; `request_cancel` exige escopo tenant/realm autenticado pelo servidor, mas não autentica o chamador.
- Não publicar em produção sem integração de lifecycle, testes de falhas e supervisão do subprocesso.

## Critérios de aceite
- `python -m unittest discover -q` passa integralmente (165/165 registrados no README).
- `renew` falha com worker/epoch errados, lease expirado ou cancelamento pedido; cancelar `QUEUED` libera orçamento; `finalize` após cancelamento é rejeitado; heartbeat sinaliza `lost=True` ao perder o lease.

## Evidências e testes
- Suíte do pacote de origem: `python -m unittest discover -q` — o README registra 165/165 aprovados localmente na origem (151 anteriores + 14 novos de `test_lease28.py`).
- Nesta auditoria (2026-11-29) nenhum teste foi reexecutado; o status permanece DOCUMENTED.
