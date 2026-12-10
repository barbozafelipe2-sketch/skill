# SKILL-HERMES-DSN-008 — Handoff Limpo

- **ID:** SKILL-HERMES-DSN-008
- **Versão:** 1.2 (2026-12-10; poda de descrição, lições do teste real e fronteiras delimitadas — ver registro no fim)
- **Status:** TESTED (homologada em 2026-12-09 — teste real sobre material do Zeus/OlyHub, relatório em ~/workspace/hades-10-skills-design/testes/handoff-limpo/REPORT.md; criada por ordem do Felipecriada por ordem do Felipe em 2026-12-09, a partir da proposta nº 8 do Hades, lote designer; nasce documentada — vira TESTED após o primeiro handoff real com evidência registrada)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "entrega arquivo que dev consegue construir sem adivinhar: nomes certos, estados, medidas, comportamento de erro e de tela vazia".

## Propósito
Transformar uma tela (print, mockup ou build) num **documento de handoff que um dev constrói sem fazer uma única pergunta**: inventário de componentes com nomes estáveis, medidas e tokens, TODOS os estados (normal, vazio, carregando, erro, deslogado/não-configurado, sucesso), comportamentos (o que cada ação faz, inclusive quando falha) e textos literais. O teste da skill é cruel e simples: se o dev precisaria adivinhar qualquer coisa visível ou comportamental, o handoff está sujo.

## Quando usar (gatilho)
- Ao passar uma tela do design para implementação (dev humano, outro agente, o próprio Hermes noutra sessão).
- Quando uma tela foi aprovada no mockup (gate da UI-001) e vai virar código.
- Quando o Felipe constrói por conta própria no Zeus e quer a spec da tela que ele mesmo printou.

## Quando NÃO usar
- Para extrair spec de um site de TERCEIRO já pronto — isso é **engenharia-reversa-de-website**; o handoff-limpo documenta a NOSSA tela para o NOSSO dev.
- Para telas ainda em exploração (sem aprovação): handoff de rascunho congela cedo demais — primeiro o gate de mockup da UI-001.
- Para substituir o design system: o handoff REFERENCIA os tokens do guardiao-de-sistema; não redefine token.

## Relação com as primas (sem duplicar)
- **engenharia-reversa-de-website (WEB-002):** disseca site existente (geralmente de referência/terceiro) e produz spec executável; o handoff-limpo é a entrega **de saída** do nosso design para a nossa implementação. Um observa, o outro entrega.
- **guardiao-de-sistema (DSN-001):** fornece os tokens e aponta desvios; o handoff consome os tokens como valores oficiais da tela.
- **skill_hermes_ui_001 (UI-001):** constrói e faz QC contra o mockup; o handoff é o contrato entre o mockup aprovado dela e o código — e o QC dela confere o código contra este documento.
- **detetive-de-usuario (DSN-006):** os becos que o detetive acha (erro sem ação, vazio sem saída) viram, no handoff, estados obrigatórios com comportamento definido.

- **Delimitação (v1.2):** Use handoff-limpo quando a passagem é design → desenvolvimento (tela aprovada virando especificação construível); use traducao-inter-ia quando a passagem é de frente/contexto entre IAs.

## Entradas
1. A tela-fonte (print nítido, mockup aprovado ou build) — de preferência com mais de um estado visível.
2. Tokens/valores oficiais quando existirem (do design system ou medidos pelo guardião).
3. Contexto de navegação (de onde vem, para onde vai cada ação) — o que não se sabe é marcado **A DEFINIR**, nunca inventado.

## Saídas — o documento de handoff, com as seções fixas:
1. **Inventário de componentes:** nome estável, função, variantes presentes na tela.
2. **Medidas e tokens:** dimensões relativas/absolutas estimadas, espaçamentos, raios, cores (token ou valor amostrado), tipografia por nível — com o método de medida declarado.
3. **Estados:** para cada componente e para a tela — normal, vazio, carregando, erro, indisponível/não-configurado, sucesso — com o que muda visualmente e o texto literal de cada um (ou A DEFINIR).
4. **Comportamentos:** ação → resultado → falha possível → o que a tela faz na falha.
5. **Textos literais:** toda string visível, exatamente como está.
6. **Pendências A DEFINIR:** lista fechada do que a fonte não mostra (nunca preenchida por chute).

## Ferramentas e permissões
- **Ferramentas:** leitura da tela-fonte, visual grounding para inventariar e medir, amostragem de cor, inspeção de código quando a tela já existe em build.
- **Permissões:** documentar. Não altera a tela, não implementa, não decide o A DEFINIR — decisão é do Felipe ou de quem constrói, registrada depois no documento.

## Procedimento
1. **Inventariar** tudo o que está visível, sem exceção (inclusive o que parece óbvio: é o óbvio que o dev adivinha errado).
2. **Medir e tokenizar:** cada valor com fonte (token do sistema, medida do print com método, ou A DEFINIR).
3. **Enumerar estados** por componente e pela tela; estado não visível na fonte entra como A DEFINIR, com a pergunta exata que o resolve.
4. **Mapear comportamentos** ação a ação, incluindo falha e caminho de volta.
5. **Transcrever textos** literalmente.
6. **Teste do dev mudo:** reler o documento como quem vai construir sem poder perguntar — cada dúvida que surgir ou já está respondida, ou vira item A DEFINIR explícito. Dúvida escondida em frase vaga ("botão padrão") reprova o handoff.

## Critérios de aceite (QC)
- [ ] Nenhum componente visível fora do inventário.
- [ ] Todo valor tem fonte declarada (token/medida/A DEFINIR) — zero valor inventado.
- [ ] Estados de erro e vazio tratados (definidos ou A DEFINIR com a pergunta), nunca omitidos.
- [ ] Textos conferidos literalmente contra a tela-fonte.
- [ ] Nenhuma tela ou código foi alterado pela documentação.

## Limites
- Medida a partir de print é estimativa relativa — declarar resolução de origem e não prometer precisão de pixel de CSS.
- Comportamento invisível no print (o que acontece ao tocar) não se inventa: é A DEFINIR até a fonte (build, Felipe, dev) responder.

## Teste de homologação
- **Teste oficial:** handoff completo do card Agenda (print real de 2026-12-09) no formato da skill — relatório em ~/workspace/hades-10-skills-design/testes/handoff-limpo/REPORT.md. Só com QC aprovado contra os critérios desta skill o status sobe para TESTED, com a evidência citada na ficha.


### Lições do teste real (v1.2, 2026-12-10)
- O handoff do card Agenda inventariou 6/6 componentes com medidas e cores amostradas do print, e registrou o defeito a NÃO replicar: folga ≈ 0 entre botão e link, com folga mínima de 16px marcada como decisão de correção, não como medida (entregável: REPORT.md do teste, print 1 — 1177×436).
- Estados não mostrados na fonte (configurado, vazio, carregando, erro) viraram lista fechada A DEFINIR com a pergunta que resolve cada um — 6 pendências explícitas, zero valor inventado.
- O beco achado pelo detetive-de-usuario entrou como comportamento documentado: "Abrir calendário" sem integração cai em tela sem ação, e o comportamento-alvo ficou A DEFINIR, não presumido.

## Registro de auditoria (v1.1, 2026-12-09)
- Scan SkillSpector (estático, --no-llm): SAFE — relatório em ~/workspace/tools/skillspector-reports/hermes-dsn/handoff-limpo.json, registrado em ~/workspace/skill-intake/vereditos.json.
- Auditoria de conteúdo contra o Protocolo Universal (SKILL MODE): ficha com ID/versão/status, entradas, saídas, ferramentas/permissões, limites, critérios de aceite e teste de homologação — completa nesta versão (a v1.0 não trazia a seção de teste explícita; adicionada aqui).
- Fronteiras com as primas conferidas uma a uma na seção própria de cada skill; nenhum procedimento duplicado encontrado.

## Registro v1.2 (2026-12-10)
- v1.2 — poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.
- Status TESTED permanece; evidência do teste real em ~/workspace/hades-10-skills-design/testes/handoff-limpo/REPORT.md.
