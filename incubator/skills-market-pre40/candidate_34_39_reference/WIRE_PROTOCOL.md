# Contrato do protocolo remoto v1 — somente leitura

## Operação

`GET https://<host pinado>/v1/delivery-status?key=<idempotency_key-url-encoded>`

- Resposta esperada: `HTTP 200`, `Content-Type: application/json`, sem redirects. O `GET` **nunca** inicia envio, reenvio ou alteração remota.
- O cliente gera nonce aleatório de 16 bytes (hex lowercase, 32 chars) e `issued_at` em segundos desde epoch.
- Os cabeçalhos `X-Skill-Request-Nonce`, `X-Skill-Request-Timestamp`, `X-Skill-Request-Key-Id`, `X-Skill-Request-Signature`, `X-Skill-Provider`, `X-Skill-Audience` são obrigatórios; assinatura e chave são entregues somente por canal seguro.
- Assinatura da requisição: `hex(HMAC_SHA256(request_secret, b"skillmarket-lookup-request-v1\x00" + canonical_json(request)))`.
- `request` contém **exatamente** `schema`, `provider`, `audience`, `idempotency_key`, `nonce`, `issued_at`, `method="GET"` e `path="/v1/delivery-status"`. O servidor deve reconstruir essa estrutura da requisição recebida e validar HMAC antes de fornecer dados.
- `canonical_json`: serialização JSON com chaves ordenadas, `separators=(',', ':')`, `ensure_ascii=True`, `allow_nan=False`, UTF-8/ASCII.

## Resposta

JSON com **exatamente** os campos abaixo:

```json
{
  "schema": "skillmarket.lookup.v1",
  "provider": "trusted-recipient",
  "audience": "skills-market",
  "nonce": "<o mesmo nonce da requisição>",
  "idempotency_key": "skill-delivery:v1:<digest>",
  "issued_at": 1700000000,
  "status": "DELIVERED",
  "payload_sha256": "<hash SHA256 lowercase do payload>",
  "receipt": "<recibo durável e sem caracteres de controle>",
  "provider_reference": "<referência opcional, ou null>"
}
```

Para `NOT_FOUND` e `UNKNOWN`, `payload_sha256` e `receipt` precisam ser `null` (mas os campos devem existir). O servidor **não** deve interpretar `NOT_FOUND` como permissão de retransmissão; o cliente mantém quarentena.

Cabeçalhos:
- `X-Skill-Response-Key-Id: <key id pinado>`
- `X-Skill-Response-Signature: <hex lowercase de HMAC_SHA256(response_secret, b"skillmarket-lookup-response-v1\x00" + canonical_json(response_json))>`

O cliente verifica signature com `hmac.compare_digest`, identity provider, audience, idempotency key, nonce, timestamp limitado, tipo e valor de todos os campos. Respostas não são aceitas apenas pelo HTTP 200.

## Rotação e segregação

- Use segredos aleatórios independentes com no mínimo 32 bytes para assinaturas de requisição e resposta, separados por destinatário, ambiente e público.
- A atualização da allowlist de `response_keys` requer processo auditado e autorização administrativa. Uma chave desconhecida **nunca** é aceita automaticamente.
- A presença de `X-Skill-Response-Key-Id` sem assinatura válida não é evidência de confiança.
- Nunca imprima cabeçalhos de assinatura ou segredo em logs, traces ou mensagens de erro.
- Proteja a `idempotency_key` dos access logs, embora ela não contenha o payload e não deva ser considerada segredo de autenticação.

## Limites de segurança

- O cliente limita resposta, exige HTTPS e não segue redirects. O servidor deve ter autenticação, validação de requisições, rate limit e proteção de nonce/relógio.
- Este contrato não é um protocolo de certificação de artefatos nem substitui assinaturas do publicador da skill.
- Requisição e resposta assinadas exigem projeto de custódia e rotação das chaves, distribuição segura e ensaios de compatibilidade ponta a ponta.
