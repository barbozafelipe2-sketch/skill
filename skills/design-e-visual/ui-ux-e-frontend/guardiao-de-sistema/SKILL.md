# SKILL-HERMES-DSN-001 — Guardião de Sistema

- **ID:** SKILL-HERMES-DSN-001
- **Versão:** 1.1 (2026-12-09; auditoria de conteúdo pós-scan — ver registro no fim)
- **Status:** TESTED (homologada em 2026-12-09 — teste real sobre material do Zeus/OlyHub, relatório em ~/workspace/hades-10-skills-design/testes/guardiao-de-sistema/REPORT.md; criada por ordem do Felipecriada por ordem do Felipe em 2026-12-09, a partir da proposta nº 1 do Hades, lote designer; nasce documentada — vira TESTED após a primeira auditoria real com evidência registrada)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "não deixa cada tela inventar um botão novo; produto que parece um só, não 20 telas de 20 pessoas".

## Propósito
Auditar a aderência de telas reais a um design system: extrair os tokens de fato (cores, tipografia, raios, espaçamentos, componentes) das telas entregues, compará-los entre si e contra o sistema declarado, e listar **violações verificáveis** — cada uma com tela, elemento, valor medido e valor esperado. O guardião não desenha nem corrige: ele prova onde o produto deixou de parecer um só.

## Quando usar (gatilho)
- Ao receber telas novas de um produto que já tem telas no ar (Zeus Proxy/OlyHub, Hercules Hub, Mundo do Lorenzo).
- Antes de homologar uma UI nova: "isso combina com o resto?"
- Quando o Felipe disser que um site/app "tá estranho" ou "parece outro produto".

## Quando NÃO usar
- Para construir a tela — construir é da **skill_hermes_ui_001**; o guardião audita o que ela (ou qualquer um) construiu.
- Para decidir a identidade nova de um produto sem sistema ainda — sem baseline, não há violação; aí é trabalho de tradutor-de-marca (DSN-005).
- Para gosto pessoal disfarçado de regra: violação só existe contra token medido ou declarado, nunca contra "eu prefiro".

## Relação com as primas (sem duplicar)
- **skill_hermes_ui_001 (UI-001):** constrói interfaces com gates de mockup e QC. Esta skill é a **auditoria de aderência pós-construção**, transversal a quem construiu (agente, dev, o próprio Felipe).
- **design-mobile-apps:** guia de design mobile genérico. O guardião trabalha sobre o sistema **deste** produto, com valores medidos das telas reais dele.
- **cor-que-inclui (DSN-003):** o guardião trava o token (a cor certa é esta); a cor-que-inclui prova que o token é **usável por todos** (contraste, daltonismo). Auditoria de cor completa = as duas.
- **hierarquia-implacavel (DSN-004):** hierarquia julga a tela parada (ordem de leitura); o guardião julga a **consistência entre telas**.

## Entradas
1. Telas reais (prints, build rodando ou arquivos de UI) — no mínimo 2 superfícies do mesmo produto.
2. Sistema declarado, se existir (tokens, guia, telas-baseline aprovadas pelo Felipe).
3. Escopo da auditoria (produto inteiro ou fluxo).

## Saídas
1. Tabela de tokens extraídos (cor/fonte/raio/espaçamento/componente × tela), com o método de medição (amostragem de pixel, inspeção de código, medida relativa).
2. Lista de violações: tela, elemento, valor medido × valor esperado/baseline, severidade (QUEBRA — usuário percebe outro produto / DESVIO — inconsistente mas coeso / RUÍDO — microvariação sem impacto).
3. Veredito: SISTEMA COESO / COESO COM DESVIOS / FRAGMENTADO, com a contagem por severidade.

## Ferramentas e permissões
- **Ferramentas:** leitura das telas (prints e renders), amostragem de cor por pixel (ffmpeg/Python sobre os arquivos), inspeção de CSS/código quando acessível, visual grounding para localizar elementos.
- **Permissões:** auditar e registrar. O guardião **não altera tela, código nem repo** — correção é de quem constrói, com aprovação do Felipe onde a frente exigir.

## Procedimento
1. **Fixar a baseline:** sistema declarado; na falta dele, a tela aprovada mais recente do Felipe vira baseline provisória (declarar isso no relatório).
2. **Extrair tokens por amostragem:** cores dominantes e de destaque (amostrar pixels de fundo, texto, acento, estados), raios de canto relativos, escala tipográfica relativa (altura do título × altura do corpo), espaçamentos recorrentes, inventário de componentes (botão primário/secundário, card, input, navegação).
3. **Comparar tela × tela e tela × baseline:** toda diferença vira candidata a violação; diferença intencional documentada (decisão do Felipe) sai da lista com a citação da decisão.
4. **Classificar e ordenar** por severidade; QUEBRA primeiro.
5. **Veredito + relatório** com as tabelas — sem elogio, sem correção aplicada.

## Critérios de aceite (QC da auditoria)
- [ ] Toda violação tem valor **medido** (não "parece diferente") e a fonte da medida.
- [ ] Baseline declarada explicitamente (sistema, tela aprovada ou provisória).
- [ ] Diferenças intencionais do Felipe excluídas com citação.
- [ ] Nenhuma tela ou código foi alterado pela auditoria.

## Limites
- Print comprime e redimensiona: medidas de pixel são **relativas/estimadas** a partir do arquivo recebido — declarar a resolução de origem e não fingir precisão de CSS.
- Sem acesso às telas reais, não há auditoria: mockup do próprio agente não é baseline.

## Teste de homologação
- **Teste oficial:** auditoria real dos prints do Zeus/OlyHub de 2026-12-09 (tokens extraídos por amostragem + violações) — relatório em ~/workspace/hades-10-skills-design/testes/guardiao-de-sistema/REPORT.md. Só com QC aprovado contra os critérios desta skill o status sobe para TESTED, com a evidência citada na ficha.

## Registro de auditoria (v1.1, 2026-12-09)
- Scan SkillSpector (estático, --no-llm): SAFE — relatório em ~/workspace/tools/skillspector-reports/hermes-dsn/guardiao-de-sistema.json, registrado em ~/workspace/skill-intake/vereditos.json.
- Auditoria de conteúdo contra o Protocolo Universal (SKILL MODE): ficha com ID/versão/status, entradas, saídas, ferramentas/permissões, limites, critérios de aceite e teste de homologação — completa nesta versão (a v1.0 não trazia a seção de teste explícita; adicionada aqui).
- Fronteiras com as primas conferidas uma a uma na seção própria de cada skill; nenhum procedimento duplicado encontrado.
