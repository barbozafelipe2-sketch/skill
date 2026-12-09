# SKILL-HERMES-MKT-019 — Find High-Intent Keywords

- **ID:** SKILL-HERMES-MKT-019
- **Versão:** 1.0.1 (2026-11-29)
- **Status:** TESTED (2026-12-08 — execução real no negócio do Felipe, turnover STR Miami, com tabela de 30 keywords validada na SERP; evidência na seção Evidências e testes)
- **Fonte:** prompt nº 19 de Chase Dimond, "30 Marketing ChatGPT Prompts" (Threads, 28/11/2026) — usado só como TEMA. Método construído por pesquisa própria (fontes citadas na seção Fontes).
- **Origem:** encomenda do Felipe (2026-11-29) via Radar Skill Factory: transformar os 30 prompts em skills com método pesquisado.

## Propósito

Gerar uma lista priorizada de keywords de alta intenção para um negócio,
agrupadas por intenção de busca e por estágio do funil, com o tipo de página
certo para cada grupo. Alta intenção não é sinônimo de alto volume: é a
keyword cuja busca indica proximidade de uma decisão (comparar, cotar,
comprar, agendar, contratar). Esta skill impede o erro mais comum do prompt
original — devolver 30 frases soltas, sem validação — exigindo classificação
de intenção, validação na SERP real e mapeamento para página.

## Quando usar

- Ao planejar páginas comerciais, de serviço, de comparação ou de preço.
- Ao montar pauta de SEO local (ex.: serviços em Miami com "near me").
- Ao priorizar um backlog de keywords: o que atacar primeiro pelo potencial
  de receita, não pelo volume bruto.
- Ao auditar uma lista existente que mistura intenção informacional e
  transacional na mesma página.

## Quando NÃO usar

- Para pauta editorial de topo de funil pura (guias, curiosidades): aí a
  intenção informacional domina e outra skill de keyword research serve.
- Para nomear produto/marca ou para copy de anúncio pago (intenção de busca
  orgânica ≠ intenção de clique em ad, embora haja sobreposição).
- Sem saber o que o negócio vende, para quem e em que geografia: sem isso,
  "alta intenção" vira chute. Pare e peça esses três dados.
- Como substituto de dados de volume/dificuldade de uma ferramenta
  (Ahrefs, Semrush, Search Console): a skill classifica e estrutura; números
  de volume só entram se vierem de fonte real consultada, nunca inventados.

## Entradas

- Negócio: o que vende (produto/serviço), ticket médio aproximado se houver.
- Público e geografia: cidade/país, idioma das buscas.
- Ofertas e páginas atuais: URLs existentes (para não propor duplicata).
- Concorrentes conhecidos (2–5) e diferenciais reais (preço, garantia,
  prazo, área atendida).
- Opcional: export de Search Console, Ahrefs ou Semrush; lista-semente
  de termos que clientes já usam.

## Saídas

- Tabela com exatamente o recorte pedido (padrão: 30 keywords), colunas:
  keyword | intenção (I/N/C/T) | estágio do funil | modificador que sinaliza
  a intenção | tipo de página recomendado | evidência da SERP (o que ranqueia
  hoje) | prioridade (alta/média/baixa) e justificativa de 1 linha.
- Resumo de cobertura: quantas por intenção e por estágio; lacunas
  declaradas (ex.: "nenhuma transacional local — geografia não fornecida").
- Próxima ação por grupo: criar página, ajustar página existente ou descartar.

## Procedimento

1. **Fixar o contexto comercial.** Registre oferta, público, geografia e
   ação de conversão (comprar, agendar, pedir orçamento, assinar, baixar).
   Critério: sem ação de conversão nomeada, não avance — intenção só existe
   em relação a uma ação.
2. **Montar sementes a partir do negócio, não de sinônimos genéricos.**
   Combine: [serviço/produto] × [geografia] × [público/ocasião] ×
   [problema/job]. Ex.: "airbnb turnover cleaning" × "Miami" × "host" .
   Critério: cada semente precisa poder virar uma página que vende ou
   qualifica; descarte semente que só gera artigo informativo distante.
3. **Expandir com modificadores por intenção.** Aplique as listas da seção
   Método: comerciais (best, vs, review, alternatives, pricing, compare) e
   transacionais (buy, book, hire, price, cost, quote, near me, for sale,
   discount, free trial, sign up). Gere candidatos em excesso (60–100) para
   depois cortar — lista final é seleção, não brainstorm.
4. **Classificar cada candidata na taxonomia de 4 intenções** (informacional,
   navegacional, comercial, transacional) usando primeiro o modificador e
   depois o substantivo. Navegacional de concorrente (marca de terceiro)
   sai da lista, salvo se for base legítima para página de comparação/vs.
   Critério: se você não consegue dizer em 1 frase o que a pessoa quer ao
   buscar aquilo, a keyword não está classificada — investigue ou corte.
5. **Validar na SERP real (etapa obrigatória).** Para cada keyword finalista,
   consulte a busca real (ou o SERP Overview da ferramenta) e anote os
   3 Cs: tipo de conteúdo que ranqueia (blog, página de serviço, produto,
   categoria, vídeo), formato (guia, lista, comparativo, calculadora) e
   ângulo. Se a SERP discorda do modificador (ex.: "best X" retornando só
   páginas de produto), vale a SERP: reclassifique. Registre a evidência
   na coluna própria da tabela. Critério de qualidade: nenhuma keyword
   entra na lista final sem evidência de SERP anotada ou sem a marca
   explícita "não validada — sem acesso à SERP nesta execução".
6. **Mapear intenção → funil → página.** Aplique a tabela de mapeamento da
   seção Método. Uma keyword = uma intenção dominante = um tipo de página.
   Keywords com SERP mista e intenções distintas NÃO dividem a mesma página:
   separe ou escolha a intenção dominante e declare a escolha.
7. **Priorizar por intenção e viabilidade, não por volume.** Ordem padrão:
   transacional local/direta > comercial (comparação/vs/pricing) >
   transacional genérica > comercial ampla. Dentro do grupo, desempate por:
   aderência à oferta real, concorrência visível na SERP e existência de
   página atual aproveitável. Volume, quando houver dado real, é critério
   secundário e entra anotado com a fonte.
8. **Cortar até o recorte pedido (padrão 30) mantendo o equilíbrio.**
   Garanta presença dos três estágios quando o negócio os tiver; se um
   estágio ficar vazio, declare por quê em vez de enchê-lo com keyword
   fraca. Critério: é melhor entregar 24 fortes + lacuna declarada do que
   30 com enchimento — mas, se o pedido exige 30, complete com as melhores
   candidatas restantes marcadas como prioridade baixa.
9. **Entregar a tabela + resumo + próximas ações**, com as fontes de dados
   usadas (ferramenta, SERP consultada em que data, ou "sem dados externos").

## Método e frameworks

### Taxonomia de intenção — duas linguagens que se correspondem

A indústria de SEO usa 4 rótulos: **informacional** (quero aprender),
**navegacional** (quero chegar a um site/página específica), **comercial**
ou investigação comercial (quero comparar antes de decidir) e
**transacional** (quero agir: comprar, agendar, assinar, baixar).

As Search Quality Rater Guidelines do Google usam vocabulário próprio:
**Know** (e Know Simple, resposta curta e específica) ≈ informacional;
**Website** ≈ navegacional; **Do** (realizar uma ação: comprar, baixar,
usar) cobre comercial e transacional; **Visit-in-Person** cobre a intenção
local ("perto de mim"). As diretrizes admitem que muitas queries não cabem
numa só categoria — por isso a classificação é hipótese até a SERP confirmar.

### Modificadores como sinal (não como prova)

- Informacional: what, how, why, guide, tutorial, tips, examples.
- Comercial: best, top, vs, compare, review, reviews, alternatives,
  pricing (quando comparando), worth it.
- Transacional: buy, book, hire, order, price, cost, quote, discount,
  coupon, free trial, sign up, near me, [cidade], for sale.
- Navegacional: nome de marca/produto + login, official, contact, app.

Modificador é pista inicial. A prova é a SERP: o Google mostra, pelos tipos
de página que ranqueia, o que entende ser a intenção dominante daquela
busca. É o método dos "3 Cs" difundido pela Ahrefs: ler tipo, formato e
ângulo das páginas que já ranqueiam e alinhar a sua a isso.

### Mapeamento intenção → funil → página

| Intenção | Funil | Página que satisfaz |
|---|---|---|
| Informacional (problema) | Topo | Guia, tutorial, artigo que responde e aprofunda |
| Comercial (solução em avaliação) | Meio | Comparativo, review, lista "best", página vs |
| Transacional (decisão/ação) | Fundo | Página de serviço/produto, pricing, agendamento, landing local |
| Navegacional | Qualquer | A página oficial buscada (só a do próprio negócio conta) |
| Local (Visit-in-Person) | Fundo | Página de serviço por cidade/bairro + perfil local |

### Por que intenção manda mais que volume

Uma keyword transacional com poucas buscas mensais pode valer mais que uma
informacional com milhares: quem busca "pool service near me pricing" está
a um passo de contratar; quem busca "how does pool filtration work" talvez
nunca contrate. Priorizar por volume inverte o funil e enche o site de
tráfego que não converte. Volume serve para desempate e dimensionamento,
nunca como critério principal nesta skill.

## Fontes

Nota de acesso (2026-11-29): as buscas retornaram o conteúdo destas fontes
com URLs completas; a abertura individual de páginas foi bloqueada por
rate-limit (429) do serviço de navegação nesta execução — URLs abaixo são
exatamente as retornadas pelas buscas, sem edição.

1. Google Search Central — Creating helpful, reliable, people-first content: https://developers.google.com/search/docs/fundamentals/creating-helpful-content
2. Google Search Central Blog — E-A-T gets an extra E for Experience (Search Quality Rater Guidelines): https://developers.google.com/search/blog/2022/12/google-raters-guidelines-e-e-a-t
3. Ahrefs Help — How to filter keywords based on Search intent (as 4 intenções estimadas a partir da SERP): https://help.ahrefs.com/en/articles/9973393-how-to-filter-keywords-based-on-search-intent-and-other-useful-attributes
4. Ahrefs (versão original republicada) — Search Intent: modifiers, 4 tipos e análise da SERP: https://bloggerjet.com/search-intent/
5. Morrison — Search Intent: A Practical Guide (correspondência Know/Do/Website/Visit-in-Person das Rater Guidelines, versão 2025-09-11): https://morrison.app/guides/search-intent

## Exemplo trabalhado

Negócio do Felipe: limpeza de turnover de STR/Airbnb em Miami.
Ação de conversão: host pedir orçamento/agendar turnover.
Amostra da saída (6 de 30):

| Keyword | Intenção | Funil | Página |
|---|---|---|---|
| airbnb turnover cleaning miami pricing | Comercial/Transacional | Fundo | Pricing explicado do turnover |
| best airbnb cleaning service miami | Comercial | Meio | Comparativo/lista com critérios |
| vacation rental cleaning service near me | Transacional local | Fundo | Página de serviço Miami |
| airbnb cleaning checklist for hosts | Informacional | Topo | Guia/checklist (apoio, não venda direta) |
| turnover cleaning vs regular cleaning | Comercial | Meio | Comparativo de serviços |
| hire airbnb cleaner miami beach | Transacional | Fundo | Landing por bairro |

Leitura: as 2 primeiras e a 5ª sustentam a tese do negócio (vender a
garantia do check-in, não "faxina"): pricing e comparação respondem à
objeção real do host antes da reserva seguinte.

## Ferramentas e permissões

Ferramentas de keyword (Ahrefs, Semrush, Google Keyword Planner ou similar) são opcionais e só nas contas/dados que o Felipe fornecer ou autorizar; a validação de intenção é feita na SERP pública via navegador. Sem ferramenta, volume e dificuldade não são estimados de memória — a lista sai qualitativa e marcada como não validada nesses campos. A skill não compra assinatura nem publica conteúdo.

## Limites e riscos

- Classificação de intenção é probabilística: SERPs mudam, variam por
  país/idioma/dispositivo e podem ser mistas. Revalidar em uso real.
- Sem ferramenta paga, volume e dificuldade são desconhecidos — a skill
  não inventa esses números; trabalha com SERP e aderência comercial.
- Keyword de marca de concorrente: uso legítimo é página comparativa
  honesta; nunca página que se passe pelo concorrente (risco legal e de
  confiança).
- Local: "near me" depende de presença local real (perfil, endereço,
  avaliações); keyword sozinha não cria ranking local.
- Lista de keywords não é resultado: sem página que satisfaça a intenção,
  nada ranqueia nem converte.

## Critérios de aceite

- [ ] Exatamente o recorte pedido (ou lacuna declarada e justificada).
- [ ] Toda keyword com intenção, estágio e tipo de página preenchidos.
- [ ] Toda keyword finalista com evidência de SERP anotada ou marca
      explícita de "não validada".
- [ ] Nenhum número de volume/dificuldade sem fonte real citada.
- [ ] Navegacionais de terceiros fora da lista (exceto base de vs).
- [ ] Prioridade ordenada por intenção/viabilidade, não por volume.

## Evidências e testes

**TESTED em 2026-12-08** pelo programa horário de homologação — aplicação
completa ao negócio real do Felipe (turnover STR Miami, pré-lançamento):
tabela de exatamente 30 keywords (T 16 · C 8 · I 6 · N 0 com lacuna
declarada — negócio sem marca/site, navegacional de terceiro fora por
regra), 10 buscas reais de SERP executadas e evidência anotada por linha
(24 validadas/família, 6 marcadas explicitamente "não validada"), passo 5
exercido com reclassificação pela SERP ("how much…cost" → Informacional,
SERP de guias), prioridade ordenada por intenção sem nenhum número de
volume inventado, QC por script 46/46 contra os critérios de aceite.
Entregável: ~/workspace/skill-testing/find-high-intent-keywords-test/KEYWORDS.md;
relatório: ~/workspace/skill-testing/find-high-intent-keywords-test/REPORT.md.

**Changelog:** 2026-12-03 — auditoria estrutural (lote 6): adicionada a seção Ferramentas e permissões (única lacuna contra o SKILL MODE); demais seções conferidas e íntegras. Versão 1.0.0 → 1.0.1.
