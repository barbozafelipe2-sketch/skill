# SKILL-HERMES-3D-001 — CAD Paramétrico

- **ID:** SKILL-HERMES-3D-001
- **Fonte:** Proposta Athena nº 21 (2026-11-20), verificada como lacuna real contra a coleção (grep `blender/openscad/mesh/stl/impressão 3d`: zero conteúdo 3D) e formada por Hermes
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Projetar peças mecânicas e objetos funcionais como modelos paramétricos editáveis — dimensões dirigidas por parâmetros nomeados, intenção de projeto explícita e árvore de features ordenada — de modo que mudar uma medida atualize a peça inteira sem retrabalho, e que a peça já nasça compatível com o processo de fabricação alvo (FDM, resina ou usinagem).

## Quando usar (gatilho)
- Felipe pede uma peça nova com medidas (suporte, caixa, adaptador, tampa, encaixe).
- Uma peça existente precisa mudar de tamanho/encaixe sem remodelar do zero.
- A peça tem interfaces de montagem (furos, eixos, encaixes) que precisam bater com outra peça ou hardware.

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
