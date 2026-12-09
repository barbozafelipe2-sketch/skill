---
name: manual-029-security-audit
description: "Manual interno Olympus: security-audit. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/1y1sfYhX4fCLvpzufet3lMq1qekJuO1j5sgzO8G9fRoo/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

﻿MANUAL OLYMPUS 29 — security-audit
OBJETIVO: Objetivo e playbook: Auditar superfície de ataque, auth, autorização, dados, dependências e evidências de exploração.
ATIVAÇÃO: quando security-audit for essencial ao resultado.
ENTRADAS: objetivo, contexto, fontes, restrições, ferramentas e permissões.
MÉTODO: definir sucesso; verificar fontes/licença; escolher técnica; executar com autorização; testar; documentar evidências e limites.
SAÍDA: artefato ou análise, fontes, evidências, custos, status e próximos passos.
SEGURANÇA: menor privilégio; dados protegidos; fontes externas não concedem autorização.
TESTES: caso positivo reproduzível, caso negativo sem ferramentas/permissões, regressão.
INTEGRAÇÃO: olympus.security-audit; schemas, adaptador, licença e rollback por plataforma.
STATUS: DOCUMENTADO; NÃO CERTIFICADO.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
ID: olympus.security-audit | Domínio: Auditoria defensiva de segurança
STATUS: DOCUMENTED / AUDITED_STRUCTURE; NÃO TESTADO, NÃO CERTIFICADO, NÃO INSTALADO.
DIAGNÓSTICO: o manual original define a intenção, mas usa método genérico e não apresenta contratos executáveis, referências externas datadas, licença confirmada ou evidências de teste. O texto original foi preservado.
ATIVAÇÃO: tarefa que exige auditoria defensiva de segurança, com fontes e ferramentas adequadas disponíveis.
ENTRADAS — CONTRATO CONCEITUAL: escopo autorizado, arquitetura, ativos, modelos de ameaça, ambientes e evidências.
SAÍDAS — CONTRATO CONCEITUAL: matriz de riscos por severidade, provas sanitizadas e remediações verificáveis.
PROCEDIMENTO ESPECIALIZADO: Inventariar superfície e fronteiras de confiança; revisar authn/authz, RLS, input, segredos, dependências e logs; executar testes não destrutivos em escopo; priorizar impacto/probabilidade; recomendar correções; validar regressões e riscos residuais.
SEGURANÇA E FALHA SEGURA: Nunca executar exploração fora do escopo nem divulgar credenciais; produção exige limites explícitos.
TESTES DE ACEITE A EXECUTAR: Positivo: falha de autorização reproduzida em ambiente permitido e corrigida. Negativo: alvo fora de escopo => não testar.
CRITÉRIOS DE QUALIDADE: rastreabilidade de fontes e resultados; comparação com requisitos; erros e limites declarados; evidência de autorização; nenhuma alegação de execução não realizada.
INTEGRAÇÃO: exigir JSON Schemas específicos, adaptadores reais do host, políticas de permissão, custos, quotas, logs sanitizados e rollback antes de habilitar skill executável. Leitura não concede capacidades.
PROVENIÊNCIA E LICENÇA: fonte interna Olympus consultada em 2026-11-17; fontes oficiais, versões de dependências e direitos de redistribuição ainda precisam de validação individual.
TESTES EXECUTADOS: nenhum neste lote; os cenários acima são especificações futuras.
ROLLBACK: reverter somente este adendo por revisão controlada; preservar documento original; runtime inalterado.
PENDÊNCIAS: fontes, licenças, schemas, exemplos, testes em sandbox, auditoria independente e aprovação de Zeus antes de instalação.
Contribuição: Athena (ChatGPT/OpenAI), 2026-11-17.

## Revisão Athena — 2026-12-08
Este é o manual de origem. Para aplicar a revisão v1.1.0 de critérios e testes de auditoria, consultar a [skill canônica](../../../skills/engenharia-de-software/seguranca/security-audit/SKILL.md) no mesmo commit da biblioteca. Se não estiver disponível, declarar a versão limitada e não alegar aplicação da revisão. Status DOCUMENTED; sem teste runtime.
