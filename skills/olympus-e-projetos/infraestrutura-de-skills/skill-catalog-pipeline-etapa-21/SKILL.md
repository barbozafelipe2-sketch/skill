# SKILL-CC-PKG-21 — Catalog-gated pipeline (Etapa 21)

- **ID:** SKILL-CC-PKG-21
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_CATALOG_PIPELINE_ETAPA_21.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a executar o pipeline local de skills com portão de catálogo: `CatalogPipeline` (em `catalog_pipeline.py`, subclasse de `BudgetPipeline`) conecta o catálogo SQLite da etapa 20 ao pipeline de admissão, orçamento, fila e subprocesso das etapas 15–19, exigindo skill instalada, ativada para o realm/tenant, na versão instalada e com módulo local confiável explicitamente mapeado — e revalidando tudo antes do subprocesso.

## Quando usar (gatilho)
- Para submeter e executar skills somente se estiverem instaladas e ativas no catálogo para aquele realm/tenant.
- Para garantir que desativação ou upgrade entre admissão e execução impeçam rodar o trabalho antigo.

## Quando NÃO usar
- Para executar código não confiável ou hostil — não há sandbox nem autenticação HTTP.
- Em produção ou conectado ao Zeus Proxy ou a aplicações comerciais — é um protótipo local.
- Quando for exigida atomicidade entre catálogo e fila — os bancos SQLite são separados e a correção definitiva (snapshot/lease transacional) é a etapa 22.
- Para subir código de skills — o mapa de módulos é fechado e confiável; não aceita upload de código.

## Entradas
- `Catalog` da etapa 20 com a skill instalada e ativada; `BudgetStore` com limites configurados (etapa 18/19).
- `trusted_modules`: dicionário confiável que mapeia skill → módulo local executável (não aceita upload de código).
- Callback `trusted_identity` do host; assinatura: `CatalogPipeline(store, catalog, trusted_modules, *, trusted_identity, limits=None)`, com `submit(session, skill_id, request, *, idempotency_key, approval=None, now=None)` e `work_once(worker, *, now=None, ttl=30)`.

## Saídas
- Operações admitidas, orçadas e executadas em subprocesso somente enquanto a versão catalogada permanece ativa e pinada; ou rejeição no portão de catálogo/admissão.
- Resultado persistido pelo pipeline herdado (fila + orçamento liquidados transacionalmente no store).

## Procedimento
1. Extrair o pacote, ler o `README.md` de `skill_catalog_pipeline_step21/` e montar store, catálogo e mapa de módulos confiáveis.
2. Submeter via `CatalogPipeline.submit(...)`: a admissão (etapa 15) roda junto da verificação de catálogo — skill instalada, ativada para realm+tenant, versão instalada e módulo local confiável mapeado; falha levanta `CatalogGateError`.
3. A reserva de orçamento continua obrigatória e somente custo zero é executável (herança do `BudgetPipeline`).
4. Em `work_once`, a execução revalida ativação, versão e dependências fixadas imediatamente antes de iniciar o subprocesso.
5. Se a skill foi desativada ou atualizada entre admissão e execução, o trabalho antigo não executa.
6. Serializar submissões no host ou instanciar executores por operação: os catálogos internos do executor são mutáveis e compartilhados, sem segurança para submissões concorrentes no mesmo objeto.

## Ferramentas/permissões
- Python, SQLite (dois bancos separados: catálogo e fila), subprocessos locais, `jsonschema`.
- Host confiável responsável por identidade, serialização de submissões e mapa de módulos.

## Limites e riscos
- Origem é um pacote de código já-skill, ETAPA 21 de um pipeline de 40 etapas; protótipo local, não implantado em produção, não conectado ao Zeus Proxy nem a aplicações comerciais.
- Não há autenticação HTTP, sandbox para código hostil, assinatura digital, execução distribuída em PostgreSQL nem medição de custos externos.
- Sem garantia transacional entre os bancos SQLite separados do catálogo e da fila: a validação pré-subprocesso tem janela de corrida se um administrador desativar a skill simultaneamente (correção definitiva — snapshot/lease transacional — é a etapa 22).
- O dicionário de módulos é confiável e fechado; a mutação dos catálogos internos do executor não é thread-safe para submissões concorrentes no mesmo objeto.

## Critérios de aceite
- Submeter skill não instalada/inativa deve ser rejeitado.
- Desativar entre admissão e execução deve impedir o subprocesso.

## Evidências e testes
- Comando de teste do pacote: `python -m unittest discover -p 'test_*.py' -q` na pasta do pacote.
- O README do pacote registra 100 testes locais aprovados, incluindo 12 novos desta etapa (`test_catalog_pipeline.py`) — registro do pacote, não reexecução nesta auditoria.
- Status permanece DOCUMENTED: nenhuma evidência de teste executado acompanha esta skill.
