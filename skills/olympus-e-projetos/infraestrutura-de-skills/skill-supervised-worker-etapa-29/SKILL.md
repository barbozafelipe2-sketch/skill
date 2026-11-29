# SKILL-CC-PKG-29 — SupervisedWorker com heartbeat e cancelamento (Etapas 28–29)

- **ID:** SKILL-CC-PKG-29
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_SUPERVISED_WORKER_ETAPA_29.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Executar skills locais confiáveis sob supervisão ativa de lease: o `SupervisedWorker` (etapa 29) combina o controle de leases e cancelamento cooperativo da etapa 28 (`lease_control.py`: `LeaseStore` + `Heartbeat`) com monitoramento durante o subprocesso — renovando o lease em thread auxiliar, consultando cancelamento/epoch/lease enquanto a skill roda e matando o grupo de processos em cancelamento, perda de lease ou timeout.

## Quando usar (gatilho)
- Quando tarefas longas não podem depender só do TTL fixo do worker básico (etapa 25) nem do supervisor sem renovação (etapa 27).
- Quando um tenant precisa cancelar uma operação `QUEUED` (liberando o orçamento na hora) ou pedir o cancelamento de uma `RUNNING` com efeito real sobre o subprocesso.
- Ao integrar com o `Supervisor` da etapa 27 para um loop que também interrompe execuções órfãs ou canceladas.

## Quando NÃO usar
- Para executar código não confiável ou com efeitos externos: o worker só roda skills locais confiáveis e sem efeitos externos — não é sandbox de código hostil.
- Em ambiente não-POSIX ou com store `UnifiedStore` puro: o `SupervisedWorker` exige `LeaseStore` (etapa 28) e sinais POSIX para matar o grupo de processos.
- Quando basta o worker básico (etapa 25) ou o supervisor sem renovação (etapa 27): tarefas curtas com TTL fixo não precisam de heartbeat nem de cancelamento cooperativo.

## Entradas
- `LeaseStore` (subclasse de `UnifiedStore` que adiciona a coluna `cancel_requested` por migração SQLite aditiva) — o `SupervisedWorker` exige esse tipo e rejeita `UnifiedStore` puro.
- Catálogo confiável `(skill_id, version) -> (manifest, module)` de módulos locais sem efeitos externos, como nas etapas 24/25.
- Configuração coerente de lease: `SupervisedWorker(..., lease_ttl=2)` com `heartbeat_interval` válido (`0 < interval < lease_ttl/2`, `lease_ttl>=2`; padrões `lease_ttl=3`, `interval=0.2`) e, ao usar o Supervisor, `SupervisorConfig(lease_seconds=2)` — os valores **precisam coincidir**.
- Ambiente POSIX; Python + `jsonschema`; SQLite local. Pacote cumulativo com toda a base até a etapa 28.

## Procedimento
1. Criar o store como `LeaseStore(path)`: ele garante a coluna `cancel_requested` nas operações sem quebrar bancos existentes.
2. Usar as operações de lease da etapa 28 conforme a necessidade:
   - `renew(op, worker, epoch, ttl)`: renova só se worker/epoch conferem, o lease ainda está válido e não há cancelamento pedido.
   - `request_cancel(op, realm, tenant)`: valida o escopo tenant/realm; se `QUEUED`, cancela na transação e liquida a reserva de orçamento (retorna `CANCELLED`); se `RUNNING`, apenas marca `cancel_requested=1` (`REQUESTED`) para cancelamento cooperativo; estados terminais retornam `ALREADY_TERMINAL` e operação de outro tenant, `NOT_FOUND`.
   - `finalize(...)` rejeita resultado após cancelamento e liquida reserva zero na mesma transação; `settle_cancelled()` e `reconcile_cancellations()` encerram operações canceladas e liberam suas reservas.
   - `Heartbeat`: abrir em conexão SQLite separada, em thread auxiliar, durante a execução; ao perder o lease ou receber cancelamento, marca `lost=True` — o host inicia/para ao redor da execução e verifica `lost` antes de confiar no resultado.
3. Instanciar `SupervisedWorker(store, trusted_catalog, limits=None, heartbeat_interval=0.2, lease_ttl=3)` (`supervised_worker.py`). Relógio injetado (`now`) é proibido: ele exige relógio real, e o `ttl` de `work_once` precisa ser igual ao `lease_ttl` configurado.
4. Executar `work_once(worker)`: faz o claim herdado, inicia o `Heartbeat`, re-verifica catálogo confiável, hash do manifesto, hash da requisição e SHA-256 do arquivo do módulo, rejeita `side_effects`, valida o payload pelo `input_schema` e roda o módulo em subprocesso (`worker.py` com limites do `isolated_runner`).
5. Durante o subprocesso, o worker faz polling em conexão separada: se `heartbeat.lost`, se a linha da operação divergir (status ≠ `RUNNING`, `cancel_requested`, worker/epoch trocados, lease vencido) ou se estourar o timeout de parede, interrompe e mata o grupo de processos (`SIGKILL` no process group). Ao final, valida o resultado pelo `output_schema`, confere `heartbeat.lost` de novo e só então `finalize(...)`; em exceção, liquida como cancelada se havia pedido de cancelamento, senão registra falha com fencing.
6. Rodar a suíte do pacote: `python -m unittest discover -q` (o README registra 165/165 aprovados localmente para a base da etapa 28 — 151 anteriores + 14 novos — e a suíte específica `test_supervised29.py` para esta etapa).

## Saídas
- Execuções longas com lease renovado continuamente enquanto saudáveis; resultados só são aceitos com lease válido, epoch correto e sem cancelamento.
- Cancelamentos com efeito observável: `QUEUED` some liberando orçamento na hora; `RUNNING` tem o subprocesso morto e o resultado descartado, com reservas liquidadas/reconciliadas.

## Ferramentas/permissões
- Python 3 + SQLite local (múltiplas conexões ao mesmo arquivo), `jsonschema`; sinais POSIX para matar o grupo de processos do subprocesso. Sem rede nem credenciais.

## Limites e riscos
- Origem é um pacote de código já-skill — ETAPA 29 de um pipeline de 40 etapas. Atenção à leitura: o README do pacote é cumulativo e sua primeira metade descreve a ETAPA 28 (leases/cancelamento, ainda sem integração automática ao worker/supervisor); a segunda metade descreve a etapa 29, que faz essa integração no `SupervisedWorker`. O comando de teste citado no README menciona a pasta da etapa 27 (`skill_supervisor_step27`), resíduo de cópia entre etapas.
- Na camada da etapa 28 sozinha, cancelar uma `RUNNING` **não mata** o subprocesso — quem mata é o `SupervisedWorker` da etapa 29. Heartbeat isolado é componente disponível, não habilitado automaticamente no `UnifiedWorker` comum.
- POSIX apenas; polling local; **não é sandbox de código hostil**; não garante efeitos externos exatamente uma vez — por isso só skills sem efeitos externos.
- A verificação do arquivo por hash e o início do subprocesso não são atômicos no filesystem; em produção seriam necessários artefatos imutáveis e isolamento de SO. Hash não substitui assinatura digital (etapas 30–32).
- SQLite local, sem teste PostgreSQL/multihost; `request_cancel` exige escopo tenant/realm do servidor autenticado, mas não autentica o chamador. O supervisor continua local, não é um serviço implantado.

## Critérios de aceite
- [ ] `python -m unittest discover -q` passa, incluindo `test_supervised29.py` e `test_lease28.py`.
- [ ] Uma skill lenta (`skill_slow.py`) mantém o lease vivo via heartbeat além do TTL inicial e conclui com resultado aceito.
- [ ] `request_cancel` numa operação `RUNNING` sob `SupervisedWorker` mata o subprocesso e o resultado não é persistido; numa `QUEUED`, libera a reserva de orçamento na mesma transação.
- [ ] Perda de lease (worker/epoch divergente) durante a execução interrompe o subprocesso e marca `heartbeat.lost`.
- [ ] Com `Supervisor`, `lease_seconds` do supervisor e `lease_ttl` do worker iguais fazem o loop operar sem fencing espúrio.

## Evidências e testes
- Status DOCUMENTED: os números de testes citados no corpo (165/165 da base da etapa 28 e a suíte `test_supervised29.py`) são registros do README do pacote de origem; nenhum teste foi reexecutado nesta auditoria (2026-11-29).
