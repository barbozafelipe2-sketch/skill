# Como cadastrar uma skill

1. Criar `skill_library/skills/<id>/SKILL.md` com frontmatter `name` e `description`.
2. Registrar uma entrada única em `skill_library/catalog.json`: `id`, `title`, `description`, `source_url`, `status`, `visibility`, `sha256`, `kind`.
3. O `sha256` é dos bytes exatos de SKILL.md (incluindo a primeira linha de frontmatter).
4. Executar `python -m unittest discover -s tests -v`, `python -m skill_library.cli verify` e `python -m pip wheel . --no-deps`.
5. Não elevar DOCUMENTED a TESTED sem evidência de uso real e auditoria.
6. Nunca inserir conteúdo de terceiro sem conferir direitos de distribuição. O GitHub permanecerá privado.
