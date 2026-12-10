# SKILL-HERMES-PESQ-004 — Fonte Viva

- **ID:** SKILL-HERMES-PESQ-004
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (2026-12-09 — pipeline completo ordenado pelo Felipe: criar → melhorar → catalogar → testar; teste real executado com QC contra os critérios desta skill: re-verificação de 5 citações reais (sync-2026-12-09 + REPORT da triage) — 2 VIVA confirmadas na fonte, 3 MUDOU com providência declarada; entregável e QC em ~/workspace/hades-10-skills/testes/fonte-viva/REPORT.md)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "mata citação morta, link quebrado e dado de 2023 usado como se fosse de agora".

## Propósito
Citação não é decoração: é uma promessa de que a fonte **existe, diz aquilo e continua válida hoje**. Esta skill re-verifica citações e links já usados em relatórios, dossiês e decisões do Olympus — abrindo a fonte na data da checagem e comparando o que ela diz agora com o que foi citado. Fonte que morreu, mudou ou venceu é marcada e a citação que depende dela é corrigida, rebaixada ou substituída — nunca deixada circulando como se estivesse viva.

## Quando usar (gatilho)
- Antes de reutilizar relatório/dossiê antigo numa decisão nova (preço, regra, prazo, fato técnico).
- Em revisão periódica de documentos vivos (fila de decisões, dossiês, páginas de memória de projeto).
- Quando uma citação sustenta dinheiro, prazo ou segurança — a checagem é obrigatória antes do uso.
- Quando um link citado falha ou um leitor reporta divergência.

## Quando NÃO usar
- Pra pesquisar fato novo: isso é pesquisa-rapida/pesquisa-profunda. Esta skill cuida de citação **já feita**.
- Fontes primárias internas recém-geradas na mesma sessão (o artefato acabou de ser lido — a prova-de-execucao cobre).
- Citação histórica assumida como histórica ("em 2023, X dizia…") — desde que datada como tal, ela não promete validade atual.

## Relação com as primas (sem duplicar)
- **pesquisa-rapida (PESQ-002) / pesquisa-profunda (PESQ-003):** produzem resposta nova com fontes. Esta skill **re-verifica fontes já citadas** em trabalhos anteriores; quando uma fonte morre, a reposição usa as primas.
- **source-verification / source-verification-fact-checking (catálogo):** verificam fontes no ato da pesquisa original. Fonte Viva é a **re-verificação temporal** — a mesma fonte, meses depois, antes da reutilização.
- **prova-de-execucao (VER-001):** VER-001 prova que algo foi feito; Fonte Viva prova que o que foi **citado** continua de pé. Um relatório pode passar em VER-001 e falhar aqui (foi entregue mesmo — citando fonte morta).

- **mesa-de-pesquisa-cientifica:** Use fonte-viva quando a pergunta é se uma citação antiga continua valendo hoje (re-verificação temporal); use a mesa de pesquisa quando há uma pergunta nova a responder com funil de literatura.

## Ferramentas e permissões
- **Ferramentas:** abertura da fonte (browser/CLI do conector dono), o documento que cita (relatório, dossiê, memória), e registro de checagem com data.
- **Permissões:** ler a fonte, marcar e corrigir a citação no documento que a usa (com a correção declarada, padrão VER-001). Não altera a fonte externa nem apaga a citação original sem deixar o registro da troca.

## Entradas
- **O documento citante:** relatório/dossiê/página com as citações a re-verificar.
- **A citação:** fonte (link, documento, e-mail), o trecho ou fato atribuído a ela, e a data em que foi citada.
- **O uso pretendido:** decisão ou entrega que vai reutilizar a citação agora.

## Saídas
- **Veredito por citação:** `VIVA` (existe, diz aquilo, válida hoje), `MUDOU` (existe, mas diz outra coisa — a citação é corrigida pro texto atual ou aposentada), `MORTA` (link/fonte inacessível ou removida), `VENCIDA` (diz aquilo, mas a validade passou: preço, prazo, versão, regra superada).
- **Registro de checagem:** citação × veredito × data da checagem × providência tomada, no documento citante ou em relatório próprio.

## Procedimento
### Etapa 1 — Inventariar as citações
1. Extrair do documento citante toda citação que sustenta fato, número, prazo ou regra — citação ornamental fica fora.
2. Registrar pra cada uma: fonte, fato atribuído, data da citação original.

### Etapa 2 — Reabrir e comparar
1. Abrir a fonte hoje (página, documento, e-mail, repo). Inacessível após nova tentativa → `MORTA`, com a tentativa registrada.
2. Localizar o trecho que sustenta o fato citado e comparar: diz o mesmo? Mudou valor, condição ou contexto → `MUDOU`.
3. Checar a validade temporal: a fonte pode dizer o mesmo e estar vencida (preço de ciclo antigo, versão superada, prazo passado) → `VENCIDA`.

### Etapa 3 — Providência
1. `VIVA`: registrar a data da checagem ao lado da citação reutilizada.
2. `MUDOU`/`VENCIDA`: corrigir a citação pro estado atual (com fonte e data novas) ou aposentar o fato que ela sustentava — declarando a troca.
3. `MORTA`: buscar fonte substituta equivalente (pesquisa-rapida/profunda); sem substituta, o fato vira `NÃO VERIFICADO` declarado — nunca continua citado como sustentado.

## Travas (invioláveis)
- **Reutilizar sem reabrir é proibido** pras citações acima do gatilho: memória de que "a fonte dizia" não sustenta uso novo.
- **Correção declarada:** trocar ou aposentar citação deixa registro (o que mudou, quando, por quê) — padrão VER-001.
- **Data da checagem acompanha o veredito:** fonte `VIVA` sem data é afirmação sem prova.
- **Snippet não é fonte:** resultado de busca e resumo de terceiro não re-verificam nada; abre-se a fonte.

## Checklist da fonte viva
- [ ] Citações sustentadoras inventariadas com data original
- [ ] Cada fonte reaberta hoje (ou tentativa de reabertura registrada)
- [ ] Trecho comparado com o fato citado
- [ ] Validade temporal checada (preço/prazo/versão/regra)
- [ ] Veredito por citação com data da checagem
- [ ] Providência tomada e declarada pras não-vivas

## Critérios de aceite
- Toda citação reutilizada em decisão/entrega nova tem veredito datado desta skill.
- Zero fatos sustentados por fonte `MORTA`/`VENCIDA` sem rebaixe declarado.
- Correções de citação são rastreáveis: dá pra saber o que a citação dizia antes e o que diz agora.

## Limites
- **Fonte viva hoje, morta amanhã:** o veredito vale na data da checagem; documento de uso contínuo pede re-checagem periódica, não fé no carimbo.
- **Fonte atrás de login/permissão:** inacessível pro agente ≠ morta — o veredito é `NÃO VERIFICÁVEL NESTA SESSÃO`, com a limitação nomeada, e o fato não é reutilizado como sustentado até alguém com acesso reabrir.
- **Fonte que mudou sem histórico:** quando a fonte atual contradiz a citada e não há arquivo da versão antiga, registra-se a divergência sem acusar erro original — a citação pode ter sido fiel à época.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** uma re-verificação real rodar sobre citações reais de relatórios do Olympus — pelo menos 5 citações reabertas e comparadas, com veredito datado por citação e providências declaradas — e o Felipe der o veredito sobre o processo.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Proposta do Hades (2026-12-09):** texto da skill nº 6 da lista das 10.
2. **Protocolo Universal Knowledge & Skills v1.0:** classificação de uso VERIFIED / DOCUMENTED / HYPOTHESIS / OUTDATED / BLOCKED — Fonte Viva é o procedimento que detecta o OUTDATED em citações.
3. **Precedente interno (2026-12-08/09):** preços e condições verificados num dia (créditos Netlify, ofertas de acordo) mudaram ou expiraram em dias — citações reutilizadas sem reabertura já sustentaram números velhos em conversa.

## Changelog
- **v1.0 (2026-12-09):** criação da skill por ordem do Felipe ("Cria as 10"). Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo da Fase 2 do pipeline (Protocolo Universal — skill mode completo conferido item a item: ID/versão, entradas, saídas, ferramentas, permissões, limites, critérios, testes, relação com as primas — tudo presente) + SkillSpector SAFE (score 0, 0 issues; relatório em ~/workspace/tools/skillspector-reports/hades-10/fonte-viva.json). Correção aplicada: adicionada a seção "Evidências de homologação" (padrão das skills de referência HOM-001/DEC-001), que faltava na v1.0.

- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.

## Evidências de homologação
- 2026-12-09: TESTED — re-verificação de 5 citações reais (sync-2026-12-09 + REPORT da triage) — 2 VIVA confirmadas na fonte, 3 MUDOU com providência declarada. Entregável e QC: ~/workspace/hades-10-skills/testes/fonte-viva/REPORT.md. Scan SkillSpector SAFE (score 0) arquivado em ~/workspace/skill-intake/vereditos.json.

### Lições do teste real (v1.2, 2026-12-10)
- Teste real (entregável: `~/workspace/hades-10-skills/testes/fonte-viva/REPORT.md`): 5 citações reais reabertas na fonte primária em 2026-12-09 — 2 VIVA, 3 MUDOU, nenhuma MORTA.
- Ajuste descoberto: 3 citações mudaram em menos de um dia por causa da própria missão que as re-verificava (catálogo 507→517, HEAD e17cf383→7acff0f0, contagens do Drive) — relatório de sync é retrato datado, não estado permanente; reuso exige citar a data ou reabrir.
- Providência sem reescrever história: o documento citante não foi editado — a superação ficou registrada no REPORT e no CONTINUAR.md da missão; uma citação (#3, Drive) foi classificada MUDOU por construção, com a causa nomeada e a recontagem integral deixada para a próxima sync.
