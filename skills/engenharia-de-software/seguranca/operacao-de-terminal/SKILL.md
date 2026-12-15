# SKILL-CAP-028 — Operar o Terminal (Bash/Shell) com Segurança e Registro

- **Fonte:** Programa 100 Capacidades (lista do Felipe, 2026-12-14) — capacidade 28, sem cobertura prévia no catálogo (635) nem nas instaladas (349)
- **Modo:** SKILL MODE (procedimento executável)
- **Versão:** 1.0 · **Estado:** DOCUMENTED (nasce documentada; homologação só com uso real)
- **Classificação interna:** DOCUMENTED
- **Scan SkillSpector (2026-12-14, --no-llm, pós-criação):** SAFE — score 0, 0 issue(s). Relatório: `scans/cap28-operacao-de-terminal.json`

## Objetivo
Executar operações no shell (navegação, busca, pipes, processos, permissões, scripts .sh) como procedimento disciplinado: comando certo, no diretório certo, com prévia do efeito antes de qualquer coisa destrutiva — e registro do que foi feito. As skills de linguagem (Python/JS) escrevem programas; esta opera o sistema onde eles rodam.

## Ativação
Pedido de "roda no terminal", "acha os arquivos que…", "mata esse processo", "ajusta a permissão", "faz um script .sh", ou qualquer tarefa cuja ferramenta natural é o shell e não uma linguagem de programação.

## Entradas
- Objetivo da operação e o diretório/ambiente alvo (nunca presumir: confirmar com `pwd`/`ls`).
- Nível de efeito pretendido: leitura, escrita local ou destrutivo (apagar, sobrescrever, matar processo, mudar permissão).

## Saídas
- Operação executada com saída conferida (não só "rodei": o resultado esperado, verificado).
- Registro curto: comandos executados, diretório, efeito produzido — suficiente pra desfazer ou repetir.

## Ferramentas e permissões
- Shell do ambiente (bash), utilitários padrão (find, grep, sed, awk, ps, chmod, tar) e o executor de comandos disponível.
- Permissões do usuário da sessão — esta skill não eleva privilégio por conta própria: `sudo` só quando o pedido o inclui explicitamente, e o comando exato é mostrado antes.

## Procedimento
1. **Localizar-se:** `pwd`, `ls` do alvo, e identificar o que existe ANTES de operar. Comando certo no diretório errado é o acidente mais comum do terminal.
2. **Prévia do efeito (dry-run mental e literal):** pra qualquer operação em massa ou destrutiva, rodar primeiro a versão que só LISTA o que seria afetado (`find ... -print`, `echo` no lugar do comando, `-n`/`--dry-run` quando existir) e conferir a lista.
3. **Um efeito por comando:** encadear com `&&` quando a ordem importa e o fracasso deve parar a sequência; nunca esconder erro com `;` ou `|| true` sem declarar.
4. **Pipes com conferência por estágio:** ao montar pipeline, conferir a saída de cada estágio (contagem de linhas é o termômetro barato) antes de ligar o próximo.
5. **Processos:** identificar por nome/usuário/porta (`ps`, `ss -ltnp`) e confirmar o PID certo antes de sinalizar; SIGTERM primeiro, SIGKILL só com o teimoso identificado e declarado.
6. **Permissões:** ler o estado atual (`ls -l`, `stat`) antes de mudar; mudança mínima que resolve (nada de 777 como atalho); registrar antes/depois.
7. **Scripts .sh:** escrever em arquivo (não em one-liner gigante), `set -euo pipefail` no topo, variáveis entre aspas, e rodar primeiro com `bash -n` (sintaxe) e, quando houver, modo de simulação.
8. **Conferir o resultado** pelo efeito observável (arquivo existe com o tamanho certo, processo morreu, porta liberou) — exit code 0 sem o efeito esperado é falha disfarçada.

## Critérios de aceitação
- Nenhuma operação destrutiva sem prévia listando os afetados.
- Todo comando executado no diretório confirmado, com resultado verificado pelo efeito.
- Registro permite repetir ou desfazer a operação sem a conversa.

## Testes
- **Positivo:** localizar e somar arquivos por padrão num diretório de teste, conferindo a contagem por dois caminhos (find × ls).
- **Negativo:** simular a exclusão em massa com a prévia apenas — a lista deve mostrar um arquivo que NÃO devia ser afetado, e o teste passa se o procedimento o pega na prévia, não depois.

## Limites e riscos
- Shell não tem desfazer: a proteção é prévia, backup e alvo confirmado — nesta ordem.
- Expansão de variáveis e globbing mudam com contexto (aspas, diretório, shell interativo × script); comportamento presumido de outro contexto é causa frequente de acidente.
- Esta skill opera o ambiente local/VM do usuário; servidores remotos entram só por acesso já configurado e pedido explícito.

## Tratamento de erros
- Comando falhou → ler a mensagem inteira antes de tentar variação; repetir o mesmo comando esperando outro resultado é proibido.
- Efeito parcial (metade dos arquivos processados) → parar, registrar o ponto exato e o estado intermediário antes de decidir continuar ou reverter.
- Saída truncada/enorme → paginar ou redirecionar pra arquivo e ler em janelas; nunca concluir a partir de saída cortada.

## Evidências de execução
Nenhuma ainda — item DOCUMENTED. A primeira execução real (com saída conferida) é o teste de homologação.
