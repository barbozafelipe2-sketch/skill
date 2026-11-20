---
name: manual-177-zeus-proxy-protecao-de-orcamento-e-quotas
description: "Manual interno Olympus: Zeus Proxy — Proteção de orçamento e quotas. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/12dyuxHwqWpE8iv4ROrr9lJWQgA5Qs6pWbD0wBhTaZ40/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

﻿ZEUS PROXY — MANUAL 177: Proteção de orçamento e quotas
CAPACIDADE: Reservas de custo, limites por provedor e endpoint; fail closed.
ESTADO: conforme auditoria do repositório; não presumir operação real.
PRÉ-CONDIÇÕES: owner autenticado, escopo de projeto, limites, fontes e aprovação.
PROCEDIMENTO: conferir implementação e feature flags; identificar dependências; revisar política; testar fluxo isolado; registrar evidência; somente então considerar ativação.
SAÍDA: status documentado, evidências, bloqueadores, custo, rollback e plano de homologação.
TESTES: positivo controlado; negativo com credencial/permissão ausente; regressão e reversão.
SEGURANÇA: nunca habilitar flags, automações ou gastos sem validação e autorização.
FONTE: https://github.com/barbozafelipe2-sketch/zeus-proxy/blob/main/README.md




==============================================================
EXPANSÃO OPERACIONAL — ETAPA 17/20 (MANUAL_177)
==============================================================


1. OBJETIVO E FONTES
Definir orçamento por execução, limites temporais, reserva conservadora, aprovação financeira, preços estimados e reconciliação. Fontes da main inspecionadas: netlify/functions/_shared/runtime.mjs, _shared/olympus-budget.mjs, olympus-budget.mjs, _shared/model-prices.mjs e _shared/provider-observability.mjs (etapa 15). Não confundir orçamento de tempo/chamadas com autorização monetária.


2. DUAS CLASSES DE BUDGET
createExecutionBudget controla deadline, maxCalls, reserveMs, remaining(), canCall(), reserveCall(), signal() e snapshot(). olympus_job_budgets controla authorized_cents e reserved_cents em Postgres. O primeiro limita tempo e tentativas; o segundo bloqueia chamadas quando a reserva estimada ultrapassa autorização. Ambos são necessários, nenhum substitui faturamento do provedor.


3. LIMITES TEMPORAIS REAIS
runtime.mjs documenta NETLIFY_SYNC_LIMIT_MS=60000, FAST_CHAT_TIMEOUT_MS=26000, CHAT_TIMEOUT_MS=47000, CHAT_WEB_TIMEOUT_MS=51000 e STALE_EXECUTION_MS=90000. createExecutionBudget padrão: timeoutMs=48000, maxCalls=5, reserveMs=2500. signal() gera AbortSignal.timeout respeitando tempo restante. Background functions têm outra duração de plataforma, mas não são infinitas. Não gastar toda janela antes de salvar DB e enviar resposta.


4. RESERVA DE CHAMADAS
reserveCall() verifica canCall(1200,extraReserveMs) e incrementa calls antes da chamada externa. Falhas também consomem tentativa e podem ser cobradas. O código lança EXECUTION_BUDGET_EXHAUSTED ou EXECUTION_DEADLINE (503). Snapshot informa calls, maxCalls, remainingMs, timeoutMs e reserveMs; não representa custo em dólares.


5. PREÇOS ESTIMADOS
model-prices.mjs contém tabela BUILTIN de tarifas estimadas em USD por 1 milhão de tokens, com override OLYHUB_MODEL_PRICES_JSON. priceFor retorna null para modelo sem preço válido; não inventar tarifa. Valores podem variar por cache, processamento, região, gateway, ferramenta e data. Conferir fonte e fatura antes de tomar decisão financeira.


6. RESERVA CONSERVADORA OLYMPUS
maxModelCostCents(modelId,inputChars,maxOutputTokens) calcula teto aproximado: inputTokens=ceil(inputChars*4)+10000, outputTokens limitado a 40000, mínimo 1 centavo e arredondamento para cima. É heurística conservadora, não medição de tokens reais. Modelo sem preço retorna null; inputs de imagem são bloqueados em authorizeOlympusModelCall com OLYMPUS_UNPRICED_MEDIA.


7. AUTORIZAÇÃO TRANSACIONAL
authorizeOlympusModelCall verifica executionId/ownerId e mode OLYMPUS; adquire advisory lock por execução; cria orçamento se ausente; compara reserved_cents+amount com authorized_cents; incrementa reserved_cents e insere olympus_call_reservations na mesma transação. Evita duas chamadas simultâneas ultrapassarem teto por corrida. Não significa que cobrança externa já ocorreu.


8. LIMITE INICIAL E AMPLIAÇÃO
olympus-budget.mjs expõe GET/POST /api/olympus-budget. GET devolve authorizedCents, reservedCents e state; fallback de apresentação 800 centavos. POST exige authorization='add_five_usd' e expectedAuthorizedCents inteiro >=800, depois lock e comparação de versão; adiciona 500 centavos por aprovação explícita. Não executar POST de ampliação por iniciativa de agente ou apenas por resposta textual ambígua.


9. CONTROLE DE CONCORRÊNCIA
A comparação expectedAuthorizedCents funciona como controle otimista: duas telas não podem aprovar simultaneamente o mesmo valor esperado. BUDGET_VERSION_CHANGED exige recarregar GET antes de nova decisão. A aprovação não deve ser repetida automaticamente após timeout: consultar valor atual para evitar dois acréscimos.


10. ESTADOS TERMINAIS
POST bloqueia COMPLETED e CANCELLED; estados intermediários exigem escopo e owner. Um job FAILED pode ter cobrança pendente e precisa de reconciliação. Aumentar orçamento não reativa automaticamente worker, não recupera arquivo e não garante sucesso. UI deve distinguir 'autorização concedida' de 'execução retomada'.


11. CUSTO DESCONHECIDO
authorizeOlympusModelCall bloqueia OLYMPUS_UNKNOWN_MODEL_PRICE; imagens exigem reserva multimodal precificada. Web search, áudio, vídeo e ferramentas externas não devem passar pela fórmula exclusiva de texto. A ausência de preço não equivale a grátis. Definir políticas próprias antes de habilitar essas capacidades.


12. RESERVA APÓS TIMEOUT
Comentário explícito em olympus-budget.mjs: chamada externa pode ser faturada após timeout; manter valor reservado até conciliação com usage/invoice confiável. Não devolver a reserva automaticamente por erro de rede, nem somar reserva como gasto efetivo. Diferenciar reserved, estimated, billed e reconciled.


13. INTEGRAÇÃO COM TELEMETRIA
provider-observability.mjs distingue estimatedUsd, estimateCoverage full/partial/none, unknownCostCalls, pricedCalls e untrackedCalls. Painel financeiro deve exibir subtotal conhecido e lacunas. Uma estimativa de custo com cobertura parcial não pode ser rotulada total. Para decisões de limite, preferir reserva máxima segura; para contabilidade, fatura autoritativa.


14. PLAYBOOK DE CHAMADA
1 Verificar sessão e escopo. 2 Definir deadline e limite de tentativas. 3 Classificar tipo texto/imagem/web/voz. 4 Validar preço e reserva compatível. 5 Calcular máximo estimado. 6 Adquirir autorização transacional. 7 Registrar reservationId e correlationId. 8 Fazer chamada uma única vez por tentativa. 9 Capturar usage e outcome. 10 Persistir resultado/artefato. 11 Reconciliar cobrança quando disponível. 12 Reportar sucesso, custo estimado, reservas e lacunas.


15. FALHAS E RECUPERAÇÃO
EXECUTION_BUDGET_EXHAUSTED: parar antes de nova chamada. EXECUTION_DEADLINE: finalizar com estado recuperável. OLYMPUS_APPROVAL_REQUIRED: aguardar aprovação do Zeus. OLYMPUS_UNKNOWN_MODEL_PRICE: configurar preço verificado ou escolher outro modelo. OLYMPUS_UNPRICED_MEDIA: usar contrato de preço multimodal. BUDGET_VERSION_CHANGED: GET e nova decisão. Timeout remoto: reconciliar antes de repetir, pois pode haver cobrança e efeito externo.


16. SEGURANÇA E POLÍTICA
Aprovação de dinheiro é ação financeira explícita. Verificar owner e sessão no backend, proteger CSRF e rate limits, não confiar em valores client-side, registrar auditoria de quem aprovou, quando e qual execução. Nunca permitir que modelo altere OLYHUB_MODEL_PRICES_JSON ou authorized_cents como atalho. Separar credenciais de cobrança de prompt/model output.


17. DASHBOARD PROPOSTO
Por execução: teto autorizado, reserva comprometida, saldo não reservado, subtotal estimado, cobertura de preço, tokens medidos, chamadas falhas potencialmente cobradas, tempo restante e último recibo. Por projeto: custos diários/semanais, limites por especialista, top modelos e alertas. Mostrar 'não conciliado' onde não há invoice. Não afirmar que painel já existe.


18. INTERFACES FUTURAS PROPOSTAS
budget.plan({executionId,capabilities}); budget.reserve({executionId,model}); budget.inspect({executionId}); budget.approval.request({executionId,amount}); budget.reconcile({reservationId,invoice}); budget.release_verified({reservationId}); budget.usage.breakdown({projectId}); budget.alerts.configure({ownerId}); budget.simulate({model,estimatedTokens}); budget.audit({executionId}). Dez interfaces propostas, não endpoints implementados.


19. MELHORIAS RECOMENDADAS
A Preços versionados com timestamp e fonte. B Reconciliação invoice→reservationId. C Reserva específica de web/image/audio/video. D Limites diários e mensais por owner/projeto. E Alertas de custo desconhecido. F Idempotência de aprovação e de chamadas externas. G UI clara para saldo reservado versus cobrado. H Experimentos de roteamento por custo por sucesso verificado. I TTL de reservas com reconciliação segura. J Logs auditáveis sem PII. K Simulador antes de tarefa longa. L Testes de concorrência e falhas. Propostas, sem implementação nesta etapa.


20. TESTES DE ACEITAÇÃO
B01 budget padrão tem 5 chamadas. B02 reserveCall incrementa. B03 sexta chamada bloqueia. B04 deadline bloqueia. B05 signal respeita reserva. B06 snapshot expõe remainingMs. B07 preço desconhecido retorna null. B08 override inválido não autoriza tarifa. B09 tarifa negativa rejeitada. B10 teto mínimo é 1 centavo. B11 saída limitada a 40000 tokens na heurística. B12 imagem é bloqueada sem preço multimodal. B13 owner incorreto é rejeitado. B14 execução não OLYMPUS é rejeitada. B15 reserva e ledger são transacionais. B16 concorrência não excede teto. B17 limite de 800 centavos é inicial. B18 GET não amplia orçamento. B19 POST sem add_five_usd falha. B20 expectedAuthorizedCents inválido falha. B21 POST incrementa exatamente 500 centavos. B22 versão concorrente falha. B23 job COMPLETED não amplia. B24 job CANCELLED não amplia. B25 timeout não libera reserva automaticamente. B26 falha de rede pode permanecer não conciliada. B27 gasto estimado não é fatura. B28 web fee desconhecida não vira zero. B29 unknownCostCalls aparece no painel. B30 segredo não entra em logs. B31 aprovação exige sessão verificada. B32 retry não duplica acréscimo. B33 custo de multimodal tem política separada. B34 Trace Lab não confunde reserva com execução. B35 smoke staging valida concorrência, teto, aprovação e reconciliação simulada. Testes especificados; não executados.


21. ROADMAP
Gate 0 homologar auth e proteção financeira. Gate 1 testes determinísticos do budget de tempo e chamadas. Gate 2 reservas transacionais e concorrência. Gate 3 preços versionados por capacidade. Gate 4 reconciliação de usage e invoice. Gate 5 painel e alertas. Gate 6 limites por owner/projeto e políticas de mídia. Gate 7 staging smoke e rollout gradual com rollback. Preservar contratos existentes e migrações idempotentes.


22. CONCLUSÃO
MANUAL_177 ampliado com orçamento temporal, teto de chamadas, reservas em centavos, autorização explícita de US$5, cobertura de preços, reconciliação, 10 interfaces propostas, 35 testes e roadmap. Apenas documentação; nenhum runtime, código, commit ou deploy.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
MANUAL_177 | STATUS: DOCUMENTED / AUDITED. Nenhum teste de runtime ou certificação de produção executado nesta auditoria.
Contrato operacional complementar: Reservas transacionais por owner/projeto, preços por modalidade, limites temporais, fail closed, custo máximo aprovado e reconciliação com fornecedor.
Teste de aceite proposto (não executado): Duas requisições simultâneas não ultrapassam teto; preço desconhecido bloqueia execução paga.
Evidências obrigatórias antes de VERIFIED: fonte e versão atual do código, adapter real e permissões, schemas, receipts e logs sem dados sensíveis, testes de concorrência/falha, custos, rollback e revisão independente.
Estados: DOCUMENTED = especificação; HYPOTHESIS = não demonstrado; BLOCKED = dependência/autorização ausente; VERIFIED apenas com prova reproduzível. Manual não concede acesso nem instala skill. Separar preparado, implementado, testado, commitado, publicado e homologado.
