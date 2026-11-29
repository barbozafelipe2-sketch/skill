# SKILL-CC-161 — Zeus Proxy — Coordenação Poseidon Text/Voice

- **ID:** SKILL-CC-161
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_161 — Zeus Proxy — Coordenação Poseidon Text/Voice (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Unificar o contexto de chat e voz no Zeus Proxy, interpretar a intenção do usuário, selecionar o especialista adequado e preservar a política de permissões, sem confundir o coordenador (Poseidon) com o executor de ferramentas. A skill especifica a arquitetura de coordenação, o contrato universal de capability proposto, a máquina de estados de execução e os testes de aceite para uma futura implementação.

## Quando usar (gatilho)
- Quando o usuário solicitar operação, auditoria ou alteração ligada diretamente à coordenação Poseidon Text/Voice.
- Quando for preciso descobrir, planejar, autorizar, executar ou verificar uma capability a partir de entrada de texto ou voz, mantendo equivalência de permissões entre os dois canais.
- Se o objetivo for uma skill genérica, preferir o catálogo MANUAL_001–160, conforme o próprio manual orienta.

## Quando NÃO usar
- Para tratar as interfaces discover/plan/authorize/execute como endpoints existentes: são interfaces-alvo propostas, NÃO endpoints confirmados.
- Para conversa comum: ela não aciona ferramentas; e capability planejada ou sem adapter não é candidata a execução.
- Para o coordenador simular execução ou auditoria independente: Poseidon coordena — quem executa é o especialista autorizado, e Zeus/auditoria não deve ser simulado pelo coordenador.

## Entradas
- Identidade do proprietário e projeto, contexto, objetivo verificável, permissões, ferramentas reais do host, orçamento, riscos e evidências anteriores.
- Confirmação de estado e commit antes de afirmar disponibilidade.
- Para o contrato proposto: intent, projectId e permissões disponíveis (discover); capabilityId, input e projectId (plan); planId, ownerSession e approvalToken (authorize); planId e idempotencyKey (execute).

## Procedimento
1. Identificar componente, versão e status (ativo, parcial, staged, planejado) e inspecionar código, configuração, políticas e fontes de verdade relevantes.
2. Conferir autenticação, autorização, escopo de projeto e efeitos externos — a decisão de autorização deve ocorrer no servidor, nunca no prompt, no modelo ou no navegador.
3. Seguir o fluxo de referência: entrada (texto/voz) → normalização → identidade e projeto → contexto confiável → classificador de intenção → catálogo de capacidades → política determinística → plano de execução → tool executor autorizado → recibo → resposta e persistência.
4. Classificar a intent (conversar, consultar, criar artefato, modificar código, publicar, gastar, alterar dados, auditar): conversa comum não aciona ferramentas; consultas são read-only; escrita exige ferramenta habilitada, autorização e validação.
5. Selecionar o especialista por capabilityId, não apenas pelo nome do Deus, respeitando o catálogo canônico (`public/realm-blueprint.json`) e o status — ferramentas planejadas não são candidatas; validar source/target, impedir autodelegação e aplicar limites de profundidade e de número de delegações via `skill-delegation.mjs` / `authorizeSkillInvocation`.
6. Planejar a menor ação reversível, com limites de custo, tempo e tentativas; reservar orçamento total (modelo + ferramenta + armazenamento + rede + retries) antes de iniciar e registrar custo estimado e observado em campos separados.
7. Executar somente quando ambiente e aprovação permitirem, seguindo plan → authorize → execute → verify; caso contrário, produzir plano sem simular execução. Delegação em cadeia herda permissões reduzidas, nunca ampliadas.
8. Acompanhar a máquina de estados (requested → classified → planned → awaiting_approval → authorized → queued → running → verifying → succeeded | failed | partial | cancelled), com eventos append-only por transição; em timeout de HTTP, recuperar pelo executionId antes de repetir, usando a mesma idempotencyKey.
9. Tratar falhas conforme o manual: 401/403 interromper sem trocar para proprietário fixo; 409 resolver concorrência/versão; 429 com backoff com teto; falha de ferramenta persiste erro sanitizado e estado partial quando houve efeito; fallback de modelo só após falha elegível e dentro da mesma classe de capacidade.
10. Validar com testes unitários, integração, smoke e evidências do servidor conforme o risco, e registrar resultado, commit/deploy quando houver, limitações, bloqueadores e rollback — a saída do especialista retorna ao coordenador sem ser substituída por texto inventado, com recibos anexados separadamente da explicação natural.

## Saídas
- Contrato de saída `{capability, status, source_commit, owner_scope, inputs, action, evidence, tests, risks, cost, rollback, next_step}`, com evidência distinguindo alegação do modelo, código presente, teste local, publicação e funcionamento real.
- Registro de evidência por execução: executionId, correlationId, capabilityId/version, projectId, principal verificado, sourceCommit, adapterVersion, timestamps, transições de estado, receiptIds, artifactIds, provider/model/transport quando relevante, custo estimado e observado e resultados de testes, nas categorias not_executed, model_only, read_verified, artifact_saved (external_effect_verified é proposta, não estado legado confirmado).

## Ferramentas/permissões
- Fontes de leitura citadas: `docs/AUTOMATIC_ROUTING.md`; `README.md`; `netlify/functions/_shared/skill-delegation.mjs`; `netlify/functions/_shared/zeus-directed.mjs`; `docs/ZEUS_PROXY_FINAL_AUDIT_5OF5_2026-11-14.md`; fonte primária `docs/AUTOMATIC_ROUTING.md` no repositório `barbozafelipe2-sketch/zeus-proxy`.
- As interfaces discover_capabilities, plan_capability, authorize_capability, execute_capability, get_execution, cancel_execution e verify_execution são interfaces-alvo propostas, NÃO endpoints existentes confirmados.
- Autorização explícita para ações financeiras, públicas e destrutivas; nenhum segredo no cliente ou nos logs.

## Limites e riscos
- Estado de implementação: código/fluxo identificado; homologação depende de testes. Evidência documental/código não substitui teste autenticado em produção; nenhuma ação de produção foi realizada no manual.
- O catálogo não pode inferir `operational` a partir de `documented`/`coded`; estados permitidos: documented, coded, staged, connected, verified, operational, disabled. Skill pode ser conhecimento puro; toolAdapter ausente significa execução indisponível.
- Poseidon coordena; especialistas executam somente ferramentas permitidas. Zeus/auditoria independente não deve ser simulado pelo coordenador. O pipeline `zeus-directed.mjs` (CREATOR, DIRECTOR, CEO) é rota legada compatível, não três ferramentas externas executadas.
- A preferência de modelo do proprietário não autoriza ferramenta nem ultrapassa budget; nenhuma credencial de provider deve chegar ao prompt ou ao cliente. Trace Lab T1/T2 ainda não é pipeline completo de ingestão.
- A descrição da skill não concede privilégios: outro agente deve verificar toolAdapter real e permissão no host antes de afirmar execução.

## Critérios de aceite
- Critérios de aceitação do manual: A) descrição corresponde ao código e à documentação atuais; B) fluxo de sucesso testável em ambiente isolado; C) caso negativo de falta de permissão/credencial falha sem efeito externo; D) evidência confiável, com custo, versão e limites documentados; E) produção somente após gates específicos, sem promover staged a ativo por redação.
- Testes de aceite propostos T01–T15 (não executados nesta etapa): catálogo ignora Realms planned e adapters ausentes; conversa comum produz zero tool calls; autorização negativa produz zero efeito externo; troca de projeto não herda permissão; autodelegação e ciclos bloqueados; limites de depth/call/budget interrompem antes do efeito; timeout com retry usa mesmo executionId sem duplicar escrita; recibo forjado pelo modelo não vira verified; erro de provider mantém evidência e fallback explícito; voz e texto geram mesma política de autorização; cancelamento registra partial quando já houve efeito; segredo em input/log é redigido; reprocessamento preserva ordem e estado; comparação com `public/realm-blueprint.json` detecta drift; smoke autenticado comprova função em produção antes de status operational.
- Ordem de implementação recomendada: Gate 0 autenticação real e escopo por projeto; Gate 1 contrato de capability + schemas + registry fail-closed; Gate 2 adaptadores read-only e recibos; Gate 3 engine de plano, autorização e idempotência; Gate 4 worker durável, retry, cancelamento e observabilidade; Gate 5 escrita aprovada, testes E2E e rollout gradual; Gate 6 integração voz/skill forge/trace.
- Auditoria Athena 2026-11-17 v1.1: status DOCUMENTED / AUDITED; teste de aceite proposto (não executado) — comando de voz sem confirmação de ação irreversível é bloqueado e handoff preserva owner e escopo; VERIFIED só com evidência contemporânea (commit/SHA, adapter e permissões reais, contratos, logs/receipts sem segredos, testes positivos e negativos, custo, rollback e revisão independente).

## Evidências e testes
- Status DOCUMENTED / AUDITED (auditoria Athena 2026-11-17 v1.1): os testes T01–T15 são propostos e não executados; nenhum teste foi reexecutado nesta auditoria (2026-11-29).
