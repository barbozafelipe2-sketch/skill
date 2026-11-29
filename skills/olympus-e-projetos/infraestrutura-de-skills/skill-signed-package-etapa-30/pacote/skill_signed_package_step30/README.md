# Etapa 30/40 — Signed Skill Package v0.1

## Objetivo
Pacote ZIP de dados com `package.json` canônico, SHA-256 de cada arquivo e `signature.json` Ed25519. A assinatura cobre todos os nomes, hashes, tamanhos, skill_id e version. Verificação requer mapa de chaves públicas previamente confiáveis fornecido pelo host. Não há geração/armazenamento de chave privada no pacote.

## Requisitos
Python 3.11+ e `cryptography>=42,<47` (testado localmente com 46.0.4).

## Exemplo
```python
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from signed_package import create, verify
key = Ed25519PrivateKey.generate() # somente demonstração; produção exige KMS/HSM e rotação
blob = create({'manifest.json': b'{}'}, 'demo', '1.0.0', 'publisher-a', key)
meta, files = verify(blob, {'publisher-a': key.public_key()}, 'demo', '1.0.0')
```

## Testes
`python -m unittest discover -q` — 14/14 testes da etapa aprovados.

## Limites e próximos passos
- Não extrai, instala ou executa código; não modifica o catálogo das etapas anteriores.
- A confiança depende de provisionamento seguro de chaves públicas, revogação, rotação e proteção das privadas. Ainda não há PKI nem assinatura de publisher cadastrada em produção.
- Arquivos são validados em memória com limites de tamanho/quantidade; uso de memória e decompression bomb exigem hardening adicional antes de aceitar ZIPs hostis em escala.
- Não é uma sandbox. Não protege contra um publisher malicioso legitimamente autorizado.
- Não há integração com o `CatalogPipeline` ou com as 182 skills ainda.
