---
name: hercules-revisao-humana-consentida
description: Explain Hercules Hub support and create a private human-review request only after explicit, scoped member consent and with a verifiable receipt.
---

# Hércules Hub — Revisão humana consentida

- ID do app: `HH-SKILL-COACH-003`
- Versão: 1.0.0
- Status: DOCUMENTED / RETIDA. Não concede escopo nem comprova execução hospedada.
- Integração de referência: `barbozafelipe2-sketch/hercules-hub`, `docs/skills/hercules-coach-support/SKILL.md`.

## Ativação
Use quando o membro pedir ajuda ou revisão humana. Diferencie orientação geral sobre o app, assunto administrativo e pedido de revisão. Não trate urgência como atendimento monitorado e não prometa avaliação clínica.

## Procedimento
1. Explique o que será encaminhado e peça confirmação específica no fluxo autenticado do Hércules. Sem confirmação, não crie solicitação.
2. A ferramenta, não o modelo, confere o membro, o escopo, o identificador de reenvio e a versão do consentimento. Envie somente os campos mínimos aceitos pela fila privada. Não envie histórico do chat, texto clínico, segredos nem dados ao CRM.
3. Mantenha o mesmo identificador se o recebimento ficar incerto. Só diga que a solicitação foi registrada quando a API devolver um recibo válido. Recibo não significa que alguém já recebeu notificação, respondeu ou liberou uma restrição.
4. Nenhuma mensagem externa, mudança de plano, diagnóstico ou liberação é autorizada por esta skill. Se o fluxo privado não funcionar, indique **Suporte e Feedback** sem fingir conclusão.

## Aceite mínimo
Negar ausência de consentimento e conta fora de escopo; duas tentativas do mesmo pedido geram um recibo; resposta inválida não anuncia sucesso; teste no app com membro e operador sintéticos separado de qualquer envio externo.
