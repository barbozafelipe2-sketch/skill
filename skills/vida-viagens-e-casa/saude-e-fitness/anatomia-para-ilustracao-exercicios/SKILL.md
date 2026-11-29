# SKILL-HERMES-COACH-003 — Anatomia para Ilustração de Exercícios

- **ID:** SKILL-HERMES-COACH-003
- **Fonte:** Proposta Athena nº 3 (2026-11-20), verificada como lacuna real contra a coleção (SL-005/SL-070 tratam de cânone de personagens, não de anatomia de exercício) e formada por Hermes
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Converter "exercício + músculos-alvo" (saída da COACH-001) num **brief visual estruturado** para gerar ilustrações educativas de exercício anatomicamente fiéis: posição do corpo, ângulos articulares, músculo em destaque, ângulo de câmera que expõe o alvo e a lista de erros de geração a banir.

## Quando usar (gatilho)
- Produzir ilustração de exercício para conteúdo do Hercules Hub (post, carrossel, material do coach).
- Ilustrar um exercício do plano para o aluno entender a execução.
- Preparar a imagem que acompanha uma explicação da COACH-001/COACH-002.

## Quando NÃO usar

- Como instrução médica ou prova de técnica segura — a ilustração é material educacional; uma imagem bonita não certifica execução segura.
- Ilustrando posições fora do banco aprovado ou acima do teto do aluno em peça personalizada.
- Com semelhança a pessoas reais sem autorização, ou corpos idealizados apresentados como meta.
- Aprovando imagem anatomicamente errada porque o gerador falhou repetidamente no mesmo ponto — declarar a limitação e propor alternativa (outra fase, outro ângulo, diagrama esquemático).

## Entradas
- Exercício e variante (do banco aprovado).
- Identificação anatômica da COACH-001: músculos primários (destaque) e secundários (contexto).
- Fase a ilustrar (início, meio ou fim do movimento) — uma ilustração mostra **uma** fase.

## Saídas
- Brief visual completo: exercício, fase, posição, ângulos, destaque muscular, câmera, especificação negativa, instrução de rotulagem como camada posterior.
- Parecer de auditoria da imagem gerada contra o brief (aprovada / correções concretas).

## Procedimento
1. Fixe a fase e descreva a posição corporal em linguagem espacial simples: apoios no chão, alinhamento do tronco, direção do olhar, posição da carga.
2. Descreva os ângulos articulares em linguagem leiga e verificável ("joelho dobrado a cerca de 90°", "quadril flexionado como quem senta numa cadeira alta"), não em jargão.
3. Defina o destaque: músculo(s) primário(s) em cor de destaque sobre figura em tons neutros; secundários sem destaque ou em tom mais fraco. Rótulos e nomes entram **depois**, como camada editável sobre a arte (regra Olympus: texto essencial nunca é gerado dentro da imagem).
4. Escolha o ângulo de câmera que expõe o alvo: vista lateral para dobradiça de quadril e agachamento (plano sagital legível); 3/4 posterior para remada e puxada (costas visíveis); frontal para empurrar vertical e unilateral (simetria verificável). Se o ângulo esconde o músculo-alvo, troque o ângulo — não o alvo.
5. Escreva a especificação negativa a partir dos erros típicos de gerador neste domínio: membros extras ou fundidos, pegada trocada (pronada/supinada invertida), carga flutuando ou atravessando o corpo, plano de movimento errado (ex.: remada virando encolhimento), espelhamento esquerdo/direito inconsistente, articulação dobrando para o lado impossível.
6. Entregue o brief ao pipeline de imagem vigente (imagegen, SKILL-CC-015; direção de ilustração, SKILL-SL-070) e audite o resultado contra este brief antes de aprovar: posição, ângulo, destaque e negativa, item a item.

## Ferramentas/permissões
Consome COACH-001. Entrega para imagegen (SKILL-CC-015) e SL-070; auditoria no espírito do QC em duas passagens da SL-005. Não gera imagem por si só — produz o brief e o parecer.

## Limites e riscos
- A ilustração é material **educacional**, não instrução médica nem prova de técnica: uma imagem bonita não certifica execução segura (ver módulo de biomecânica do SL-094 v1.1).
- Não ilustrar posições fora do banco aprovado ou acima do teto do aluno quando a peça for personalizada.
- Figura humana ilustrada segue as regras gerais de conteúdo do projeto (sem semelhança com pessoas reais sem autorização; sem corpos idealizados apresentados como meta).
- Se o gerador falhar repetidamente no mesmo ponto anatômico, declare a limitação e proponha alternativa (outra fase, outro ângulo, diagrama esquemático) em vez de aprovar imagem errada.

## Critérios de aceite
- Todo brief especifica fase única, câmera que expõe o alvo e negativa com os erros típicos do exercício.
- Nenhum brief pede texto/rótulo dentro da arte gerada.
- Auditoria de uma imagem de teste aponta corretamente um erro plantado (ex.: pegada trocada) antes da aprovação.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
