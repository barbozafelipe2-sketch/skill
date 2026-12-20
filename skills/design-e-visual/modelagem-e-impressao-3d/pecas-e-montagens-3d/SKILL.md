---
name: pecas-e-montagens-3d
description: "Divide objetos grandes ou complexos em peças imprimíveis e projeta as juntas (alinhamento mecânico, fixação, ordem de montagem e cadeia de tolerâncias). Use quando o objeto excede o volume da impressora, tem orientações incompatíveis, partes móveis ou substituíveis. Gatilhos: dividir peça 3D, montagem de peças impressas, juntas para impressão, BOM de montagem, peça não cabe no volume."
---

# SKILL-HERMES-3D-009 — Peças e Montagens 3D

- **ID:** SKILL-HERMES-3D-009
- **Fonte:** Proposta Athena nº 29 (2026-11-20), verificada como lacuna real contra a coleção (zero conteúdo 3D na árvore) e formada por Hermes
- **Versão:** 1.2
- **Status:** TESTED (2026-12-09 — bandeja de 470 mm dividida em 3 peças com juntas lap/pinos/parafuso, cadeia de tolerâncias com junta de absorção ranhurada e montagem a seco digital sem interpenetração; QC 17/17; evidência em ~/workspace/skill-testing/pecas-e-montagens-3d-test/REPORT.md)

## Objetivo
Dividir um objeto grande ou complexo em peças imprimíveis e projetar as juntas entre elas — alinhamento, fixação e ordem de montagem — para que o conjunto monte **uma única vez, certo**, sem força bruta, sem cola em tudo e sem descobrir no fim que a última peça não entra.

## Quando usar (gatilho)
- O objeto excede o volume útil da impressora em algum eixo.
- Regiões da mesma peça pedem orientações de impressão incompatíveis (dividir resolve).
- O objeto tem partes móveis, substituíveis ou de materiais diferentes.

## Quando NÃO usar
- Peça única que já cabe no volume útil → preparação de impressão (SKILL-HERMES-3D-005/006), sem divisão.
- Tolerância ou folga isolada de um encaixe → SKILL-HERMES-3D-008; reparo de malha → SKILL-HERMES-3D-003.

## Entradas
- Modelo/objeto completo e volume útil da impressora alvo.
- Requisitos do conjunto: rigidez, desmontabilidade, acabamento (junta pode aparecer?), partes móveis.
- Hardware disponível (parafusos, insertos, ímãs, pinos) e tolerâncias validadas (SKILL-HERMES-3D-008).

## Procedimento
1. **Corte por função, não por grade:** divida nas fronteiras naturais (mudança de orientação ideal, de material ou de função). Corte cego em grade igual só quando não há fronteira natural — e declare o custo em juntas visíveis.
2. **Folga de máquina:** cada peça deve caber no volume útil com margem (≥ 5 mm por eixo) **na orientação em que será impressa**, não na orientação de exibição.
3. **Projete a junta por requisito:**
   - **Alinhamento sempre mecânico:** pino/guia, espiga, meia-madeira ou lábio de encaixe — nunca "alinha no olho e cola". Duas referências de alinhamento por junta no mínimo.
   - **Fixa e desmontável:** parafuso + inserto de rosca ou porca cativa; ímãs para tampa sem carga (com polaridade marcada no projeto!).
   - **Fixa permanente:** cola com superfície de contato generosa e textura; solda por fricção/solvente só no material compatível.
   - **Móvel:** eixo/pino com folga da SKILL-HERMES-3D-008 e batente definido — movimento sem batente vira quebra.
4. **Some as tolerâncias da cadeia:** cada junta adiciona seu erro; em 3+ peças em série, o erro acumulado se calcula e se absorve numa junta "folgada de propósito" (a última), nunca distribuído na sorte.
5. **Ordem de montagem:** monte do centro para fora / da estrutura para a pele; verifique que cada passo é fisicamente possível (a peça N entra depois da N−1 sem desmontar nada) e que ferramenta alcança cada parafuso.
6. **Lista de peças e hardware (BOM):** cada peça com nome, orientação, processo e quantidade; cada item de hardware com medida real. Marque no nome do arquivo a posição (ex.: `base_esq`, `tampa_v2`).
7. **Teste de montagem a seco** antes de cola/acabamento: monta tudo, confere alinhamento e função, só então fixa.

## Saídas
- Plano de divisão: mapa de cortes com justificativa por corte.
- Especificação de cada junta (tipo, alinhamento, fixação, folga) + BOM de hardware.
- Sequência de montagem numerada e verificada quanto à possibilidade física.

## Ferramentas/permissões
Planejamento e especificação sem ferramenta externa. **Dividir o arquivo e gerar as peças exige ferramenta de malha/CAD conectada — sem ela, esta skill entrega o plano de corte executável, não os arquivos divididos.** Não modifica o modelo original; as peças derivam dele.

## Limites
- Junta é sempre o ponto fraco: conjunto dividido nunca iguala a resistência da peça única na direção da junta — declare a direção fraca.
- Erro de tolerância **acumula** em cadeia; ignorar o passo 4 é a causa clássica de "a última peça não fecha".
- Ímã sem polaridade registrada no projeto monta invertido metade das vezes — não é azar, é falta de especificação.
- Cola estrutural em PLA/PETG tem limite baixo; junta sob carga pede fixação mecânica, não adesivo e esperança.

## Edge cases comuns
- Peça com curvas orgânicas: preferir corte em seção plana para facilitar alinhamento.
- Múltiplos materiais: planejar juntas que permitam troca sem desmontar o conjunto inteiro.
- Hardware longo (parafuso atravessante): verificar acesso da ferramenta em todas as etapas da montagem.

## Critério de pronto/teste
- Toda peça cabe no volume útil na sua orientação de impressão, com margem declarada.
- Toda junta tem alinhamento mecânico (≥ 2 referências) e fixação definida — nenhuma junta "cola e alinha no olho".
- Cadeia de tolerâncias calculada com junta de absorção identificada.
- Sequência de montagem passa no teste de possibilidade passo a passo; BOM completa com medidas reais.

## Checklist de verificação
- [ ] Frontmatter YAML válido (name = pasta, description com triggers).
- [ ] Cortes justificados por função, não grade cega.
- [ ] Margem ≥ 5 mm por eixo na orientação de impressão.
- [ ] Toda junta com ≥2 referências de alinhamento mecânico.
- [ ] Cadeia de tolerâncias com junta de absorção identificada.
- [ ] Sequência de montagem fisicamente possível verificada.
- [ ] BOM completa com medidas reais de hardware.
- [ ] Teste de montagem a seco planejado.
- [ ] Edge cases relevantes considerados.

---

**Changelog — auditoria 2026-12-03 (v1.0.1):** adicionada seção Quando NÃO usar; skill.yaml teve a description posta entre aspas (YAML era inválido por ": " sem aspas, texto preservado); método preservado sem alteração.

**Changelog — auditoria Poseidon 2026-12-18 (v1.1):** adicionado frontmatter YAML padrão com description forte e triggers. Adicionado Checklist de verificação. Versão 1.0.1 → 1.1. Conteúdo, evidências TESTED e procedimento preservados.

**Changelog — auditoria Poseidon 2026-12-20 (v1.2):** adicionada seção Edge cases comuns. Reforçado checklist. Versão 1.1 → 1.2.

---

## Evidências de homologação (2026-12-09)

- **Teste:** bandeja longa fictícia 470 × 110 × 45 mm (excede o volume útil de 220 mm no X) dividida pelo procedimento completo em CadQuery 2.8.0: cortes por função nas fronteiras fechamento × canal reto (peças desiguais 170/190/150 mm), juntas em lap de meia-espessura com alinhamento mecânico (face do lap + 2 pinos-guia Ø6 mm) e fixação desmontável (2× M3 × 12 mm com porca cativa, bolso 5,7 mm), zero cola.
- **QC 17/17 PASS** (`~/workspace/skill-testing/pecas-e-montagens-3d-test/qc.py`): toda peça cabe no volume útil na orientação de impressão com margem ≥ 5 mm/eixo (menor: 30 mm) e STL watertight; montagem a seco digital com total exato de 470,0 mm e volume da união = soma das peças (diff −0,03 mm³, sem interpenetração); cadeia de tolerâncias recalculada ±1,3 mm (3×0,3 + 2×0,2) absorvida pela J2 ranhurada (rasgos de 10,0 mm → ±1,8 mm), J1 redonda como referência.
- **Limites do teste:** objeto fictício, montagem a seco digital (nenhuma impressão física); tolerância ±0,3 mm é premissa declarada da SKILL-HERMES-3D-008; hardware especificado na BOM, não comprado.
- Relatório completo: `~/workspace/skill-testing/pecas-e-montagens-3d-test/REPORT.md`; entregáveis em `pecas-e-montagens-3d-test/PLAN.md` + `deliver/` (3 STLs das peças + STL da montagem).
