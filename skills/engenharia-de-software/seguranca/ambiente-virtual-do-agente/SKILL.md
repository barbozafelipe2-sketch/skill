# SKILL-HERMES-SEG-002 — Ambiente Virtual do Agente (orquestrador de ambientes isolados)

**Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)
**Versão:** 1.0

## Ideia central

Dar a um agente (Hermes, Zeus ou o agente de um cliente) um **ambiente de trabalho isolado e descartável** — o mais próximo possível da experiência de "o agente tem a própria máquina" — compondo níveis de isolamento a partir das peças que existem, e escolhendo o nível mínimo que a tarefa exige. Esta skill é o **orquestrador**: ela classifica a tarefa, escolhe o nível, monta o ambiente pelo checklist e encadeia as skills donas de cada camada. Quem executa cada camada são elas: `sandbox-de-execucao` (container), `agent-browser` / `webapp-testing` (navegador), `using-git-worktrees` (pasta isolada), `vigia` (jobs longos), `self-healing-automation` (recuperação).

## A verdade de base (ler antes de prometer qualquer coisa)

**Uma VM completa igual à do Muse — VM Linux + navegador na nuvem + home persistente + serviços do sistema + jobs agendados — é infraestrutura de PLATAFORMA. Nenhuma skill instala uma.** O que esta skill faz é compor equivalentes isolados por camadas e declarar, sem maquiagem, qual pedaço da experiência cada nível reproduz e qual não reproduz:

- Persistência entre sessões, home do agente e agendamento nativo são da plataforma — nos níveis compostos, quem aproxima isso é arquivo de estado + `vigia`, não a VM.
- Isolamento de navegador não isola código; container não dá navegador logado; worktree não isola nada além de arquivos.
- Quem vender "VM igual à do Muse" a partir desta skill está mentindo: o entregável honesto é **isolamento proporcional ao risco**, com o mapa de lacunas explícito.

## Quando usar

- Antes de um agente executar código que ele mesmo escreveu ou que veio de fonte externa.
- Antes de automação de site com login/cookies próprios, teste destrutivo, ou trabalho em repo/produção de cliente.
- Quando dois ou mais agentes vão trabalhar em paralelo no mesmo projeto.
- Ao desenhar a camada de tools de um agente novo (Zeus, agente de cliente): a pergunta "em que ambiente isso roda?" é respondida aqui, na arquitetura — não depois do incidente.

## Os 4 níveis de ambiente (+ o nível zero)

### N0 — Host direto
- **O que é:** execução normal no ambiente do agente/humano, sem isolamento.
- **Isola:** nada.
- **Custo:** zero setup, zero latência.
- **Não protege:** contra nada — é o nível do código confiável e revisado, e só dele.

### N1 — Pasta/worktree isolada
- **O que é:** `using-git-worktrees` — cada agente/tarefa numa cópia separada do repo (worktree ou pasta), detectando isolamento nativo da plataforma antes de cair pro git manual.
- **Isola:** arquivos e estado de trabalho entre agentes/tarefas paralelas; um agente não sobrescreve o outro.
- **Custo:** segundos de setup; disco por cópia.
- **Não protege:** contra código malicioso ou desastroso — o processo roda com as permissões do host, lê `.env`, rede e o resto do disco. N1 é organização, **não é segurança**.

### N2 — Navegador emulado
- **O que é:** `agent-browser` (Chrome real automatizado, com sessões/cookies/logins próprios e descartáveis) e `webapp-testing` (jornadas ponta a ponta com screenshots e evidência por fluxo).
- **Isola:** a navegação — cookies, logins, histórico e perfil do navegador do agente ficam separados do navegador pessoal do Felipe/do cliente; o navegador é descartável.
- **Custo:** setup do CLI/perfil; latência de navegação real; logins precisam ser refeitos por perfil.
- **Não protege:** o host fora do navegador — downloads executados, código fora do browser e o sistema de arquivos seguem no nível em que rodarem. Login em conta real continua sendo credencial real: entra por cofre/fluxo seguro, nunca colada em prompt.

### N3 — Container sandbox
- **O que é:** `sandbox-de-execucao` (SEG-001) — container Docker efêmero e endurecido por execução, lançado pelo runner daquela skill e destruído em qualquer desfecho. Sem Docker no host, a execução é **recusada**, nunca rebaixada pro host.
- **Isola:** a execução de código — filesystem, rede, processos e credenciais do host ficam fora do alcance do código não confiável.
- **Custo:** host com Docker; segundos por subida; sem persistência (é o ponto: efêmero).
- **Não protege:** contra escape de container em workload hostil multi-tenant de verdade (terceiros desconhecidos em escala pedem tier acima — microVM/serviço dedicado, ver N4 e os limites da SEG-001), nem contra o que o próprio agente decidir **exportar** do container pelo contrato de saída.

### N4 — VM/sandbox em nuvem
- **O que é:** ambiente completo fora da máquina local, de uma classe de serviços externos (sandboxes de código/microVMs tipo E2B ou Daytona, runners de CI tipo GitHub Actions, cloud browsers). O exemplo da casa já catalogado: `zeus-proxy-sandbox-github-actions-offline` — validações do Zeus rodando offline em runner externo.
- **Isola:** tudo que o N3 isola, mais o hardware/rede local: nada roda na máquina do Felipe nem na do cliente.
- **Custo:** dinheiro por uso, latência de rede, conta e credencial no provedor, setup inicial maior.
- **Não protege:** contra custo descontrolado sem teto, nem contra dados enviados ao provedor — o que sobe pra nuvem de terceiro está na nuvem de terceiro. **Escolha de provedor concreto exige checagem datada (preço, limites, política de dados) na hora da decisão — esta skill não recomenda provedor de memória.**

## Regra de escolha (a tabela é a skill)

Nível **mínimo** por tipo de tarefa. Abaixo disso, a tarefa não roda; acima, só com motivo declarado.

| Tipo de tarefa | Nível mínimo | Por quê |
|---|---|---|
| Código do próprio Felipe/Olympus, revisado e versionado, fluxo normal | N0 | Execução confiável comum; isolar é desperdício |
| Leitura pontual, chamada simples de API, consulta sem escrita | N0 | Sem superfície de risco que justifique ambiente |
| Agentes em paralelo no mesmo repo/projeto | N1 | Colisão de arquivos é o risco; worktree resolve |
| Automação de site sem login (raspagem pública, checagem de página) | N2 | Navegador descartável, evidência por screenshot |
| Automação de site **com login** (conta do agente ou delegada) | N2 (+ credencial por cofre) | Perfil isolado separa a sessão da pessoal |
| Teste de webapp / jornada ponta a ponta | N2 | É o desenho da `webapp-testing` |
| Código que o agente escreveu e vai executar | N3 | Código de agente roda com as permissões de quem executa — ver SEG-001 |
| Código de fonte externa (reel, repo, tutorial, cliente) | N3 | Não confiável por definição |
| Teste destrutivo (migração, limpeza, script que apaga/mexe em massa) | N3 (ou N4 se o alvo é produção de cliente) | O estrago fica dentro da caixa |
| Trabalho em sistema de **cliente** (código, automação, dados dele) | N3 + N1 | Isolamento é argumento de venda e de contrato: a caixa dele não toca a de outro |
| Job longo (render, varredura, produção em série) | Nível da tarefa + `vigia` | Ambiente sem vigia segura a sessão; estado em arquivo, retomada sem recomeço |
| Workload hostil multi-tenant / código de terceiros desconhecidos em escala | N4 (microVM/serviço dedicado) | Docker sozinho não basta — limite declarado da SEG-001 |

**Os dois erros que esta skill existe pra evitar:** rodar abaixo do nível (o incidente) e rodar tudo no nível máximo (o desperdício — sandbox pra código revisado só adiciona atrito e custo, e ensina a equipe a contornar a regra).

## Montagem do ambiente (checklist)

Antes da primeira execução em N1–N4, conferir e registrar:

1. **Base declarada** — imagem/template/worktree de origem nomeada e versionada; nada de ambiente "montado na mão" sem registro.
2. **Ferramentas mínimas** — só o que a tarefa usa; ferramenta a mais é superfície a mais.
3. **Segredos só por ambiente** — variáveis de ambiente injetadas na execução, **nunca** gravadas na imagem, no template ou em arquivo dentro da caixa; segredo que a tarefa não usa não entra.
4. **Política de rede** — o que a caixa pode alcançar (allowlist quando dá; rede fechada quando a tarefa não precisa dela).
5. **Contrato de entrada/saída** — o que entra (arquivos, dados) e o que pode sair (artefatos nomeados); o resto morre com a caixa.
6. **Timeout e teto de custo** — toda execução tem limite de tempo; N4 tem teto de gasto. Sem teto, não sobe (regra anti-swarm do Olympus vale aqui).
7. **Kill switch** — como parar e destruir o ambiente no meio, testado antes de precisar.
8. **Captura de log** — stdout/stderr e artefatos de evidência saem pelo contrato e ficam registrados fora da caixa.
9. **Teardown** — N3 destrói sempre; N1/N2 declaram quando a cópia/perfil é descartado ou promovido a persistente (e por quê).

Job longo dentro de qualquer nível: `vigia` por cima (CONTINUAR.md, fila, portão humano antes de gastar/publicar). Falha repetida com reparo reversível: `self-healing-automation` classifica e escala — nunca "conserta" subindo o nível de permissão.

## Entradas

- A tarefa a executar (o que roda, onde, com que dados e credenciais).
- Classificação de confiança do código/dados: próprio revisado / escrito pelo agente / externo.
- Host disponível (tem Docker? tem navegador automatizável? orçamento pra N4?).

## Saídas

- Ambiente montado e registrado (nível, base, política de rede, teto, kill switch) + execução com log e artefatos pelo contrato de saída — ou a **recusa fundamentada** (nível exigido indisponível: ex. sem Docker pro N3), que é uma saída válida e preferível a rodar rebaixado.

## Regras

- **Nível mínimo é piso, não sugestão.** Sem o nível, não roda — rebaixa-se a tarefa (adiar, pedir host, ir pro N4), nunca o isolamento.
- Nenhum segredo em imagem, template, prompt ou arquivo persistido dentro da caixa.
- N4: provedor só entra com checagem datada registrada (preço, limites, retenção de dados); recomendação de memória é proibida.
- Ambiente de cliente é por cliente: caixas não se compartilham entre clientes nem entre cliente e Olympus.
- Toda montagem nova é registrada (nível, base, data) — ambiente sem registro é tratado como inexistente na auditoria.

## Limites honestos

- Esta skill **orquestra**; ela não cria a infraestrutura. N3 depende de host com Docker (nesta VM do Hermes, Docker não está disponível — a SEG-001 está estacionada no programa de testes por isso); N2 depende da política de rede do ambiente (o Chrome local já foi bloqueado pelo proxy desta VM); N4 depende de conta e gasto em provedor externo, decisão do Felipe.
- Isolamento reduz blast radius; não torna código ruim em código bom, nem substitui revisão, nem o prompt de defesa da aplicação (camadas diferentes, complementares — como a própria SEG-001 declara).

## Critérios de homologação (→ TESTED)

- Subir UM nível real pra uma tarefa real do Felipe, pelo checklist completo, com o registro da montagem arquivado.
- Evidência de isolamento no padrão da skill dona da camada (ex.: suíte de ataques da SEG-001 pro N3; jornada com screenshots da `webapp-testing` pro N2; retomada do `vigia` se o job for longo).
- Pelo menos 1 caso de **recusa fundamentada** ou de escolha de nível que o Felipe reconheça como correta (registrado na entrega) — a skill que só sobe ambiente e nunca diz "não roda aqui" não foi testada de verdade.

## Evidências

- (vazia — nasce DOCUMENTED em 2026-12-08; homologação pendente do primeiro ambiente real montado sob esta skill.)
