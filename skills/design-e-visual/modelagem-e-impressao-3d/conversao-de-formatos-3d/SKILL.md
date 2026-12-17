---
name: conversao-de-formatos-3d
description: "Converte modelos entre formatos 3D (STL, OBJ, 3MF, STEP e vizinhos) preservando unidade, escala, orientação e fidelidade geométrica, registrando perdas de cada formato. Use quando o arquivo chegou num formato e o destino pede outro, a peça abriu com escala errada, ou é preciso sair de malha para CAD ou vice-versa. Entrega arquivo convertido + log da conversão (ou especificação se sem ferramenta). Não use para reparar malha quebrada ou remodelar do zero."
type: workflow
lifecycle: active
---

# SKILL-HERMES-3D-007 — Conversão de Formatos 3D (STL/OBJ/3MF/STEP)

- **ID:** SKILL-HERMES-3D-007
- **Fonte:** Proposta Athena nº 27 (2026-11-20), verificada como lacuna real contra a coleção (zero conteúdo 3D na árvore) e formada por Hermes
- **Versão:** 1.1
- **Status:** TESTED (2026-12-08 — ver seção de evidências no fim deste arquivo)

## Objetivo
Converter modelos entre formatos 3D (STL, OBJ, 3MF, STEP e vizinhos) sem perder o que importa: **unidade, escala, orientação e fidelidade geométrica** — registrando o que cada formato não consegue carregar, para a conversão nunca ser uma caixa-preta que devolve a peça 25,4× maior em silêncio.

## Quando usar (gatilho)
- O arquivo chegou num formato e o destino (fatiador, CAD, cliente) pede outro.
- A peça abriu gigante ou minúscula no destino (sintoma clássico de unidade).
- É preciso sair de malha para CAD (STEP) ou de CAD para impressão (3MF/STL).

## Quando NÃO usar
- O problema é a malha estar quebrada (buracos, normais, não-manifold), não o formato: reparar primeiro (SKILL-HERMES-3D-003) e só depois converter.
- É preciso remodelar a peça com parâmetros editáveis desde o zero: isso é modelagem (SKILL-HERMES-3D-001), não conversão.
- O destino é fatiar e imprimir já: com o arquivo num formato que o fatiador aceita, vá direto à preparação (FDM/resina); converter sem necessidade só adiciona perda.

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

## Checklist de verificação
- [ ] Formato de origem e destino identificados com o que cada um carrega.
- [ ] Unidade/escala inferida ou conhecida, fator declarado e bbox conferida (±0,1 mm).
- [ ] Orientação (Z-up vs Y-up) confirmada no destino.
- [ ] Tessitura (se CAD→malha) com tolerâncias registradas.
- [ ] Perdas (unidade, cor, parametria, estrutura) explicitamente registradas.
- [ ] Saída para impressão é malha fechada ou encaminhada a 003.
- [ ] Arquivo original preservado (nunca sobrescrito).

## Changelog
- 2026-12-17 — Daily audit Poseidon: adicionado frontmatter YAML padrão com description forte e triggers, Checklist de verificação explícito, versão 1.0.1 → 1.1. Estrutura e evidências preservadas.
- 2026-12-03 — auditoria estrutural (lote 4): adicionada a seção Quando NÃO usar (única lacuna contra o SKILL MODE); corrigido o skill.yaml, que era YAML inválido (description sem aspas com ": " no meio) — aspas adicionadas com o texto preservado. Versão 1.0 → 1.0.1.

## Evidências de homologação (2026-12-08)
- TESTED pelo programa horário de testes em 2026-12-08 — 4 conversões reais com conversor conectado (trimesh 5.2.2 + CadQuery 2.8.0/OpenCascade): A) STL em polegadas sem unidade → 3MF/STL em mm com fator 25,4 diagnosticado pelas razões da caixa (25,4/25,4/25,4), bbox erro ~0,0 mm, volume = origem × 25,4³, unidade millimeter conferida no XML do 3MF; B) OBJ Y-up → STL Z-up por rotação −90° em X, bbox erro <0,000002 mm, volume invariante, perda do MTL registrada; C) STEP analítico → STL em 2 tessituras registradas (fina corda 0,05 mm/ângulo 10° = 72 segmentos, desvio medido 0,0095 mm, 284 faces; frouxa 0,80 mm/30° = 24 segmentos, 0,0856 mm, 92 faces); D) STL → STEP como reconstrução por componente (malha de 2 sólidos) — compound com bbox/volume idênticos e 204/204 faces PLANE na reimportação, sem superfície cilíndrica: perda paramétrica provada mecanicamente. QC por script 19/19. Falhas reais corrigidas com regressão: medição de desvio por vértice inválida (corrigida pro apótema da faceta), triangulação em cache do OCC devolvendo STL idêntico em tolerância diferente (sólido novo por exportação) e reconstrução de casca única perdendo o 2º sólido. Relatório: ~/workspace/skill-testing/conversao-de-formatos-3d-test/REPORT.md + CONVERSION-LOG.md + deliver/.
