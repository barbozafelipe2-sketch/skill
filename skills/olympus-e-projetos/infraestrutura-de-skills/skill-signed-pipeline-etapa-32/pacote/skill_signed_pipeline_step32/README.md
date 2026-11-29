# Etapa 32/40 — Signed Unified Pipeline v0.1

Instalação de manifestos de skills assinados Ed25519 em um armazenamento unificado SQLite. A proveniência é persistida em `unified_signed_provenance` e é exigida nas operações de ativação, enfileiramento e reivindicação pelo worker. Chaves públicas são provisionadas pelo host confiável; nunca pelo cliente.

## Testes

`pip install jsonschema 'cryptography>=42,<47'`

`python -m unittest discover -q`

Resultado local em 18/11/2026: 180/180 testes aprovados, incluindo 11 novos.

## Segurança e limitações

- Somente manifestos assinados (`manifest.json`); nenhum código arbitrário é extraído ou executado.
- A lista de módulos Python executáveis continua local e confiável.
- Revogação é verificada a partir do mapa de chaves em memória do host. Não existe propagação distribuída nem registro de revogação transacional.
- A verificação da chave e o claim não são atômicos em uma única transação: existe uma janela TOCTOU sob revogação simultânea.
- Uma revogação após o início do subprocesso não o interrompe. Não há garantia de impedir todos os efeitos externos.
- O banco é SQLite local; não há homologação PostgreSQL, autenticação real, gestão de chaves, nem deploy.
- A API legada `UnifiedStore` continua presente para compatibilidade dos testes. Em um serviço real, não exponha sua instalação sem assinatura.
- Não existe migração automática do catálogo assinado da etapa 31 para este armazenamento; a importação exige pacote original assinado.
