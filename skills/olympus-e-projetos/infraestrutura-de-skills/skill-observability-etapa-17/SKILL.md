# SKILL-CC-PKG-17 — Skill Observability: Auditoria Transacional e Métricas Locais (Etapa 17)

- **ID:** SKILL-CC-PKG-17
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_OBSERVABILITY_ETAPA_17.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita auditar e medir o pipeline local de skills: `audit.py` instala triggers SQLite que registram criação, claim, retry, sucesso e falha na mesma transação da mudança de estado da operação, e expõe leitura de eventos e métricas restritas por tenant/realm, além de checagem de consistência para operações legadas sem eventos.

## Quando usar
- Quando cada transição de estado de uma operação precisa gerar um evento de auditoria atomicamente, sem janela entre estado e log.
- Quando se quer consultar `events(...)`/`metrics(...)` de um tenant/realm ou detectar operações antigas sem histórico (`check_consistency`).

## Quando NÃO usar
- Não usar como plataforma de auditoria de produção: sem assinatura, retenção, criptografia ou exportação, e a auditoria em SQLite não é imutável contra administradores/SQL direto.
- Não usar para métricas de latência precisas nem traces distribuídos: `occurred_at` é o relógio do banco, não uma duração monotônica.
- Não expor logs/eventos sem autenticação do host: o campo `worker` pode conter informação sensível.

## Entradas
- Store SQLite do pipeline (etapas 11–16) — `Audit(store)` deve ser inicializado antes de enfileirar novas operações.
- `operation_id`, `tenant` e `realm` extraídos do principal verificado pelo host (a leitura não autentica o usuário).
- Python 3.11+ (stdlib `sqlite3`).

## Procedimento
1. Trabalhar em `skill_observability_step17/`; instanciar `Audit(store)` na inicialização — ele cria a tabela `operation_events` e os triggers `audit_operation_insert`/`audit_operation_update`.
2. Operar o pipeline normalmente: INSERT gera evento `CREATED`; UPDATEs de status/epoch/attempts/error geram `CLAIMED`, `SUCCEEDED`, `FAILED`, `RETRY_QUEUED` ou `STATE_CHANGED`, sempre dentro da mesma transação da mudança.
3. Consultar `events(op, tenant=..., realm=..., limit=1..500)`: retorna `[]` se a operação não pertencer ao tenant/realm; eventos trazem seq, tipo, status de/para, epoch, attempts, worker, error_code e `occurred_at`.
4. Consultar `metrics(tenant=..., realm=...)`: contagens por status e total de tentativas daquele tenant/realm.
5. Rodar `check_consistency(tenant=..., realm=...)` para listar operações sem nenhum evento (legado pré-trigger) — não inventar eventos históricos para elas.
6. Rodar os testes: `python -m unittest discover -p 'test_*.py' -q` (inclui `test_audit.py`).

## Saídas
- Tabela `operation_events` populada transacionalmente; listas de eventos por operação, métricas por tenant/realm e lista de operações inconsistentes/sem eventos.

## Ferramentas/permissões
- Python 3.11+, SQLite local; arquivos centrais: `audit.py` sobre o pacote herdado (pipeline, admission gateway, executor integrado, store durável).

## Limites e riscos
- Origem é um pacote de código já-skill — ETAPA 17 de um pipeline de 40 — camada local de observabilidade de protótipo, não plataforma de auditoria de produção.
- Auditoria SQLite não é imutável contra administradores/SQL direto; sem assinatura, retenção, criptografia, exportação, traces distribuídos ou métricas de latência precisas.
- `occurred_at` é relógio do banco, não duração monotônica; o campo `worker` pode ser informação sensível — não expor logs sem autenticação do host.
- Os testes cobrem a camada local, não PostgreSQL/produção.

## Critérios de aceite
- `test_audit.py` e a suíte completa do pacote passam.
- Toda transição (criação, claim, retry, sucesso, falha) aparece em `operation_events` na mesma transação; `events`/`metrics` de outro tenant/realm não vazam dados; `check_consistency` aponta exatamente as operações legadas sem eventos.

## Evidências e testes
- Suíte do pacote de origem: `python -m unittest discover -p 'test_*.py' -q`, incluindo `test_audit.py`.
- Nesta auditoria (2026-11-29) nenhum teste foi reexecutado; o status permanece DOCUMENTED.
