# SKILL-CC-PKG-20 — Skill Catalog manifest-only (Etapa 20)

- **ID:** SKILL-CC-PKG-20
- **Fonte:** Conhecimento Compartilhado (Drive) — `SKILL_CATALOG_ETAPA_20.zip` (pacote .zip já-skill) Conteúdo do pacote também versionado neste repo, na subpasta `pacote/` desta skill (descompactado do .zip e trazido do Drive em 2026-11-29; o Drive segue como origem).
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a manter um catálogo local de pacotes de skills apenas por manifesto: `catalog.py` instala pacotes conferindo o SHA-256 do ZIP contra um hash de fonte confiável, valida o manifesto pelo contrato v0.1, guarda versões imutáveis, ativa/desativa por realm/tenant e resolve dependências fixadas — sem executar código algum.

## Quando usar (gatilho)
- Para instalar, ativar, desativar ou consultar versões de skills num catálogo local governado.
- Quando é preciso garantir que a versão ativa para um realm/tenant é exatamente a instalada e validada, com dependências pinadas.

## Quando NÃO usar
- Para executar código de skills — este catálogo é manifest-only e não executa código algum.
- Como prova de autenticidade ou identidade do editor de um pacote — o SHA-256 só comprova integridade contra um hash obtido por canal confiável.
- Como marketplace ou catálogo para clientes — o isolamento por tenant é apenas lógico, sem autenticação nem controle de acesso de API.
- Para remover pacotes instalados — não há uninstall; a retirada de uso é feita por desativação.

## Entradas
- Arquivo do pacote (blob) e seu `expected_sha256` obtido por canal confiável.
- Manifesto válido pelo contrato v0.1 (`skill-manifest.schema.json`, com `validate_manifest.py` incluído).
- Python com `jsonschema`; banco SQLite do catálogo criado por `Catalog(path)`.

## Saídas
- Catálogo SQLite com versões imutáveis instaladas e, por realm/tenant, a versão ativa de cada skill e seu manifesto validado.
- Nenhuma execução: este pacote não contém código executável de skills.

## Procedimento
1. Extrair o pacote e ler o `README.md` de `skill_catalog_step20/`.
2. Instanciar `Catalog(path)` — o catálogo usa SQLite com transações `BEGIN IMMEDIATE`.
3. Instalar com `install(blob, expected_sha256)`: o catálogo confere o hash, desempacota (`unpack`) e valida o manifesto antes de registrar a versão como imutável.
4. Ativar a versão desejada por realm/tenant com `activate(realm, tenant, skill_id, version)`; dependências precisam ser instaladas e ativadas explicitamente — não há download automático.
5. Consultar o manifesto vigente com `active_manifest(realm, tenant, skill_id)` e os registros com `records(db)`.
6. Para retirar uma skill de uso, usar `deactivate(realm, tenant, skill_id)` — desativação segura é a única remoção; não há uninstall de pacotes.

## Ferramentas/permissões
- Python, SQLite, `jsonschema`.
- Fonte confiável externa ao pacote para obter o SHA-256 esperado de cada ZIP.

## Limites e riscos
- Origem é um pacote de código já-skill, ETAPA 20 de um pipeline de 40 etapas; a ligação ao pipeline da etapa 19 é futura (só acontece na etapa 21).
- SHA-256 comprova integridade apenas em relação a um hash obtido por canal confiável; não comprova identidade do editor nem autenticidade. Faltam assinatura digital, distribuição e verificação de publisher.
- Isolamento por tenant é apenas lógico, sem autenticação nem controle de acesso de API — não é marketplace pronto para clientes.
- Sem testes em PostgreSQL e sem implantação em produção; pacote enxuto (catalog, registry, validate_manifest, contrato v0.1 e `test_catalog.py`), conforme evidenciado pela leitura.

## Critérios de aceite
- Instalar com hash divergente deve ser rejeitado.
- Ativar versão não instalada ou com dependência ausente deve falhar.
- `active_manifest` deve devolver exatamente a versão ativada.

## Evidências e testes
- Comando de teste do pacote: `python -m unittest discover -v` na pasta do pacote (dependência: `jsonschema`), com `test_catalog.py` aprovado.
- Status permanece DOCUMENTED: nenhuma evidência de teste executado acompanha esta skill.
