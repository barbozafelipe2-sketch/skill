# Etapa 33/40 — Confiança persistente e revogação transacional

Extensão do protótipo local da etapa 32. `signed_unified.py` mantém `publisher_trust` no mesmo SQLite do catálogo, orçamento e fila. Chaves públicas são vinculadas por SHA-256; revogação é persistente e não pode ser revertida pela simples reinicialização. Instalação, ativação, enfileiramento e claim verificam confiança dentro de `BEGIN IMMEDIATE`.

## Testar
`python -m unittest discover -p 'test_*.py' -q`

## Limites
- A revogação impede novos claims, mas não interrompe uma execução que já foi reivindicada. Para isso, é necessário vincular revogação ao heartbeat/cancelamento do subprocesso.
- A lista de chaves públicas ainda é provisionada pelo host; o banco armazena fingerprint e revogação, não um serviço de PKI.
- SQLite local, não homologado para PostgreSQL/múltiplos servidores.
- Apenas skills de manifesto assinado e módulos Python locais confiáveis; nenhuma execução segura de código arbitrário.
- A suite inclui testes herdados repetidos por herança na classe de teste adicional; 208 é o número de casos executados, não de casos únicos.
