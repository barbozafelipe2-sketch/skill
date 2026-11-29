# Skill Registry — etapa 08/40

Registro **local** e imutável de manifestos Skill Contract v0.1. Não instala, executa, publica ou autoriza skills.

## Uso

```bash
python -m pip install jsonschema
python registry.py --registry ./registry_data add skill_contract_v01/manifest.example.json
python registry.py --registry ./registry_data lock olympus.unit-economics --output skills.lock.json
python registry.py --registry ./registry_data verify skills.lock.json
python -m unittest -v test_validator.py test_registry.py
```

## Regras

- Cada versão fica em `<registry>/<skill_id>/<version>.json`, sem sobrescrita; mesma versão e mesmos bytes canônicos são idempotentes.
- Manifesto é validado pelo JSON Schema e políticas do validador da etapa 07.
- Dependências v0.1 são **IDs**, não intervalos de versão. O resolver escolhe a versão estável mais alta disponível, ou uma versão exata explicitamente fixada em `--pin skill.id@1.2.3`.
- Ordem do lockfile: dependências primeiro. SHA-256 do JSON canônico protege contra alterações acidentais; **não é assinatura criptográfica de origem**.
- Ciclos, dependências ausentes, versões fixadas inexistentes e alterações de uma versão registrada são rejeitados.
- Publicação simultânea em múltiplos hosts, controle de acesso, proveniência de pacotes, ranges SemVer, downgrade policy e transações entre registros ainda **não** estão implementados.
- Não misturar credenciais nem dados do Olympus pessoal com o catálogo comercial.
