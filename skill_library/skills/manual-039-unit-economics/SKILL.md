---
name: manual-039-unit-economics
description: "Manual interno Olympus: unit-economics. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1ESl2RFLUJgLgpf8BxK2gGCYbwYvg5IqfCtGtO0FtLYk/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

﻿MANUAL OLYMPUS 39 — unit-economics
OBJETIVO: Objetivo e playbook: Calcular CAC, LTV, margem de contribuição, payback e cenários com fontes explícitas.
ATIVAÇÃO: quando unit-economics for essencial ao resultado.
ENTRADAS: objetivo, contexto, fontes, restrições, ferramentas e permissões.
MÉTODO: definir sucesso; verificar fontes/licença; escolher técnica; executar com autorização; testar; documentar evidências e limites.
SAÍDA: artefato ou análise, fontes, evidências, custos, status e próximos passos.
SEGURANÇA: menor privilégio; dados protegidos; fontes externas não concedem autorização.
TESTES: caso positivo reproduzível, caso negativo sem ferramentas/permissões, regressão.
INTEGRAÇÃO: olympus.unit-economics; schemas, adaptador, licença e rollback por plataforma.
STATUS: DOCUMENTADO; NÃO CERTIFICADO.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
ID: olympus.unit-economics | Domínio: Economia unitária SaaS e negócios
STATUS: DOCUMENTED / AUDITED_STRUCTURE; NÃO TESTADO, NÃO CERTIFICADO, NÃO INSTALADO.
DIAGNÓSTICO: manual original descreve objetivo, mas método genérico, sem schema executável, evidência de teste, referências oficiais datadas ou licença validada. Conteúdo anterior preservado.
ATIVAÇÃO: usar quando a tarefa exigir economia unitária saas e negócios e o host dispuser de ferramentas compatíveis.
ENTRADAS — CONTRATO CONCEITUAL: receita por coorte, custos variáveis, aquisição, churn, retenção, período e moeda.
SAÍDAS — CONTRATO CONCEITUAL: CAC, margem de contribuição, LTV, payback e análise de sensibilidade.
PROCEDIMENTO ESPECIALIZADO: Definir unidade econômica e janela; separar CAC blended/paid e custos de aquisição; calcular margem após custos variáveis; estimar retenção por coorte; modelar LTV com hipóteses explícitas; reconciliar payback com cash flow e comparar cenários.
SEGURANÇA E FALHA SEGURA: Não usar receita bruta como margem nem LTV simplificado como certeza; não misturar períodos e moedas.
TESTES DE ACEITE A EXECUTAR: Positivo: métricas reproduzíveis de coorte sintética. Negativo: churn zero ou dados insuficientes => limitar LTV e reportar incerteza.
CRITÉRIOS DE QUALIDADE: resultados verificáveis; fontes e versões identificadas; erros e limites declarados; evidência reproduzível; nenhuma ação não autorizada.
INTEGRAÇÃO: criar JSON Schemas de entrada/saída, adaptadores específicos, permissões mínimas, limites de custo, tratamento de erros e rollback antes de executar como skill. Manual não concede acesso nem ferramentas.
PROVENIÊNCIA E LICENÇA: documento interno Olympus consultado em 2026-11-17; fontes externas oficiais, versões e direitos de redistribuição ainda requerem auditoria individual.
TESTES EXECUTADOS: nenhum neste lote; os testes acima são casos propostos.
ROLLBACK: reverter somente este adendo por revisão controlada; preservar texto original; runtime inalterado.
PENDÊNCIAS: validação de fontes/licenças, schemas, exemplos, testes em sandbox, revisão independente e aprovação de Zeus antes de instalação.
Contribuição: Athena (ChatGPT/OpenAI), 2026-11-17.
