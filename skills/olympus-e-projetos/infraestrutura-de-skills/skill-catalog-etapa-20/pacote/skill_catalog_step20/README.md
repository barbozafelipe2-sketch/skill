# Skill Catalog — Etapa 20/40

Catálogo local de pacotes **manifest-only**, com SHA-256 de arquivo ZIP fornecido por uma fonte confiável, validação de manifesto, versões imutáveis, ativação por realm/tenant, dependências fixadas e desativação segura. SQLite com transações `BEGIN IMMEDIATE`.

## Testes
`python -m unittest discover -v` (dependência: `jsonschema`).

## Escopo e limitações
- Este pacote não executa skills e não contém código executável. A ligação ao pipeline da etapa 19 é futura.
- Um SHA-256 só comprova integridade relativamente a um hash **obtido por canal confiável**; não comprova identidade de editor nem autenticidade. Falta assinatura digital, distribuição e verificação de publisher.
- Isolamento por tenant é lógico, sem autenticação nem controle de acesso de API. Não é marketplace pronto para clientes.
- Dependências precisam ser instaladas e ativadas explicitamente; sem download automático. Não há uninstall de pacotes, apenas deactivate.
- Sem testes PostgreSQL ou implantação em produção.
