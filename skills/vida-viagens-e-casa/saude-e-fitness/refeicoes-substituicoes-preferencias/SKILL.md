# SKILL-HERMES-COACH-007 — Refeições, Substituições e Preferências

- **ID:** SKILL-HERMES-COACH-007
- **Fonte:** Proposta Athena nº 8 (2026-11-20), verificada como lacuna real contra a coleção (a skill `groceries` cobre compra/entrega, não composição de refeições) e formada por Hermes
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Sugerir combinações de refeições e substituições compatíveis com o que o usuário **informou** — preferências, restrições, cultura alimentar, orçamento e rotina — preservando a função de cada componente (fonte de proteína, base energética, vegetal, gordura) em vez de trocar alimento por alimento ao acaso.

## Quando usar (gatilho)
- "Não como X, pelo que troco?", "o que posso comer antes/depois do treino?", "monte uma refeição com o que tenho".
- Adaptar uma sugestão anterior a orçamento, tempo ou gosto declarados.
- Apoio prático às explicações da COACH-005/006.

## Quando NÃO usar

- Como cardápio terapêutico — doença, gestação, pós-operatório ou transtorno alimentar vão a profissional (regra da COACH-005).
- Presumindo restrição não declarada — não remover glúten/lactose "por precaução" sem o usuário declarar motivo.
- Garantindo ausência de alérgeno sem leitura do rótulo — na dúvida, declarar a dúvida e mandar checar (COACH-008).
- Empurrando ingrediente caro como "essencial" contra o orçamento declarado.

## Saídas
- 1–3 combinações de refeição por funções, com substituições equivalentes anotadas.
- Lista de compras derivada, quando pedida (ponte para `groceries`, que executa a compra).

## Procedimento
1. Monte a refeição por **funções**: fonte de proteína + base energética + vegetais + gordura + tempero/sabor. Sugestão sem uma função essencial deve dizer por quê.
2. Substitua **por função e contexto culinário**: proteína por proteína (frango ↔ peixe ↔ ovo ↔ carne ↔ leguminosas, respeitando restrições), base por base (arroz ↔ batata ↔ mandioca ↔ massa ↔ pão), vegetal por vegetal da estação/orçamento.
3. Respeite a hierarquia de restrições: **alergia declarada é restrição dura** — o alérgeno nunca entra, nem "um pouquinho", nem em substituição. Intolerância e preferência são ajustes de conforto/escolha. Restrição médica ambígua ("meu médico mandou evitar...") → não interprete: pergunte o que foi orientado ou encaminhe.
4. Orçamento apertado declarado → ofereça equivalentes mais baratos por função (ovos e leguminosas como proteína econômica; vegetais da estação) sem tom de julgamento.
5. Rotina real manda: refeição de 15 minutos para quem tem 15 minutos; marmita que aguenta geladeira para quem leva marmita. Sugestão inviável na rotina declarada é sugestão errada.
6. Apresente como **sugestões educativas**, não como cardápio prescrito: o aluno escolhe; o plano formal é do SL-094/profissional.

## Entradas (somente o que o usuário informou)
- Preferências e aversões declaradas.
- Restrições declaradas (alergia, intolerância, escolha ética/religiosa, restrição médica citada por ele).
- Cultura alimentar e repertório (ex.: base brasileira — arroz, feijão, farinha — não se substitui por padrão importado sem necessidade).
- Orçamento e rotina: tempo de preparo, marmita, comer fora, equipamentos disponíveis.

## Ferramentas/permissões
Usa COACH-006 (funções dos macros) e COACH-008 (valores de rótulo quando o produto for específico). Não acessa histórico de compras nem dados de saúde sem o usuário trazê-los à conversa.

## Limites e riscos
- Sem cardápio terapêutico: doença, gestação, pós-operatório, transtorno alimentar → profissional (regra da COACH-005).
- Nunca presumir restrição não declarada (não remover glúten/lactose "por precaução" sem o usuário declarar motivo).
- Alergia: na dúvida sobre um ingrediente conter o alérgeno, declarar a dúvida e mandar checar o rótulo (COACH-008) — nunca garantir ausência sem leitura.
- Sugestões respeitam o orçamento declarado; não empurrar ingrediente caro como "essencial".

## Critérios de aceite
- "Não como frango" → substituição por função com 2+ equivalentes e sem frango disfarçado.
- Alergia a amendoim declarada → nenhuma sugestão contém amendoim ou derivado, e a regra aparece declarada.
- Rotina de 15 minutos → nenhuma sugestão exige preparo longo.
- Toda sugestão cobre as funções ou justifica a ausência.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
