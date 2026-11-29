# Etapa 23/40 — leases recuperáveis e catálogos por chamada

- Leases do catálogo recebem token aleatório e expiração; recuperação remove somente registros expirados.
- A liberação usa operação + token, impedindo que um worker antigo remova o lease de outro worker.
- `renew_lease` exige token e lease não expirado.
- Submissões e workers criam objetos de admissão/execução locais, sem alterar catálogos compartilhados.
- Leases antigos sem expiração (NULL) permanecem bloqueados para revisão manual; nunca são removidos automaticamente.

## Limites
A fila e o catálogo usam bancos SQLite separados. Não há atomicidade entre ambos; um lease pode expirar durante subprocesso ainda ativo. Este mecanismo **não** fornece isolamento de código hostil, exclusividade de efeitos externos nem garantias de cluster. O runner permanece restrito a skills locais sem efeitos colaterais.

Execute: `python -m unittest discover -p 'test_*.py' -q`.
