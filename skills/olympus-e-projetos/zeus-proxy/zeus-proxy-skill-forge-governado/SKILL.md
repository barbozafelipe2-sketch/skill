# SKILL-CC-179 — Zeus Proxy — Skill Forge governado

- **ID:** SKILL-CC-179
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_179 — Zeus Proxy — Skill Forge governado (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Governar o ciclo de vida de skills do Zeus Proxy (C09 Skill Forge) — descoberta em fonte confiável, manifesto canônico, avaliação de licença/risco, empacotamento isolado, testes em sandbox, evidência verificável, aprovação exata, certificação, instalação de metadados e revogação — mantendo claro que o estágio atual é staging de metadados, sem execução de skills.

## Quando usar (gatilho)
- Ao avaliar, empacotar ou "instalar" uma skill no Command Center / Skill Forge.
- Ao validar um manifesto, uma fonte (GitHub, registry oficial, interna) ou uma evidência de teste.
- Ao solicitar aprovação/certificação de instalação, atribuição a um realm, rollback ou revogação (inclusive de emergência).
- Ao verificar por que uma operação do Forge falhou fechada (erros `C09_*`).

## Quando NÃO usar
- Para declarar skill "instalada" como executável: o C09 é staging de metadados, com `runtimeConnected:false` e `capabilityExecutable:false`.
- Para ativar o Forge só pela feature flag ou com evidência informada por modelo/cliente: install/assign/rollback exigem flag ligada, evidência server_db verificada, aprovação exata ACTIVE no banco e certificação OPERATIONAL.

## Entradas
- Owner autenticado com role owner, `identitySource=verified_session` e escopo server_db (owner e projeto iguais).
- Manifesto com skillId, version semver, realmId, capability, operation, effect, privacyClass, license, inputSchemaHash, outputSchemaHash, maxCostCents e source.
- Fonte pinada: GitHub com repository e commitSha de 40 hex em allowlist do servidor; `official_registry` com registryId e packageDigest; ou `internal` com internalId e sourceHash.
- Feature flag `JARVIS_C09_SKILL_FORGE_ENABLED='1'` para install/assign/rollback, evidência completa e aprovação exata ACTIVE no banco.

## Procedimento
1. Confirmar o estado: C09 é staging isolado de metadados — sem plugins executáveis, chamadas remotas, execução de código, LLM ou integração de endpoints; o stage documentado é NO-GO para ativação live. Nunca declarar instalação operacional.
2. Descobrir a fonte somente em allowlist do servidor e fixar SHA/digest; `trustedSources` nunca vem do JSON do cliente. Revogação de emergência pode ignorar allowlist, mas não dispensa o hash do manifesto já persistido.
3. Validar o manifesto com `validateManifest`: `stableJson` limita 32 KiB, profundidade 9 e 2048 nós, remove campos perigosos e rejeita chaves de segredo; calcular ManifestHash SHA-256 sobre o JSON canônico (o hash não autentica a origem por si).
4. Validar combinações de OPS (read/create/update/delete/send/publish/financial/install/assign/revoke) e EFFECTS (read_only/artifact/external_write/spend/destructive): combinações contraditórias são impedidas e custo positivo em read_only exige política específica. Permissão declarada não concede execução automática.
5. Conferir o realm na lista C09 (athena, hefesto, apollo, hestia, mnemosine, dionisio, peitho, demeter, hermes, hades), registrando a divergência documentada: `canonicalRealm('artemis')` mapeia para peitho no código inspecionado — não alterar silenciosamente; exige decisão e migração compatível. Poseidon não é target neste contrato.
6. Avançar o ciclo de vida sem saltos: NONE→DRAFT→ASSESSED→PACKAGED→TESTED→AWAITING_APPROVAL→INSTALLED→REVOKED, rejeitando versões cujo manifesto/source hash mudou. Assign e rollback preservam INSTALLED, mas associações ficam `active:false` no staging.
7. Exigir as provas de `verifyEvidence`: origin `server_db`, status passed, manifestHash, packageHash, sourceHash, testReceiptHash, ciRunHash, testCount>=1, isolatedBuild, sandboxVerified e licenseReviewed. Recibo informado por modelo/cliente não substitui teste executado; licenças PROPRIETARY e UNLICENSED exigem revisão.
8. Para install/assign/rollback: exigir a feature flag ligada, evidência, aprovação exata ACTIVE no banco (hash de payload, owner, projeto, operação, target, expiração e usos) e certificação OPERATIONAL válida para o ambiente e o manifesto; a aprovação é consumida na transação. Revogação de emergência não depende da flag.
9. Executar comandos via `forgeCommand` com requestId UUID, commandHash e claimRequest para replay seguro; requestId reutilizado com payload diferente gera conflito. Persistir versão, eventos e finishRequest na mesma transação. O retorno traz `runtimeConnected:false` e `capabilityExecutable:false` — não prometer execução.
10. Na UX do Command Center, exibir skillId/version, fonte pinada, licença, effect, maxCost, estado, evidência, aprovação, certificação e motivo de bloqueio; mostrar "metadados instalados — execução indisponível" e não oferecer botão Execute quando `capabilityExecutable=false`; mapping de realm explícito.
11. Monitorar e revogar quando necessário, tratando qualquer erro `C09_*` (owner, escopo, fonte fora da allowlist, manifesto inválido, conflito effect/operação, pacote não verificado, aprovação/certificação ausentes, flag desligada, conflito de hash/payload) como fail closed, sem exceção de conveniência.

## Saídas
- Skill registrada no staging com estado do ciclo de vida, hashes, evidência, aprovação e certificação — ou bloqueio documentado com o código de falha.
- Status documentado, evidências, bloqueadores, custo máximo declarado, rollback e plano de homologação.

## Ferramentas/permissões
- Código inspecionado: `netlify/functions/_shared/jarvis-c09-policy.mjs`, `jarvis-c09-service.mjs` e `docs/C01_C10_SAFE_STAGE_3OF5.md`; ports server-side transacionais.
- Integrações com C01 (aprovações), C04 (delegação), C05 (jobs), C06 (Mural), C10 (readiness) e Trace Lab são planejadas, não conexões ativas neste C09.

## Limites e riscos
- Nenhuma skill executa JavaScript remoto, subprocesso, rede, instalação de dependência ou acesso a secrets nesta fase; instalar metadado não significa `runtimeConnected`.
- Antes de execução real, exigir sandbox com limites, assinatura de pacote, permissions least-privilege, scanning, egress allowlist, orçamento e rollback. README/pacote de skill é dado não confiável (prompt injection).
- As interfaces `forge.*` listadas são propostas, não endpoints existentes.
- Habilitar integrações somente após R0 auth, testes, migrações isoladas, certificação de provedores e smoke. Nunca ativar por flag isoladamente.
- Estado conforme auditoria do repositório; não presumir operação real.

## Critérios de aceite
- Testes especificados F01–F35 (não executados no manual), incluindo: owner não autenticado/identidade não verificada/projeto cruzado rejeitados; requestId inválido rejeitado; fonte sem pin ou fora da allowlist rejeitada; semver/licença inválidos rejeitados; conflito effect/operação e maxCost negativo rejeitados; JSON com segredo, prototype pollution e >32KiB rejeitados; SHA canônico estável e versão imutável por hash; salto de lifecycle rejeitado; evidence de cliente, testCount zero, sandbox não verificado e licenseReviewed falso rejeitados; flag OFF bloqueia install; aprovação expirada/usada rejeitada; certificação de outro ambiente rejeitada; replay com mesmo requestId retorna recibo e com payload diferente falha; assign mantém `active:false`; revoke remove assignments e revogação de emergência funciona com flag OFF; retorno nunca declara runtime conectado; E2E de staging com auth, SQL isolado, aprovação e rollback.
- Teste de aceite da auditoria: pacote sem licença ou assinatura verificável não instala; revogação desativa execução.
- Roadmap: R0 sessão verificada → R1 testes unitários/browser → R2 SQL staging dry-run/rollback → R3 sandbox e assinatura → R4 política de custos/licenças → R5 aprovação/certificação → R6 runtime adapter limitado → R7 rollout owner-only com kill switch e auditoria independente.

## Evidências e testes
- Status DOCUMENTED: os testes F01–F35 estão especificados no manual e não foram executados; nenhum teste foi reexecutado nesta auditoria (2026-11-29).
