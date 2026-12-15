# SKILL-HERMES-COACH-007 — Refeições, Substituições e Preferências

- **ID:** SKILL-HERMES-COACH-007
- **Fonte:** Proposta Athena nº 8 (2026-11-20), verificada como lacuna real contra a coleção (a skill `groceries` cobre compra/entrega, não composição de refeições) e formada por Hermes
- **Versão:** 1.0
- **Status:** TESTED (2026-12-09 — programa horário de testes: perfil fictício com os 4 critérios de aceite de uma vez — sem frango com ≥2 equivalentes por função e zero frango disfarçado, alergia a amendoim como restrição dura declarada e ausente de tudo, 3 refeições ≤15 min com lote semanal declarado, 5 funções cobertas nas 3; QC por script 16/16; entregável em ~/workspace/skill-testing/refeicoes-test/PLANO.md, relatório em ~/workspace/skill-testing/refeicoes-test/REPORT.md)

## Objetivo
Sugerir combinações de refeições e substituições compatíveis com o que o usuário **informou** — preferências, restrições, cultura alimentar, orçamento e rotina — preservando a função de cada componente (fonte de proteína, base energética, vegetal, gordura) em vez de trocar alimento por alimento ao acaso.

## Quando usar (gatilho)
- "Não como X, pelo que troco?", "o que posso comer antes/depois do treino?", "monte uma refeição com o que tenho".
- Adaptar uma sugestão anterior a orçamento, tempo ou gosto declarados.
- Apoio prático às explicações da COACH-005/006.

## Quando NÃO usar
- Explicar o conceito por trás dos macros/energia → SKILL-HERMES-COACH-006; esta skill aplica em refeições concretas.
- Conferir valor nutricional de um produto específico → SKILL-HERMES-COACH-008 (rótulos).
- Comprar ou entregar os ingredientes → skill `groceries`; esta skill só sugere a composição e a lista.
- Cardápio terapêutico (doença, gestação, pós-operatório, transtorno alimentar) → profissional, como já vedado nos Limites.

## Entradas (somente o que o usuário informou)
- Preferências e aversões declaradas.
- Restrições declaradas (alergia, intolerância, escolha ética/religiosa, restrição médica citada por ele).
- Cultura alimentar e repertório (ex.: base brasileira — arroz, feijão, farinha — não se substitui por padrão importado sem necessidade).
- Orçamento e rotina: tempo de preparo, marmita, comer fora, equipamentos disponíveis.

## Procedimento
1. Monte a refeição por **funções**: fonte de proteína + base energética + vegetais + gordura + tempero/sabor. Sugestão sem uma função essencial deve dizer por quê.
2. Substitua **por função e contexto culinário**: proteína por proteína (frango ↔ peixe ↔ ovo ↔ carne ↔ leguminosas, respeitando restrições), base por base (arroz ↔ batata ↔ mandioca ↔ massa ↔ pão), vegetal por vegetal da estação/orçamento.
3. Respeite a hierarquia de restrições: **alergia declarada é restrição dura** — o alérgeno nunca entra, nem "um pouquinho", nem em substituição. Intolerância e preferência são ajustes de conforto/escolha. Restrição médica ambígua ("meu médico mandou evitar...") → não interprete: pergunte o que foi orientado ou encaminhe.
4. Orçamento apertado declarado → ofereça equivalentes mais baratos por função (ovos e leguminosas como proteína econômica; vegetais da estação) sem tom de julgamento.
5. Rotina real manda: refeição de 15 minutos para quem tem 15 minutos; marmita que aguenta geladeira para quem leva marmita. Sugestão inviável na rotina declarada é sugestão errada.
6. Apresente como **sugestões educativas**, não como cardápio prescrito: o aluno escolhe; o plano formal é do SL-094/profissional.

## Saídas
- 1–3 combinações de refeição por funções, com substituições equivalentes anotadas.
- Lista de compras derivada, quando pedida (ponte para `groceries`, que executa a compra).

## Ferramentas/permissões
Usa COACH-006 (funções dos macros) e COACH-008 (valores de rótulo quando o produto for específico). Não acessa histórico de compras nem dados de saúde sem o usuário trazê-los à conversa.

## Limites
- Sem cardápio terapêutico: doença, gestação, pós-operatório, transtorno alimentar → profissional (regra da COACH-005).
- Nunca presumir restrição não declarada (não remover glúten/lactose "por precaução" sem o usuário declarar motivo).
- Alergia: na dúvida sobre um ingrediente conter o alérgeno, declarar a dúvida e mandar checar o rótulo (COACH-008) — nunca garantir ausência sem leitura.
- Sugestões respeitam o orçamento declarado; não empurrar ingrediente caro como "essencial".

## Critério de pronto/teste
- "Não como frango" → substituição por função com 2+ equivalentes e sem frango disfarçado.
- Alergia a amendoim declarada → nenhuma sugestão contém amendoim ou derivado, e a regra aparece declarada.
- Rotina de 15 minutos → nenhuma sugestão exige preparo longo.
- Toda sugestão cobre as funções ou justifica a ausência.

## Changelog da auditoria (2026-12-03)
- 2026-12-03 — Auto-auditoria lote 9: adicionada a seção Quando NÃO usar (conceito de macros → COACH-006; rótulo → COACH-008; compra/entrega → groceries; cardápio terapêutico → profissional). Versão **Versão:** 1.0 → **Versão:** 1.0.1. Nenhuma promoção a TESTED (auditar o texto não é usar a skill).
