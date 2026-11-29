# SKILL-CC-175 — Zeus Proxy — Telemetria de provedores e custos

- **ID:** SKILL-CC-175
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_175 — Zeus Proxy — Telemetria de provedores e custos (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Diagnosticar e relatar o comportamento de provedores/modelos do Zeus Proxy — transporte, latência, categorias de falha, uso de tokens e estimativas de custo — a partir da telemetria observada, sem prompts brutos, sem confundir estimativa com fatura e sem esconder cobertura parcial de tokens/custos.

## Quando usar (gatilho)
- Uma chamada falhou, ficou lenta, abriu circuit breaker ou caiu em fallback e é preciso identificar transporte/provedor/modelo e failureClass.
- Pergunta sobre quanto custou/vai custar uma execução, projeto ou período.
- Status de saúde de um transporte/provedor precisa ser interpretado (configured vs observado).
- Reconciliação entre custo estimado, subtotal conhecido e fatura real do provedor/gateway.

## Quando NÃO usar
- Para apresentar estimativa como fatura ou subtotal parcial como gasto total: a fatura do provedor/gateway é a autoridade final, e a cobertura (full/partial/none) deve ser sempre declarada.
- Para registrar prompts brutos, credenciais ou PII na telemetria, ou tratar as interfaces `telemetry.*` como endpoints: são propostas futuras, não implementadas.

## Entradas
- run_id/requestId, project_id, owner, modelo/ferramenta, versão, contexto, limites e intervalo de tempo.
- Telemetria da execução (recordProviderAttempt/snapshotProviderTelemetry) e, quando disponível, fatura real do provedor/gateway.

## Procedimento
1. Inspecionar as fontes: `netlify/functions/_shared/provider-observability.mjs`, `_shared/ai-router.mjs`, `scripts/phase7-observability-tests.mjs` e `docs/TRACE_LAB_T1_T2_STAGE_4OF5.md`. recordProviderAttempt usa WeakMap por budget de execução, registra até 24 tentativas com stage, transport, provider, family, model, outcome, durationMs, tokens quando reportados, failureClass e status HTTP limitado — sem prompt, corpo de resposta, arquivos, PII, erros brutos ou secrets.
2. Seguir o playbook de diagnóstico: identificar requestId/runId e intervalo; confirmar site, deploy e versão; verificar status configured versus observed; comparar chamadas por transport/provider/model; analisar failureClass e HTTP; conferir circuit breaker, timeout e budget; verificar sucesso do fallback; conferir missingTokenFields, unknownCostCalls e untrackedCalls; reconciliar fatura real quando disponível; relatar hipóteses separadas de fatos; corrigir o menor componente; testar regressões e smoke real antes de declarar resolução.
3. Interpretar transportes: gateway, openai_direct e gemini_direct (não reconhecidos são normalizados para gateway na telemetria — cuidado para não confundir classificação com origem comprovada). independentFallbackUsed só é verdadeiro com falha de gateway E sucesso em transporte não-gateway na mesma execução; fallback de modelo dentro do gateway não é fallback independente.
4. Classificar falhas pela categoria: circuit_open, budget, timeout, auth (401/403), quota (402), rate_limit (429), model_invalid_cached, model_unavailable (404), invalid_request (400/413/422), upstream (5xx) e network_or_unknown. Guardar categoria e status, nunca a mensagem bruta com token. 429 é limite, não indisponibilidade permanente; 401 é autenticação — diagnosticar, não repetir cegamente.
5. Ler saúde com timestamp: not_configured, configured_unverified (configuração presente, não chamada validada), observed_healthy (último resultado observado com sucesso, não SLA), recent_failure e degraded (circuit open é degradação); mostrar lastSeenAt junto do status.
6. Tratar tokens com cobertura honesta: inputTokens/outputTokens são null quando alguma tentativa não tem uso conhecido; zero só quando medido como zero. summarizeRequestUsage v2 preserva null, reportedInputTokens/reportedOutputTokens, missingTokenFields e tokenCoverage full/partial/none — não esconder chamadas sem uso para parecer custo baixo.
7. Estimar custo só com preço conhecido: priceFor por modelo; apenas sucesso com input/output conhecidos produz estimatedUsd por chamada. Falhas potencialmente faturáveis, preço desconhecido, web tool fees e chamadas não rastreadas entram em unknownCostCalls; estimateCoverage full/partial/none e estimateLabel estimated/known_subtotal/unknown — subtotal parcial não é gasto total e a fatura do provedor/gateway é a autoridade final.
8. Tratar web search separadamente: webSearch.estimatedUsd permanece null e toolFeesIncluded=false até haver preço completo e confiável — nunca apresentar "pesquisa grátis"; a chamada web pode contar em budgetCalls mesmo sem tokens medidos.
9. Considerar o buffer: limite deliberado de 24 eventos por budget; se budgetCalls excede as tentativas registradas, há untrackedCalls — ausência de eventos além do limite não é ausência de cobrança.
10. Entender o roteador econômico ao diagnosticar escolhas: ai-router seleciona o modelo elegível de preço conhecido mais barato pela estimativa de tokens do classificador (preço desconhecido não é adivinhado); mensagens triviais podem ir por rota fast sem chamada adicional; classificação AI tem budget, timeout de 4500 ms e maxOutputTokens 120, e sua falha retorna rules_fallback mantendo a tentativa na telemetria e nas reservas de custo.

## Saídas
- Diagnóstico por transporte/provedor/modelo com failureClass, latência, saúde e hipóteses separadas de fatos.
- Custo como estimativa/subtotal conhecido com cobertura declarada (full/partial/none) e unknownCostCalls/untrackedCalls explícitos, ou custo reconciliado com a fatura.

## Ferramentas/permissões
- Módulos citados no item: provider-observability.mjs (recordProviderAttempt, snapshotProviderTelemetry, summarizeTransportEvidence, summarizeRequestUsage) e ai-router.mjs (priceFor).
- Não registrar prompts brutos, tokens (credenciais) ou PII; owner scope obrigatório; segredos server-side.
- Interfaces futuras citadas como proposta (telemetry.run.inspect, telemetry.provider.health, telemetry.transport.compare, telemetry.cost.coverage, telemetry.usage.reconcile, telemetry.failure.breakdown, telemetry.latency.percentiles, telemetry.budget.audit, telemetry.alert.configure, telemetry.export.redacted) — não são endpoints implementados.

## Limites e riscos
- Estado do item: documentação e código identificados; telemetria T0 não é trilha append-only persistida nem recibo de commit/deploy, e o Trace Lab T1/T2 está codificado isoladamente, sem ingestão persistente ativa — não provar disponibilidade das métricas no deploy atual a partir do manual.
- Distinguir reserva de budget, tentativa efetiva, tokens reportados e cobrança confirmada; retries podem duplicar gasto mesmo com uma única resposta final; cobrança externa pode chegar depois da execução.
- T3 pode propor otimização de roteamento, nunca trocar modelos automaticamente sem validação e aprovação.
- SLOs/alertas do item são propostas que exigem baseline (amostra mínima, deduplicação, severidade, janela, responsável); um único timeout não dispara migração de gateway.
- Agregados sem dados pessoais; tracing externo exige consentimento, redaction e allowlist.
- Os 35 testes M01–M35 são especificados, não executados.

## Critérios de aceite
- Checklist derivado dos testes do item: sem budget ou sem model não registra; registra no máximo 24 eventos e sanitiza provider/stage; nunca registra prompt nem segredo em logs; sucesso registra duração; erros classificam auth 401, rate_limit 429, timeout e upstream 5xx, circuit aberto vira circuit_open; transporte gateway/direto reconhecidos e fallback independente só com gateway falho + direct bem-sucedido; configured sem observação é configured_unverified, último sucesso é observed_healthy e circuit aberto é degraded; token ausente vira null e zero reportado permanece zero; cobertura parcial não vira full; preço desconhecido não vira zero e falha potencialmente faturável entra em unknownCostCalls; web fees permanecem desconhecidas; untrackedCalls detecta buffer insuficiente; subtotal conhecido é identificado e fatura não é confundida com estimativa; ai-router não inventa preço, classificador trivial evita chamada, falha de classificação preserva a tentativa e timeout do roteador aplica fallback; Trace Lab não confunde telemetria com recibo de publicação; smoke E2E em staging mede chamada real, falha simulada, fallback e custo desconhecido. Teste de aceite da auditoria: custo estimado e faturado exibidos separadamente; falha parcial não é custo zero presumido.

## Evidências e testes
- Status DOCUMENTED: os testes M01–M35 estão especificados no manual e não foram executados; nenhum teste foi reexecutado nesta auditoria (2026-11-29).
