# Etapa 17/40 — Auditoria transacional e métricas locais

`python -m unittest discover -p 'test_*.py' -q`

`Audit(store)` instala triggers SQLite para registrar criação, claim, retry, sucesso e falha na **mesma transação** da mudança de estado. `events(op, tenant=..., realm=...)` e `metrics(tenant=..., realm=...)` restringem leitura lógica ao tenant e realm. `check_consistency` identifica operações legadas sem eventos. A implantação deve inicializar Audit antes de enfileirar novas operações; não inventamos eventos históricos.

**Limitações**: auditoria SQLite não é imutável contra administradores/SQL direto; sem assinatura, retenção, criptografia, exportação, traces distribuídos ou métricas de latência precisas. O `worker` pode ser informação sensível; não expor logs sem autenticação do host. Os tempos `occurred_at` são relógio do banco e não fornecem duração monotônica. A leitura de eventos não autentica o usuário: parâmetros tenant/realm devem ser extraídos do principal verificado. Os testes cobrem a camada local, não PostgreSQL/produção.
