---
name: hercules-progresso-e-relatorio-mensal
description: Summarize logged Hercules Hub member progress and deliver the existing private monthly report without inventing results, estimated nutrition or unsupported claims.
---

# Hércules Hub — Progresso e relatório mensal

- ID do app: `HH-SKILL-COACH-002`
- Versão: 1.0.0
- Status: DOCUMENTED / RETIDA. Não concede escopo nem comprova execução hospedada.
- Integração de referência: `barbozafelipe2-sketch/hercules-hub`, `docs/skills/hercules-coach-progress/SKILL.md`.

## Ativação
Use quando o membro pedir progresso, consistência ou relatório do período e o aplicativo puder consultar sua própria conta autenticada. Esta skill não autoriza acesso a dados.

## Procedimento
1. Use o período e os registros da mesma conta, com escopo validado pelo servidor. Compare janelas equivalentes; se não houver janela anterior comparável, diga isso.
2. Separe registro, plano, estimativa, valor assumido e dado ausente. Ausência de registro não implica que o membro descansou ou comeu conforme o plano. Não invente peso, calorias, sessões ou melhora.
3. Relate o que está sustentado e uma sugestão simples que não altere o plano nem viole restrições. Quando solicitado, use a exportação privada já autorizada, preservando data e idioma.
4. Só afirme que o documento foi entregue quando a exportação retornar com sucesso. Não exponha registros a outro membro, ferramentas públicas ou canais de marketing.

## Aceite mínimo
Apenas a conta correta tem evidência; janela parcial é identificada; registro ausente não vira medida; export usa o mesmo dado e respeita as permissões. Exija teste no fluxo do app antes de marcar como validada.
