# SKILL-CC-PKG-12 — Controlled Local Skill Executor (Etapa 12)

- **ID:** SKILL-CC-PKG-12
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_CONTROLLED_EXECUTOR_ETAPA_12.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a executar, de forma controlada e local, uma função Python pura e confiável previamente registrada, sobre a fila durável SQLite da etapa 11: o `controlled_executor.py` confere posse da operação, lease, epoch de fencing, hash do request, versão fixada da skill e schemas de entrada/saída antes de gravar o resultado com o finalize protegido da etapa 11.

## Quando usar
- Para demonstrar/testar execução real local de uma skill confiável sobre operações enfileiradas e reivindicadas (claim) no store durável.
- Caso de demonstração do pacote: executar `olympus.unit-economics` (contribution = revenue − variable_cost).
- Nunca para código desconhecido, plugins arbitrários ou produção.

## Quando NÃO usar
- Para código desconhecido, plugins arbitrários ou qualquer implantação em produção — o próprio README do pacote manda não implantar em produção.
- Como sandbox de segurança: não há isolamento de SO, e um callable malicioso ou com bug acessa os recursos do processo.
- Para operação multi-instância/distribuída ou com efeitos externos que exijam rollback ou idempotência de provedor — o SQLite é single-host e efeitos externos não têm rollback.

## Entradas
- Base da etapa 11 inalterada: `durable_store.py` (fila SQLite com unicidade por `(tenant, realm, idempotency_key)`, claim atômico `BEGIN IMMEDIATE`, leases, heartbeat e fencing por epoch), `registry.py`, `policy.py`, `execution_contract.py` e contrato v0.1.
- Operação persistida já admitida (o contrato de admissão da etapa 10 deve rodar no host antes do enqueue; o store trata o plano recebido como confiável).
- Função Python pura, revisada e explicitamente registrada no executor.

## Procedimento
1. Extrair o pacote e ler `README.md` (etapa 11) e `STEP12_README.md` (etapa 12) na pasta `skill_executor_step11/`.
2. Enfileirar a operação no store durável (mesma chave de idempotência com plano/payload alterados é rejeitada) e reivindicá-la (claim) obtendo lease e epoch.
3. Registrar no executor apenas adaptadores locais puros e confiáveis, explicitamente.
4. Executar via `controlled_executor.py`: ele verifica posse persistida da operação, lease, epoch de fencing, hash do request, versão pinada da skill, schema de entrada, schema de saída e ausência de efeitos externos declarados.
5. Gravar o resultado no SQLite usando o finalize com fencing da etapa 11 — resultado de worker obsoleto (stale) é rejeitado na finalização.
6. Tratar falhas de preflight ciente de que a operação permanece `RUNNING` até o lease expirar; retries são limitados, com backoff, e leases expirados têm tratamento terminal quando as tentativas se esgotam.

## Saídas
- Resultado da skill persistido na operação SQLite, com no máximo um resultado terminal aceito (semântica at-least-once, não exactly-once).
- Demonstração executável de `olympus.unit-economics` de ponta a ponta no protótipo local.

## Ferramentas/permissões
- Python + SQLite local, execução in-process, single-host.
- Nenhuma ferramenta externa: não contata provedores, não cobra contas, não autentica usuários.

## Limites e riscos
- Origem é um pacote de código já-skill, ETAPA 12 de um pipeline de 40 etapas, construído sobre o protótipo exato da etapa 11; o zip inclui `__pycache__` (.pyc), que é artefato de execução e não fonte.
- **Não é sandbox**: callable malicioso ou com bug acessa recursos do processo, faz I/O, bloqueia ou ignora o manifesto. Sem isolamento de SO, timeout imposto, medidor de custo real, PostgreSQL distribuído, idempotência de provedor, autenticação ou permissões de rede.
- O executor não reautoriza a admissão original nem prova chamador confiável; execução in-process pode ultrapassar o lease e efeitos externos não têm rollback.
- SQLite não é datastore distribuído multi-instância; fencing impede escrita obsoleta no banco, não chamadas externas duplicadas.
- O próprio README manda não implantar em produção.

## Critérios de aceite
- Execução demonstrativa de `olympus.unit-economics` retorna contribution correta e persiste o resultado via finalize com fencing.
- Resultado de worker obsoleto (stale) é rejeitado na finalização, com no máximo um resultado terminal aceito por operação.

## Evidências e testes
- `python -m unittest discover -v` na pasta do pacote (inclui `test_controlled_executor.py` e `test_durable_store.py`) com todos os testes aprovados.
- Status permanece DOCUMENTED: nenhum teste foi executado nesta auditoria; a evidência acima é o critério documentado no pacote de origem.
