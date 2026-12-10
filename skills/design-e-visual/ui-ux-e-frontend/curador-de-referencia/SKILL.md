# SKILL-HERMES-DSN-009 — Curador de Referência

- **ID:** SKILL-HERMES-DSN-009
- **Versão:** 1.2 (2026-12-10; poda de descrição, lições do teste real e fronteiras delimitadas — ver registro no fim)
- **Status:** TESTED (homologada em 2026-12-09 — teste real sobre material do Zeus/OlyHub, relatório em ~/workspace/hades-10-skills-design/testes/curador-de-referencia/REPORT.md; criada por ordem do Felipecriada por ordem do Felipe em 2026-12-09, a partir da proposta nº 9 do Hades, lote designer; nasce documentada — vira TESTED após a primeira curadoria real com evidência registrada)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "busca referência sem copiar: mostra o que roubar de estrutura e o que não pode roubar de identidade; inspiração que gera original, não plágio disfarçado".

## Propósito
Para cada problema de design concreto, montar uma curadoria curta de referências de **padrão** (como produtos maduros resolvem aquele problema) com a linha divisória explícita: **o que se aproveita** (estrutura, fluxo, hierarquia, comportamento — solução de problema, que é patrimônio comum do ofício) × **o que não se toca** (identidade: marca, ilustração autoral, texto, combinação cromática-assinatura, asset). Referência sem essa linha vira cópia com desculpa; a skill existe para desenhar a linha antes de qualquer uso.

## Quando usar (gatilho)
- Um problema achado pelas auditorias deste lote (DSN-001..008) precisa de caminho de solução conhecido.
- Início de tela/produto novo: "como quem faz bem resolve isto?"
- Quando o Felipe manda uma referência ("quero igual a isso") — a skill separa o "isso" em estrutura aproveitável × identidade dele.

## Quando NÃO usar
- Para minerar bancos de sites em volume e montar biblioteca de referências — isso é **minerar-bancos-de-websites (WEB-001)**; o curador trabalha problema a problema, com poucas referências e juízo sobre cada uma.
- Para copiar identidade de concorrente com outro nome — é exatamente o que a skill proíbe e detecta.
- Para gosto solto ("sites bonitos"): sem problema concreto, não há curadoria, há moodboard — outra entrega.

## Relação com as primas (sem duplicar)
- **minerar-bancos-de-websites (WEB-001):** mineração ampla de fontes de referência verificadas (o acervo); o curador **usa** o acervo (e o que mais houver) para responder a UM problema, com a linha estrutura × identidade por item.
- **Radar de Criadores:** monitora criadores e o que eles publicam (conteúdo/método); o curador avalia referências de **design de produto** contra um problema — criador pode ser fonte, mas o objeto é o padrão, não o criador.
- **tradutor-de-marca (DSN-005):** fornece as regras da NOSSA marca; o curador confere cada referência contra elas (o que conflita com a marca sai, mesmo sendo bom).
- **engenharia-reversa-de-website (WEB-002):** disseca UMA referência a fundo até virar spec; o curador compara poucas referências no nível do padrão e decide o que entra — dissecar a escolhida é passo seguinte, da WEB-002.

## Entradas
1. O problema concreto (da auditoria, do Felipe ou do projeto), em uma frase testável.
2. As regras da nossa marca (tradutor-de-marca), quando existirem.
3. Referências candidatas (do Felipe, do acervo WEB-001, de produtos conhecidos).

## Saídas
1. Por problema: 1–3 referências, cada uma com (a) o padrão observado descrito em palavras (não "olha o print"), (b) **APROVEITAR:** o elemento estrutural e como ele resolve o problema, (c) **NÃO TOCAR:** o elemento de identidade e por quê.
2. Aplicação sugerida ao nosso caso: o padrão traduzido para os nossos tokens/marca.
3. Veredito por referência: USAR O PADRÃO / USAR COM ADAPTAÇÃO / DESCARTAR (com o motivo — conflito de marca, identidade inseparável do padrão, padrão fraco).

## Ferramentas e permissões
- **Ferramentas:** busca e leitura de páginas/produtos reais, o acervo de referências (WEB-001), leitura visual de telas das referências, as regras do tradutor-de-marca.
- **Permissões:** curar e recomendar. Não copia asset, não baixa identidade alheia para uso, não implementa a solução — quem constrói é a UI-001.

## Procedimento
1. **Fixar o problema** em uma frase ("tela de erro sem próximo passo") — problema vago gera curadoria vaga.
2. **Selecionar poucas referências fortes** (1–3) que resolvem ESSE problema de forma conhecida e verificável.
3. **Descrever o padrão em palavras:** estrutura, ordem, comportamento — se não dá para descrever sem mostrar a marca, o padrão e a identidade estão fundidos: sinal amarelo.
4. **Traçar a linha** por referência: APROVEITAR × NÃO TOCAR, item a item.
5. **Conferir contra a nossa marca** (DSN-005) e traduzir o padrão para os nossos tokens.
6. **Veredito por referência** e a aplicação sugerida — sem prometer que padrão alheio garante resultado nosso.

## Critérios de aceite (QC)
- [ ] Toda referência está amarrada ao problema concreto, com o padrão descrito em palavras.
- [ ] Linha APROVEITAR × NÃO TOCAR explícita em 100% das referências.
- [ ] Nenhum asset, texto ou identidade de terceiro copiado para a entrega.
- [ ] Aplicação traduzida para os tokens/marca do Felipe, não colada da referência.

## Limites
- Referência inacessível (paywall, app fechado) só entra pelo que é verificável dela; o resto é declarado não verificado.
- Padrão consagrado não é garantia: a skill recomenda o padrão, quem prova é o teste na nossa tela (DSN-004/006).

## Teste de homologação
- **Teste oficial:** curadoria real para os problemas achados nos testes DSN-001..006 — relatório em ~/workspace/hades-10-skills-design/testes/curador-de-referencia/REPORT.md. Só com QC aprovado contra os critérios desta skill o status sobe para TESTED, com a evidência citada na ficha.


### Lições do teste real (v1.2, 2026-12-10)
- Cinco problemas reais (DSN-001 a DSN-006) geraram cinco referências, cada uma com APROVEITAR × NÃO TOCAR e aplicação traduzida para os tokens próprios (folga de 16px, sublinhado em link, token nomeado por papel) — nada colado da referência (entregável: REPORT.md do teste).
- Ajuste descoberto: o padrão de erro inline (Slack/WhatsApp) só vale com adaptação — a severidade precisa ser classificada antes; se o executor bloqueia todas as respostas, o banner de topo se justifica.
- A curadoria recomenda o mecanismo (ex.: um token `accent` nomeado por papel), mas não escolhe qual valor/cor vence — essa decisão é do Felipe/dev.

## Registro de auditoria (v1.1, 2026-12-09)
- Scan SkillSpector (estático, --no-llm): SAFE — relatório em ~/workspace/tools/skillspector-reports/hermes-dsn/curador-de-referencia.json, registrado em ~/workspace/skill-intake/vereditos.json.
- Auditoria de conteúdo contra o Protocolo Universal (SKILL MODE): ficha com ID/versão/status, entradas, saídas, ferramentas/permissões, limites, critérios de aceite e teste de homologação — completa nesta versão (a v1.0 não trazia a seção de teste explícita; adicionada aqui).
- Fronteiras com as primas conferidas uma a uma na seção própria de cada skill; nenhum procedimento duplicado encontrado.

## Registro v1.2 (2026-12-10)
- v1.2 — poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.
- Status TESTED permanece; evidência do teste real em ~/workspace/hades-10-skills-design/testes/curador-de-referencia/REPORT.md.
