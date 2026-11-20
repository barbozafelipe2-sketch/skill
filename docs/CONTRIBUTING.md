# Como cadastrar e validar uma skill

1. Criar `skills/<categoria>/<subcategoria>/<id>/SKILL.md` e os assets necessários.
2. Incluir uma entrada única em `catalogo.json` (`name`, `title`, `category`, `subcategory`, `source`, `path`).
3. Não editar `skill_library/catalog.json` ou duplicar arquivos em `skill_library/skills`: são um legado pré-consolidação. O manifesto da distribuição é gerado pelo build.
4. Executar `python -m skill_library.cli verify`, `python -m unittest discover -s tests -v` e `python -m pip wheel . --no-deps -w dist`.
5. O CI também testa o wheel instalado fora do checkout, incluindo todas as skills e arquivos auxiliares.
6. Status `DOCUMENTED` não vira `TESTED` sem evidência operacional. Skills sob quarentena continuam bloqueadas por padrão.
7. Validar licenças, direitos de redistribuição, dados pessoais e segredos antes de qualquer release.
