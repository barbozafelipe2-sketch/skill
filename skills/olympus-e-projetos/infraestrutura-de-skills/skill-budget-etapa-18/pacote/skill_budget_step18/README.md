# Etapa 18/40 — Orçamento transacional SQLite

`budget.py` implementa `BudgetStore(Store)` com tabelas `budgets` e `budget_reservations`.

- `configure_budget(tenant,realm,skill_id,limit_micro)` define teto total em micro-USD.
- `enqueue(plan,payload)` reserva `estimated_cost_usd` e insere operação na **mesma transação**; retry idempotente não reserva novamente.
- `finalize(...,actual_micro=0)` liquida reserva junto com sucesso, rejeitando valor real acima do estimado.
- `fail(...)` libera reserva na falha terminal; retries preservam a reserva.
- `reconcile_terminal()` libera reservas de operações terminais, inclusive leases expirados após esgotar tentativas. Precisa ser chamado periodicamente pelo host.
- `budget_status(tenant,realm,skill_id)` devolve limite, reservado e gasto.

## Testar

```bash
python -m unittest discover -p 'test_*.py' -q
```

## Limitações / riscos

1. Apenas SQLite local; não é solução homologada para múltiplos servidores PostgreSQL.
2. O limite é acumulado e não tem janela diária/mensal; não há ledger de pagamentos.
3. `actual_micro` deve vir de medição confiável do servidor. O valor padrão 0 **não** deve ser usado para cobrança real.
4. Custos superiores à reserva são rejeitados e exigem reconciliação; não há cobrança externa integrada.
5. O orçamento não se recupera automaticamente de operações em estado RUNNING cujo lease expirou até o store executar `claim` e o host chamar `reconcile_terminal`.
6. O módulo controla autorização de consumo, não substitui autenticação, rate limiting ou sandbox.
7. O fluxo E2E permanece com `Store` por padrão; para ativar orçamento, instancie `BudgetStore` e configure limites antes de usar `Pipeline`. Esta integração é testada no nível do store, não homologada ponta a ponta.
8. Código confiável somente. Não executar plugins arbitrários.
