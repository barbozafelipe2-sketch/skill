# Etapa 28/40 — Renovação de leases e cancelamento cooperativo

Novo `lease_control.py`: `LeaseStore(UnifiedStore)` e `Heartbeat`. `LeaseStore` acrescenta a coluna `cancel_requested` com migração SQLite aditiva. `renew()` verifica worker, epoch, lease ainda válido e ausência de cancelamento. `request_cancel()` valida tenant/realm e cancela transacionalmente operações QUEUED (liberando orçamento), ou marca RUNNING para cancelamento cooperativo. `finalize()` rejeita resultados após cancelamento e liquida reserva zero na mesma transação. `settle_cancelled()` e `reconcile_cancellations()` encerram e liberam reservas de operações canceladas.

`Heartbeat` usa conexão SQLite separada, renovando em thread auxiliar enquanto o host a mantiver ativa. Ao perder o lease ou receber cancelamento, marca `lost=True`. O host deve iniciar/parar heartbeat ao redor da execução e verificar `lost` antes de confiar no resultado. **Ainda não há integração automática no `UnifiedWorker` ou no `Supervisor` da etapa 27.**

## Testes

`cd skill_supervisor_step27 && python -m unittest discover -q` — 165/165 aprovados localmente (151 anteriores, 14 novos).

## Limitações e segurança

- Cancelamento RUNNING **não mata** subprocessos. A função já em execução pode continuar até o timeout. O resultado não será aceito após o pedido de cancelamento.
- Heartbeat é um componente disponível, não habilitado automaticamente no worker. A renovação não garante interrupção de código antigo nem proteção contra efeitos externos.
- SQLite local, sem teste PostgreSQL/múltiplos hosts; apenas módulos confiáveis sem efeitos externos.
- `request_cancel` exige escopo tenant/realm do servidor autenticado; não autentica o chamador.
- Não publicar em produção sem integração de lifecycle, testes de falhas e supervisão do subprocesso.

## Etapa 29 — SupervisedWorker
`supervised_worker.py` executa skills locais confiáveis sem efeitos externos, inicia Heartbeat em conexão SQLite separada, consulta cancelamento/epoch/lease durante o subprocesso e mata o grupo de processos em cancelamento, perda de lease ou timeout. Para usar com `Supervisor`, configure `SupervisorConfig(lease_seconds=2)` quando `SupervisedWorker(..., lease_ttl=2)`; valores precisam coincidir. O supervisor ainda é local, não um serviço implantado.

Limites: POSIX; polling local; não é sandbox de código hostil; não garante efeitos externos exatamente uma vez; uso de SQLite e verificação de arquivo por hash não substituem assinatura digital. A verificação do arquivo e o início do subprocesso não são uma operação atômica no filesystem. Em produção é necessário usar artefatos imutáveis e isolamento do sistema operacional.
