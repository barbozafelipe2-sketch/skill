# SKILL-HERMES-3D-007 — Conversão de Formatos 3D (STL/OBJ/3MF/STEP)

- **ID:** SKILL-HERMES-3D-007
- **Fonte:** Proposta Athena nº 27 (2026-11-20), verificada como lacuna real contra a coleção (zero conteúdo 3D na árvore) e formada por Hermes
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Converter modelos entre formatos 3D (STL, OBJ, 3MF, STEP e vizinhos) sem perder o que importa: **unidade, escala, orientação e fidelidade geométrica** — registrando o que cada formato não consegue carregar, para a conversão nunca ser uma caixa-preta que devolve a peça 25,4× maior em silêncio.

## Quando usar (gatilho)
- O arquivo chegou num formato e o destino (fatiador, CAD, cliente) pede outro.
- A peça abriu gigante ou minúscula no destino (sintoma clássico de unidade).
- É preciso sair de malha para CAD (STEP) ou de CAD para impressão (3MF/STL).

## Entradas
- Arquivo de origem e formato de destino.
- Unidade de origem, se conhecida (ou a caixa envolvente esperada da peça, para inferir).
- Finalidade do destino: impressão, edição em CAD, visualização ou arquivo.

## Procedimento
1. **Identifique o que cada formato carrega** antes de converter:
   - **STL:** só triângulos. **Sem unidade** (mm é convenção, não dado), sem cor/material, sem estrutura. Binário é compacto; ASCII é legível e enorme.
   - **OBJ:** malha + MTL (cor/textura), unidade igualmente **não declarada**.
   - **3MF:** malha com **unidade explícita**, cor/material e metadados — formato preferido para impressão moderna.
   - **STEP:** sólido B-rep (superfícies exatas), unidade explícita, padrão de troca CAD (AP203/214/242). É o único da lista que preserva geometria editável de verdade.
   - **PLY:** malha com cor por vértice — comum em scan.
2. **Fixe a unidade de origem:** meça a caixa envolvente e compare com o tamanho esperado da peça. Razão ~25,4 = polegada↔mm; ~10 = cm↔mm; ~1000 = m↔mm. Declare o fator aplicado — nunca "ajustei a escala" sem número.
3. **Orientação:** confirme o eixo para cima (Z-up em impressão/CAD vs. Y-up em parte do mundo visual). Converter sem checar troca altura por profundidade.
4. **CAD → malha (STEP→STL/3MF):** defina a tolerância de tessitura — altura de corda (chord height) típica 0,01–0,05 mm e ângulo 5–15°; tolerância frouxa facetiza curvas visíveis, apertada demais explode o arquivo. Registre os valores usados.
5. **Malha → CAD (STL/OBJ→STEP):** declare que isso é **reconstrução**, não recuperação: o resultado é casca facetada ou superfície ajustada, não o sólido paramétrico original. Para interface crítica, remodelar (SKILL-HERMES-3D-001) é a resposta honesta.
6. **Valide a saída:** caixa envolvente confere com a origem (±0,1 mm após o fator de escala declarado), volume > 0, malha fechada se o destino é impressão (senão, SKILL-HERMES-3D-003).
7. **Registre a conversão:** origem → destino, fator de escala, tolerância de tessitura, o que se perdeu (cor? estrutura? parametria?).

## Saídas
- Arquivo convertido + registro da conversão (fator de escala, tolerâncias, perdas declaradas).
- Sem ferramenta conectada: especificação da conversão com todos os parâmetros prontos para executar em CAD/conversor.

## Ferramentas/permissões
**Executar a conversão e validar o binário exige CAD/conversor conectado (FreeCAD, Blender, Fusion ou equivalente) — sem ele, esta skill entrega a especificação e o diagnóstico de unidade/escala, não arquivo convertido verificado.** O arquivo original nunca é sobrescrito.

## Limites
- STL/OBJ **não têm unidade**: toda conversão a partir deles carrega uma inferência de escala que deve ser declarada e conferida pela caixa envolvente.
- Malha→STEP não restaura intenção de projeto, esboços nem parâmetros — quem prometer isso está vendendo casca facetada como CAD.
- Cor/textura se perde em STL e em STEP sem AP242/aparência; se cor importa, o trilho é OBJ/3MF.
- Tessitura é perda controlada, não zero: curvas viram facetas; a tolerância escolhida define o tamanho dessa perda.

## Critério de pronto/teste
- Fator de escala declarado e caixa envolvente da saída conferida contra a origem.
- Eixo para cima confirmado no destino.
- Perdas do formato (unidade/cor/parametria) registradas no relatório da conversão.
- Saída para impressão validada como malha fechada ou encaminhada ao reparo (003).
