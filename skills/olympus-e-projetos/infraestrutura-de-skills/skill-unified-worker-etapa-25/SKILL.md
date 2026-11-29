# SKILL-CC-PKG-25 — Unified Worker com claim transacional (Etapa 25)

- **ID:** SKILL-CC-PKG-25
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_UNIFIED_WORKER_ETAPA_25.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Executar as operações admitidas pela etapa 24 com segurança transacional: o `UnifiedWorker` reivindica (claim) operações do `UnifiedStore` conferindo ativação vigente (versão + SHA-256 do manifesto), reserva de custo zero, e fencing por epoch, e só então executa módulos Python locais confiáveis em subprocesso isolado, com validação de entrada/saída pelo contrato da skill.

## Quando usar (gatilho)
- Ao fechar o ciclo admissão→execução do pipeline unificado: alguém precisa consumir a fila da etapa 24 sem executar versão trocada, sem reserva ou duas vezes.
- Ao operar workers locais sobre skills confiáveis de custo zero, sem efeitos externos.
- Como base para as camadas seguintes (supervisor da etapa 27, leases da 28/29), que herdam este worker.

## Quando NÃO usar
- Para executar código de terceiros não confiável: o subprocesso não é sandbox de segurança — só módulos locais da allowlist confiável.
- Para skills com custo real ou efeitos externos: o claim só aceita reserva de valor exatamente 0, e skill com `side_effects=true` é rejeitada.
- Como escalonador: quem chama `work_once` em loop é o host (ou o Supervisor da etapa 27).

## Entradas
- Banco SQLite criado pelo `UnifiedStore` (etapa 24) com pacotes instalados, ativações por realm/tenant, orçamentos e operações `QUEUED`.
- `trusted_catalog`: dict `(skill_id, version) -> (manifest, module_name)` somente com módulos locais confiáveis; o worker calcula e guarda o SHA-256 do arquivo de cada módulo na construção.
- Limites de execução (`isolated_runner.Limits`) ou o padrão.
- Python + `jsonschema`. O pacote é cumulativo: traz `unified_store.py`, `durable_store.py`, `integrated_executor.py`, `isolated_runner.py`, pipelines de catálogo/orçamento e `skill_contract_v01/`.

## Procedimento
1. Instanciar `UnifiedWorker(store, trusted_catalog, limits=None)` (`unified_worker.py`). Módulo ausente no catálogo confiável aborta a construção.
2. Reivindicar com `claim(worker, ttl=30, now=None)`, numa transação `BEGIN IMMEDIATE`:
   - Primeiro reconcilia tentativas expiradas no limite de tentativas (`RUNNING` com lease vencido e `attempts>=max_attempts` → `FAILED`).
   - Para cada operação elegível (`QUEUED` disponível ou `RUNNING` com lease vencido, em ordem de criação), confere: ativação atual == (versão, `manifest_sha256`) do plano **e** reserva de orçamento exatamente `(tenant, realm, skill, 0, 'RESERVED')`. Se inválida, marca a operação `FAILED` ('activation or reservation invalid'), liquida a reserva e segue para a próxima.
   - Na válida: incrementa `epoch` (fencing), grava `RUNNING` + worker + `lease_until`, incrementa `attempts`, commita e retorna `(operation_id, epoch)`. Sem elegível, retorna `None`.
3. Executar com `work_once(worker, ttl=30, now=None)`: após o claim, re-verifica que a chave está no catálogo confiável, que o hash canônico do manifesto == o do plano e que o SHA-256 do arquivo do módulo não mudou desde a construção; rejeita skills com `execution.side_effects=true`.
4. Delegar ao `IntegratedExecutor.execute_claimed(...)`, que roda o módulo em subprocesso isolado e valida payload/resultado contra `input_schema`/`output_schema` do manifesto. Exceções fazem `work_once` registrar `fail(...)` com fencing (somente se a operação ainda estiver `RUNNING` sob aquele worker/epoch) e retornar `(op, None)`.
5. Rodar a suíte completa do pacote: `python -m unittest discover -q` (README registra 129 testes aprovados no ambiente local).

## Saídas
- Operações concluídas com resultado validado pelo schema de saída, ou falhas registradas com fencing por epoch — nunca execução de versão/digest divergente da ativação, nem de módulo alterado.
- `work_once` retorna `(operation_id, result)` em sucesso, `(operation_id, None)` em falha tratada, ou `None` quando não há trabalho.

## Ferramentas/permissões
- Python 3 + SQLite local, `jsonschema`; execução de subprocessos Python locais apenas com módulos da allowlist confiável. Sem rede nem credenciais.

## Limites e riscos
- Origem é um pacote de código já-skill — ETAPA 25 de um pipeline de 40 etapas; o delta da etapa é `unified_worker.py` + `test_step25.py` sobre a base cumulativa até a etapa 24.
- SQLite local; sem PostgreSQL, autenticação real ou deploy comercial. Subprocesso **não é sandbox de segurança**: não executar código de terceiros não confiável.
- Somente custo zero e módulos locais confiáveis, sem efeitos externos. A reserva conferida no claim precisa ser de valor 0.
- Sem migração de bancos antigos; sem scheduler integrado (quem chama `work_once` em loop é o host — ou o Supervisor da etapa 27).
- Execuções com lease expirado e tentativas esgotadas precisam de reconciliação explícita de reservas; a ativação fica bloqueada enquanto houver operação `RUNNING`, inclusive com lease vencido até a recuperação.
- Integridade SHA-256 não substitui assinatura de publicador (isso só chega nas etapas 30–32). Testes de concorrência distribuída e de segurança hostil não foram executados.

## Critérios de aceite
- [ ] `python -m unittest discover -q` passa (129 testes registrados no README da etapa).
- [ ] `work_once` executa uma operação `QUEUED` válida de custo zero e persiste o resultado validado.
- [ ] Trocar a ativação ou o digest após a admissão faz o claim falhar a operação em vez de executá-la.
- [ ] Alterar o arquivo de um módulo confiável após a construção do worker faz a execução ser rejeitada por digest divergente.
- [ ] Skill com `side_effects=true` é rejeitada.

## Evidências e testes
- Status DOCUMENTED: os 129 testes citados no corpo são registros do README do pacote de origem; nenhum teste foi reexecutado nesta auditoria (2026-11-29).
