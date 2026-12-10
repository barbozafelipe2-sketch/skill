# SKILL-HERMES-DSN-006 — Detetive de Usuário

- **ID:** SKILL-HERMES-DSN-006
- **Versão:** 1.2 (2026-12-10; poda de descrição, lições do teste real e fronteiras delimitadas — ver registro no fim)
- **Status:** TESTED (homologada em 2026-12-09 — teste real sobre material do Zeus/OlyHub, relatório em ~/workspace/hades-10-skills-design/testes/detetive-de-usuario/REPORT.md; criada por ordem do Felipecriada por ordem do Felipe em 2026-12-09, a partir da proposta nº 6 do Hades, lote designer; nasce documentada — vira TESTED após o primeiro mapa de fluxo real com evidência registrada)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "segue o caminho real do usuário, não o caminho ideal do Figma; mostra onde ele trava, desiste e clica errado".

## Propósito
Reconstruir o **caminho real** de um usuário numa tarefa — tela a tela, toque a toque, a partir das telas e mensagens que de fato existem — e mapear os pontos de fricção: onde ele **trava** (não sabe o próximo passo), **desiste** (o custo supera o motivo) ou **clica errado** (a tela promete um caminho que não entrega). Cada ponto sai com a evidência (a tela, a mensagem, o beco) e o próximo passo que a interface **não** oferece.

## Quando usar (gatilho)
- Fluxo com mensagens de erro, "não configurado", "indisponível" ou login que não resolve.
- Produto onde o Felipe é o próprio usuário-teste e relata frustração ("tá assim", print de tela quebrada).
- Antes de priorizar correções de UX: o mapa ordena o conserto pelo estrago no caminho.

## Quando NÃO usar
- Para julgar uma tela isolada parada — isso é **hierarquia-implacavel (DSN-004)**; o detetive só entra quando há caminho (2+ estados/telas ou tela + consequência).
- Para pesquisa com usuários reais em escala (entrevistas, analytics) — o detetive reconstrói dos artefatos disponíveis e DECLARA que é reconstrução, não observação de usuários.
- Para culpar o usuário: fricção é sempre defeito do caminho, nunca do andante.

## Relação com as primas (sem duplicar)
- **hierarquia-implacavel (DSN-004):** hierarquia congela a tela e ordena o olhar; o detetive anda o fluxo e ordena os tropeços. Tela que flui pode estar num fluxo que trava.
- **guardiao-de-sistema (DSN-001):** consistência visual entre telas; o detetive mede consistência de **promessa** entre telas (o botão promete X, a tela seguinte entrega Y ou um beco).
- **auditoria-de-entregavel:** audita o entregável contra a spec; o detetive audita a experiência contra a **intenção do usuário**.

## Entradas
1. A tarefa em linguagem do usuário ("quero ver meus compromissos de hoje").
2. As telas/estados reais do caminho (prints, build, mensagens de erro literais).
3. O contexto de entrada (de onde o usuário veio: aba, notificação, link).

## Saídas
1. Mapa do caminho: passo a passo (tela → ação → resultado), marcando o passo onde a tarefa morre, se morrer.
2. Tabela de fricções: ponto, tipo (TRAVA/DESISTE/CLIQUE ERRADO), evidência literal, o que o usuário esperava × o que recebeu.
3. O próximo passo ausente: o que a tela deveria oferecer naquele ponto (ação, explicação ou saída honesta) — como recomendação, não como correção aplicada.
4. Veredito do fluxo: COMPLETA / COMPLETA COM CUSTO / MORRE NO PASSO N.

## Ferramentas e permissões
- **Ferramentas:** leitura das telas e mensagens reais, visual grounding para mapear ações disponíveis em cada tela, memória de contexto do produto.
- **Permissões:** reconstruir, mapear e recomendar. Não altera tela, fluxo nem código; não executa o fluxo em conta real do Felipe sem autorização da frente.

## Procedimento
1. **Escrever a tarefa como o usuário a diria** e o que conta como sucesso — antes de abrir as telas.
2. **Andar o caminho** usando só o que as telas oferecem: em cada passo, listar as ações visíveis e seguir a que o usuário real seguiria (a mais óbvia, não a certa).
3. **Registrar cada fricção no ponto exato**, com a mensagem literal da tela como evidência.
4. **Detectar becos:** tela que informa um problema sem oferecer ação que o resolva, saída ou explicação do que fazer — beco é a fricção máxima.
5. **Detectar promessas quebradas:** rótulo de botão/link × destino real.
6. **Fechar o mapa** com veredito e as recomendações ordenadas pelo estrago (beco > trava > clique errado > custo).

## Critérios de aceite (QC)
- [ ] Caminho reconstruído só de ações visíveis nas telas reais — nenhum passo imaginado.
- [ ] Toda fricção tem evidência literal (mensagem, rótulo, ausência demonstrada).
- [ ] Becos e promessas quebradas nomeados explicitamente, ou declarado que não há.
- [ ] Reconstrução declarada como reconstrução (não é teste com usuários).

## Limites
- Sem as telas reais de todos os estados, o mapa para onde a evidência para — e diz onde parou.
- Estado dinâmico (loading, erro intermitente) só entra se houver registro dele; o resto é declarado não observado.

## Teste de homologação
- **Teste oficial:** mapa de fricção do fluxo real da Agenda (prints de 2026-12-09) — relatório em ~/workspace/hades-10-skills-design/testes/detetive-de-usuario/REPORT.md. Só com QC aprovado contra os critérios desta skill o status sobe para TESTED, com a evidência citada na ficha.


### Lições do teste real (v1.2, 2026-12-10)
- O fluxo "ver meus compromissos de hoje" morre no passo 2: o card Compromissos informa que o login "não está disponível neste ambiente" sem ação, saída ou explicação — beco de severidade máxima (entregável: REPORT.md do teste, prints Agenda 1–2).
- Promessa quebrada nomeada: "Abrir calendário" não abre calendário nenhum; e o vocabulário de sistema ("neste ambiente", "no recorte consultado") aumenta a fricção exatamente no ponto de falha.
- Limite: é reconstrução a partir dos prints — o ramo "Ver conexões" declara onde a evidência para; beco se fecha com ação real ou com verdade acionável, nunca com silêncio.

## Registro de auditoria (v1.1, 2026-12-09)
- Scan SkillSpector (estático, --no-llm): SAFE — relatório em ~/workspace/tools/skillspector-reports/hermes-dsn/detetive-de-usuario.json, registrado em ~/workspace/skill-intake/vereditos.json.
- Auditoria de conteúdo contra o Protocolo Universal (SKILL MODE): ficha com ID/versão/status, entradas, saídas, ferramentas/permissões, limites, critérios de aceite e teste de homologação — completa nesta versão (a v1.0 não trazia a seção de teste explícita; adicionada aqui).
- Fronteiras com as primas conferidas uma a uma na seção própria de cada skill; nenhum procedimento duplicado encontrado.

## Registro v1.2 (2026-12-10)
- v1.2 — poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.
- Status TESTED permanece; evidência do teste real em ~/workspace/hades-10-skills-design/testes/detetive-de-usuario/REPORT.md.
