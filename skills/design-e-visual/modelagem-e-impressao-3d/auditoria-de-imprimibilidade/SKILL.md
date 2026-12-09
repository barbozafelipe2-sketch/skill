# SKILL-HERMES-3D-004 — Auditoria de Imprimibilidade

- **ID:** SKILL-HERMES-3D-004
- **Fonte:** Proposta Athena nº 24 (2026-11-20), verificada como lacuna real contra a coleção (zero conteúdo 3D na árvore) e formada por Hermes
- **Versão:** 1.1 (2026-12-08 — revisão Athena; histórico anterior preservado nos commits)
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Decidir, antes de gastar filamento/resina e horas de máquina, se um modelo é imprimível no processo alvo — com veredito claro (imprimível / imprimível com ajustes / não imprimível) e achados itemizados com severidade, localização e correção sugerida.

## Quando usar (gatilho)
- Qualquer modelo novo vai para a fila de impressão, FDM ou resina.
- Um modelo falhou e é preciso saber se a causa é geometria (esta skill) ou processo (SKILL-HERMES-3D-010).
- Antes de prometer prazo/custo de uma peça a alguém.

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
## Revisão Athena — 2026-12-08
Status da revisão: DOCUMENTED. Procedimento ampliado; nenhum teste de runtime ou homologação independente executado nesta revisão. Preservar o conteúdo anterior e aplicar este adendo como refinamento de critérios, sem ampliar permissões.

### Validação geométrica orientada ao processo v1.1
- Fixar arquivo/hash, unidade, material, impressora, perfil do fatiador, largura real de linha, camada, tolerância e uso da peça. Os números do procedimento original são heurísticas de triagem, não limites universais; substituir por parâmetros do fabricante/perfil e teste de cupom quando disponíveis.
- Verificar auto-interseções, faces degeneradas/duplicadas, componentes desconectados, cavidades, paredes finas, tolerâncias de encaixe, anisotropia e orientação de carga; para resina, drenagem e ventilação de cavidades, ilhas e riscos de resina presa. Distinguir análise de malha, preview de fatiamento e impressão física.
- Achado: ID, coordenada/região ou imagem marcada, valor, unidade, método/resolução da medição, limiar e fonte, impacto, ação e reteste. Registrar área não mensurada e margem de erro. Peças críticas de segurança ou contato alimentar exigem validação especializada de projeto/material/processo; não certificar por geometria.
- Fixtures NOT_RUN: STL sem unidade, malha não-manifold, parede fina localizada, peça maior que volume útil, encaixe sem folga, cavidade fechada em resina e geometria sem arquivo. Não declarar imprimível se bloqueador aberto ou parâmetro obrigatório desconhecido.
