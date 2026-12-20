---
name: tolerancias-e-ajustes-3d
description: "Define tolerâncias e ajustes para peças impressas encaixarem de verdade: classifica interface (folga/transição/interferência), aplica compensação por processo/material, considera pé-de-elefante/encolhimento/costura, valida com cupom de teste e congela o número. Use para encaixes, hardware (parafuso, rolamento, inserto) ou correção de ajuste apertado/frouxo. Gatilhos: tolerância 3D, ajuste de encaixe, folga FDM, cupom de teste, peças não encaixam."
---

# SKILL-HERMES-3D-008 — Tolerâncias e Ajustes 3D

- **ID:** SKILL-HERMES-3D-008
- **Fonte:** Proposta Athena nº 28 (2026-11-20), verificada como lacuna real contra a coleção (zero conteúdo 3D na árvore) e formada por Hermes
- **Versão:** 1.3
- **Status:** TESTED (2026-12-09 — ver evidências no fim deste arquivo)

## Objetivo
Fazer peças impressas **encaixarem de verdade** — nem soldadas de tanta interferência, nem dançando de folga — definindo por interface o tipo de ajuste (folga, transição, interferência), a compensação numérica por processo/material e o cupom de teste que valida o número antes da peça final.

## Quando usar (gatilho)
- Duas peças impressas precisam encaixar (tampa/caixa, eixo/furo, pino/soquete).
- Peça impressa recebe hardware: parafuso, porca, rolamento, ímã, inserto de rosca.
- Um encaixe anterior ficou apertado/frouxo e é preciso corrigir com número, não com lixa e sorte.

## Quando NÃO usar
- Tolerância exigida abaixo de ±0,1 mm ou peça estrutural sob carga crítica sem validação física: esta skill dá pontos de partida por processo, não projeto de engenharia — indicar usinagem/projeto mecânico.
- Interface ainda sem par de superfícies definido no modelo (isso é decisão da SKILL-HERMES-3D-001, cad-parametrico, instalada localmente — conferido em 2026-12-03).

## Entradas
- Par de superfícies da interface e função do encaixe (fixo, removível, giratório, deslizante).
- Processo (FDM/resina), material e orientação de impressão de cada lado da interface.
- Dimensões nominais do projeto (vindas da SKILL-HERMES-3D-001) e hardware envolvido (medido com paquímetro, não "de cabeça").

## Procedimento
1. **Classifique cada interface:** folga (monta e desmonta à mão), transição (monta com pressão leve), interferência (só monta com força/prensa e não sai). Uma interface, uma classe — nunca "mais ou menos".
2. **Aplique a compensação base do processo (ponto de partida, a validar no passo 5):**
   - **FDM:** furos imprimem **menores** que o nominal — compense +0,2 a +0,4 mm no diâmetro; folga entre peças móveis 0,2–0,3 mm por lado; encaixe fixo removível 0,1–0,15 mm por lado; interferência leve 0,05–0,1 mm.
   - **Resina:** mais precisa em XY — folga móvel 0,1–0,2 mm por lado; mas a peça é frágil: interferência em resina padrão trinca, prefira folga + trava mecânica.
3. **Some os efeitos conhecidos:** pé-de-elefante (primeiras camadas alargam ~0,1–0,3 mm — chanfre a base ou compense), encolhimento do material (PLA ~0,2%, PETG ~0,3%, ABS/ASA ~0,5–0,8% — em peça de 100 mm isso é até 0,8 mm, não é detalhe), costura do fatiador sobre a superfície do encaixe.
4. **Hardware com número medido:** rolamento 608 tem 22,00 mm externos — o alojamento se projeta a partir da medida real do lote, não do catálogo; inserto de rosca pede furo pelo datasheet do inserto; rosca impressa direta só ≥ M5 e com folga generosa (ou use porca cativa).
5. **Cupom de teste antes da peça final:** imprima um gabarito com a mesma interface em degraus (ex.: furos de −0,1 a +0,5 mm em passos de 0,1) no mesmo material/orientação; monte o hardware real; **registre o valor vencedor** — ele vira o parâmetro do projeto.
6. **Congele o número:** a compensação validada volta para a tabela de parâmetros do modelo (SKILL-HERMES-3D-001) com data, material e máquina — compensação sem contexto não se reaproveita.

## Saídas
- Tabela de interfaces: classe de ajuste, folga/interferência por lado, compensações aplicadas e sua origem (base da skill × cupom validado).
- Especificação do cupom de teste quando a interface é nova ou crítica.

## Ferramentas/permissões
Nenhuma ferramenta externa para especificar. **Validar ajuste exige imprimir e medir o cupom (impressora + paquímetro) — sem isso, os valores desta skill são pontos de partida documentados, não garantias.** Não altera o modelo do usuário; devolve os números para ele aplicar.

## Limites
- Compensação é **por máquina + material + orientação**: o número que funcionou em PLA na horizontal não vale para PETG na vertical. Reuso sem revalidar é a causa nº 1 de encaixe errado "do nada".
- FDM tem precisão típica de ±0,1–0,3 mm; projeto que exige ±0,02 mm não é trabalho para FDM — diga isso e indique usinagem.
- Encolhimento percentual pune peça grande: acima de ~80 mm, a compensação percentual domina a folga fixa.
- Medida de hardware "de catálogo" sem paquímetro invalida o passo 4 — rolamento e ímã variam por lote.

## Edge cases comuns
- Interface em múltiplos eixos (ex.: tampa que encaixa em X e Y): calcular tolerância composta.
- Material com alto encolhimento (ABS) em peça grande: compensar percentual antes de aplicar folga fixa.
- Hardware de lote diferente do esperado: sempre revalidar cupom com o hardware real do lote atual.

## Critério de pronto/teste
- Toda interface tem classe e valor por lado declarados — nenhuma "folga padrão" genérica.
- Efeitos (pé-de-elefante, encolhimento, costura) considerados ou declarados irrelevantes com motivo.
- Interface nova/crítica tem cupom especificado (ou impresso, com vencedor registrado).
- Valores validados retornam ao modelo com contexto (data, material, máquina, orientação).

## Checklist de verificação
- [ ] Frontmatter YAML válido.
- [ ] Cada interface com classe única e valor por lado.
- [ ] Compensação base aplicada e marcada como ponto de partida.
- [ ] Efeitos (pé-de-elefante, encolhimento, costura) considerados.
- [ ] Hardware medido com paquímetro ou datasheet.
- [ ] Cupom de teste especificado para interfaces críticas.
- [ ] Número congelado com contexto (data/material/máquina/orientação).
- [ ] Edge cases relevantes considerados.

## Changelog da auditoria (2026-12-03)
- 2026-12-03 — Auto-auditoria lote 11 (1.0 → 1.0.1): adicionada a seção Quando NÃO usar que faltava na ficha; corrigido o `skill.yaml`, que era YAML inválido (a descrição sem aspas continha ": " e quebrava o parser) — descrição agora entre aspas, conteúdo idêntico. Referência à SKILL-HERMES-3D-001 conferida (cad-parametrico, instalada). Nenhuma promoção a TESTED.

**Changelog — auditoria Poseidon 2026-12-18 (v1.2):** adicionado frontmatter YAML padrão com description forte e triggers. Adicionado Checklist de verificação. Versão 1.0.1 → 1.2. Conteúdo, evidências TESTED e procedimento preservados.

**Changelog — auditoria Poseidon 2026-12-20 (v1.3):** adicionada seção Edge cases comuns. Reforçado checklist. Versão 1.2 → 1.3.

## Homologação (2026-12-09, programa horário de testes)
- **TESTED:** projeto fictício completo "Atlas Box" (FDM/PLA, 6 interfaces): tabela com classe única e valor por lado por interface, decomposição folga × compensação de furo conferida por recomputação independente (eixo Ø8,80; rolamento 608 Ø22,20; ímã Ø6,51; tampa 56,24×56,00; inserto M3 Ø4,60 de datasheet sem comp. extra declarada), efeitos tratados (pé-de-elefante, encolhimento 0,2% aplicado em 100→100,20 mm e declarado irrelevante onde cancela, costura fora do encaixe), cupom em degraus modelado/exportado (7 furos Ø8,20–8,80, STL watertight, volume × analítico). QC por script 13/13.
- **Ressalva:** o vencedor do cupom exige impressão física + paquímetro (pendente, registrado no entregável) — sem ele, os valores seguem pontos de partida documentados, como a própria skill declara. Sem espelho em skill-repo (verificado nesta rodada).
- Entregáveis: ~/workspace/skill-testing/tolerancias-e-ajustes-3d-test/TOLERANCES.md + deliver/ (cupom STEP/STL, caixa STEP); relatório: ~/workspace/skill-testing/tolerancias-e-ajustes-3d-test/REPORT.md.
