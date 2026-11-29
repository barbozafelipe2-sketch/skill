# Etapa 19/40 — Integração E2E do orçamento

`budget_pipeline.py` introduz `BudgetPipeline`, exigindo `BudgetStore` para impedir bypass acidental do orçamento. O gateway existente faz validação de admissão antes de `BudgetStore.enqueue`, que reserva orçamento e insere operação atomicamente. O worker verifica a reserva, executa skills locais confiáveis de custo estimado zero, finaliza e liquida zero na mesma transação. Falhas definitivas liberam a reserva. `work_once` chama reconciliação após claim para liberar reservas de leases terminais expirados.

## Testes

```bash
python -m unittest discover -p 'test_*.py' -q
```

88/88 aprovados localmente na preparação deste pacote, incluindo 15 novos testes de pipeline orçamentário.

## Limitações críticas

- SQLite e subprocessos locais; não homologado para produção distribuída ou código não confiável.
- **Operações com custo estimado positivo não são executadas**: faltam medição confiável e reconciliação de custo real do provedor. A admissão pode rejeitar estimativas positivas conforme limites do manifesto.
- `BudgetStore.finalize` herdado da etapa 18 tem `actual_micro=0` por padrão. Não usar diretamente com operações pagas sem medição confiável; este pipeline apenas admite execução automática com reserva zero.
- A operação sem reserva, em caso de corrupção manual do banco, é rejeitada; a falha terminal pode não ser gravada porque a liquidação transacional detecta a ausência da reserva. É necessária intervenção administrativa para reparar dados corrompidos.
- A reconciliação de leases expirados depende de chamadas periódicas a `work_once`; não existe scheduler autônomo.
- Não há ledger externo, cobranças Stripe, custos reais de IA, autenticação HTTP, rate limiting, sandbox robusta ou PostgreSQL.
- Isolamento por tenant depende de principal verificado pelo host. Não há deploy comercial.
