# SKILL-CC-PKG-17 — Skill Observability: Auditoria Transacional e Métricas Locais (Etapa 17)

- **ID:** SKILL-CC-PKG-17
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_OBSERVABILITY_ETAPA_17.zip` (pacote .zip já-skill)
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Capacita auditar e medir o pipeline local de skills: `audit.py` instala triggers SQLite que registram criação, claim, retry, sucesso e falha na mesma transação da mudança de estado da operação, e expõe leitura de eventos e métricas restritas por tenant/realm, além de checagem de consistência para operações legadas sem eventos.

## Quando usar (gatilho)
- Quando cada transição de estado de uma operação precisa gerar um evento de auditoria atomicamente, sem janela entre estado e log.
- Quando se quer consultar `events(...)`/`metrics(...)` de um tenant/realm ou detectar operações antigas sem histórico (`check_consistency`).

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

## Limites
- Origem é um pacote de código já-skill — ETAPA 17 de um pipeline de 40 — camada local de observabilidade de protótipo, não plataforma de auditoria de produção.
- Auditoria SQLite não é imutável contra administradores/SQL direto; sem assinatura, retenção, criptografia, exportação, traces distribuídos ou métricas de latência precisas.
- `occurred_at` é relógio do banco, não duração monotônica; o campo `worker` pode ser informação sensível — não expor logs sem autenticação do host.
- Os testes cobrem a camada local, não PostgreSQL/produção.

## Critério de pronto/teste
- `test_audit.py` e a suíte completa do pacote passam.
- Toda transição (criação, claim, retry, sucesso, falha) aparece em `operation_events` na mesma transação; `events`/`metrics` de outro tenant/realm não vazam dados; `check_consistency` aponta exatamente as operações legadas sem eventos.
