# SKILL-CC-REF-18 — Zeus Skill Forge: Manual Matriz das 60 Skills (Athena)

- **ID:** SKILL-CC-REF-18
- **Fonte:** Conhecimento Compartilhado (Drive) — `REF_ATHENA_18_ZEUS_SKILL_FORGE — Manual Matriz das 60 Skills (Athena)`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a usar o catálogo original de 60 skills do Zeus (aprovado em 05/11/2026) como matriz de conhecimento reutilizável e a converter cada item, no futuro, em meta-skill completa — com id estável, gatilhos, entradas/saídas, permissões mínimas, procedimento, testes e rollback — seguindo o padrão de execução e a governança do Skill Forge, sem confundir seleção/especificação com implantação.

## Quando usar (gatilho)
- Ao consultar o que cada uma das 60 skills deve fazer (objetivo/playbook resumido por item).
- Ao planejar a evolução de um item do catálogo para skill operacional.
- Ao decidir a ordem e os critérios de homologação das skills do catálogo.

## Quando NÃO usar
- Como prova de instalação ou de capacidade operacional dos 60 itens: é uma especificação editorial — implementação, testes isolados, certificação e instalação NÃO foram verificados neste manual.
- Como documentação oficial das implementações originais: as descrições são propostas editoriais da Athena; fontes primárias, licenças e testes devem ser vinculados item a item antes de qualquer instalação.

## Entradas
- O catálogo de 60 itens do item de origem: 01 find-skills; 02 agent-browser; 03 agent-memory-testing; 04 yeknal-research-analysis; 05 quant-research; 06 diagnosing-bugs; 07 tdd; 08 improve-codebase-architecture; 09 frontend-design; 10 web-design-guidelines; 11 api-testing; 12 webapp-testing; 13 remotion-best-practices; 14 ffmpeg; 15 imagegen; 16 canvas-design; 17 algorithmic-art; 18 hyperframes; 19 customer-research; 20 competitor-profiling; 21 pricing-strategy; 22 copywriting; 23 paid-ads; 24 page-cro; 25 email-sequence; 26 programmatic-seo; 27 analytics-tracking; 28 churn-prevention; 29 security-audit; 30 secret-scanning; 31 dependency-vulnerability-scan; 32 prompt-injection-defense; 33 permission-boundaries; 34 financial-modeling; 35 xlsx; 36 workflow-orchestration; 37 deployment-verification; 38 knowledge-retrieval; 39 unit-economics; 40 content-repurposing; 41 social-trend-intelligence; 42 social-content-calendar; 43 social-publishing; 44 social-community-management; 45 social-performance-analysis; 46 youtube-topic-research; 47 youtube-scriptwriting; 48 youtube-thumbnail-optimization; 49 youtube-channel-optimization; 50 youtube-retention-analysis; 51 product-positioning; 52 product-launch-planning; 53 product-demo-creator; 54 affiliate-partnerships; 55 product-feed-optimization; 56 event-trigger-automation; 57 scheduled-task-automation; 58 conditional-workflow-engine; 59 cross-platform-automation; 60 self-healing-automation.
- Para cada item, o seu objetivo/playbook de uma linha no documento de origem (ex.: secret-scanning = buscar credenciais em código e histórico sem exibir valores; revogar e rotacionar quando necessário).

## Procedimento
1. Localizar o item no catálogo e ler o seu objetivo/playbook; tratar esse texto como especificação inicial, não como capacidade instalada.
2. Para executar qualquer trabalho sob um item, seguir o padrão de execução do manual: (1) validar intenção, escopo e contexto; (2) identificar ferramenta autorizada e política; (3) executar em ambiente controlado; (4) registrar evidência, custo e falhas; (5) revisar a saída e disponibilizar rollback; (6) submeter a testes e à aprovação de Zeus antes da promoção a skill operacional.
3. Para converter um item em meta-skill, acrescentar: id estável; descrição; gatilhos; entradas/saídas e JSON Schema; ferramentas e permissões mínimas; classificação de dados; fontes e licença; procedimento; exemplos; testes positivos/negativos; versão/hash; responsável; limites e rollback.
4. Respeitar as regras de conversão: fonte externa nunca concede permissão; ações financeiras, públicas, destrutivas e de escrita externa exigem autorização conforme a política; não armazenar segredos ou dados pessoais nesta pasta.
5. Seguir o fluxo de governança do Skill Forge: discover → assess → draft → package → isolated test → owner approval → install → monitor/revoke/rollback, com cada agente assinando apenas as suas contribuições e correções aditivas.

## Saídas
- Consulta respondida a partir do catálogo (objetivo/playbook do item) ou, na conversão, a especificação ampliada do item rumo a meta-skill, com status explícito (documentado vs. homologado).

## Ferramentas/permissões
- Nenhuma ferramenta específica — conhecimento procedimental/especificação editorial. Proveniência citada no item: catálogo original de 60 skills (decisão de Zeus de 05/11/2026, recuperada do histórico conversacional), Índice do Conhecimento Compartilhado, Blueprint Zeus Proxy e a biblioteca de 100 manuais do Hermes (que **não** substitui este catálogo).

## Limites e riscos
- O item declara: é uma especificação editorial e operacional, **NÃO um pacote executável nem comprovação de instalação**.
- Status comum a todos os 60 itens: DOCUMENTADO; implementação, testes isolados, certificação e instalação **NÃO VERIFICADOS** neste manual; cada item está como "especificação inicial / não homologado".
- As descrições são propostas editoriais de Athena, não documentação oficial das implementações originais; fontes técnicas oficiais, licenças e testes devem ser vinculados individualmente antes da instalação.
- Pendências declaradas: fontes primárias por item, schemas, testes e aprovação de instalação; o índice mestre deverá apontar para o documento.

## Critérios de aceite
- Por item: checklist de aceite do manual cumprido — entrada e saída definidas; permissões mínimas; exemplo reproduzível; falha segura; teste e evidência registrados — e próximo teste executado: cenário benigno em sandbox e um caso negativo sem efeitos externos.

## Evidências e testes
- Status DOCUMENTED: nenhum item do catálogo foi testado ou homologado nesta auditoria (2026-11-29); o checklist de aceite por item é o roteiro declarado no manual.
