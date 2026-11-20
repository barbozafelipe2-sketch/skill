# Olympus Skill Library

Repositório **privado** de **184 skills documentadas**, instalável offline, com SHA-256 de cada SKILL.md.

## Instalação

```bash
git clone git@github.com:barbozafelipe2-sketch/skill.git
cd skill
python -m pip install .
olyskill verify
olyskill list
olyskill search design
olyskill install all --dry-run
olyskill install all
# ou uma skill: olyskill install hermes-ui-001
```

Destino: `~/.agents/skills/<id>/SKILL.md`. Utilize `--target` para outra pasta. O instalador não executa scripts de terceiros nem sobrescreve skills modificadas. Para atualizar skills gerenciadas, use `--replace`.

## Conteúdo

- **182 manuais** numerados do Conhecimento Compartilhado (Olympus, Hermes e Athena)
- **2 skills Hermes** completas (UI e Jarvis)
- Cada entrada preserva a fonte e usa status **DOCUMENTED**, não TESTED.
- Material **somente interno**, sem licença comercial auditada. Não publicar sem revisão de privacidade e copyright.
- O Skills Market de etapas 33–39 segue como projeto técnico **não homologado**, separado do instalador; consulte [docs/SKILLS_MARKET.md](docs/SKILLS_MARKET.md).

## Segurança e contribuição

[SECURITY.md](SECURITY.md) · [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md) · [docs/SOURCES.md](docs/SOURCES.md)
