# SKILL-CC-177 — Zeus Proxy — Proteção de orçamento e quotas

- **ID:** SKILL-CC-177
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_177 — Zeus Proxy — Proteção de orçamento e quotas (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Proteger o Zeus Proxy contra gastos não autorizados combinando duas classes de budget — budget de execução (tempo e número de chamadas) e budget Olympus em centavos (autorizado vs. reservado em Postgres) — com reserva conservadora, aprovação financeira explícita, fail closed para custo desconhecido e reconciliação posterior com usage/invoice do provedor.

## Quando usar (gatilho)
- Antes de qualquer chamada paga a modelo/provedor no modo OLYMPUS.
- Ao definir deadline, limite de tentativas ou teto em centavos de uma execução.
- Ao ampliar orçamento, tratar erros de budget (`EXECUTION_BUDGET_EXHAUSTED`, `OLYMPUS_APPROVAL_REQUIRED`, `BUDGET_VERSION_CHANGED` etc.) ou reconciliar uma reserva após timeout.
- Ao montar painel financeiro ou decidir limites a partir de estimativas de custo.

## Quando NÃO usar
- Para ampliar orçamento por iniciativa do agente ou por resposta textual ambígua: o POST /api/olympus-budget exige autorização explícita `add_five_usd` do owner com sessão verificada e nunca é repetido automaticamente após timeout.
- Para tratar estimativa, reserva ou snapshot de budget como fatura: reserved, estimated, billed e reconciled são valores distintos, e a reserva não é devolvida automaticamente após timeout.
- Para precificar chamada sem tarifa válida na tabela de preços: preço desconhecido bloqueia a execução (fail closed) — nunca é inventado nem tratado como grátis.

## Entradas
- Owner autenticado, escopo de projeto e executionId/mode OLYMPUS válidos.
- Limites definidos: deadline, `maxCalls`, `reserveMs` e `authorized_cents`.
- Tabela de preços (`model-prices.mjs` / override `OLYHUB_MODEL_PRICES_JSON`) com tarifa válida para o modelo e a modalidade (texto, imagem, web, áudio, vídeo).
- Aprovação explícita do Zeus para ampliação de orçamento, quando necessária.

## Procedimento
1. Conferir implementação e feature flags nas fontes da main: `runtime.mjs`, `olympus-budget.mjs`, `_shared/olympus-budget.mjs`, `_shared/model-prices.mjs` e `_shared/provider-observability.mjs`; não confundir orçamento de tempo/chamadas com autorização monetária.
2. Verificar sessão e escopo; definir deadline e limite de tentativas com `createExecutionBudget` (padrão documentado: `timeoutMs=48000`, `maxCalls=5`, `reserveMs=2500`; limites da plataforma: `NETLIFY_SYNC_LIMIT_MS=60000`, timeouts de chat 26000/47000/51000 ms, `STALE_EXECUTION_MS=90000`), usando `signal()` para respeitar o tempo restante e deixando janela para salvar no DB e responder.
3. Classificar o tipo da chamada (texto/imagem/web/voz) e validar preço: `priceFor` retorna `null` para modelo sem preço válido — nunca inventar tarifa.
4. Calcular o máximo estimado com `maxModelCostCents(modelId, inputChars, maxOutputTokens)` — heurística conservadora: `inputTokens=ceil(inputChars*4)+10000`, output limitado a 40000 tokens, mínimo de 1 centavo, arredondamento para cima.
5. Adquirir autorização transacional com `authorizeOlympusModelCall`: verificar executionId/ownerId e mode OLYMPUS, advisory lock por execução, criar orçamento se ausente, comparar `reserved_cents + amount` com `authorized_cents`, incrementar `reserved_cents` e inserir em `olympus_call_reservations` na mesma transação. Bloquear com `OLYMPUS_UNKNOWN_MODEL_PRICE` se sem preço e `OLYMPUS_UNPRICED_MEDIA` para imagem sem preço multimodal.
6. Antes de cada chamada externa, usar `reserveCall()` (verifica `canCall(1200, extraReserveMs)` e incrementa `calls` antes da chamada); falhas também consomem tentativa. Em `EXECUTION_BUDGET_EXHAUSTED` ou `EXECUTION_DEADLINE` (503), parar e finalizar com estado recuperável.
7. Registrar `reservationId` e `correlationId`; fazer a chamada uma única vez por tentativa; capturar usage e outcome; persistir resultado/artefato.
8. Para ampliar orçamento, usar apenas `POST /api/olympus-budget` com `authorization='add_five_usd'` e `expectedAuthorizedCents` inteiro >= 800 (limite inicial documentado), o que adiciona exatamente 500 centavos por aprovação explícita, com lock e comparação de versão. Em `BUDGET_VERSION_CHANGED`, recarregar via GET antes de nova decisão; nunca repetir a aprovação automaticamente após timeout nem executar o POST por iniciativa do agente ou por resposta textual ambígua. GET nunca amplia orçamento; POST é bloqueado em jobs COMPLETED e CANCELLED.
9. Após timeout ou erro de rede, manter o valor reservado até conciliação com usage/invoice confiável — a chamada pode ter sido faturada; não devolver a reserva automaticamente nem somar reserva como gasto efetivo. Diferenciar sempre reserved, estimated, billed e reconciled.
10. Reportar sucesso, custo estimado, reservas e lacunas usando a telemetria de `provider-observability.mjs` (`estimatedUsd`, `estimateCoverage` full/partial/none, `unknownCostCalls`, `pricedCalls`, `untrackedCalls`); estimativa com cobertura parcial nunca é rotulada como total.

## Saídas
- Status documentado da proteção de orçamento, evidências, bloqueadores, custo estimado/reservado, plano de rollback e plano de homologação.
- Por execução: teto autorizado, reserva comprometida, saldo não reservado, subtotal estimado, cobertura de preço, tokens medidos, chamadas falhas potencialmente cobradas, tempo restante e último recibo — marcando "não conciliado" onde não há invoice.

## Ferramentas/permissões
- Código do repositório Zeus Proxy citado no manual: `netlify/functions/_shared/runtime.mjs`, `_shared/olympus-budget.mjs`, `olympus-budget.mjs`, `_shared/model-prices.mjs`, `_shared/provider-observability.mjs`; endpoint `GET/POST /api/olympus-budget`; tabelas Postgres `olympus_job_budgets` e `olympus_call_reservations`.
- Aprovação financeira é ação explícita do owner/Zeus, com sessão verificada no backend, proteção CSRF, rate limits e auditoria de quem aprovou, quando e para qual execução.

## Limites e riscos
- Preços da tabela BUILTIN são estimados (USD por 1 milhão de tokens) e podem variar por cache, processamento, região, gateway, ferramenta e data; conferir fonte e fatura antes de decisão financeira.
- A heurística de reserva não é medição de tokens reais; snapshot de budget (calls, remainingMs) não representa custo em dólares.
- Web search, áudio, vídeo e ferramentas externas não devem passar pela fórmula exclusiva de texto; ausência de preço não equivale a grátis — exigem políticas próprias antes de habilitação.
- Aumentar orçamento não reativa worker, não recupera arquivo e não garante sucesso; autorização concedida ≠ execução retomada.
- As 10 interfaces `budget.*` e o dashboard descritos são propostas, não endpoints implementados. Nenhum modelo pode alterar `OLYHUB_MODEL_PRICES_JSON` ou `authorized_cents` como atalho.
- Estado conforme auditoria do repositório; não presumir operação real. Nunca habilitar flags, automações ou gastos sem validação e autorização.

## Critérios de aceite
- Testes de aceitação especificados B01–B35 (não executados no manual), incluindo: budget padrão com 5 chamadas e bloqueio da 6ª; deadline e signal respeitando reserva; preço desconhecido retornando null e bloqueando; teto mínimo de 1 centavo e saída limitada a 40000 tokens; imagem bloqueada sem preço multimodal; owner incorreto e execução não-OLYMPUS rejeitados; reserva e ledger transacionais; concorrência sem exceder o teto; POST sem `add_five_usd` falhando e incrementando exatamente 500 centavos quando válido; timeout sem liberar reserva automaticamente; gasto estimado distinto de fatura; aprovação exigindo sessão verificada; retry sem duplicar acréscimo.
- Teste de aceite da auditoria: duas requisições simultâneas não ultrapassam o teto; preço desconhecido bloqueia execução paga.
- Roadmap de homologação: Gate 0 auth/proteção financeira → Gate 1 testes do budget temporal → Gate 2 reservas transacionais/concorrência → Gate 3 preços versionados → Gate 4 reconciliação → Gate 5 painel/alertas → Gate 6 limites por owner/projeto → Gate 7 smoke em staging e rollout gradual com rollback.

## Evidências e testes
- Status DOCUMENTED: os testes B01–B35 estão especificados no manual e não foram executados; nenhum teste foi reexecutado nesta auditoria (2026-11-29).
