# SKILL-CC-PKG-19 — Integração E2E do orçamento (Etapa 19)

- **ID:** SKILL-CC-PKG-19
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_BUDGET_PIPELINE_ETAPA_19.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a rodar o pipeline local de skills com orçamento obrigatório de ponta a ponta: `budget_pipeline.py` introduz `BudgetPipeline`, que exige `BudgetStore` (etapa 18) para impedir bypass acidental do orçamento — admissão valida primeiro, o enqueue reserva e enfileira atomicamente, o worker executa e liquida na mesma transação.

## Quando usar
- Para executar o fluxo completo admissão → reserva → fila → worker com orçamento ativo, em vez do `Store` padrão sem orçamento.
- Para testar integração: bypass de orçamento, liquidação zero, liberação de reserva em falha definitiva, reconciliação após claim de lease expirado.

## Quando NÃO usar
- Quando a operação tem custo estimado positivo — este pipeline só admite execução automática com reserva zero.
- Com o `Store` padrão, sem orçamento — `BudgetPipeline` exige `BudgetStore` (etapa 18).
- Para produção distribuída ou código não confiável — não homologado para esse uso (ver Limites e riscos).

## Entradas
- `BudgetStore` configurado com limites (etapa 18) — `BudgetPipeline.__init__(store, catalog, *, trusted_identity, limits=None, cost_meter=None)` rejeita store comum.
- Catálogo confiável, callback `trusted_identity` do host e gateway de admissão das etapas anteriores (todos herdados no pacote).
- Skills locais confiáveis de custo estimado zero — único perfil executável automaticamente neste pipeline.

## Saídas
- Operações executadas com reserva orçamentária verificada e liquidada transacionalmente, ou rejeitadas antes da execução.
- Reservas de operações terminais/leases expirados liberadas pela reconciliação integrada ao `work_once`.

## Procedimento
1. Extrair o pacote, ler o `README.md` de `skill_budget_step19/` e instanciar `BudgetPipeline` passando um `BudgetStore` (nunca o `Store` padrão).
2. Submeter pelo gateway existente: a validação de admissão ocorre antes de `BudgetStore.enqueue`, que reserva o orçamento e insere a operação atomicamente.
3. Executar com o worker: ele verifica a reserva, executa skills locais confiáveis de custo estimado zero, finaliza e liquida zero na mesma transação.
4. Em falhas definitivas, garantir a liberação da reserva; `work_once` chama a reconciliação após o claim para liberar reservas de leases terminais expirados.
5. Usar `reconcile()`/`work_once` periodicamente a partir do host — não existe scheduler autônomo.
6. Nunca chamar `BudgetStore.finalize` diretamente com operações pagas: ele herda `actual_micro=0` por padrão da etapa 18 e este pipeline só admite execução automática com reserva zero.

## Ferramentas/permissões
- Python + SQLite local e subprocessos locais; suíte completa do pacote (inclui `test_budget_pipeline.py`, com 15 testes novos desta etapa).
- Nenhum ledger externo, cobrança ou provedor de custo real.

## Limites e riscos
- Origem é um pacote de código já-skill, ETAPA 19 de um pipeline de 40 etapas; pacote cumulativo com todo o pipeline anterior. Não homologado para produção distribuída ou código não confiável; sem deploy comercial.
- **Operações com custo estimado positivo não são executadas**: faltam medição confiável e reconciliação de custo real do provedor; a admissão pode rejeitar estimativas positivas conforme os limites do manifesto.
- Operação sem reserva (corrupção manual do banco) é rejeitada e a falha terminal pode não ser gravada, porque a liquidação transacional detecta a ausência da reserva — exige intervenção administrativa.
- Sem ledger externo, cobranças Stripe, custos reais de IA, autenticação HTTP, rate limiting, sandbox robusta ou PostgreSQL.
- Isolamento por tenant depende de principal verificado pelo host.

## Critérios de aceite
- `python -m unittest discover -p 'test_*.py' -q` na pasta do pacote: o README registra 88/88 aprovados localmente na preparação do pacote, incluindo os 15 novos testes de pipeline orçamentário.
- Tentativa de construir `BudgetPipeline` com `Store` comum deve falhar (anti-bypass), e execução de custo zero deve liquidar a reserva na mesma transação.

## Evidências e testes
Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED. O resultado de 88/88 testes aprovados registrado em Critérios de aceite é conforme o README do pacote de origem (preparação do pacote), não uma execução verificada nesta auditoria.
