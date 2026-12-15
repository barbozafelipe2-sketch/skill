# SKILL-HERMES-DSN-010 — Apresentador de Decisão

- **ID:** SKILL-HERMES-DSN-010
- **Versão:** 1.3 (2026-12-10; poda de descrição, lições do teste real e fronteiras delimitadas — ver registro no fim)
- **Status:** TESTED (homologada em 2026-12-09 — teste real sobre material do Zeus/OlyHub, relatório em ~/workspace/hades-10-skills-design/testes/apresentador-de-decisao/REPORT.md; criada por ordem do Felipecriada por ordem do Felipe em 2026-12-09, a partir da proposta nº 10 do Hades, lote designer; nasce documentada — vira TESTED após a primeira apresentação real com evidência registrada)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "apresenta design pela decisão, não pelo efeito: explica problema, opção descartada e por que essa solução ficou; cliente aprova porque entendeu, não porque achou bonito".

## Propósito
Montar a apresentação de uma decisão de DESIGN em **uma página** (one-pager) que se sustenta sem o apresentador do lado: o problema, as opções que existiram (incluindo as descartadas e o custo de cada descarte), a escolhida e o porquê dela — com a evidência (medida, auditoria, regra de marca) citada por afirmação. Quem lê deve conseguir aprovar, reprovar ou pedir UMA coisa específica — nunca apenas "gostei/não gostei".

## Quando usar (gatilho)
- Decisão de design tomada ou em disputa que o Felipe (ou cliente dele) precisa aprovar: troca de cor, assinatura, layout, identidade.
- Fechamento de auditoria deste lote que exige decisão (violações do guardião, cortes da hierarquia, falhas da cor-que-inclui).
- Quando uma escolha visual já foi feita na prática e precisa virar registro defensável.

## Quando NÃO usar
- Para decidir NEGÓCIO com prazo e custo de espera — isso é **dossie-de-decisao (DEC-001)**, que decide com dono, prazo e consequência; o apresentador vende/explica decisão **de design** já tomada ou em aprovação. (Os dois se encontram quando a decisão de design tem prazo: o dossiê carrega a decisão, o one-pager é o anexo visual dela.)
- Para apresentar resultado bonito sem decisão dentro (portfólio, vitrine) — sem problema e sem opção descartada, não há o que esta skill monte.
- Para esconder fraqueza: opção descartada boa demais para o texto é sinal de que a escolha precisa ser reexaminada, não editada.

## Relação com as primas (sem duplicar)
- **dossie-de-decisao (DEC-001):** dossiê é o instrumento de decisão de negócio com prazo, dono e custo de não decidir; o apresentador é a **peça de comunicação** da decisão de design — problema/opções/escolha em uma página. Dossiê sem design não chama esta skill; design com prazo chama as duas.
- **critico-honesto (DSN-007):** o crítico ataca a peça ANTES; o apresentador defende a decisão DEPOIS, com as críticas e auditorias como evidência — inclusive as que doeram.
- **tradutor-de-marca (DSN-005):** as regras da marca são a régua citada no "por que esta ficou"; decisão que fere a regra precisa dizer isso e justificar, ou atualizar a regra (decisão do Felipe).

- **Delimitação (v1.2):** Use apresentador-de-decisao quando uma decisão precisa ser apresentada visualmente em uma página para escolha/aprovação; use dossie-de-decisao quando a decisão exige dossiê documental com prazo, dono e custo de não decidir.

## Entradas
1. A decisão (tomada ou em aprovação) em uma frase.
2. O problema real que a forçou (com a evidência: print, auditoria, reclamação, medida).
3. As opções que existiram de verdade — incluindo "não fazer nada" — e o destino de cada uma.
4. Quem aprova e o que a aprovação libera.

## Saídas — o one-pager, com as seções fixas:
1. **A decisão** (1 frase, no topo).
2. **O problema** (o que estava errado/custando, com evidência citada).
3. **Opções consideradas:** tabela opção × o que resolve × o que custa × destino (escolhida/descartada e por quê).
4. **Por que esta ficou:** 2–4 razões, cada uma com a evidência ou a regra que a sustenta.
5. **O que muda / o que NÃO muda** (escopo honesto da decisão).
6. **Aprovação:** quem decide, o que a decisão libera, e o que reabriria a discussão.

## Ferramentas e permissões
- **Ferramentas:** as evidências das auditorias do lote (DSN-001..009), os artefatos da decisão (antes/depois), montagem do one-pager em documento ou página (infograficos quando a peça for visual de uma página).
- **Permissões:** apresentar e registrar. O apresentador não aprova por ninguém nem executa a decisão — aprovação é do Felipe; execução, da frente dona da tela/peça.

## Procedimento
1. **Escrever a decisão em uma frase** — se não couber, a decisão ainda não está tomada; devolver como questão, não como one-pager.
2. **Reconstruir o problema com evidência** — sem evidência, o problema é opinião e o one-pager declara isso.
3. **Listar as opções REAIS** (as que foram consideradas de fato, mais "não fazer nada"), com custo honesto de cada descarte — opção de palha para enfeitar a tabela reprova a peça.
4. **Amarrar cada razão da escolha** a uma evidência ou regra citada.
5. **Delimitar o escopo:** o que muda, o que não muda, o que fica para depois.
6. **Teste do leitor ausente:** reler como quem aprova sem o autor do lado — toda pergunta óbvia ("e se…?", "quanto custa voltar atrás?") respondida no texto ou listada como risco declarado.

## Critérios de aceite (QC)
- [ ] Cabe em uma página e a decisão está na primeira frase.
- [ ] Toda opção descartada é real e tem custo declarado — zero opção de palha.
- [ ] Toda razão da escolha cita evidência ou regra — zero "ficou melhor" solto.
- [ ] Escopo (muda/não muda) e quem aprova estão explícitos.

## Limites
- One-pager defende decisão, não a ressuscita: se a reconstrução mostrar que a escolha não se sustenta, a skill manda reabrir a decisão em vez de maquiar a apresentação — e diz isso ao Felipe.
- Decisão ainda em aberto vira peça de APROVAÇÃO (com o pedido explícito), nunca texto que finge que já foi decidido.

## Teste de homologação
- **Teste oficial:** one-pager real da decisão "vinheta mais verde + Empowered by Olympus Systems" — relatório em ~/workspace/hades-10-skills-design/testes/apresentador-de-decisao/REPORT.md. Só com QC aprovado contra os critérios desta skill o status sobe para TESTED, com a evidência citada na ficha.


### Lições do teste real (v1.2, 2026-12-10)
- O entregável do teste foi a própria decisão real (vinheta/assinatura azul → verde + "Empowered by Olympus Systems", ordem do Felipe em 2026-12-09): one-pager com a decisão na primeira frase e 4 opções reais, incluindo "não fazer nada" com custo (entregável: REPORT.md do teste, que contém o one-pager).
- As razões se sustentaram em evidência medida (DSN-001/DSN-005): a UI já vivia em verde-água #70e7d1, o logo azul era o corpo estranho — não em gosto.
- Escopo explícito protegeu a decisão: o que NÃO muda ficou registrado e o pillarbox/corpo da assinatura (crítica DSN-007) ficou como "para depois", antes de a vinheta virar abertura oficial.

## Registro de auditoria (v1.1, 2026-12-09)
- Scan SkillSpector (estático, --no-llm): SAFE — relatório em ~/workspace/tools/skillspector-reports/hermes-dsn/apresentador-de-decisao.json, registrado em ~/workspace/skill-intake/vereditos.json.
- Auditoria de conteúdo contra o Protocolo Universal (SKILL MODE): ficha com ID/versão/status, entradas, saídas, ferramentas/permissões, limites, critérios de aceite e teste de homologação — completa nesta versão (a v1.0 não trazia a seção de teste explícita; adicionada aqui).
- Fronteiras com as primas conferidas uma a uma na seção própria de cada skill; nenhum procedimento duplicado encontrado.

## Registro v1.2 (2026-12-10)
- v1.2 — poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.
- Status TESTED permanece; evidência do teste real em ~/workspace/hades-10-skills-design/testes/apresentador-de-decisao/REPORT.md.

## Construir uma apresentação (narrativa primeiro, slide depois)

Apresentação não é documento fatiado: é uma história contada em telas, na ordem em que a audiência consegue absorver. Quem começa pelo template termina com slides bonitos que não levam a lugar nenhum.

**Procedimento:**
1. **Uma frase de destino:** o que a audiência deve pensar, sentir ou DECIDIR ao fim — em uma frase. Apresentação sem destino é relatório com plateia.
2. **Roteiro em títulos-ação:** escrever só os títulos dos slides, em sequência, cada um uma afirmação completa ("O custo subiu 18% por causa de X"), não um rótulo ("Custos"). Se a sequência de títulos, lida sozinha, conta a história e chega ao destino, o roteiro está pronto; se não conta, nenhum design salva.
3. **Um slide = uma ideia:** cada slide sustenta seu título com UMA evidência principal (gráfico, número, imagem). Segunda ideia importante = slide novo. Texto corrido em slide é documento disfarçado — vai pra nota do apresentador ou pro anexo.
4. **Abertura e fecho dedicados:** o primeiro slide cria a tensão/pergunta; o último entrega o destino (decisão pedida, próximo passo, prazo). O meio é a prova; as pontas são o sentido.
5. **Design a serviço da hierarquia:** título maior que evidência, evidência maior que rodapé; contraste e respiro antes de enfeite. Usar o sistema visual já definido (skill de design/marca) — não inventar um por apresentação.
6. **Revisão em voz alta:** ler a apresentação como quem apresenta, cronometrando. Slide que precisa de explicação longa demais está com ideia demais ou evidência de menos. Cortar 20% é o padrão, não o fracasso.

**Critério de aceitação:** os títulos sozinhos contam a história até o destino; cada slide tem uma ideia e uma evidência; o fecho pede algo concreto (decisão, ação ou data).

> **Emenda aplicada em 2026-12-14 — Programa 100 Capacidades, capacidade 47:** seção incorporada de `capacidades-100/melhorias/EMENDA-apresentador-de-decisao--cap47-apresentacoes.md`, mescla aprovada pelo Felipe.

## Registro — programa horário de testes (2026-12-15)
- Revalidada pelo programa horário (skills-teste-horario): one-pager novo de decisão de design real distinta da original — a simplificação blank-start do Olympus Residence (correção do Felipe em 2026-12-14, verificada no ar no mesmo dia) — com as 6 seções fixas, 4 opções reais incl. "não fazer nada" com custos, razões amarradas a evidência datada e teste do leitor ausente; QC por script 19/19. Entregável e relatório em ~/workspace/skill-testing/apresentador-de-decisao-test/ (ONE-PAGER.md + REPORT.md). Homologação original de 2026-12-09 preservada; status TESTED mantido.
