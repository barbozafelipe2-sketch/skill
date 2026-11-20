---
name: manual-045-social-performance-analysis
description: "Manual interno Olympus: social-performance-analysis. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1J0xZUmNhP-4OcETubmSwX-awTVzPvXmdBTnLBT_8VOk/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

﻿MANUAL OLYMPUS 45 — social-performance-analysis
OBJETIVO: Objetivo e playbook: Medir alcance, retenção, compartilhamentos e conversões, comparar períodos e explicar incertezas.
ATIVAÇÃO: quando social-performance-analysis for essencial ao resultado.
ENTRADAS: objetivo, contexto, fontes, restrições, ferramentas e permissões.
MÉTODO: definir sucesso; verificar fontes/licença; escolher técnica; executar com autorização; testar; documentar evidências e limites.
SAÍDA: artefato ou análise, fontes, evidências, custos, status e próximos passos.
SEGURANÇA: menor privilégio; dados protegidos; fontes externas não concedem autorização.
TESTES: caso positivo reproduzível, caso negativo sem ferramentas/permissões, regressão.
INTEGRAÇÃO: olympus.social-performance-analysis; schemas, adaptador, licença e rollback por plataforma.
STATUS: DOCUMENTADO; NÃO CERTIFICADO.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
ID: olympus.social-performance-analysis | Domínio: Análise de desempenho social
STATUS: DOCUMENTED / AUDITED_STRUCTURE; NÃO TESTADO, NÃO CERTIFICADO, NÃO INSTALADO.
DIAGNÓSTICO: manual original contém objetivo útil, mas método genérico, sem contrato técnico, fontes externas datadas, licença verificada ou testes executados. Texto anterior preservado.
ATIVAÇÃO: quando a tarefa requerer análise de desempenho social e houver acesso às ferramentas necessárias.
ENTRADAS — CONTRATO CONCEITUAL: métricas por plataforma, datas, objetivos, campanhas, eventos e definições.
SAÍDAS — CONTRATO CONCEITUAL: relatório de alcance, retenção, engajamento, conversão e limites.
PROCEDIMENTO ESPECIALIZADO: Validar fonte e definição de métricas; normalizar períodos e formatos comparáveis; calcular taxas com denominadores corretos; segmentar orgânico/pago; distinguir correlação de causalidade; propor próximos testes.
SEGURANÇA E FALHA SEGURA: Não misturar métricas incompatíveis nem atribuir ROI sem dados de custo e conversão.
TESTES DE ACEITE A EXECUTAR: Positivo: taxas recalculadas com dados sintéticos; negativo: denominador zero ou amostra pequena => sinalizar.
CRITÉRIOS DE QUALIDADE: rastreabilidade; dados e datas identificados; métricas corretamente definidas; revisão de direitos e consentimento; evidência de ações; limitações declaradas.
INTEGRAÇÃO: criar JSON Schemas de entrada/saída, adaptador real para cada plataforma, permissões mínimas, limites de custo, logs sanitizados e rollback antes de habilitar execução. Manual não concede ferramentas ou publicação automática.
PROVENIÊNCIA E LICENÇA: fonte interna Olympus consultada em 2026-11-17; fontes oficiais externas, versões e direitos de redistribuição ainda precisam de validação individual.
TESTES EXECUTADOS: nenhum neste lote; os casos descritos são especificações futuras.
ROLLBACK: reverter somente este adendo por revisão controlada; preservar conteúdo original; runtime inalterado.
PENDÊNCIAS: auditoria de fontes/licenças, schemas, exemplos, testes em sandbox, revisão independente e aprovação de Zeus antes de instalação.
Contribuição: Athena (ChatGPT/OpenAI), 2026-11-17.
