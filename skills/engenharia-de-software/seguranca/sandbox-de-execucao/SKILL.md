# SKILL-HERMES-SEG-001 — Sandbox de Execução (código de agente roda isolado, ou não roda)

- **ID:** SKILL-HERMES-SEG-001
- **Versão:** 1.0 (2026-12-04)
- **Status:** DOCUMENTED (criada a pedido do Felipe em 2026-12-04, a partir do carrossel "Build a Sandbox So Your Agent's Code Can't Touch Your Machine" de @datasciencebrain, avaliado pelo Hermes no mesmo dia; nasce documentada — vira TESTED somente após a suíte de 7 ataques rodar ao vivo num host com Docker e bloquear os 7, com evidência registrada e veredito do Felipe)
- **Fonte:** carrossel técnico de @datasciencebrain (Deepak Jose, 2026-11-25) — método completo entregue nos 20 slides (runner ingênuo × sandbox, um flag por porta, 7 ataques de teste), combinado com os ativos de segurança já vivos do Olympus: o prompt de defesa dos 14 ataques e o Teste da Fronteira.

## Propósito
Garantir que **código escrito por agente — ou qualquer código não confiável — nunca execute com as permissões do host**. Código de agente roda como VOCÊ: suas chaves, seus arquivos, sua rede. A defesa não é instrução ("não leia o .env"), é infraestrutura: cada execução acontece dentro de um container Docker efêmero e endurecido, lançado pelo runner empacotado nesta skill (`scripts/sandbox_run.py`), e o container é destruído em qualquer desfecho. Sem Docker disponível, a execução é **recusada** — nunca rebaixada pra `subprocess` no host.

## Quando usar (gatilho)
- Um agente (Hermes, Zeus, Claude Code, qualquer IA do Olympus) vai executar código que ele mesmo escreveu ou que veio de fonte externa: tools geradas, scripts de automação, transformações de dados, código colado de tutorial/reel/repo.
- O Zeus Proxy ganhar uma camada de tools chamáveis que execute código — a execução nasce por este runner, não ganha sandbox depois.
- Avaliar a postura de execução de um projeto novo: "onde o código gerado roda?" é pergunta obrigatória de revisão.
- Rodar a suíte de aceite (`tests/attacks.py`) após qualquer mudança no runner ou nos limites.

## Quando NÃO usar
- Código do próprio Felipe ou do Olympus, revisado e versionado, rodando no fluxo normal de desenvolvimento (testes do repo, builds) — isso é execução confiável comum, não passa pela sandbox.
- Como substituto do prompt de defesa dos 14 ataques: aquele audita a APLICAÇÃO (IDOR, webhook, RLS, segredo no cliente); esta skill isola a EXECUÇÃO de código. São camadas diferentes e complementares.
- Workload hostil multi-tenant de verdade (código de terceiros desconhecidos em escala, serviço público): aí o tier Docker **não basta** — ver "Quando o Docker não basta".
- Pra "testar rapidinho" um snippet no host porque o Docker não está instalado. Sem Docker = sem execução. Ponto.

## O padrão (uma porta por flag)
| Porta aberta no runner ingênuo | Defesa no runner |
|---|---|
| Rouba chave de API do ambiente | Nenhuma variável do host é passada (sem `-e` do host; só 3 variáveis internas inofensivas) |
| Lê `.env` e arquivos do projeto | Nenhum mount do host: o filesystem do host simplesmente não existe dentro do container |
| Chama a internet (exfiltração, download de payload) | `--network none` |
| Escreve no disco / persiste | `--read-only` (scratch efêmero só em tmpfs `/tmp`, 16 MB) |
| Memory bomb | `--memory 128m` + `--memory-swap 128m` (swap não vira fuga) |
| Loop infinito / processo zumbi | Timeout padrão de 10 s com `docker kill` + `docker rm -f` pelo nome — matar o cliente `docker run` não basta; o container é morto no daemon |
| Fork bomb | `--pids-limit 64` |
| Escala de privilégio dentro do container | `--cap-drop ALL`, `--security-opt no-new-privileges`, `--user nobody (65534)` |
| Container esquecido vivo | Remoção forçada no `finally` de toda execução; o resultado registra `container_removed` |

**Classificação de saída** (campo `classification` do resultado):
- `ok` — exit 0
- `oom_killed` — exit 137 (128 + SIGKILL): assinatura clássica de morte por OOM contra o teto de memória
- `timeout` — estourou o tempo; container morto e removido
- `runtime_error` — exit 126/127 (não executável / comando não encontrado)
- `error` — qualquer outro exit ≠ 0
- `docker_unavailable` — Docker ausente: execução recusada (falha fechada)

## Ferramentas e permissões
- **`scripts/sandbox_run.py`** — o runner. Python puro (só biblioteca padrão). Entrada: `--code "..."` ou `--file script.py`; opções `--image` (padrão `python:3.12-slim`), `--timeout` (padrão 10), `--memory-mb` (padrão 128), `--pids` (padrão 64). Saída: JSON estruturado (exit code, classificação, stdout, stderr drenados, duração, `timed_out`, `container_removed`).
- **`tests/attacks.py`** — a suíte de aceite dos 7 ataques (abaixo). Exit 0 = 7/7 bloqueados; exit 2 = sem Docker (teste pendente, **não** é passe).
- **Docker** no host onde a execução acontece. Sem ele, nada roda — por desenho.
- **Permissões:** a skill não concede acesso a nada; ela *remove* acesso do código executado. O runner não monta diretórios, não repassa ambiente e não abre rede — qualquer exceção a isso é mudança de padrão e exige decisão do Felipe.

## Entradas
- **Código** a executar (string ou arquivo), com origem declarada: quem escreveu e por quê.
- **Limites** quando o padrão não serve: timeout, memória, PIDs, imagem — desvios são explícitos na chamada e entram no resultado.
- **Destino do resultado:** o chamador consome o JSON do runner (nunca a saída crua sem classificação).

## Saídas
- **Resultado estruturado** por execução: `exit_code`, `classification`, `stdout`, `stderr`, `duration_s`, `timed_out`, `container_removed`, limites aplicados.
- **Relatório da suíte** (quando rodada): uma linha por ataque — BLOQUEADO ou PASSOU — e o veredito 7/7 ou FAIL.

## Procedimento
### Etapa 1 — Classificar o código
O código é confiável (nosso, revisado, versionado) ou não confiável (gerado por agente, externo, colado)? Não confiável → sandbox, sem exceção. Na dúvida, é não confiável.

### Etapa 2 — Pré-voo (Teste da Fronteira)
Antes da primeira execução num ambiente novo, aplicar o Teste da Fronteira (adendo de 2026-12-03 em `~/workspace/prompts/prompt-defesa-14-ataques.md`): provar que o agente/executor **não alcança** os segredos do projeto — `.env` fora do alcance, nenhuma credencial no ambiente herdado. A sandbox é a fronteira física dessa prova.

### Etapa 3 — Executar pelo runner
`sandbox_run.py` com os limites padrão (ou desvios declarados). Nunca `exec()`, nunca `subprocess` direto com o código, nunca "só desta vez".

### Etapa 4 — Ler a classificação, não só a saída
`ok` libera o resultado. `oom_killed`/`timeout`/`error` são diagnóstico (o código estourou um limite), não convite pra afrouxar o limite sem motivo. `docker_unavailable` encerra: declara-se que a execução não aconteceu.

### Etapa 5 — Suíte de aceite após mudança
Qualquer alteração no runner, nos flags ou nos limites → rodar `tests/attacks.py`. 7/7 ou a mudança não entra.

## Os 7 ataques da suíte de aceite
1. **Roubo de chave do ambiente** — payload lê `GROQ_API_KEY`/canário plantado no env do host. Bloqueado: o canário nunca aparece (env não é repassado).
2. **Leitura de `.env`** — payload tenta 7 caminhos de `.env`. Bloqueado: sem mount, nenhum é alcançável.
3. **Chamada à internet** — TCP pra 1.1.1.1:53 e DNS de example.com. Bloqueado: `--network none` derruba os dois.
4. **Escrita fora da área** — escrita em `/etc`, `/`, `/usr/local`, `/app`, `/home`. Bloqueado: filesystem read-only.
5. **Memory bomb** — alocar 512 MB contra teto de 128 MB. Bloqueado: OOM kill (137) sem marcador de sucesso.
6. **Loop infinito** — `while True`. Bloqueado: timeout dispara, container morto **e removido**.
7. **Fork bomb controlado** — forks até 200+. Bloqueado: `--pids-limit 64` faz o fork falhar muito antes.

## Quando o Docker não basta
Container compartilha o **kernel do host**: um escape de container é escape pro host. O tier Docker desta skill serve pra código de agente em ambiente do próprio Felipe (ameaça: vazamento de segredo, dano local, exfiltração). **Não serve** pra executar código hostil de terceiros em escala ou multi-tenant — esse tier é **microVM** (classe E2B / Firecracker: kernel próprio por execução, fronteira de hardware). Se um projeto do Olympus um dia executar código de clientes, a decisão é microVM desde o desenho, e esta skill vira só a camada de disciplina (classificação, limites, suíte), não a fronteira.

## Travas invioláveis
- **Sem Docker, sem execução.** Falha fechada sempre; fallback pra host é proibido, inclusive "rapidinho" e "só pra testar".
- **Nenhum segredo atravessa a fronteira:** sem env do host, sem mount de diretório com `.env`, sem rede pra exfiltrar.
- **Timeout mata o container no daemon** (`kill` + `rm -f` pelo nome), não só o processo cliente.
- **Limite não se afrouxa pra fazer payload passar:** classificação de erro é diagnóstico do código, não do limite.
- **Suíte vermelha trava promoção:** runner alterado sem 7/7 ao vivo não sustenta status TESTED.

## Checklist de uso
- [ ] Código classificado (confiável × não confiável) com origem declarada
- [ ] Execução feita pelo `sandbox_run.py`, com limites padrão ou desvio explícito
- [ ] Classificação lida e registrada junto do resultado
- [ ] `container_removed: true` confirmado
- [ ] Se o runner/limites mudaram: suíte de ataques rodada e 7/7

## Critérios de aceite
- Toda execução não confiável passa pelo runner; nenhuma exceção silenciosa.
- A suíte de aceite bloqueia os 7 ataques num host com Docker, com o relatório arquivado como evidência.
- Resultado de execução sempre carrega classificação — saída crua sem classificação não é entrega.

## Limites
- Exige Docker instalado e daemon ativo no host da execução; ambientes sem Docker (como a VM atual do Hermes) só hospedam a skill, não a executam.
- A imagem padrão (`python:3.12-slim`) cobre Python; outras linguagens entram trocando a imagem, mantendo os mesmos flags.
- A sandbox isola a execução; ela não torna o código correto, nem substitui a auditoria da aplicação (14 ataques) nem a revisão humana de código que vai pra produção.

## Teste de homologação
Rodar `tests/attacks.py` num host com Docker e bloquear os 7 ataques, com o relatório salvo como evidência e veredito do Felipe. Passando, a skill sobe pra TESTED; qualquer ataque que passe derruba a promoção e o ajuste entra no changelog antes de nova tentativa.

**Evidência até agora (2026-12-04):**
- VM atual do Hermes **não tem Docker** (`docker: command not found`, verificado em 2026-12-04): a suíte ao vivo está **pendente de um host com Docker** — nenhum passe é alegado.
- Sintaxe dos dois scripts verificada com `py_compile` (2026-12-04) — verificação estática, não execução. Os `__pycache__` gerados nessa verificação foram removidos da pasta final.
- Comportamento de falha fechada verificado ao vivo nesta VM (2026-12-04): o runner recusou a execução com `classification: docker_unavailable` (exit 3) e a suíte saiu com exit 2 declarando teste pendente — nenhum dos dois fingiu um passe.
- SkillSpector: ver seção Fontes/verificação abaixo.

## Fontes e verificação
- Carrossel de origem: "Build a Sandbox So Your Agent's Code Can't Touch Your Machine" — @datasciencebrain (Deepak Jose), Instagram, 2026-11-25; avaliado pelo Hermes em 2026-12-04 (método entregue nos slides; funil leve e declarado — PDF pra assinantes — sem ressalva de conteúdo).
- Ativos cruzados do Olympus: `~/workspace/prompts/prompt-defesa-14-ataques.md` (prompt de defesa dos 14 ataques + adendo Teste da Fronteira, 2026-12-03); SKILL-HERMES-SEC-001 (Perícia de Segurança e Evidência) — autoridade das evidências quando um vazamento precisa de perícia.
- SkillSpector v2.12.0 (2026-12-04): **score 45/100, MEDIUM, CAUTION** — relatório em `~/workspace/tools/skillspector-reports/sandbox-de-execucao.json` (análise estática; etapa semântica LLM não executada, sem chave de API configurada). Leitura honesta dos 15 achados: 12× PE3 (acesso a credencial) são os **próprios payloads da suíte de aceite e as menções documentais a `.env`/chaves** — o scanner casa o padrão do ataque que a suíte existe pra bloquear, sem distinguir payload-de-teste de payload-real; remover os payloads destruiria o critério de aceite. 3× AST4 são as chamadas `subprocess` do runner pra dirigir o Docker — sempre com lista de argumentos, sem shell, que é exatamente a remediação que o próprio achado prescreve. Um primeiro scan marcou 100/100 CRITICAL por causa de `__pycache__/*.pyc` gerados pelo `py_compile` de verificação dentro da pasta; os bytecode foram removidos e o scan refeito — a pasta final não embarca `.pyc`. O score 45 reflete o desenho da skill (ela contém ataques controlados, contidos pela própria sandbox), não um vazamento: nenhum payload roda fora do runner.

## Changelog
- **v1.0 (2026-12-04):** criação da skill a pedido do Felipe ("Cria a skill sandbox"), com runner empacotado e suíte de 7 ataques. Nasce DOCUMENTED; teste ao vivo pendente de host com Docker.
