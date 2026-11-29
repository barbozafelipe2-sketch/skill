# Etapa 14/49 — Integração do executor durável e subprocesso

## Resultado verificado

`python -m unittest -v test_integration.py` — 13 testes aprovados no ambiente local.

Fluxo: plano de operação previamente admitido -> SQLite `enqueue` -> `claim` com lease/epoch -> checagem do hash e versão -> validação de input -> execução de módulo local confiável em subprocesso com limites -> validação de output -> `finalize` com fencing. Falhas no subprocesso geram `fail` e requeue/FAILED conforme tentativas.

## Arquivos

- `integrated_executor.py`: ponte entre o executor SQLite e o subprocesso
- `durable_store.py`: armazenamento da etapa 11
- `isolated_runner.py`, `worker.py`, `skill_*.py`: execução controlada da etapa 13
- `test_integration.py`: 13 testes de integração
- Contrato/validador/política/registro de etapas anteriores incluídos como referência, mas a admissão completa não é invocada pelo novo módulo.

## Limitações e bloqueadores

- O plano precisa ter sido admitido por camada confiável; este módulo não autentica sessões nem chama automaticamente o motor de políticas da etapa 9.
- Não é sandbox para código hostil: subprocessos ainda têm potencial acesso à rede e arquivos do usuário do sistema. Não executar plugins externos desconhecidos.
- `communicate()` acumula stdout/stderr antes de verificar tamanho; saída limitada por streaming é pendência.
- SQLite serve para protótipo local; não fornece coordenação distribuída para produção serverless.
- `now` nos testes injeta relógio para testes determinísticos; em produção deve usar relógio confiável, e leases devem superar o tempo de execução ou receber heartbeat.
- Crash após executar efeito externo não é exactly-once; somente skills locais sem efeitos externos são permitidas.
- Não houve deploy nem integração com Zeus Proxy ou backend comercial.
