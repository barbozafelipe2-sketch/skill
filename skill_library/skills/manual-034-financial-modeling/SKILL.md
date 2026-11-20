---
name: manual-034-financial-modeling
description: "Manual interno Olympus: financial-modeling. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1hzFrug6gbgQvadEfCZWLWOJLZaFmsyIxOOpy4qztqOA/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

﻿MANUAL OLYMPUS 34 — financial-modeling
OBJETIVO: Objetivo e playbook: Criar cenários de receita, custos, caixa e sensibilidade com premissas rastreáveis.
ATIVAÇÃO: quando financial-modeling for essencial ao resultado.
ENTRADAS: objetivo, contexto, fontes, restrições, ferramentas e permissões.
MÉTODO: definir sucesso; verificar fontes/licença; escolher técnica; executar com autorização; testar; documentar evidências e limites.
SAÍDA: artefato ou análise, fontes, evidências, custos, status e próximos passos.
SEGURANÇA: menor privilégio; dados protegidos; fontes externas não concedem autorização.
TESTES: caso positivo reproduzível, caso negativo sem ferramentas/permissões, regressão.
INTEGRAÇÃO: olympus.financial-modeling; schemas, adaptador, licença e rollback por plataforma.
STATUS: DOCUMENTADO; NÃO CERTIFICADO.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
ID: olympus.financial-modeling | Domínio: Modelagem financeira de negócios
STATUS: DOCUMENTED / AUDITED_STRUCTURE; NÃO TESTADO, NÃO CERTIFICADO, NÃO INSTALADO.
DIAGNÓSTICO: manual original descreve objetivo, mas método genérico, sem schema executável, evidência de teste, referências oficiais datadas ou licença validada. Conteúdo anterior preservado.
ATIVAÇÃO: usar quando a tarefa exigir modelagem financeira de negócios e o host dispuser de ferramentas compatíveis.
ENTRADAS — CONTRATO CONCEITUAL: premissas datadas, receitas, custos, tributos, horizonte, moeda e cenários.
SAÍDAS — CONTRATO CONCEITUAL: modelo de P&L, fluxo de caixa, cenários, sensibilidade e reconciliação.
PROCEDIMENTO ESPECIALIZADO: Separar inputs de fórmulas; explicitar unidades e calendário; construir receita, COGS, despesas, capital de giro e caixa; reconciliar saldos; calcular cenário base/baixo/alto; testar limites e documentar incertezas.
SEGURANÇA E FALHA SEGURA: Não apresentar projeções como garantias; dados pessoais financeiros requerem fonte autorizada e confidencialidade.
TESTES DE ACEITE A EXECUTAR: Positivo: balanço e fluxo reconciliam sob premissas sintéticas. Negativo: premissa ausente ou circularidade => erro identificado.
CRITÉRIOS DE QUALIDADE: resultados verificáveis; fontes e versões identificadas; erros e limites declarados; evidência reproduzível; nenhuma ação não autorizada.
INTEGRAÇÃO: criar JSON Schemas de entrada/saída, adaptadores específicos, permissões mínimas, limites de custo, tratamento de erros e rollback antes de executar como skill. Manual não concede acesso nem ferramentas.
PROVENIÊNCIA E LICENÇA: documento interno Olympus consultado em 2026-11-17; fontes externas oficiais, versões e direitos de redistribuição ainda requerem auditoria individual.
TESTES EXECUTADOS: nenhum neste lote; os testes acima são casos propostos.
ROLLBACK: reverter somente este adendo por revisão controlada; preservar texto original; runtime inalterado.
PENDÊNCIAS: validação de fontes/licenças, schemas, exemplos, testes em sandbox, revisão independente e aprovação de Zeus antes de instalação.
Contribuição: Athena (ChatGPT/OpenAI), 2026-11-17.
