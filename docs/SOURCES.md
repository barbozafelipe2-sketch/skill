# Fontes incorporadas

- Fonte única das skills: `catalogo.json` e diretórios `skills/<categoria>/<subcategoria>/<id>/`.
- O build gera o manifesto SHA-256 `skill_library/catalog.json` **dentro do wheel**, a partir do catálogo canônico; o arquivo legado de 184 entradas em checkout não é utilizado.
- A pasta de distribuição inclui `SKILL.md` e arquivos auxiliares da skill.
- Repositório interno e privado: licenças e conteúdo pessoal exigem revisão antes de publicação.
- `DOCUMENTED` é documentação, não certificação operacional.
- `agent-payment-x402` é experimental/quarentenado e não entra na instalação padrão; `cloud-sync` não está catalogada.
