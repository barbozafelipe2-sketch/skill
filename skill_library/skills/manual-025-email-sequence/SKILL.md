---
name: manual-025-email-sequence
description: "Manual interno Olympus: email-sequence. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/15eO1qduFzQWRS0TujfR275EijcqCRXKzJkf0b_gCv6o/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

﻿MANUAL OLYMPUS 25 — email-sequence
OBJETIVO: Objetivo e playbook: Planejar sequência de boas-vindas, nutrição e recuperação com consentimento e opt-out.
ATIVAÇÃO: quando email-sequence for essencial ao resultado.
ENTRADAS: objetivo, contexto, fontes, restrições, ferramentas e permissões.
MÉTODO: definir sucesso; verificar fontes/licença; escolher técnica; executar com autorização; testar; documentar evidências e limites.
SAÍDA: artefato ou análise, fontes, evidências, custos, status e próximos passos.
SEGURANÇA: menor privilégio; dados protegidos; fontes externas não concedem autorização.
TESTES: caso positivo reproduzível, caso negativo sem ferramentas/permissões, regressão.
INTEGRAÇÃO: olympus.email-sequence; schemas, adaptador, licença e rollback por plataforma.
STATUS: DOCUMENTADO; NÃO CERTIFICADO.




AUDITORIA E PADRONIZAÇÃO ATHENA — 2026-11-17 — v1.1
ID: olympus.email-sequence | Domínio: Sequências de e-mail consentidas
STATUS: DOCUMENTED / AUDITED_STRUCTURE; NÃO TESTADO, NÃO CERTIFICADO, NÃO INSTALADO.
DIAGNÓSTICO: o manual original define a intenção, mas usa método genérico e não apresenta contratos executáveis, referências externas datadas, licença confirmada ou evidências de teste. O texto original foi preservado.
ATIVAÇÃO: tarefa que exige sequências de e-mail consentidas, com fontes e ferramentas adequadas disponíveis.
ENTRADAS — CONTRATO CONCEITUAL: objetivo, audiência consentida, estágio do funil, frequência, tom e provedor.
SAÍDAS — CONTRATO CONCEITUAL: mapa de mensagens, calendário, gatilhos, templates e opt-out.
PROCEDIMENTO ESPECIALIZADO: Segmentar destinatários por consentimento; definir entrada/saída e frequência; redigir sequência de boas-vindas/nutrição/recuperação; revisar remetente, assunto e links; testar personalização, entrega, descadastro e supressão; medir resultados sem exposição de PII.
SEGURANÇA E FALHA SEGURA: Não enviar sem autorização e base legal; honrar opt-out e evitar listas compradas ou dados sensíveis.
TESTES DE ACEITE A EXECUTAR: Positivo: usuário consentido recebe sequência de teste. Negativo: descadastrado => nunca reentrar.
CRITÉRIOS DE QUALIDADE: rastreabilidade de fontes e resultados; comparação com requisitos; erros e limites declarados; evidência de autorização; nenhuma alegação de execução não realizada.
INTEGRAÇÃO: exigir JSON Schemas específicos, adaptadores reais do host, políticas de permissão, custos, quotas, logs sanitizados e rollback antes de habilitar skill executável. Leitura não concede capacidades.
PROVENIÊNCIA E LICENÇA: fonte interna Olympus consultada em 2026-11-17; fontes oficiais, versões de dependências e direitos de redistribuição ainda precisam de validação individual.
TESTES EXECUTADOS: nenhum neste lote; os cenários acima são especificações futuras.
ROLLBACK: reverter somente este adendo por revisão controlada; preservar documento original; runtime inalterado.
PENDÊNCIAS: fontes, licenças, schemas, exemplos, testes em sandbox, auditoria independente e aprovação de Zeus antes de instalação.
Contribuição: Athena (ChatGPT/OpenAI), 2026-11-17.
