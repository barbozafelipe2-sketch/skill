---
name: auditoria-de-imprimibilidade
description: "Audita se um modelo 3D é imprimível no processo alvo (FDM ou resina) antes de gastar material e tempo de máquina. Entrega veredito claro (imprimível / imprimível com ajustes / não imprimível) com achados itemizados de integridade, escala, espessura de parede, detalhe mínimo, overhangs, pontes e ilhas/sucção. Use quando um modelo novo vai para a fila, uma impressão falhou e é preciso isolar geometria, ou antes de prometer prazo/custo. Não use para diagnosticar falha de processo já ocorrida ou para reparar a malha."
type: workflow
lifecycle: active
---

# SKILL-HERMES-3D-004 — Auditoria de Imprimibilidade

- **ID:** SKILL-HERMES-3D-004
- **Fonte:** Proposta Athena nº 24 (2026-11-20), verificada como lacuna real contra a coleção (zero conteúdo 3D na árvore) e formada por Hermes
- **Versão:** 1.2
- **Status:** TESTED (2026-12-08 — auditoria FDM real com trimesh de malha defeituosa plantada e controle bom; QC 11/11; evidência em ~/workspace/skill-testing/auditoria-de-imprimibilidade-test/REPORT.md)

## Objetivo
Decidir, antes de gastar filamento/resina e horas de máquina, se um modelo é imprimível no processo alvo — com veredito claro (imprimível / imprimível com ajustes / não imprimível) e achados itemizados com severidade, localização e correção sugerida.

## Quando usar (gatilho)
- Qualquer modelo novo vai para a fila de impressão, FDM ou resina.
- Um modelo falhou e é preciso saber se a causa é geometria (esta skill) ou processo (SKILL-HERMES-3D-010).
- Antes de prometer prazo/custo de uma peça a alguém.

## Quando NÃO usar
- Para diagnosticar por que uma impressão já falhou no processo (causa de processo é SKILL-HERMES-3D-010; esta skill decide geometria ANTES de imprimir).
- Como simulação de fatiamento ou promessa de adesão/temperatura/comportamento do material — fora do escopo (ver Limites).
- Para corrigir a malha: achado de integridade encaminha para reparo (SKILL-HERMES-3D-003), não é corrigido aqui.

## Entradas
- Modelo (malha ou referência ao arquivo) e processo alvo: FDM (bico e volume da máquina) ou resina (área e altura da tela).
- Material pretendido, quando houver exigência mecânica/térmica.
- Requisitos da peça: faces funcionais, encaixes, acabamento esperado.

## Procedimento
1. **Integridade da malha:** fechada, manifold, normais para fora, volume > 0. Reprovou aqui → SKILL-HERMES-3D-003 antes de continuar.
2. **Unidade e escala:** confirme mm e caixa envolvente; compare com o volume útil da máquina (folga mínima de 5 mm por eixo). Escala errada é o achado nº 1 em arquivo baixado.
3. **Espessura de parede:** FDM — mínimo absoluto ~0,8 mm (2 perímetros de bico 0,4), recomendado ≥ 1,2 mm em parede estrutural; resina — mínimo ~0,5 mm só em detalhe curto, ≥ 1,0 mm em parede sustentada. Liste toda região abaixo do mínimo com a espessura medida.
4. **Detalhe mínimo:** FDM não resolve feature menor que o bico (0,4 mm) em XY nem camada em Z; resina resolve ~0,05–0,1 mm em XY mas detalhe fino quebra no manuseio. Texto em relevo abaixo disso = achado.
5. **Overhangs e pontes (FDM):** superfícies além de ~45° da vertical exigem suporte ou reorientação; pontes > 10–15 mm tendem a ceder. Para resina: identifique **ilhas** (regiões que começam no ar) e áreas de sucção (copos sem furo de alívio).
6. **Orientação candidata:** proponha a orientação que minimiza suporte nas faces funcionais e maximiza adesão/estabilidade; declare o custo (tempo, suporte, acabamento) de cada alternativa.
7. **Veredito e achados:** cada achado com severidade (bloqueia / degrada / cosmético), onde está e a correção (engrossar, reorientar, dividir a peça — SKILL-HERMES-3D-009 — ou redesenhar).

## Saídas
- Veredito + lista de achados itemizada com severidade, localização e correção.
- Orientação recomendada e estimativa qualificada de risco por região.
- Encaminhamento explícito: reparo (003), preparação FDM (005) ou resina (006), divisão em peças (009).

## Ferramentas/permissões
Auditoria geométrica completa exige ferramenta de análise de malha conectada (fatiador ou Blender/MeshLab) para medir espessuras e ilhas — **sem ela, a auditoria é feita sobre as dimensões e descrições disponíveis e cada medição não executada é declarada como não verificada, nunca presumida.** Não altera o modelo auditado.

## Limites
- Auditoria geométrica **não é simulação de fatiamento**: não prevê adesão, temperatura nem comportamento real do material — isso é preparação (005/006) e diagnóstico (010).
- Medir parede mínima em malha densa exige amostragem; o relatório declara o método (menor valor encontrado × estimativa), não precisão absoluta.
- Peça aprovada para FDM pode ser reprovada para resina e vice-versa; o veredito vale só para o processo auditado.
- Sem o arquivo (só foto/descrição), o veredito máximo é "provável" — nunca "imprimível" seco.

## Critério de pronto/teste
- Veredito presente e coerente com os achados (nenhum "imprimível" com achado bloqueante aberto).
- Toda região abaixo da espessura mínima listada com valor medido ou marcada como não medida.
- Escala/unidade e encaixe no volume da máquina conferidos explicitamente.
- Cada achado tem correção acionável ou encaminhamento para a skill dona da correção.

## Checklist de verificação
- [ ] Veredito emitido e coerente (sem bloqueantes abertos em "imprimível").
- [ ] Integridade, escala/unidade e volume da máquina explicitamente conferidos.
- [ ] Toda espessura abaixo do mínimo listada com medida ou marcada não medida.
- [ ] Overhangs/pontes/ilhas/sucção avaliados para o processo alvo.
- [ ] Orientação recomendada com trade-offs declarados.
- [ ] Cada achado tem severidade + correção ou encaminhamento.
- [ ] Medições não executadas declaradas como não verificadas.

---

### Changelog
- 2026-12-17 — Daily audit Poseidon: adicionado frontmatter YAML padrão (name + description forte com triggers), Checklist de verificação explícito, versão 1.1 → 1.2. Estrutura e evidências preservadas.
- 2026-12-03 — Auto-auditoria lote 2: adicionada a seção Quando NÃO usar (única lacuna SKILL MODE); demais seções conferidas e íntegras; **defeito pré-existente corrigido** — o skill.yaml tinha a description sem aspas com ": " no meio e era YAML inválido; aspas adicionadas com o texto preservado e YAML revalidado. Versão 1.0 → 1.1. Status segue DOCUMENTED.

## Evidências de teste
- 2026-12-08 (programa horário): auditoria FDM completa de 2 malhas STL medidas com trimesh 5.2.2 — defeituosa (não watertight, 4 arestas de borda, 230 mm > volume 220, placa 0,6 mm < 0,8, nervura 0,3 mm < bico 0,4, ponte de 30 mm) → NÃO IMPRIMÍVEL com 5 achados itemizados e encaminhamentos 003/009; controle (50×40×20 watertight, volume 40.000 mm³) → IMPRIMÍVEL, encaminhamento 005. QC por script 11/11 contra os critérios de pronto da skill. Falha real do harness corrigida: split() do trimesh preenche buracos e mascarava o corpo aberto — integridade medida por contagem de arestas de borda. Entregável: ~/workspace/skill-testing/auditoria-de-imprimibilidade-test/AUDIT.md
