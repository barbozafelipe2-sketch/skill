# SKILL-HERMES-PESQ-003 — Pesquisa Profunda (dossiê com evidência auditável)

- **ID:** SKILL-HERMES-PESQ-003
- **Versão:** 1.0 (2026-12-08)
- **Status:** DOCUMENTED (criação original do Hermes por ordem do Felipe em 2026-12-08 — par de pesquisa rápida + profunda; nasce documentada, vira TESTED após a homologação abaixo)

## Ideia central

Pesquisa geral profunda — mercado, produto, pessoa, tecnologia, decisão — que termina num **dossiê auditável**: resposta primeiro, tabela de evidências, conflitos declarados e a frase que mais dossiês escondem: **o que mudaria esta conclusão**. A skill é dona do enquadramento, da triangulação e da classificação; motores de coleta (deep research, wide-research, busca) são ferramentas dela, não substitutos dela.

## Quando usar

- Decisão cara ou difícil de reverter que depende de entender um tema (entrar num mercado, escolher fornecedor/stack, apostar numa frente).
- Tema com fontes em conflito, marketing agressivo dos dois lados ou muito material de segunda mão.
- Pergunta "me explica X de verdade" em que uma resposta de busca simples seria rasa ou enviesada.
- Sub-perguntas factuais que surgem no caminho são resolvidas pela `pesquisa-rapida` (PESQ-002) — ver relação abaixo.

## Quando NÃO usar

- Pergunta factual pontual → `pesquisa-rapida` (PESQ-002). Profunda pra fato simples é desperdício declarado.
- Pergunta científica/acadêmica ("o que a literatura revisada por pares diz?") → modo acadêmico é da `mesa-de-pesquisa-cientifica` (PESQ-001), acionada explicitamente (etapa 7) — esta skill NÃO duplica o funil dela.
- Due diligence legal/médica/financeira regulada: a skill organiza evidência; a palavra final nesses campos é de profissional habilitado, e o dossiê diz isso quando o tema pede.

## Entradas

- A pergunta/decisão do Felipe, no estado em que estiver (a etapa 1 a enquadra).
- Contexto que muda a resposta (frente dele envolvida, restrições, prazo da decisão) — o que faltar vira pergunta de enquadramento ou premissa declarada no dossiê.

## Método

1. **Enquadramento.** Antes de coletar qualquer coisa: a decisão/pergunta exata, o escopo (o que entra), o fora de escopo (o que NÃO entra, nomeado) e o **orçamento de profundidade** combinado (varredura ampla × profundidade por fonte; tempo/frentes). Pesquisa sem enquadramento vira acúmulo.
2. **Mapa de fontes.** Listar onde a verdade sobre o tema mora, por camada, ANTES de abrir tudo: fontes primárias (docs oficiais, dados, registros, o próprio objeto), relatos de primeira mão (quem fez/usou), especialistas e criadores (material demonstrado × opinado), e imprensa/agregadores (última camada, menor peso). Cada camada rotulada no mapa.
3. **Coleta com disciplina de captura.** Material bruto arquivado ANTES da análise quando a fonte é perecível ou vai virar evidência (post, página que muda, vídeo) — cadeia com a `captura-do-radar` (CAP-001) onde ela se aplica. Nada de analisar de memória de uma leitura feita horas atrás: a evidência fica guardada e citável.
4. **Triangulação.** Claim estrutural (aquele de que a conclusão depende) só entra com **2 fontes independentes ou 1 fonte primária**. Fonte que cita a outra não conta como independente. **Conflito entre fontes é REPORTADO no dossiê** — nunca resolvido por média, maioria silenciosa ou escolha da fonte mais simpática à hipótese.
5. **Classificação (Protocolo Olympus).** Cada claim estrutural recebe um selo: **VERIFIED** (primária lida/confere) · **DOCUMENTED** (fonte confiável documenta, sem conferência primária) · **HYPOTHESIS** (inferência ou fonte única fraca) · **OUTDATED** (era verdade, a data passou) · **BLOCKED** (inacessível com os meios atuais). Hipótese nunca é escrita como fato no dossiê.
6. **Dossiê (contrato de saída abaixo).** Resposta primeiro; depois a evidência que a sustenta, os conflitos e as perguntas abertas; e a seção "o que mudaria esta conclusão" — a evidência que, se aparecesse, derrubaria ou inverteria a resposta.
7. **Modo acadêmico por cadeia.** Se no caminho a pergunta virar científica (literatura, estudos, consenso), acionar a `mesa-de-pesquisa-cientifica` (PESQ-001) pra essa parte e incorporar a ficha de claim dela ao dossiê, citando a origem — sem refazer o funil científico aqui dentro.

## Saídas (contrato — o dossiê)

```
# <Pergunta>
**Resposta:** <conclusão direta, com os selos de confiança embutidos onde importa>
## Tabela de evidências
| Claim | Selo | Fonte(s) | Data |
## Conflitos e perguntas abertas
## O que mudaria esta conclusão
## Fora de escopo / premissas declaradas
```

- Arquivo Markdown em pasta própria do tema (não só no chat), pra ser relido e auditado depois.

## Motores de coleta (papel honesto)

- A skill PODE delegar a coleta a motores como a pesquisa profunda do runtime (`browser.deep_research`) e a varredura paralela (`wide-research`): eles varrem e rascunham; **a skill continua dona** do enquadramento (etapa 1), da triangulação (etapa 4), da classificação (etapa 5) e do dossiê final. Saída de motor nunca é entregue crua como conclusão — passa pelas etapas 4–6 ou é descartada.
- Busca comum e leitura de páginas seguem a mesma disciplina da `pesquisa-rapida`: snippet é pista, evidência é a fonte aberta e lida.

## Regras

- **Nenhum claim estrutural sem selo.** Se não dá pra classificar, ele vai pra "perguntas abertas", não pra conclusão.
- **Conflito declarado é resultado, não falha.** Dossiê que esconde divergência pra parecer conclusivo é dossiê inválido.
- **Data em tudo.** Fonte sem data de acesso (e, quando houver, data de publicação) não sustenta claim VERIFIED.
- **Escopo é contrato.** Achado fora do escopo entra, no máximo, como nota de 1 linha em "perguntas abertas" — não expande a pesquisa sem o Felipe saber.
- Identificadores copiados caractere a caractere das fontes; número sem fonte é removido, não arredondado.

## Limites honestos

- Profundidade tem teto de acesso: fontes atrás de paywall, login de terceiro ou dado proprietário viram BLOCKED com o motivo — o dossiê declara o buraco em vez de disfarçá-lo.
- Triangulação reduz erro, não o elimina: duas fontes independentes podem repetir o mesmo erro de origem comum; quando a origem é comum, o dossiê trata como fonte única.
- A classificação é julgamento do pesquisador sobre a evidência disponível na data — dossiê é retrato datado, não verdade permanente; temas que andam rápido pedem re-checagem, e o dossiê diz a data dele.

## Relação com as outras skills de pesquisa

- **Recebe escalonamento da `pesquisa-rapida` (PESQ-002)** quando o fato simples vira disputa ou mapa; **usa a rápida** pras sub-perguntas factuais que surgem na coleta.
- **Ciência → `mesa-de-pesquisa-cientifica` (PESQ-001)** (etapa 7).
- **Material bruto de criadores/Radar → `captura-do-radar` (CAP-001)** antes da análise (etapa 3).
- Dossiê que termina em decisão com prazo pode virar entrada do `dossie-de-decisao`; ideia que sai da pesquisa pode ir pro `teste-de-ideia-48h` ou pro painel `shark-tank` — a pesquisa entrega evidência, não decide.

## Critérios de homologação (→ TESTED)

- 1 dossiê profundo real sobre uma pergunta viva do Felipe, produzido com as 7 etapas.
- Tabela de evidências auditável: cada claim VERIFIED relido na fonte citada e conferindo.
- Pelo menos 1 conflito ou pergunta aberta declarado honestamente (ou declaração explícita de que nenhum foi encontrado, com o mapa de fontes mostrando a busca).
- Seção "o que mudaria esta conclusão" presente e substantiva (não genérica).

## Evidências

- (vazia — skill criada em 2026-12-08, aguardando o primeiro dossiê real de homologação)
