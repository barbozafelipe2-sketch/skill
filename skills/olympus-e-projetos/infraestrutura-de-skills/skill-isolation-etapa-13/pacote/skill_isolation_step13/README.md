# Etapa 13/49 — Executor em subprocesso com limites (protótipo)

## Executar

Python 3.11+ em POSIX/Linux:

```bash
python -m unittest -v test_isolated_runner.py
```

Exemplo:

```python
from isolated_runner import execute
result = execute('skill_unit_economics', {'revenue': 100, 'variable_cost': 30}, allowed_modules={'skill_unit_economics'})
assert result == {'contribution': '70'}
```

## Controles existentes

- Allowlist explícita e módulos confiáveis instalados junto do worker.
- Python `-I`, ambiente reduzido, diretório temporário por execução.
- `RLIMIT_CPU`, `RLIMIT_AS`, `RLIMIT_FSIZE`, `RLIMIT_CORE`, timeout de parede e `killpg`.
- Limite de entrada JSON e validação do resultado JSON.
- Falha fechada para módulos desconhecidos e erros de execução.

## LIMITAÇÕES CRÍTICAS

**Não é uma sandbox de segurança para código não confiável.** O processo ainda herda o usuário do sistema, tem acesso potencial ao filesystem e à rede, e pode ler recursos acessíveis ao processo. `RLIMIT_AS` é específico do ambiente e não representa um limite completo de memória para todos os descendentes. `communicate()` armazena stdout/stderr em memória antes de checar os limites de saída; a mitigação de saída por streaming com limites precisa ser implementada. Os subprocessos são apenas uma etapa intermediária.

**Próximos requisitos para execução de terceiros:** container/microVM efêmero, usuário sem privilégios, filesystem somente leitura, sem segredos, network deny-by-default, limites por cgroup, seccomp/AppArmor, quotas de stdout em streaming, artefatos assinados e revisão de supply chain.

O módulo não foi conectado ao Zeus Proxy, ao SQLite da etapa 11 ou a serviços externos. Não houve deploy.
