# SKILL-CC-PKG-14 — Skill Integrated Executor (Etapa 14)

- **ID:** SKILL-CC-PKG-14
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_INTEGRATED_EXECUTOR_ETAPA_14.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita ligar a fila durável SQLite (etapa 11) ao executor em subprocesso com limites (etapa 13): `integrated_executor.py` pega uma operação previamente admitida, reivindica com lease/epoch, confere hash e versão, valida input, executa módulo local confiável em subprocesso, valida output e finaliza com fencing — falhas geram `fail` com requeue ou `FAILED` conforme as tentativas.

## Quando usar
- Quando é preciso o fluxo completo local admitido → enqueue → claim → execução isolada → finalize, sem efeitos externos.
- Para testar integração entre store durável e runner isolado com catálogo `skill_id -> (manifesto validado, módulo confiável)`.

## Quando NÃO usar
- Para plugins externos desconhecidos ou código hostil: não é sandbox — subprocessos mantêm acesso potencial a rede e arquivos do usuário do sistema.
- Para skills com efeitos externos: só skills locais sem efeitos externos são permitidas, e crash após efeito externo não é exactly-once.
- Sem admissão prévia por camada confiável (etapa 10): este módulo não autentica sessões nem invoca automaticamente o motor de políticas da etapa 9.
- Como deploy ou integração pronta com Zeus Proxy ou backend comercial: é integração de protótipo, sem deploy.

## Entradas
- Plano de operação previamente admitido por camada confiável (etapa 10); este módulo não autentica sessões nem invoca automaticamente o motor de políticas da etapa 9.
- `Store` SQLite da etapa 11, catálogo com manifesto e nome do módulo empacotado, payload da operação.
- Python 3.11+, `jsonschema`; somente skills locais sem efeitos externos (`execution.side_effects` falso e `mode` em `local`/`reasoning`).

## Procedimento
1. Trabalhar em `skill_integrated_step14/`; construir `IntegratedExecutor(store, catalog, limits=Limits())`.
2. Enfileirar a operação admitida no store (`enqueue`) e reivindicá-la (`claim`) obtendo worker e epoch.
3. Chamar `execute_claimed(op_id, worker, epoch, payload, now=None)`: ele rejeita (`Rejected`/`NotClaimed`) se a operação não estiver `RUNNING` sob aquele worker/epoch com lease válido, se o `canonical_hash` de plano+payload divergir do hash gravado, se a skill não estiver no catálogo ou se versão/manifesto divergirem.
4. Rejeitar skills com efeitos externos; validar o payload contra o `input_schema` do manifesto (`Draft202012Validator`).
5. Executar via `isolated_runner.execute(...)` com os `Limits`; validar o resultado contra o `output_schema`.
6. Em exceção do subprocesso, chamar `store.fail(...)` (requeue/`FAILED` conforme tentativas); em sucesso, `store.finalize(...)` com fencing de epoch/lease.
7. Rodar: `python -m unittest -v test_integration.py` — README registra 13 testes aprovados no ambiente local de origem.

## Saídas
- Resultado validado da skill e operação finalizada no store; ou operação marcada para retry/`FAILED` com o tipo do erro.

## Ferramentas/permissões
- Python 3.11+, `jsonschema`, SQLite local, subprocessos POSIX; arquivos centrais: `integrated_executor.py`, `durable_store.py`, `isolated_runner.py`, `worker.py`, `skill_*.py` de exemplo, mais contrato/validador/política/registro das etapas anteriores como referência.

## Limites e riscos
- Origem é um pacote de código já-skill — ETAPA 14 de um pipeline (README: 14/49) — integração de protótipo, sem deploy nem integração com Zeus Proxy ou backend comercial.
- A admissão completa não é invocada pelo módulo novo: o plano precisa ter sido admitido antes; sem autenticação de sessão.
- Não é sandbox para código hostil: subprocessos mantêm acesso potencial a rede e arquivos do usuário do sistema; não executar plugins externos desconhecidos.
- `communicate()` acumula stdout/stderr antes de verificar tamanho; SQLite não dá coordenação distribuída; `now` injetado nos testes exige relógio confiável e heartbeat em produção.
- Crash após efeito externo não é exactly-once — por isso só skills locais sem efeitos externos são permitidas.

## Critérios de aceite
- Fluxo verificável de ponta a ponta: hash/versão conferidos, input e output validados, finalize protegido por fencing, e falha de subprocesso resulta em requeue ou `FAILED` conforme o orçamento de tentativas.

## Evidências e testes
- `test_integration.py` passa (13 testes, conforme README do pacote de origem).
- Status permanece DOCUMENTED: nenhum teste foi executado nesta auditoria; a evidência acima é o registro do README do pacote de origem.
