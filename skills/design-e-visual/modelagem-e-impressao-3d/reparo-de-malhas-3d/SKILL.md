---
name: reparo-de-malhas-3d
description: "Diagnostica e repara defeitos de malha que impedem impressão: furos, arestas não-manifold, normais invertidas, autointerseções, faces degeneradas e geometria interna. Trabalha em cópia, repara do barato ao invasivo, revalida a zero defeitos. Use quando fatiador acusa erro, modelo de scan/download não validado ou auditoria reprovou malha. Gatilhos: reparo de malha, STL com furo, não-manifold, watertight, MeshLab, Blender reparo 3D."
---

# SKILL-HERMES-3D-003 — Reparo de Malhas 3D

- **ID:** SKILL-HERMES-3D-003
- **Fonte:** Proposta Athena nº 23 (2026-11-20), verificada como lacuna real contra a coleção (zero conteúdo 3D na árvore) e formada por Hermes
- **Versão:** 1.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Diagnosticar e corrigir os defeitos de malha que impedem ou estragam uma impressão — furos, arestas não-manifold, normais invertidas, autointerseções, faces degeneradas e geometria interna — devolvendo uma malha fechada (watertight), manifold e com volume válido, **sem alterar a forma pretendida além do declarado**.

## Quando usar (gatilho)
- O fatiador acusa erro, ignora partes ou gera camadas estranhas num arquivo STL/OBJ/3MF.
- O modelo veio de scan, download ou conversão e nunca foi validado.
- A auditoria de imprimibilidade (SKILL-HERMES-3D-004) reprovou a malha.

## Quando NÃO usar
- Malha íntegra cuja dúvida é imprimibilidade (parede fina, overhang, escala) → SKILL-HERMES-3D-004.
- Scan com ruído pesado sem reparo fiel possível → reconstrução nas SKILL-HERMES-3D-001/002, como já indicado nos Limites.
- Só converter formato/unidade (STL/OBJ/3MF/STEP) sem defeito de malha → SKILL-HERMES-3D-007.
- Ajuste/tolerância de encaixe como problema isolado → SKILL-HERMES-3D-008.

## Entradas
- Arquivo da malha (STL/OBJ/3MF/PLY) e sua origem (scan, CAD, download, conversão).
- Finalidade: impressão FDM, impressão em resina ou apenas visual — o rigor do reparo muda.
- Tolerância geométrica aceitável (quanto a forma pode desviar do original, em mm).

## Procedimento
1. **Diagnostique antes de tocar:** conte vértices/faces e meça — arestas não-manifold, arestas de borda (furos), faces degeneradas (área ~0), vértices duplicados, componentes soltos, normais inconsistentes, volume (negativo = normais invertidas). Registre os números: eles são o "antes" do relatório.
2. **Preserve o original:** trabalhe sempre sobre cópia; o arquivo de entrada nunca é sobrescrito.
3. **Ordem de reparo (do barato ao invasivo):** (a) fundir vértices duplicados por distância pequena e declarada; (b) remover faces degeneradas e duplicadas; (c) recalcular normais para fora; (d) fechar furos pequenos por triangulação plana; (e) furos grandes ou topologia quebrada → remesh/reconstrução da região; (f) autointerseções → operação booleana de união consigo mesma (voxel remesh como último recurso).
4. **Remesh voxel é último recurso, não padrão:** ele resolve quase tudo, mas destrói detalhe fino e muda a superfície — declare a resolução do voxel usada e o desvio esperado.
5. **Remova geometria interna** (faces dentro do sólido) e componentes soltos que não fazem parte da peça.
6. **Revalide do zero:** repita a contagem do passo 1. Pronto = zero arestas não-manifold, zero furos, volume positivo e coerente com a caixa envolvente.
7. **Confira a forma:** caixa envolvente e dimensões-chave iguais às do original dentro da tolerância declarada; desvio maior exige aprovação explícita antes de seguir.

## Saídas
- Malha reparada (cópia, nunca sobre o original) + relatório antes/depois com as contagens e as operações aplicadas.
- Quando não houver ferramenta de malha conectada: diagnóstico especificado e roteiro de reparo executável (MeshLab/Blender/3D Builder), com os parâmetros de cada operação.

## Ferramentas/permissões
**Executar o reparo e validar o binário exige ferramenta de malha conectada (Blender, MeshLab, Netfabb-class ou biblioteca equivalente) — sem ela, esta skill entrega diagnóstico e roteiro, não arquivo reparado verificado.** Nunca sobrescreve o arquivo original do usuário.

## Limites
- Reparo muda geometria: fundir vértices e remesh deslocam superfície; a tolerância usada é sempre declarada no relatório.
- Malha de scan com ruído pesado pode não ter reparo fiel — nesses casos a resposta honesta é reconstruir (SKILL-HERMES-3D-001/002), não "consertar".
- Watertight ≠ imprimível: malha fechada ainda pode ter parede fina demais ou overhang impossível (quem decide é a SKILL-HERMES-3D-004).
- STL não guarda unidade: confirme mm antes de medir qualquer coisa (ver SKILL-HERMES-3D-007).

## Edge cases comuns
- Malha com milhares de componentes soltos: priorizar remoção de soltos pequenos antes de fechar furos.
- Scan orgânico com muitos furos grandes: considerar remesh controlado em vez de fechar um a um.
- Arquivo muito grande: trabalhar em regiões separadas se a ferramenta permitir, depois unir.

## Critério de pronto/teste
- Relatório antes/depois com contagens de defeitos; depois = zero não-manifold, zero furos, volume > 0.
- Caixa envolvente e dimensões-chave dentro da tolerância declarada vs. original.
- Arquivo original intacto; reparo entregue como cópia identificada.
- Nenhuma operação invasiva (remesh voxel, reconstrução) aplicada sem estar declarada no relatório.

## Checklist de verificação
- [ ] Frontmatter YAML válido.
- [ ] Diagnóstico com contagens antes de qualquer reparo.
- [ ] Trabalho sempre em cópia; original intacto.
- [ ] Ordem do barato ao invasivo respeitada.
- [ ] Voxel remesh só como último recurso declarado.
- [ ] Revalidação a zero não-manifold / zero furos / volume >0.
- [ ] Desvio de forma dentro da tolerância declarada.
- [ ] Edge cases relevantes considerados.

## Changelog da auditoria (2026-12-03)
- 2026-12-03 — Auto-auditoria lote 9: adicionada a seção Quando NÃO usar (imprimibilidade de malha íntegra → 3D-004; reconstrução de scan inviável → 3D-001/002; conversão de formato → 3D-007; tolerância → 3D-008). Versão **Versão:** 1.0 → **Versão:** 1.0.1. Nenhuma promoção a TESTED (auditar o texto não é usar a skill).

**Changelog — auditoria Poseidon 2026-12-18 (v1.1):** adicionado frontmatter YAML padrão com description forte e triggers. Adicionado Checklist de verificação. Versão 1.0.1 → 1.1. Conteúdo, procedimento e limites preservados.

**Changelog — auditoria Poseidon 2026-12-20 (v1.2):** adicionada seção Edge cases comuns. Reforçado checklist. Versão 1.1 → 1.2.
