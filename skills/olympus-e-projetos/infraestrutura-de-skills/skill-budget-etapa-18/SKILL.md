# SKILL-CC-PKG-18 — Orçamento transacional SQLite (Etapa 18)

- **ID:** SKILL-CC-PKG-18
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_BUDGET_ETAPA_18.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a controlar o consumo de skills com orçamento transacional em SQLite: `budget.py` estende o store durável (`BudgetStore(Store)`) para reservar o custo estimado na mesma transação do enqueue, liquidar a reserva no sucesso, liberá-la na falha terminal e reconciliar reservas órfãs de operações terminais.

## Quando usar
- Quando uma skill tem custo declarado e é preciso impedir execução sem teto por tenant/realm/skill.
- Para testar atomicidade orçamento+fila: reserva duplicada em retry idempotente, custo real acima do estimado, liberação em falha, reconciliação de leases expirados.

## Quando NÃO usar
- Para cobrança real ou ledger externo — não há integração de pagamento, e o `actual_micro` padrão 0 não deve ser usado para cobrança real.
- Em ambiente com múltiplos servidores ou PostgreSQL — o pacote é apenas SQLite local, não homologado para esse uso.
- Como substituto de autenticação, rate limiting ou sandbox — o módulo controla apenas a autorização de consumo.

## Entradas
- Store durável das etapas anteriores e o pipeline/admission gateway herdados no pacote.
- Limite configurado em micro-USD por (tenant, realm, skill_id) via `configure_budget`.
- `estimated_cost_usd` declarado no plano da operação; medição confiável de custo real no servidor para o `actual_micro` da liquidação.

## Saídas
- Tabelas `budgets` e `budget_reservations` consistentes com a fila de operações: limite, total reservado e total gasto por tenant/realm/skill.
- Operações sem orçamento disponível não são enfileiradas; reservas nunca sobrevivem a estados terminais após a reconciliação.

## Procedimento
1. Extrair o pacote, ler o `README.md` de `skill_budget_step18/` e instanciar `BudgetStore` no lugar do `Store` padrão.
2. Configurar tetos antes de qualquer uso: `configure_budget(tenant, realm, skill_id, limit_micro)` define o teto total acumulado em micro-USD.
3. Enfileirar via `enqueue(plan, payload)`: a reserva de `estimated_cost_usd` e a inserção da operação acontecem na mesma transação; retry idempotente não reserva novamente.
4. No sucesso, chamar `finalize(..., actual_micro=...)`: liquida a reserva junto com o sucesso e rejeita valor real acima do estimado.
5. Na falha terminal, `fail(...)` libera a reserva; retries não-terminais preservam a reserva.
6. Agendar no host chamadas periódicas a `reconcile_terminal()` para liberar reservas de operações terminais, inclusive leases expirados após esgotar tentativas.
7. Consultar consumo com `budget_status(tenant, realm, skill_id)`, que devolve limite, reservado e gasto.

## Ferramentas/permissões
- Python + SQLite local; suíte de testes do pacote (inclui `test_budget.py`, `test_audit.py`, `test_pipeline.py` e testes herdados).
- Nenhuma integração de pagamento: não há ledger externo nem cobrança.

## Limites e riscos
- Origem é um pacote de código já-skill, ETAPA 18 de um pipeline de 40 etapas; pacote cumulativo que carrega todo o pipeline anterior (admission gateway, audit, pipeline, worker, contrato v0.1).
- Apenas SQLite local; não homologado para múltiplos servidores/PostgreSQL. Limite é acumulado, sem janela diária/mensal e sem ledger de pagamentos.
- `actual_micro` padrão é 0 e **não** deve ser usado para cobrança real; custos acima da reserva são rejeitados e exigem reconciliação, sem cobrança externa integrada.
- Reservas de operações `RUNNING` com lease expirado só são liberadas quando o store executar `claim` e o host chamar `reconcile_terminal`.
- O fluxo E2E usa `Store` por padrão: ativar orçamento exige instanciar `BudgetStore` e configurar limites antes do `Pipeline`; a integração é testada no nível do store, não homologada ponta a ponta (isso é a etapa 19).
- O módulo controla autorização de consumo; não substitui autenticação, rate limiting ou sandbox. Código confiável somente.

## Critérios de aceite
- `python -m unittest discover -p 'test_*.py' -q` na pasta do pacote, com toda a suíte aprovada (inclui os testes novos de orçamento).
- Cenários verificáveis: retry idempotente sem reserva dupla, `finalize` rejeitando real > estimado, `fail` terminal liberando reserva e `budget_status` coerente após reconciliação.

## Evidências e testes
Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED. A suíte registrada em Critérios de aceite é a do pacote de origem (`test_budget.py`, `test_audit.py`, `test_pipeline.py` e testes herdados), a executar para promoção de estado.
