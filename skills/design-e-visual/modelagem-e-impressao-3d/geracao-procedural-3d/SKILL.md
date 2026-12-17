---
name: geracao-procedural-3d
description: "Gera geometria 3D por código reprodutível (OpenSCAD para peças mecânicas paramétricas, Blender Python para formas orgânicas e lotes). Mesmos parâmetros + mesma semente = mesmo modelo. Use para famílias de variantes, formas definidas por regra/matemática ou regenerar o mesmo modelo com medidas novas. Entrega código-fonte comentado (+ binários se motor conectado). Não use para peça única de forma livre sem regra ou interface crítica de CAD."
type: workflow
lifecycle: active
---

# SKILL-HERMES-3D-002 — Geração Procedural 3D (Blender/OpenSCAD)

- **ID:** SKILL-HERMES-3D-002
- **Fonte:** Proposta Athena nº 22 (2026-11-20), verificada como lacuna real contra a coleção (zero conteúdo 3D na árvore) e formada por Hermes
- **Versão:** 1.1
- **Status:** TESTED (2026-12-08)
- **Evidência:** TESTED em 2026-12-08 — família paramétrica de vasos por revolução em OpenSCAD 2021.01 (AppImage oficial; apt preso em lock): parâmetros no topo com unidade/faixa, semente 42 registrada, $fn=96; 3 variantes só por -D (h40/h60/h80) executadas limpas, altura da bbox exata (erro 0,0 ≤ ±0,1), volume >0, watertight/winding PASS (trimesh); determinismo provado — reexecução h60 sha256 idêntico, semente 7 difere — ~/workspace/skill-testing/geracao-procedural-3d-test/REPORT.md + vase.scad + deliver/*.stl

## Objetivo
Gerar geometria 3D por código — OpenSCAD para peças mecânicas paramétricas e Blender Python (bpy) para formas orgânicas, arranjos e variantes em lote — de modo reprodutível: mesmos parâmetros + mesma semente = mesmo modelo, e cada variante sai de um parâmetro, não de edição manual.

## Quando usar (gatilho)
- A peça é família de variantes (tamanhos, furos, textos, padrões repetidos).
- A forma é definida por regra/matemática: roscas, engrenagens, vasos por revolução, relevos a partir de imagem, grades e treliças.
- É preciso regenerar o mesmo modelo com medidas novas sem abrir um CAD gráfico.

## Quando NÃO usar
- Peça única de forma livre sem família de variantes nem regra matemática — modelagem direta é mais rápida.
- Interface crítica que exige precisão de CAD paramétrico (usar SKILL-HERMES-3D-001) ou malha existente a reparar (SKILL-HERMES-3D-003).

## Entradas
- Descrição da forma e das dimensões governantes (mm).
- Lista de parâmetros que devem variar e seus intervalos.
- Destino do modelo: impressão (malha fechada) ou visual (malha pode ser aberta).
- Semente fixa quando houver aleatoriedade (textura, distribuição), para reprodutibilidade.

## Procedimento
1. **Escolha o motor pela forma:** peça mecânica/medida exata → OpenSCAD; forma orgânica, array artístico, texto/relevo sobre superfície → Blender Python. Declare a escolha e o motivo.
2. **Parâmetros no topo do arquivo**, nomeados e comentados com unidade (mm) e faixa válida. Nenhum número estrutural enterrado no meio do código.
3. **OpenSCAD:** módulos por subpeça (`module`), operações booleanas na ordem base → soma → subtração; `$fn` declarado por curva (rascunho 32–48, final 96–200 em furos críticos); evite `minkowski()` em geometria complexa (custo explode) — prefira `offset()`/`hull()` quando bastarem.
4. **Blender Python:** script idempotente (limpa a cena ou usa coleção própria no início), unidades da cena em métrico e escala 1,0 = 1 mm declarada na exportação; modificadores aplicados antes de exportar para impressão.
5. **Determinismo:** fixe a semente de qualquer `random`/ruído e registre-a no cabeçalho do arquivo gerado.
6. **Validação do código:** o script deve rodar de ponta a ponta sem erro e produzir malha com a caixa envolvente pretendida; confira volume > 0 e, para impressão, malha fechada (ver SKILL-HERMES-3D-003).
7. **Exporte** STL/3MF a partir do script (nunca edite o binário à mão — corrija o código e reexporte).

## Saídas
- Código-fonte completo e comentado (`.scad` ou `.py`) com bloco de parâmetros e semente.
- Tabela de variantes geradas (parâmetros → arquivo) quando houver lote.
- Quando o motor estiver conectado: os binários exportados e conferidos; quando não, o código pronto para execução + instrução de renderização.

## Ferramentas/permissões
**Executar o código e gerar/validar binários exige OpenSCAD ou Blender instalados/conectados — sem eles, esta skill entrega código-fonte textual correto e revisado, não modelo renderizado nem binário verificado.** Escrita apenas nos arquivos do projeto indicado; nenhum script roda em segundo plano sem instrução.

## Limites
- Código correto não garante malha imprimível: booleanas podem gerar geometria não-manifold — a saída passa pela auditoria (SKILL-HERMES-3D-004) antes de imprimir.
- OpenSCAD é CSG puro: sem filetes orgânicos reais; Blender é malha: sem precisão de CAD para interfaces críticas (use SKILL-HERMES-3D-001 nesses casos).
- `$fn` alto e `minkowski()` multiplicam o tempo de render; declare o custo esperado em geometrias pesadas.
- Escala do Blender é armadilha recorrente: 1 unidade ≠ 1 mm por padrão em toda exportação — conferir a caixa envolvente é obrigatório, não opcional.

## Critério de pronto/teste
- Script executa sem erro do início ao fim, em execução limpa.
- Parâmetros todos no topo, com unidade e faixa; semente registrada se houver aleatoriedade.
- Caixa envolvente do resultado confere com o pretendido (±0,1 mm).
- Para impressão: malha fechada e sem arestas não-manifold (verificado ou declarado como pendente de verificação com ferramenta).

## Checklist de verificação
- [ ] Motor escolhido e justificado (OpenSCAD vs Blender).
- [ ] Parâmetros no topo com unidade (mm) e faixa; semente registrada se aleatório.
- [ ] Script executa limpo de ponta a ponta sem erro.
- [ ] Bbox do resultado confere com o pretendido (±0,1 mm).
- [ ] Determinismo provado (mesma semente = mesmo sha/hash).
- [ ] Para impressão: malha fechada/watertight ou pendente declarado.
- [ ] Exportação a partir do código (nunca edição manual do binário).

---

**Changelog — auditoria 2026-12-03 (v1.0.1):** adicionada seção Quando NÃO usar; corrigido o skill.yaml (description com ': ' sem aspas era YAML inválido — aspas adicionadas, texto preservado).

**Changelog — 2026-12-17 (v1.1):** Daily audit Poseidon: adicionado frontmatter YAML padrão com description forte e triggers, Checklist de verificação explícito, versão 1.0.1 → 1.1. Estrutura, procedimento e evidências preservados.
