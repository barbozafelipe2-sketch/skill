---
name: cad-parametrico
description: "Projeta peças mecânicas e objetos funcionais como modelos paramétricos editáveis: dimensões dirigidas por parâmetros nomeados, intenção de projeto explícita e árvore de features ordenada. Use quando pedir peça nova com medidas, alterar tamanho/encaixe de peça existente sem remodelar do zero, ou garantir interfaces de montagem. Entrega especificação executável (ou modelo + STEP/STL se CAD conectado). Não use para reparar malha, converter formatos ou auditar imprimibilidade."
type: workflow
lifecycle: active
---

# SKILL-HERMES-3D-001 — CAD Paramétrico

- **ID:** SKILL-HERMES-3D-001
- **Fonte:** Proposta Athena nº 21 (2026-11-20), verificada como lacuna real contra a coleção (grep `blender/openscad/mesh/stl/impressão 3d`: zero conteúdo 3D) e formada por Hermes
- **Versão:** 1.2
- **Status:** TESTED (2026-12-08 — ver seção de evidências no fim deste arquivo)

## Objetivo
Projetar peças mecânicas e objetos funcionais como modelos paramétricos editáveis — dimensões dirigidas por parâmetros nomeados, intenção de projeto explícita e árvore de features ordenada — de modo que mudar uma medida atualize a peça inteira sem retrabalho, e que a peça já nasça compatível com o processo de fabricação alvo (FDM, resina ou usinagem).

## Quando usar (gatilho)
- Felipe pede uma peça nova com medidas (suporte, caixa, adaptador, tampa, encaixe).
- Uma peça existente precisa mudar de tamanho/encaixe sem remodelar do zero.
- A peça tem interfaces de montagem (furos, eixos, encaixes) que precisam bater com outra peça ou hardware.

## Quando NÃO usar
- Para reparar malha existente (SKILL-HERMES-3D-003), converter formatos (SKILL-HERMES-3D-007), auditar imprimibilidade (SKILL-HERMES-3D-004) ou fazer simulação estrutural/FEA — esta skill projeta a especificação paramétrica; tolerância real do processo é a SKILL-HERMES-3D-008.

## Entradas
- Função da peça e envelope máximo (comprimento × largura × altura, em mm).
- Interfaces obrigatórias: posições/dimensões de furos, eixos, superfícies de contato, hardware (parafuso, porca, ímã, inserto).
- Processo alvo e material pretendido (FDM/resina/externo), que definem espessuras mínimas e folgas (ver SKILL-HERMES-3D-008).
- Parâmetros que devem ficar ajustáveis (ex.: largura do encaixe) vs. dimensões fixas.

## Procedimento
1. **Declare a intenção de projeto** em uma frase por interface: o que encosta em quê, o que se move, o que é estrutural. Sem isso, não modele.
2. **Crie a tabela de parâmetros nomeados** (ex.: `largura_caixa`, `esp_parede`, `folga_encaixe`) com valor, unidade (sempre mm) e origem (medido, calculado ou chute declarado). Nada de número mágico solto no modelo.
3. **Esboços totalmente restritos:** cada sketch deve fechar sem graus de liberdade; dimensões vêm da tabela de parâmetros, não de valores digitados no sketch.
4. **Ordem da árvore de features:** corpo base → volumes aditivos → cortes/subtrações → furos e roscas → **filetes e chanfros por último** (filete cedo quebra quando o parâmetro muda).
5. **Projete pelo processo:** parede ≥ 2× a largura de extrusão no FDM (típico ≥ 0,84 mm, alvo 1,2 mm+), sem cantos internos vivos onde haverá carga, ângulos de saída quando a peça for removida de suporte/molde.
6. **Teste paramétrico:** varie cada parâmetro-chave ±20% e confirme que o modelo regenera sem erro e sem feature órfã. Se quebrar, a árvore está mal ordenada — corrija antes de entregar.
7. **Exporte nos dois trilhos:** STEP (troca CAD, preserva sólido) + STL ou 3MF (impressão), conferindo unidade e caixa envolvente na exportação (ver SKILL-HERMES-3D-007).

## Saídas
- Especificação paramétrica completa: tabela de parâmetros, ordem de features e decisões de interface — executável em qualquer CAD (Fusion 360, FreeCAD, Onshape, SolidWorks).
- Quando houver CAD conectado: o arquivo do modelo + exportações STEP e 3MF/STL verificadas.
- Lista de interfaces com folga/aperto pretendido por interface (insumo da SKILL-HERMES-3D-008).

## Ferramentas/permissões
Procedimento e especificação: nenhuma ferramenta externa. **Criar ou validar o arquivo binário do modelo exige CAD conectado (Fusion/FreeCAD/Onshape ou equivalente) — sem ele, esta skill entrega a especificação executável e o roteiro de modelagem, não um binário verificado.** Não altera arquivos de projeto existentes sem instrução explícita.

## Limites
- Unidade padrão é **milímetro**; qualquer entrada em polegada deve ser convertida e a conversão declarada (risco clássico de escala 25,4×).
- Tolerância nominal de projeto ≠ tolerância real do processo: a peça só está "certa" depois do cupom de teste da SKILL-HERMES-3D-008.
- Simulação estrutural (FEA) não faz parte desta skill; carga crítica exige validação separada.
- Filetes grandes sobre faces pequenas e padrões (patterns) pesados são as causas mais comuns de falha de regeneração — declarar quando usados.

## Critério de pronto/teste
- Tabela de parâmetros completa, sem dimensão crítica digitada fora dela.
- Modelo regenera sem erro com cada parâmetro-chave variado ±20%.
- Toda interface tem folga/aperto declarado e compatível com o processo alvo.
- Exportações conferidas: unidade mm, caixa envolvente igual à pretendida (±0,1 mm).

## Checklist de verificação
- [ ] Intenção de projeto declarada por interface.
- [ ] Tabela de parâmetros nomeados completa (valor, unidade mm, origem).
- [ ] Esboços restritos; nenhuma dimensão mágica fora da tabela.
- [ ] Árvore de features na ordem correta (filetes/chanfros por último).
- [ ] Espessuras e folgas compatíveis com processo alvo.
- [ ] Teste de regeneração ±20% nos parâmetros-chave passou.
- [ ] Exportações STEP + STL/3MF com unidade e bbox conferidas.

---

## Auditoria Olympus — estrutura SKILL MODE (Auto-auditoria 2026-12-03)

- **ID:** SKILL-HERMES-3D-001 · **Versão:** 1.2 · **Status:** TESTED (promovida em 2026-12-08 pelo programa horário de testes; evidências abaixo).

### Changelog
- 2026-12-17 — Daily audit Poseidon: adicionado frontmatter YAML padrão com description forte e triggers, Checklist de verificação explícito, versão 1.1 → 1.2. Estrutura, procedimento e evidências preservados.
- 2026-12-03 — Auto-auditoria lote 3: adicionada a seção Quando NÃO usar (única lacuna); **defeito pré-existente corrigido** — skill.yaml com description sem aspas e ": " no meio era YAML inválido; aspas adicionadas com o texto preservado e YAML revalidado. Versão 1.0 → 1.1.
- 2026-12-08 — Promovida a TESTED pelo programa horário de testes (evidências abaixo).

---

## Evidências de homologação (2026-12-08)

- **Teste:** peça funcional FDM completa projetada pelo procedimento — suporte de parede para aparelho fictício (49,6 × 34,0 × 44,0 mm) — em CadQuery 2.8.0 (kernel OpenCascade) instalado para o teste: intenção declarada por interface (5), tabela de parâmetros nomeados com origem (largura do suporte **derivada**, nunca digitada), árvore de features na ordem da skill (base → aditivos → furos → filetes por último), exports STEP + STL.
- **QC 25/25 PASS** (`~/workspace/skill-testing/cad-parametrico-test/qc.py`): sólido único válido; bbox 55,000 × 36,700 × 50,000 mm = envelope previsto pelos parâmetros (±0,1 mm); slot geométrico 50,2 = 49,6 + 2×0,30 mm de folga declarada; parede 2,40 mm ≥ 2× extrusão; **18 regenerações ±20%** (9 parâmetros-chave × 0,8/1,2) todas válidas com bbox prevista; STEP reimportado e STL watertight com o mesmo bbox.
- **Falhas reais corrigidas com regressão:** (1) filete de 2,0 mm quebrava a regeneração — exatamente a causa nº 1 nomeada nos Limites desta skill — por raio apertado na face de 2,4 mm e por um toco de aresta de 3,6 mm na silhueta (laterais mais baixas que a placa); corrigido com raio 1,6 mm derivado com margem, seletor restrito aos cantos externos e laterais em altura plena. (2) Furos construídos no plano XZ nasciam fora da placa e não cortavam — pego pelo check de volume do QC, corrigido com extrusão simétrica. (3) A regra "nada de número mágico" pegou no rascunho da especificação um `largura_suporte=60` digitado que daria folga de 2,8 mm/lado contra 0,30 pretendidos.
- **Limites do teste:** aparelho fictício; nenhum cupom físico impresso (tolerância real segue sendo a SKILL-HERMES-3D-008); filete interno do encontro piso↔placa fora do escopo, declarado na especificação.
- Relatório completo: `~/workspace/skill-testing/cad-parametrico-test/REPORT.md`; entregáveis em `cad-parametrico-test/deliver/` (STEP, STL, preview JPG) + `SPEC.md` + `model.py`.
