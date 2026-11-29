# SKILL-CC-PKG-23 — Leases recuperáveis e fencing de catálogo (Etapa 23)

- **ID:** SKILL-CC-PKG-23
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_CATALOG_FENCING_ETAPA_23.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a recuperar leases de execução órfãos do catálogo com segurança de fencing: na etapa 23 os leases ganham token aleatório e expiração, a liberação e a renovação exigem o token do dono, leases expirados podem ser removidos por recuperação, e submissões/workers passam a criar objetos locais de admissão/execução sem alterar catálogos compartilhados.

## Quando usar (gatilho)
- Para destravar skills cujo lease ficou preso após crash abrupto do processo (lacuna deixada pela etapa 22).
- Para impedir que um worker antigo remova ou renove o lease de outro worker.
- Ao operar o catálogo em cenários com múltiplos workers locais sobre o mesmo realm/tenant.

## Quando NÃO usar
- Para remover leases legados sem expiração (NULL) — eles exigem revisão manual e a recuperação automática nunca os toca.
- Como garantia de isolamento de código hostil, exclusividade de efeitos externos ou operação em cluster — o mecanismo não fornece essas garantias.
- Para executar skills com efeitos colaterais externos — o runner permanece restrito a skills locais sem efeitos colaterais.

## Entradas
- Todo o pipeline das etapas 21–22 (`CatalogPipeline` com pinning, `execution_leases` no catálogo SQLite).
- `operation_id` e o token do lease para liberar/renovar; relógio do host para avaliar expiração (`now` parametrizável nas chamadas).

## Saídas
- Leases com dono identificável por token, renováveis e recuperáveis após expiração, sem remoção indevida por workers obsoletos.
- Catálogos compartilhados estáveis durante submissões e execuções concorrentes no nível dos objetos locais.

## Procedimento
1. Extrair o pacote, ler o `README.md` de `skill_catalog_fencing_step23/` e operar sobre o catálogo da etapa 22.
2. Ao criar o lease com `execution_lease(realm, tenant, skill_id, version, operation_id, *, ttl=60, now=None)`, registrar token aleatório e instante de expiração.
3. Renovar somente com `renew_lease(operation_id, token, *, ttl=60, now=None)` e apenas se o lease não estiver expirado — token divergente ou lease vencido não renova.
4. Liberar usando operação + token, de modo que um worker antigo nunca remova o lease de outro worker.
5. Recuperar com `recover_expired_leases(*, now=None)`: remove somente registros expirados.
6. Nunca remover automaticamente leases antigos sem expiração (NULL): eles permanecem bloqueados para revisão manual.
7. Manter submissões e workers criando objetos de admissão/execução locais por chamada, sem mutar catálogos compartilhados.

## Ferramentas/permissões
- Python, SQLite, geração de token aleatório; suíte do pacote inclui `test_fencing23.py` além dos testes herdados (pinning, catalog pipeline, budget pipeline, audit etc.).

## Limites e riscos
- Origem é um pacote de código já-skill, ETAPA 23 de um pipeline de 40 etapas; pacote cumulativo mais amplo do lote, com todo o pipeline anterior.
- Fila e catálogo usam bancos SQLite separados: não há atomicidade entre ambos e um lease pode expirar durante um subprocesso ainda ativo.
- O mecanismo **não** fornece isolamento de código hostil, exclusividade de efeitos externos nem garantias de cluster; o runner permanece restrito a skills locais sem efeitos colaterais.
- Leases legados sem expiração (NULL) exigem revisão manual — a recuperação automática nunca os toca.

## Critérios de aceite
- Worker com token errado não libera nem renova lease alheio.
- `renew_lease` em lease expirado falha.
- A recuperação remove só leases expirados e preserva leases NULL para revisão manual.

## Evidências e testes
- Comando de teste do pacote: `python -m unittest discover -p 'test_*.py' -q` na pasta do pacote, com a suíte aprovada incluindo `test_fencing23.py`.
- Status permanece DOCUMENTED: nenhuma evidência de teste executado acompanha esta skill.
