# SKILL-HERMES-COACH-001 — Anatomia Funcional para Exercícios

- **ID:** SKILL-HERMES-COACH-001
- **Fonte:** Proposta Athena nº 1 (2026-11-20), verificada como lacuna real contra a coleção (SL-094/MANUAL_154 cobre programação, não anatomia) e formada por Hermes
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Identificar, para qualquer exercício do banco aprovado do Hercules Hub, os músculos envolvidos e seu papel no movimento (motor primário, sinergista, estabilizador) e as ações articulares de cada fase — para que o coach explique exercícios com precisão e responda "o que esse exercício trabalha?" sem inventar.

## Quando usar (gatilho)
- O aluno pergunta quais músculos um exercício trabalha.
- O coach precisa explicar um exercício novo do plano.
- Apoio às skills `mapa-musculo-exercicio-objetivo` (nº 2) e `anatomia-para-ilustracao-exercicios` (nº 3), que consomem esta identificação.

## Quando NÃO usar

- Como diagnóstico — anatomia funcional é conteúdo educacional; dor persistente ou com sinais de alerta vai a profissional qualificado (regra do SL-094), não se explica por "o músculo X está fraco".
- Para prometer isolamento muscular ou efeito localizado — nenhum exercício comum "isola" um músculo; ênfase de variante se declara como ênfase.
- Tomando ativação medida em EMG como prova de importância prática ou de crescimento muscular — EMG sozinha não equivale a nenhuma das duas.
- Como descrição do corpo de uma pessoa específica — a tabela descreve o padrão típico; existe variação anatômica individual.

## Entradas
- Nome/variante do exercício (idealmente um padrão do banco aprovado: agachar, dobradiça, empurrar, puxar, carregar, unilateral, tronco).
- Equipamento e amplitude pretendida, quando mudarem a ênfase.

## Saídas
- Identificação estruturada do exercício: padrão, ações articulares por fase, músculos por papel, nota de ênfase da variante.
- Explicação em linguagem simples para o aluno, quando pedida.

## Procedimento
1. Classifique o exercício num padrão de movimento e identifique a variante (ex.: agachamento frontal ≠ agachamento com barra nas costas na ênfase).
2. Decomponha o movimento em ações articulares por fase (excêntrica/concêntrica): ex. descida do agachamento = flexão de quadril e joelho + dorsiflexão; subida = extensão de quadril e joelho.
3. Liste os músculos por papel, usando a tabela de referência abaixo. Declare o nível de confiança quando a variante for incomum.
4. Declare mudanças de ênfase como **ênfase**, nunca como isolamento: nenhum exercício comum "isola" um músculo.
5. Responda na linguagem do aluno: nome comum primeiro ("parte da frente da coxa"), nome técnico entre parênteses (quadríceps).

## Tabela de referência — padrões fundamentais
- **Agachamento:** primários — quadríceps (reto femoral, vasto lateral, vasto medial, vasto intermédio), glúteo máximo. Sinergistas — adutor magno, isquiotibiais (co-contração), sóleo. Estabilizadores — eretores da espinha, core, glúteo médio (controle do joelho para dentro).
- **Dobradiça de quadril (terra, stiff, hip thrust):** primários — glúteo máximo, isquiotibiais (bíceps femoral cabeça longa, semitendinoso, semimembranoso). Sinergistas — adutor magno (porção posterior). Estabilizadores — eretores da espinha (isométrico), latíssimo do dorso, core.
- **Empurrar horizontal (supino, flexão):** primários — peitoral maior, deltoide anterior, tríceps braquial. Estabilizadores — manguito rotador, serrátil anterior.
- **Empurrar vertical (desenvolvimento):** primários — deltoide anterior e lateral, tríceps braquial. Sinergistas — trapézio superior, serrátil anterior (rotação superior da escápula), peitoral maior (porção clavicular).
- **Puxar horizontal (remada):** primários — latíssimo do dorso, romboides, trapézio médio e inferior. Sinergistas — deltoide posterior, bíceps braquial, músculo braquial. Estabilizadores — eretores da espinha, core (anti-rotação).
- **Puxar vertical (barra fixa, puxada):** primários — latíssimo do dorso, redondo maior. Sinergistas — bíceps braquial, braquiorradial, trapézio inferior, peitoral menor.
- **Carregar (farmer's walk e variantes):** primários — flexores dos dedos (preensão), trapézio. Estabilizadores — core (anti-flexão lateral), glúteo médio, musculatura do antebraço.
- **Unilateral (afundo, step-up, agachamento búlgaro):** primários — quadríceps, glúteo máximo. Estabilizadores — glúteo médio e mínimo (pelve estável), estabilizadores de joelho e tornozelo.
- **Tronco:** anti-extensão (prancha) — reto abdominal, oblíquos, transverso. Anti-rotação (Pallof) — oblíquos, transverso. Extensão (hiperextensão) — eretores da espinha, glúteos, isquiotibiais.

## Ferramentas/permissões
Nenhuma ferramenta externa. Consome o banco de exercícios aprovado (SL-094) e alimenta as skills COACH-002 e COACH-003. Não acessa dados de saúde do aluno além do que a conversa já contém.

## Limites e riscos
- Conteúdo **educacional**: anatomia funcional não é diagnóstico. Dor durante um exercício não se explica por "o músculo X está fraco" — dor persistente ou com sinais de alerta vai a profissional qualificado (regra do SL-094).
- Existe variação anatômica individual; a tabela descreve o padrão típico, não o corpo de uma pessoa específica.
- Ativação medida em laboratório (EMG) não equivale, sozinha, a importância prática nem a crescimento muscular.
- Nunca prometer isolamento muscular nem efeito localizado (ver COACH-002).

## Critérios de aceite
- Todo exercício do banco aprovado tem identificação completa (padrão + papéis + fase) sem lacunas.
- Nenhuma resposta usa "isola" ou equivalente para exercício composto.
- Ênfases de variante declaradas como ênfase, com a mudança mecânica que a causa (posição da carga, amplitude, ângulo).
- Pergunta sobre dor é roteada para a regra de dor do SL-094, não respondida com anatomia.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
