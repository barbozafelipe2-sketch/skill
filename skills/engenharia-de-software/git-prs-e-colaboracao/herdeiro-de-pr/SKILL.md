# SKILL-HERMES-DEV-010 — Herdeiro de PR

- **ID:** SKILL-HERMES-DEV-010
- **Fonte:** Proposta do Hades (2026-12-09), construída por Hermes no pipeline "Mesmo pipeline" do Felipe
- **Versão:** 1.2
- **Status:** TESTED (homologada em 2026-12-09 — teste real com entregável; ver Evidências)

## Propósito
Assumir um PR abandonado no meio — autor sumiu, contexto se perdeu — e reconstruir em 1 página: o que já foi feito, o que falta, o que está bloqueado e qual é o próximo commit seguro. Ninguém recomeça do zero porque o autor original saiu.

## Quando usar
- PR aberto há tempo sem movimento, autor indisponível ou troca de agente/IA no meio do trabalho.
- Antes de decidir entre continuar, fechar ou reescrever um PR parado.

## Quando NÃO usar
- PR vivo, com autor ativo e CI acompanhado: isso é `babysit`, que acompanha o PR do próprio autor até o merge. O Herdeiro entra quando o acompanhamento morreu junto com a presença do autor.
- Para revisar a qualidade do diff: `revisor-implacavel` — que o Herdeiro pode recomendar como próximo passo, sem executá-lo no lugar da herança.

## Fronteira com as primas
- `babysit`: vigia contínua de PR vivo (CI, comentários, conflitos) a pedido do autor. Herdeiro: reconstrução pontual de contexto de PR órfão + plano de retomada.
- `traducao-inter-ia`: traduz contexto entre IAs em geral; a página de herança é o formato especializado para PR (feito/falta/bloqueado/próximo commit).
- `herdeiro-silencioso`: herda PROJETOS inteiros; o Herdeiro de PR herda um PR — e sua página pode ser uma peça da herança maior.
- Use `herdeiro-de-pr` quando é assumir um PR abandonado; use `herdeiro-silencioso` quando é legado de projeto encerrado/inteiro; use `herdeiro-de-decisao` quando é a página de decisão de uma sessão.

## Entradas
- O PR (número, repo) e tudo que o cerca: descrição, commits, diff, comentários/reviews, status de CI, issues ligadas, branch e base.

## Procedimento
1. **Reconstruir a intenção**: o que o PR se propõe (descrição, issue, commits) — separando intenção declarada de intenção inferida do diff.
2. **Inventariar o feito**: commits e o que cada um mudou; estado do diff contra a base hoje (conflitos, distância da base).
3. **Estado real das verificações**: CI (última execução, jobs falhos e o motivo acessível), reviews pendentes/aprovadas, checks obrigatórios.
4. **Mapear o que falta**: o que separa o PR do mergeável — código, testes, correção de CI, review, conflito, decisão humana — cada item com dono possível (quem retoma pode fazer × quem precisa decidir).
5. **Identificar bloqueios**: dependência de decisão, de acesso, de outro PR, de segredo/ambiente — com a evidência do bloqueio (comentário, log, status).
6. **Definir o próximo commit seguro**: a menor unidade de trabalho que avança o PR sem apostar em decisão pendente — ou a declaração de que não há commit seguro antes de desbloquear X.
7. **Escrever a página de herança** (1 página): intenção → feito → falta → bloqueado → próximo commit seguro → riscos de retomar (base velha, contexto perdido).

## Saídas
- Página de Herança do PR (Markdown, 1 página).
- Recomendação: RETOMAR / FECHAR COM MOTIVO / REESCREVER — derivada do mapa, não de impressão.

## Ferramentas/permissões
GitHub CLI/leitura do repo; leitura de CI e reviews. O Herdeiro não commita no PR herdado: executar o próximo commit é a retomada, etapa separada e autorizada.

## Limites e riscos
- Contexto que vivia fora do PR (conversa, chat, cabeça do autor) é irrecuperável: a página declara as lacunas em vez de preenchê-las.
- Log de CI pode exigir login/permissão: bloqueio de acesso entra como bloqueio nomeado, nunca como "CI ok".
- PR abandonado pode ter sido abandonado por um bom motivo invisível: a recomendação RETOMAR exige que o motivo do abandono tenha sido procurado (comentários, issues) e o resultado registrado.

## Critérios de aceite
- Positivo: página cobre as 6 seções com evidência (links de commit, status de CI com data, comentários citados); próximo commit seguro é executável por quem nunca viu o PR.
- Negativo: resumo que só repete a descrição do PR = herança reprovada.

## Critérios de homologação (→ TESTED)
- Herdar um PR real parado com página arquivada e recomendação derivada.
- Pelo menos um fato recuperado que NÃO está na descrição do PR (de commit, CI ou comentário), com evidência.

## Evidências
- **2026-12-09 — Teste de homologação (pipeline Hades coder, Fase 4):** Página de herança real do PR #52 do zeus-proxy: intenção, feito (1 commit, +610/−15, teste próprio de 176 linhas), falta (CI, review zero, verificações ao vivo), bloqueios com evidência (anotações só com login do Felipe; base fae18916 defasada vs main dd41e7d4) e recomendação fundamentada de não retomar como está. Relatório: `~/workspace/hades-10-skills-coder/testes/herdeiro-de-pr/REPORT.md`.

### Lições do teste real (v1.2, 2026-12-10)

- Conclusão do teste real: NÃO RETOMAR o PR #52 como está — piloto parcialmente absorvido pela main por outra rota (commit `039d7f40`); a decisão real é fechar com motivo ou redesenhar o que falta (revogação ao vivo + voz) sobre a base atual, e é decisão de Felipe, não de código.
- Fatos recuperados além da descrição do PR: 0 reviews, status draft, base `fae18916` defasada frente à main `dd41e7d4` e premissa de "conta de teste" superada pela operação real.
- Bloqueio de acesso nomeado com evidência: as annotations do CI (run `48144378839`) só abrem logadas como Felipe — a API devolveu 403 neste teste; nenhum commit de código é seguro antes disso e da decisão de escopo da conta Composio. Entregável: página de herança em `REPORT.md` deste teste.

## Auditoria e melhoria — v1.1 (2026-12-09)

- **Scan (Skill Factory Etapa 7):** SkillSpector = SAFE, score 0 (relatório: `tools/skillspector-reports/hades-coder/herdeiro-de-pr.json`).
- **Auditoria de conteúdo (Protocolo Universal):** estrutura de skill mode conferida completa — ID/versão, propósito, quando usar / quando NÃO usar, fronteira com as primas, entradas, procedimento, saídas, ferramentas/permissões, limites, critérios de aceite e de homologação, evidências.
- **Refinamento aplicado nesta versão:** A página de herança passa a registrar a DISTÂNCIA DA BASE em commits e a data da última atividade humana — os dois números que decidem entre retomar e reescrever.

## Auditoria e melhoria — v1.2 (2026-12-10)

- **Changelog:** v1.2 — skill.yaml instalado criado, lições do teste real incorporadas, fronteiras delimitadas.
