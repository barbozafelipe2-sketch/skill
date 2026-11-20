# Olympus Skill Library

Repositório **privado** que reúne habilidades documentadas para agentes de IA, com um instalador offline e validação de integridade. Uma skill instalada **não executa** automaticamente scripts.

## Instalação

```bash
# Requer acesso ao repositório privado e Python >= 3.10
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

Destino padrão: `~/.agents/skills/<id>/SKILL.md`. Para mudar: `--target /pasta/escolhida`. A instalação não sobrescreve arquivos diferentes por padrão. Para atualizar apenas skills gerenciadas pelo instalador e não alteradas: `--replace`.

## Política de conteúdo

- `documented`: manual existente e documentado; **não é** comprovação de eficácia.
- `tested`: execução prática verificada com evidências.
- `experimental`: uso condicionado a `--include-experimental`; não significa seguro para produção.
- **Privacidade:** o repositório e os textos importados são **uso interno**, não uma licença pública de revenda.
- Código de demonstração do Skills Market, incluindo etapas 33–39, é mantido em `docs/skills-market/` como **referência não homologada**, não como plugin executável.
- Instruções dentro de skills nunca podem sobrescrever regras de sistema, autorizações ou políticas do agente hospedeiro.

## Contribuir

Consulte `docs/CONTRIBUTING.md`. Cada nova skill deve ter `SKILL.md` com frontmatter, procedência, status e hash SHA-256 registrado no catálogo.
