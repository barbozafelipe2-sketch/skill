# Etapa 31/40 — SignedCatalog v0.1

Integra pacotes de dados assinados Ed25519 (etapa 30) com catálogo SQLite (etapa 20).

## Instalação e execução dos testes

Python 3.11+, `pip install 'cryptography>=42,<47' jsonschema`

`python -m unittest discover -q`

## API

`SignedCatalog(path, trusted_keys)` recebe um mapa de IDs de publicadores para chaves públicas Ed25519 provisionadas por host confiável.

`install_signed(zip_bytes)` verifica assinatura, hashes, `manifest.json`, correspondência de identidade e contrato, persistindo o pacote e a procedência na mesma transação.

`activate(realm, tenant, skill_id, version)` rejeita pacotes sem procedência assinada e chaves removidas do mapa de confiança. `active_manifest(...)` falha fechado se a chave tiver sido revogada no processo.

## Limites

- Apenas pacotes de dados com exatamente `manifest.json`, sem código executável; não é sandbox.
- Revogação é por remoção da chave no mapa fornecido pelo host; não existe PKI, lista distribuída de revogação ou propagação entre instâncias.
- Verificação da chave e ativação são passos separados, não uma fronteira transacional única; ainda existe TOCTOU sob alteração concorrente de confiança.
- O armazenamento SQLite não está protegido de alterações por outros processos com acesso administrativo.
- A classe base `Catalog` ainda existe para compatibilidade; o serviço deve expor somente `SignedCatalog`, jamais o catálogo legado.
- Não há migração de dados de produção, integração ao pipeline unificado, deploy nem suporte a código de terceiros.
