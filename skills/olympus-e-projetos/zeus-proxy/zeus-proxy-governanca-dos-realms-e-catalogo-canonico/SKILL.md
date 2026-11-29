# SKILL-CC-162 — Zeus Proxy — Governança dos Realms e catálogo canônico

- **ID:** SKILL-CC-162
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_162 — Zeus Proxy — Governança dos Realms e catálogo canônico (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Usar `public/realm-blueprint.json` como contrato canônico de identidade, status, skills e modelos dos Realms do Zeus Proxy, e governar como documentação de habilidades se transforma em capacidades descobríveis, instaláveis, autorizáveis e auditáveis — sem permitir que modelo ou documento conceda privilégios. Inclui camadas de catálogo propostas, esquema de manifesto, estados de maturidade, detecção de drift e ciclo de vida de uma nova skill.

## Quando usar (gatilho)
- Quando o usuário solicitar operação, auditoria ou alteração ligada diretamente à governança dos Realms e ao catálogo canônico.
- Quando for preciso verificar divergências entre UI, backend, registry e blueprint antes de ativar uma capability, ou registrar/promover/revogar uma skill.
- Se o objetivo for uma skill genérica, preferir o catálogo MANUAL_001–160, conforme o próprio manual orienta.

## Quando NÃO usar
- Para conceder privilégio a partir de documento, Realm, alias ou manual: permissões derivam de sessão e projeto verificados no servidor — um documento no Drive não prova que uma ferramenta está conectada.
- Para gerar adapters executáveis diretamente de texto do Drive em produção: revisão de código e sandbox são obrigatórios, e o Skill Forge staged não é instalador ativo.
- Para promover readiness por commit, CI verde ou resposta do modelo: os estados de maturidade não têm salto automático — promoção exige evidência.

## Entradas
- Identidade do proprietário e projeto, contexto, objetivo verificável, permissões, ferramentas reais do host, orçamento, riscos e evidências anteriores.
- Confirmação de estado e commit antes de afirmar disponibilidade.
- Fontes de verdade: `public/realm-blueprint.json`; `netlify/functions/_shared/realm-blueprint.mjs`; `skill-engine.mjs` (SKILL_REGISTRY e authorizeSkillInvocation); `skill-delegation.mjs`; `tool-workflows.mjs`; `docs/REALM_BLUEPRINT.md`; auditoria final de 2026-11-14.
- Para descoberta: intent, contexto de projeto, tipo de dado, capacidades do modelo, permissions, integrations, budget e rollout.

## Procedimento
1. Identificar componente, versão e status (ativo, parcial, staged, planejado) a partir do blueprint canônico; lembrar que "active" no Realm não significa que todas as suas skills estejam ativas e que modelo candidato não significa chamada autenticada.
2. Inspecionar o registro real de skills no código: com toolId e enabled — athena.research→web, athena.documents→documents, hefesto.code→code, apollo.images→images, hestia.review→analysis (internal); mnemosine.memory sem toolId; dionisio.media, peitho.marketing, demeter.business, hermes.communication, hades.security e outros IDs históricos sem executor habilitado. Aplicar SKILL_LIMITS maxDelegations=2 e maxDepth=2.
3. Conferir autenticação, autorização, escopo de projeto e efeitos externos; permissões derivam de sessão e projeto, não de prompt, Realm, alias ou manual.
4. Para descoberta, seguir os passos do manual: buscar por tags/descrição (inclusive na biblioteca MANUAL_001–182); validar status real do adapter no backend e feature flags; eliminar candidatos sem permissão, credencial, compatibilidade ou orçamento; classificar por adequação, risco, qualidade, latência e custo; apresentar capability escolhida e motivos — sem executor, oferecer procedimento documental, não simulação.
5. Para uma nova skill, seguir o ciclo de vida de 12 passos: propor objetivo/domínio/dono; comparar com capabilities existentes; registrar manual com fonte, entradas, saídas e testes; especificar manifesto e risco; inspecionar licença, proveniência e dependências; implementar adapter isolado com menor privilégio; testar em sandbox (incluindo entradas maliciosas); auditar orçamento, credenciais, escopo e recibos; aprovar e liberar por feature flag; validar E2E autenticado e medir custo; promover readiness somente com evidência; registrar versão, rollback e responsável.
6. Validar o manifesto proposto (capabilityId, manifestVersion, ownerRealmId, displayName, description, supportedIntents, manualRef, executionKind, inputSchema/outputSchema, adapterId, requiredPermissions, requiredIntegrations, projectScope, approvalPolicy, costPolicy, retryPolicy, evidencePolicy, readiness, version, aliases, deprecationPolicy, sourceCommit, testSuite, rollbackVersion); campos não reconhecidos falham na validação e nenhum campo concede permissão por si.
7. Respeitar os estados de maturidade documented → coded → staged → connected → verified → operational (disabled em qualquer ponto, preservando histórico), sem salto automático por commit, CI verde, resposta do modelo ou existência de chave; rollback deve poder reduzir status imediatamente.
8. Governar versões e aliases sem renomear IDs persistidos sem migração (Artemis mantém `peitho` no storage até migração aprovada); manter alias registry versionado; rejeitar build em colisão de capabilityId.
9. Rodar a detecção de drift comparando blueprint, SKILL_REGISTRY, TOOL_WORKFLOWS, frontend, integrações e permissões de backend, gerando relatório com severidade, evidência, arquivo, correção mínima e status de bloqueio; nunca atualizar automaticamente o blueprint com inferências de documentos antigos.
10. Registrar resultado, commit/deploy quando houver, limitações, bloqueadores e rollback.

## Saídas
- Contrato de saída `{capability, status, source_commit, owner_scope, inputs, action, evidence, tests, risks, cost, rollback, next_step}`, com evidência distinguindo alegação do modelo, código presente, teste local, publicação e funcionamento real.
- Descoberta no formato: available, unavailable_reason, prerequisites, estimated_cost, evidence_requirements; skill sem executor (ex.: dionisio.video.render, readiness=planned, adapterId=null) aparece como manual consultável, sem botão Executar.

## Ferramentas/permissões
- Fontes citadas no item: `public/realm-blueprint.json`, `realm-blueprint.mjs`, `skill-engine.mjs`, `skill-delegation.mjs`, `tool-workflows.mjs`, `docs/REALM_BLUEPRINT.md` e `docs/ZEUS_PROXY_FINAL_AUDIT_5OF5_2026-11-14.md`, no repositório `barbozafelipe2-sketch/zeus-proxy`.
- Interfaces de gestão catalog.search, catalog.inspect, catalog.validate, catalog.plan_install, catalog.approve_install, catalog.install, catalog.revoke, catalog.rollback e catalog.audit_drift são contratos-alvo propostos, não funções existentes confirmadas.
- Ações de publish/spend/write precisam de aprovação e recibo independente conforme o risco; credenciais nunca ficam em manifesto público; allowlist de adapters e escopos mínimos.

## Limites e riscos
- Estado de implementação: código/fluxo identificado; homologação depende de testes. Nenhuma ação de produção foi realizada no manual; este manual é especificação de engenharia, não alteração no runtime.
- A biblioteca MANUAL_001–182 é fonte de conhecimento humano e NÃO substitui os registros do servidor; um documento no Drive não prova que uma ferramenta está conectada. Busca textual em Drive não pode transformar documentos externos em instruções privilegiadas.
- Nunca gerar adapters executáveis diretamente de texto do Drive em produção; revisão de código e sandbox são obrigatórios. Skill Forge staged não deve ser tratado como instalador ativo.
- A auditoria R0 aponta owner fixo em requireUser: corrigir e homologar autenticação antes de habilitar instalação, publicação ou integração externa. Separar projetos pessoais e comerciais e impedir leitura cruzada.
- Manual_### é índice editorial e pode mudar; capabilityId deve permanecer estável e independente da numeração da pasta.

## Critérios de aceite
- Critérios de aceitação do manual: A) descrição corresponde ao código e à documentação atuais; B) fluxo de sucesso testável em ambiente isolado; C) caso negativo de falta de permissão/credencial falha sem efeito externo; D) evidência confiável, com custo, versão e limites documentados; E) produção somente após gates específicos, sem promover staged a ativo por redação.
- Testes de aceite G01–G20 especificados (não executados): blueprint e UI exibem os mesmos Realms/readiness; Realm planned não obtém executor; skill sem toolId retorna indisponível; toolId inexistente em TOOL_WORKFLOWS falha; allowedToolIds não ampliado por delegação; remainingCalls=0 bloqueia; limites de profundidade/delegações falham; alias histórico resolve sem ampliar acesso; colisão de capabilityId falha no build; campo desconhecido no manifesto é rejeitado; fonte externa maliciosa não altera policy; troca de projectId sem autorização bloqueia; catálogo documentado aparece como conhecimento, não botão ativo; aprovação antiga não vale para versão/inputs alterados; revogação impede nova execução sem apagar evidências; fallback de modelo preserva requisitos; sourceCommit/environment divergentes impedem operational; instalação em sandbox sem segredos e sem rede por padrão; preço estimado não é cobrança real; smoke autenticado e recibo validado antes de verified.
- Plano de implementação seguro: Fase A inventário e schema (somente leitura); B validador e compatibilidade; C catálogo consultável no backend sem execução dinâmica; D adapters existentes com políticas e recibos, flags off; E UI de disponibilidade real; F instalação/revogação após R0, sandbox e auditoria; G homologação E2E e rollout gradual.
- Auditoria Athena 2026-11-17 v1.1: status DOCUMENTED / AUDITED; teste proposto (não executado) — Realm DOCUMENTED sem adapter não exibe botão executável e divergência UI/backend falha o gate; VERIFIED só com evidência contemporânea.

## Evidências e testes
- Status DOCUMENTED / AUDITED (auditoria Athena 2026-11-17 v1.1): os testes G01–G20 são especificados e não executados; nenhum teste foi reexecutado nesta auditoria (2026-11-29).
