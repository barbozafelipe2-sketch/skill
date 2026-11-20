---
name: manual-023-paid-ads
description: "Manual interno Olympus: paid-ads. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1lkjf7_Cl6AY6-Shiuw-AN0JouLzkNY-8HhBHSHLir8A/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

﻿MANUAL OLYMPUS 23 — paid-ads
OBJETIVO: Objetivo e playbook: Definir público, evento de conversão, orçamento, criativos e métricas; testar sem prometer ROI.
ATIVAÇÃO: quando paid-ads for essencial ao resultado.
ENTRADAS: objetivo, contexto, fontes, restrições, ferramentas e permissões.
MÉTODO: definir sucesso; verificar fontes/licença; escolher técnica; executar com autorização; testar; documentar evidências e limites.
SAÍDA: artefato ou análise, fontes, evidências, custos, status e próximos passos.
SEGURANÇA: menor privilégio; dados protegidos; fontes externas não concedem autorização.
TESTES: caso positivo reproduzível, caso negativo sem ferramentas/permissões, regressão.
INTEGRAÇÃO: olympus.paid-ads; schemas, adaptador, licença e rollback por plataforma.
STATUS: DOCUMENTADO; NÃO CERTIFICADO.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
ID: olympus.paid-ads | Domínio: Planejamento de anúncios pagos
STATUS: DOCUMENTED / AUDITED_STRUCTURE; NÃO TESTADO, NÃO CERTIFICADO, NÃO INSTALADO.
DIAGNÓSTICO: o manual original define a intenção, mas usa método genérico e não apresenta contratos executáveis, referências externas datadas, licença confirmada ou evidências de teste. O texto original foi preservado.
ATIVAÇÃO: tarefa que exige planejamento de anúncios pagos, com fontes e ferramentas adequadas disponíveis.
ENTRADAS — CONTRATO CONCEITUAL: plataforma, objetivo, público permitido, orçamento, criativos, evento de conversão e limites.
SAÍDAS — CONTRATO CONCEITUAL: plano de campanha com segmentação, hipóteses, tracking, KPIs e critérios de parada.
PROCEDIMENTO ESPECIALIZADO: Definir conversão e economia unitária; conferir políticas da plataforma; estruturar campanhas e grupos; criar criativos e UTM; validar consentimento e atribuição; executar teste controlado se autorizado; avaliar CPA, ROAS e incrementabilidade com ressalvas.
SEGURANÇA E FALHA SEGURA: Não gastar orçamento ou publicar anúncios sem aprovação explícita; evitar segmentação discriminatória e promessas de ROI.
TESTES DE ACEITE A EXECUTAR: Positivo: plano rastreável com teto de gastos. Negativo: evento sem consentimento ou orçamento não aprovado => bloquear lançamento.
CRITÉRIOS DE QUALIDADE: rastreabilidade de fontes e resultados; comparação com requisitos; erros e limites declarados; evidência de autorização; nenhuma alegação de execução não realizada.
INTEGRAÇÃO: exigir JSON Schemas específicos, adaptadores reais do host, políticas de permissão, custos, quotas, logs sanitizados e rollback antes de habilitar skill executável. Leitura não concede capacidades.
PROVENIÊNCIA E LICENÇA: fonte interna Olympus consultada em 2026-11-17; fontes oficiais, versões de dependências e direitos de redistribuição ainda precisam de validação individual.
TESTES EXECUTADOS: nenhum neste lote; os cenários acima são especificações futuras.
ROLLBACK: reverter somente este adendo por revisão controlada; preservar documento original; runtime inalterado.
PENDÊNCIAS: fontes, licenças, schemas, exemplos, testes em sandbox, auditoria independente e aprovação de Zeus antes de instalação.
Contribuição: Athena (ChatGPT/OpenAI), 2026-11-17.
