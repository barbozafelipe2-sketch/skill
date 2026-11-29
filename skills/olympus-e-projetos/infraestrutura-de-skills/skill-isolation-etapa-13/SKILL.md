# SKILL-CC-PKG-13 — Skill Isolation: Executor em Subprocesso com Limites (Etapa 13)

- **ID:** SKILL-CC-PKG-13
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_ISOLATION_ETAPA_13.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita executar módulos Python locais confiáveis em subprocesso isolado com limites de recursos: `isolated_runner.execute(module, payload, allowed_modules={...})` roda o worker com allowlist explícita, Python `-I`, ambiente reduzido, diretório temporário por execução, `RLIMIT_CPU`/`RLIMIT_AS`/`RLIMIT_FSIZE`/`RLIMIT_CORE`, timeout de parede e `killpg`, com limite de entrada JSON e validação do resultado JSON, falhando fechado para módulos desconhecidos e erros de execução.

## Quando usar
- Quando uma skill local confiável (ex.: `skill_unit_economics`) precisa rodar fora do processo principal, com tetos de CPU/memória/arquivo e timeout.
- Como etapa intermediária de isolamento antes de container/microVM, para módulos empacotados junto do worker (`worker.py`, `skill_unit_economics.py`, `skill_slow.py`, `skill_crash.py`).

## Quando NÃO usar
- Para código não confiável como se fosse sandbox de segurança: o processo herda o usuário do sistema, tem acesso potencial a filesystem e rede e pode ler recursos acessíveis ao processo.
- Para módulos fora da allowlist explícita ou não instalados junto do worker: a execução falha fechado.
- Fora de ambiente POSIX/Linux com Python 3.11+: os limites dependem de subprocessos e `resource` (RLIMITs).
- Esperando isolamento completo com segredos, rede deny-by-default ou filesystem somente leitura: esses requisitos futuros declarados exigem container/microVM efêmero e demais controles ainda não presentes neste pacote.

## Entradas
- Python 3.11+ em POSIX/Linux.
- Nome do módulo presente na allowlist explícita e instalado junto do worker; payload JSON dentro do limite de entrada.
- Exemplo do README: `execute('skill_unit_economics', {'revenue': 100, 'variable_cost': 30}, allowed_modules={'skill_unit_economics'})` → `{'contribution': '70'}`.

## Procedimento
1. Trabalhar na pasta `skill_isolation_step13/`, com `isolated_runner.py` e `worker.py`.
2. Registrar apenas módulos confiáveis na allowlist; qualquer módulo fora dela falha fechado.
3. Chamar `execute(modulo, payload, allowed_modules={...})` (e, nas etapas seguintes, `Limits` quando parametrizado): o runner lança o subprocesso com `-I`, ambiente reduzido e cwd temporário, aplica os RLIMITs e o timeout, e mata o grupo de processos (`killpg`) ao estourar.
4. Validar o resultado como JSON antes de aceitá-lo; tratar erro de execução, crash (`skill_crash`) e lentidão/timeout (`skill_slow`) como falha fechada.
5. Rodar a suíte: `python -m unittest -v test_isolated_runner.py`.

## Saídas
- Resultado JSON da skill executada no subprocesso, ou erro fechado (módulo desconhecido, crash, timeout, limite excedido).

## Ferramentas/permissões
- Python 3.11+ POSIX/Linux, subprocessos e `resource` (RLIMITs); nenhuma conexão com Zeus Proxy, com o SQLite da etapa 11 ou com serviços externos neste pacote.

## Limites e riscos
- Origem é um pacote de código já-skill — ETAPA 13 de um pipeline (o README marca 13/49) — protótipo intermediário, sem deploy.
- **Não é sandbox de segurança para código não confiável:** o processo herda o usuário do sistema, tem acesso potencial a filesystem e rede e pode ler recursos acessíveis ao processo.
- `RLIMIT_AS` é específico do ambiente e não limita por completo a memória de todos os descendentes; `communicate()` acumula stdout/stderr em memória antes de checar limites — saída por streaming com quotas é pendência.
- Requisitos futuros declarados para terceiros: container/microVM efêmero, usuário sem privilégios, filesystem somente leitura, sem segredos, rede deny-by-default, cgroups, seccomp/AppArmor, artefatos assinados e revisão de supply chain.

## Critérios de aceite
- Exemplo de economia unitária retorna `{'contribution': '70'}`; módulo fora da allowlist é rejeitado; skill que trava/dorme é encerrada por timeout/`killpg` sem vazar para o processo pai.

## Evidências e testes
- `test_isolated_runner.py` passa integralmente.
- Status permanece DOCUMENTED: nenhum teste foi executado nesta auditoria; a evidência acima é o critério documentado no pacote de origem.
