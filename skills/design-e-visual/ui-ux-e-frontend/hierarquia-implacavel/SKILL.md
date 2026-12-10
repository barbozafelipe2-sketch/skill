# SKILL-HERMES-DSN-004 — Hierarquia Implacável

- **ID:** SKILL-HERMES-DSN-004
- **Versão:** 1.2 (2026-12-10; poda de descrição, lições do teste real e fronteiras delimitadas — ver registro no fim)
- **Status:** TESTED (homologada em 2026-12-09 — teste real sobre material do Zeus/OlyHub, relatório em ~/workspace/hades-10-skills-design/testes/hierarquia-implacavel/REPORT.md; criada por ordem do Felipecriada por ordem do Felipe em 2026-12-09, a partir da proposta nº 4 do Hades, lote designer; nasce documentada — vira TESTED após o primeiro teste real com evidência registrada)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "deixa óbvio em 2 segundos o que olhar primeiro, segundo e onde clicar; usuário não fica perdido, ele flui".

## Propósito
Submeter UMA tela parada ao **teste dos 2 segundos**: reconstruir a ordem real de leitura (1º, 2º, 3º elemento que o olho captura), confrontá-la com a ordem que a tarefa da tela exige, e nomear tudo o que **compete** com o elemento principal — com o corte ou rebaixamento recomendado para cada competidor. Hierarquia não é opinião sobre beleza: é a distância entre a ordem que o olho faz e a ordem que a tarefa pede.

## Quando usar (gatilho)
- Tela onde o usuário precisa agir rápido (chat, checkout, painel, erro que exige resposta).
- Quando o Felipe disser "tá poluído", "não sei pra onde olhar", "cadê o botão?".
- QC de tela nova antes de homologar, junto do guardiao-de-sistema.

## Quando NÃO usar
- Para julgar o fluxo entre telas — caminho andando é do **detetive-de-usuario (DSN-006)**; esta skill congela UMA tela.
- Para consistência entre telas (DSN-001) ou leitura fina de texto (DSN-002): uma tela pode ser consistente e legível e ainda assim ter hierarquia errada.
- Para justificar gosto: competidor só é competidor se captura atenção ANTES do elemento que a tarefa manda priorizar — com a evidência da ordem de leitura.

## Relação com as primas (sem duplicar)
- **detetive-de-usuario (DSN-006):** o detetive segue o usuário pelo fluxo e acha onde ele trava entre telas; a hierarquia julga a tela parada, frame a frame.
- **guardiao-de-sistema (DSN-001):** consistência de tokens entre telas; a hierarquia usa os tokens (tamanho, cor, peso, posição) como **munição de atenção** dentro de uma tela só.
- **tipografia-viva (DSN-002):** mede se o texto se lê; a hierarquia mede se o texto certo se lê **primeiro**.

## Entradas
1. A tela real (print ou build) e a tarefa dela em uma frase ("o usuário veio fazer X aqui").
2. O elemento que deveria ser o 1º olhar e a ação principal esperada — declarados por quem pede; se ninguém declara, a skill infere da tarefa e marca como inferido.

## Saídas
1. Ordem de leitura reconstruída (1º/2º/3º) com o porquê de cada posição (tamanho, contraste, posição, cor, movimento sugerido).
2. Lista de competidores: elemento, por que captura, impacto na tarefa.
3. Cortes/rebaixamentos recomendados, ordenados: o que sai, o que encolhe, o que perde cor/peso — o mínimo para a ordem real virar a ordem da tarefa.
4. Veredito: FLUI / FLUI COM ATRITO / PERDE O USUÁRIO.

## Ferramentas e permissões
- **Ferramentas:** leitura visual da tela, visual grounding para mapear elementos e posições, amostragem de cor/tamanho quando a disputa é por contraste.
- **Permissões:** analisar e recomendar cortes. Não altera a tela — quem aplica é quem constrói (UI-001), com aprovação do Felipe.

## Procedimento
1. **Declarar a tarefa e o 1º olhar esperado** antes de olhar a tela (para não racionalizar depois).
2. **Reconstruir a ordem real:** percorrer a tela como olho novo — o que tem maior massa visual, maior contraste, posição privilegiada (topo, centro), cor única, forma humana/texto grande.
3. **Confrontar:** ordem real × ordem da tarefa, posição a posição.
4. **Nomear competidores:** tudo que aparece antes do seu turno na ordem real e não serve à tarefa principal (banner, badge, botão secundário com cor de primário, texto longo acima da ação).
5. **Recomendar o corte mínimo** por competidor: remover, rebaixar (cor/peso/tamanho), ou mover para depois da ação principal.
6. **Veredito** com a frase que o usuário diria em 2s se a tela funcionasse ("é pra eu escrever aqui") × a que ele diz hoje.

## Critérios de aceite (QC)
- [ ] Ordem de leitura tem justificativa por elemento (massa/contraste/posição), não impressão geral.
- [ ] 1º olhar esperado declarado ANTES da análise, ou marcado como inferido.
- [ ] Todo competidor tem corte/rebaixamento concreto associado.
- [ ] Nenhuma tela foi alterada pela análise.

## Limites
- O teste é uma reconstrução fundamentada da atenção, não eye-tracking: declarar que é modelo, não medição ocular.
- Print estático não mostra animação/entrada de elementos; se a tela real anima, declarar o que o frame não conta.

## Teste de homologação
- **Teste oficial:** teste dos 2 segundos sobre o print real do Chat OlyHub de 2026-12-09 — relatório em ~/workspace/hades-10-skills-design/testes/hierarquia-implacavel/REPORT.md. Só com QC aprovado contra os critérios desta skill o status sobe para TESTED, com a evidência citada na ficha.


### Lições do teste real (v1.2, 2026-12-10)
- O banner de erro rosa (#da938f, único na tela, no topo, largura quase total) sequestrou o 1º olhar do Chat: a ordem real (erro → enviar → rascunho) inverteu a tarefa (composer → enviar) e a frase em 2s virou "deu erro" (entregável: REPORT.md do teste, print do Chat 1206×2622).
- Corte que resolve sem perder informação: rebaixar o banner para aviso inline fino acima do composer, mantendo texto e fechamento; o vazio central (~50% da tela) reforçava o sequestro.
- Limite/separação aprendida: o rascunho em caixa alta é conteúdo, não layout — parte da "poluição" não se corta na UI; e a ordem é modelo fundamentado de atenção sobre print estático, não eye-tracking.

## Registro de auditoria (v1.1, 2026-12-09)
- Scan SkillSpector (estático, --no-llm): SAFE — relatório em ~/workspace/tools/skillspector-reports/hermes-dsn/hierarquia-implacavel.json, registrado em ~/workspace/skill-intake/vereditos.json.
- Auditoria de conteúdo contra o Protocolo Universal (SKILL MODE): ficha com ID/versão/status, entradas, saídas, ferramentas/permissões, limites, critérios de aceite e teste de homologação — completa nesta versão (a v1.0 não trazia a seção de teste explícita; adicionada aqui).
- Fronteiras com as primas conferidas uma a uma na seção própria de cada skill; nenhum procedimento duplicado encontrado.

## Registro v1.2 (2026-12-10)
- v1.2 — poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.
- Status TESTED permanece; evidência do teste real em ~/workspace/hades-10-skills-design/testes/hierarquia-implacavel/REPORT.md.
