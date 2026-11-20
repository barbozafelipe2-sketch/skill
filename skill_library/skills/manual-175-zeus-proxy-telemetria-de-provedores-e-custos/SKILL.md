---
name: manual-175-zeus-proxy-telemetria-de-provedores-e-custos
description: "Manual interno Olympus: Zeus Proxy — Telemetria de provedores e custos. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1DUuToJPZdJ9mEqL-s6YBLLw9FOz4UYvAA9l41kHqgHE/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

﻿ZEUS PROXY — MANUAL 175: Telemetria de provedores e custos
CAPACIDADE: Modelo, transporte, latência, falhas, uso e estimativas sem prompts brutos.
ESTADO: documentação e código identificados; distinguir código isolado de produção.
ENTRADAS: run_id, project_id, owner, modelo/ferramenta, versão, contexto e limites.
MÉTODO: localizar execução; classificar evidência; validar identidade; comparar resultado com recibo servidor; deduplicar; registrar falhas; informar status.
SAÍDA: evidência confiável, classificação, limites, custo, próximos passos e rollback.
TESTES: caso real simulado; recibo falsificado deve ser rejeitado; repetição não duplica efeitos.
SEGURANÇA: não registrar prompts brutos, tokens ou PII; owner scope obrigatório.
FONTE: https://github.com/barbozafelipe2-sketch/zeus-proxy/blob/main/docs/TRACE_LAB_T1_T2_STAGE_4OF5.md




==============================================================
EXPANSÃO OPERACIONAL — ETAPA 15/20 (MANUAL_175)
==============================================================


1. ESCOPO E FONTES
Manual de telemetria por provedor, modelo, transporte, chamada, custo e recuperação. Fontes inspecionadas na main: netlify/functions/_shared/provider-observability.mjs, netlify/functions/_shared/ai-router.mjs, scripts/phase7-observability-tests.mjs, docs/TRACE_LAB_T1_T2_STAGE_4OF5.md. Esta etapa é documental, não prova que métricas estejam disponíveis no deploy atual.


2. ARQUITETURA OBSERVADA
recordProviderAttempt usa WeakMap por budget de execução, registra até 24 tentativas e evita prompt, corpo de resposta, arquivos, PII, erros brutos e secrets. Campos por tentativa: stage, transport, provider, family, model, outcome, durationMs, tokens quando reportados, failureClass e status HTTP limitado. snapshotProviderTelemetry produz visão agregada da execução. Os eventos não constituem por si uma trilha append-only persistida.


3. TRANSPORTES
Transportes observados: gateway, openai_direct e gemini_direct. Rotas não reconhecidas são normalizadas para gateway na telemetria, o que exige cuidado para não confundir classificação com origem realmente comprovada. independentFallbackUsed é verdadeiro somente quando houve falha gateway e sucesso em transporte não-gateway na mesma execução. Um fallback de modelo dentro do gateway não é fallback independente de transporte.


4. CATEGORIAS DE FALHA
failureCategory classifica circuit_open, budget, timeout, auth (401/403), quota (402), rate_limit (429), model_invalid_cached, model_unavailable (404), invalid_request (400/413/422), upstream (5xx) e network_or_unknown. Guardar categoria e status, nunca mensagem bruta de erro com token. Um 429 é limite, não necessariamente indisponibilidade permanente; um 401 indica autenticação e exige diagnóstico, não retry cego.


5. STATUS DE SAÚDE
summarizeTransportEvidence distingue not_configured, configured_unverified, observed_healthy, recent_failure e degraded. configured=true significa configuração presente, não chamada validada. observed_healthy significa último resultado observado com sucesso, não SLA de produção. Circuit open é degradação. lastSeenAt deve ser mostrado junto com status para evitar conclusões baseadas em dados antigos.


6. COBERTURA DE TOKENS
snapshotProviderTelemetry devolve inputTokens/outputTokens null quando alguma tentativa não tem uso conhecido; zero só quando medido como zero. summarizeRequestUsage v2 preserva null, reportedInputTokens e reportedOutputTokens conhecidos, missingTokenFields e tokenCoverage full/partial/none. Não esconder chamadas sem uso para parecer custo baixo.


7. ESTIMATIVA DE CUSTO
Preço por modelo vem de priceFor; apenas sucesso com inputTokens e outputTokens conhecidos produz estimatedUsd por chamada. Falhas potencialmente faturáveis, preço desconhecido, web tool fees e chamadas não rastreadas entram em unknownCostCalls. estimateCoverage full/partial/none; estimateLabel estimated/known_subtotal/unknown. estimatedUsd parcial é subtotal conhecido, não gasto total. Fatura do provedor/gateway é autoridade final.


8. WEB SEARCH
Web usage pode registrar tokens, mas webSearch.estimatedUsd permanece null e toolFeesIncluded=false até haver preço completo e confiável. Não apresentar 'pesquisa grátis' porque não foi possível medir tarifa. Uma chamada web pode ser contabilizada no budgetCalls mesmo sem tokens medidos.


9. BUFFER E CHAMADAS NÃO RASTREADAS
O limite de 24 eventos por budget é deliberado. Se budgetCalls excede tentativas registradas, summarizeRequestUsage calcula untrackedCalls. Não interpretar ausência de eventos além do limite como ausência de cobrança. Propor contadores agregados sem PII para evitar perda de cobertura em tarefas longas.


10. ROTEADOR ECONÔMICO
ai-router.mjs seleciona o modelo elegível com preço conhecido mais barato pela estimativa de tokens do classificador; preços desconhecidos não são adivinhados. Mensagens triviais podem seguir rota fast sem chamada adicional; visão usa fallback determinístico. Classificação AI tem budget, timeout 4500 ms e maxOutputTokens 120. Se falha, retorna rules_fallback, mas a tentativa deve permanecer em telemetria e reservas de custo.


11. PLAYBOOK DE DIAGNÓSTICO
1 Identificar requestId/runId e intervalo. 2 Confirmar site, deploy e versão. 3 Verificar status configured versus observed. 4 Comparar chamadas por transport/provider/model. 5 Analisar failureClass e HTTP. 6 Conferir circuit breaker, timeout e budget. 7 Verificar sucesso do fallback. 8 Conferir missingTokenFields, unknownCostCalls e untrackedCalls. 9 Reconciliar fatura real quando disponível. 10 Relatar hipóteses separadas de fatos. 11 Corrigir menor componente. 12 Testar regressões e smoke real antes de declarar resolução.


12. MÉTRICAS RECOMENDADAS
Por projeto e modelo: calls, success rate, failures por categoria, p50/p95/p99 latency, token coverage, cost coverage, known subtotal, unknownCostCalls, rate-limited percentage, fallback success, circuit-open time, throughput, cost per verified success, provider distribution e budget exhaustion. Agregar sem dados pessoais; janelas pequenas devem indicar amostra insuficiente.


13. TRACE LAB
Telemetria T0 é insumo do Trace Lab, não recibo de commit ou deploy. O T1/T2 documentado está codificado isoladamente, sem ingestão persistente ativa. Associar futura telemetria a runId/correlationId e recibos server-side; não usar texto de modelo como prova de execução. T3 pode propor otimização de roteamento, nunca trocar modelos automaticamente sem validação e aprovação.


14. LIMITES DE PRIVACIDADE
Não coletar prompts, outputs completos, arquivos, chaves, cookies, emails ou mensagens brutas de erro. Sanitizar model IDs, provider e stage; aplicar controle de acesso por owner/projeto e retenção. Se houver tracing externo, exigir consentimento, redaction e allowlist. Agregados não podem expor dados pessoais em dimensões de cardinalidade alta.


15. SLO E ALERTAS PROPOSTOS
SLOs são propostas e exigem baseline: alertar quando auth failures surgirem, circuit breaker abrir, p95 ultrapassar alvo, cobertura de custo cair, unknownCostCalls crescer ou fallback independente falhar. Não fixar metas arbitrárias sem tráfego. Alertas devem ter deduplicação, severidade, janela e responsável. Um único timeout não deve disparar migração de gateway.


16. CONCORRÊNCIA E CUSTO REAL
Distinguir reserva de budget, tentativa efetiva, tokens reportados e cobrança confirmada. Retries podem duplicar gasto mesmo quando a resposta final é uma. Cobrança externa pode chegar depois da execução; reconciliar com invoice/provider quando houver dados. Não contabilizar dois transportes como uma única tentativa nem somar web fees inexistentes como zero.


17. INTERFACES FUTURAS PROPOSTAS
telemetry.run.inspect({runId}); telemetry.provider.health({provider}); telemetry.transport.compare({window}); telemetry.cost.coverage({projectId}); telemetry.usage.reconcile({runId}); telemetry.failure.breakdown({window}); telemetry.latency.percentiles({provider}); telemetry.budget.audit({runId}); telemetry.alert.configure({rule}); telemetry.export.redacted({projectId}). Dez interfaces de projeto, não endpoints já implementados.


18. MELHORIAS PRIORITÁRIAS
A Persistência agregada segura por run. B Medição p95 por estágio. C Reconciliação de custos reais e faturas. D Cobertura explícita de web fees. E Contadores além do buffer de 24 eventos. F Dashboards com status e timestamp. G SLOs com baseline. H Verificação de circuit breaker. I Classificação de falhas testada com provedores. J Exportação sem PII. K Correlation IDs. L Experimentos controlados de roteamento por custo/sucesso. Benefícios ainda não medidos.


19. TESTES DE ACEITAÇÃO
M01 sem budget não registra. M02 sem model não registra. M03 registra no máximo 24 eventos. M04 sanitiza provider e stage. M05 nunca registra prompt. M06 sucesso registra duração. M07 erro classifica auth 401. M08 429 vira rate_limit. M09 timeout vira timeout. M10 5xx vira upstream. M11 circuit aberto vira circuit_open. M12 transporte gateway correto. M13 transporte direto reconhecido. M14 fallback independente só com gateway falho e direct bem-sucedido. M15 configured sem observação é configured_unverified. M16 último sucesso é observed_healthy. M17 circuit aberto é degraded. M18 token ausente vira null. M19 token reportado zero permanece zero. M20 cobertura parcial não vira full. M21 preço desconhecido não vira zero. M22 falha potencialmente faturável entra unknownCostCalls. M23 web fees permanecem desconhecidas. M24 untrackedCalls detecta buffer insuficiente. M25 subtotal conhecido é identificado. M26 fatura não é confundida com estimativa. M27 ai router não inventa preço. M28 classificador trivial evita chamada. M29 falha de classificação preserva tentativa. M30 timeout de roteador aplica fallback. M31 logs não contêm segredo. M32 owner/projeto isolados em painel futuro. M33 Trace Lab não confunde telemetria com recibo de publicação. M34 alertas respeitam amostra mínima. M35 smoke E2E em staging mede uma chamada real, falha simulada, fallback e custo desconhecido. Testes especificados, não executados.


20. ROADMAP
Gate 0 autenticação e isolamento. Gate 1 testes determinísticos de observabilidade. Gate 2 métricas agregadas persistidas com TTL. Gate 3 correlação com execução e Trace Lab. Gate 4 custo e web fees reconciliáveis. Gate 5 dashboards e alertas calibrados. Gate 6 experimentos shadow e otimização de roteamento. Gate 7 smoke real, rollback por flag e auditoria de privacidade. Preservar integração existente.


21. CONCLUSÃO
MANUAL_175 expandido com contratos reais, custos de cobertura parcial, categorias de falha, status de transporte, roteamento econômico, 10 interfaces propostas, 35 testes e roadmap. Somente documentação; sem mudança de código, teste runtime, commit ou deploy.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
MANUAL_175 | STATUS: DOCUMENTED / AUDITED. Nenhum teste de runtime ou certificação de produção executado nesta auditoria.
Contrato operacional complementar: Correlacionar rota, provider, modelo, modalidade, latência, erro, tokens, preço versionado e cobrança reconciliada; evitar logs de prompts e segredos.
Teste de aceite proposto (não executado): Custo estimado e faturado exibidos separadamente; falha parcial não é custo zero presumido.
Evidências obrigatórias antes de VERIFIED: fonte e versão atual do código, adapter real e permissões, schemas, receipts e logs sem dados sensíveis, testes de concorrência/falha, custos, rollback e revisão independente.
Estados: DOCUMENTED = especificação; HYPOTHESIS = não demonstrado; BLOCKED = dependência/autorização ausente; VERIFIED apenas com prova reproduzível. Manual não concede acesso nem instala skill. Separar preparado, implementado, testado, commitado, publicado e homologado.
