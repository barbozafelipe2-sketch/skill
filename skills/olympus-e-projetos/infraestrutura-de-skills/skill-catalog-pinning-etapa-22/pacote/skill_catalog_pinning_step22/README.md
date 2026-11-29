# Etapa 22/40 — Catálogo com pinning local

Adiciona `execution_leases` ao catálogo SQLite e exige verificação atômica da versão ativada + criação do lease via `BEGIN IMMEDIATE` antes do subprocesso. `activate` e `deactivate` rejeitam alterações enquanto houver execução ativa da skill no mesmo realm/tenant. O lease é liberado em `finally`. A versão e dependências também continuam sendo verificadas no pipeline da etapa 21.

O executor calcula SHA-256 do arquivo Python autorizado ao inicializar e verifica novamente antes da execução. Isso protege contra alteração acidental de arquivo, **não** é assinatura digital, atestado de origem ou isolamento de código hostil.

Testes: `python -m unittest discover -p 'test_*.py' -q`.

## Limitações relevantes

* Um crash abrupto do processo durante a execução pode deixar um lease no catálogo sem expiração; exige recuperação transacional baseada em fencing/heartbeat, ainda não implementada. Uma exceção Python comum libera o lease.
* O catálogo e a fila continuam em arquivos SQLite distintos; não existe transação atômica entre os dois. O bloqueio vale para mutações feitas por esta API, não por acesso SQL administrativo direto.
* O catálogo de módulos do executor ainda é mutável e compartilhado entre threads; não foi corrigida a concorrência de submissões no mesmo objeto. É necessário catálogo imutável por execução ou serialização.
* Não é seguro para código desconhecido, não implementa assinatura de desenvolvedor nem publicação comercial.
