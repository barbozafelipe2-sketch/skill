# SKILL-HERMES-MKT-021 — Buyer-Focused Content

- **ID:** SKILL-HERMES-MKT-021
- **Versão:** 1.0.1 (2026-11-29; auditoria 2026-12-03)
- **Status:** TESTED (2026-12-08 — execução real com evidência registrada; ver Evidências e testes)
- **Fonte:** prompt nº 21 de Chase Dimond, "30 Marketing ChatGPT Prompts" (Threads, 28/11/2026) — usado só como TEMA. Método construído por pesquisa própria (fontes citadas na seção Fontes).
- **Origem:** encomenda do Felipe (2026-11-29) via Radar Skill Factory: transformar os 30 prompts em skills com método pesquisado.

## Propósito

Gerar ideias de conteúdo comercial para quem já está perto de comprar —
conteúdo de fundo de funil (BOFU) cuja função não é atrair tráfego genérico,
e sim remover a última objeção e ajudar o comprador a decidir. A diferença
desta skill para o prompt de uma linha: nenhuma ideia entra na lista sem
estar amarrada a (1) um formato BOFU reconhecido, (2) uma objeção ou
critério de decisão real do comprador e (3) o job que ele está tentando
resolver (Jobs-to-Be-Done). Ideia sem objeção correspondente é pauta
disfarçada de conteúdo comercial — e sai da lista.

## Quando usar

- Ao planejar páginas que sustentam a decisão: comparativos, alternativas,
  pricing, casos, reviews, migração/onboarding.
- Quando há tráfego informacional mas pouca conversão: falta fundo de funil.
- Antes de uma página de vendas: mapear as objeções que ela precisa matar.
- Para pauta de SEO comercial (buscas "X vs Y", "X alternatives",
  "X pricing") alinhada às skills MKT-019 e MKT-020.

## Quando NÃO usar

- Para descoberta/awareness (topo de funil): formato e métrica são outros.
- Sem conhecer o produto, os concorrentes reais e por que clientes compram
  ou desistem: sem isso, as "objeções" seriam inventadas. Pesquise ou peça.
- Para fabricar prova: caso, review ou número que não existe não vira
  ideia executável — vira item "bloqueado: falta prova real" (ver Limites).
- Para conteúdo enganoso de comparação (esconder onde o concorrente ganha):
  comparativo desonesto destrói a confiança que o BOFU existe para criar.

## Entradas

- Produto/serviço, preço ou faixa, e como se compra (assina, agenda, pede).
- Comprador: quem decide, quem usa, quem paga (podem ser pessoas distintas).
- Concorrentes e alternativas reais — incluindo "não fazer nada" e a
  solução caseira/manual, que em JTBD são concorrentes legítimos.
- Objeções e critérios conhecidos: de vendas, suporte, reviews, entrevistas
  ou senso documentado do negócio. Declarar a origem de cada objeção.
- Provas disponíveis: casos, números, depoimentos, garantia, certificações.
  O que não existe entra como lacuna, não como invenção.

## Saídas

- Lista no recorte pedido (padrão: 15 ideias), tabela com colunas:
  ideia (título de trabalho) | formato BOFU | busca/intenção alvo |
  objeção ou critério que ela responde | job (JTBD) em 1 frase |
  prova necessária (e se ela existe hoje) | CTA natural da peça.
- Agrupamento por tipo de decisão: comparar, justificar preço, reduzir
  risco, migrar, validar com terceiros.
- Itens bloqueados por falta de prova, listados à parte com o que falta.

## Procedimento

1. **Reconstruir a decisão real.** Escreva: quem compra, em que situação
   (gatilho), o que usava antes, quais alternativas considera (incluindo
   não comprar) e o que quase o faz desistir. Fontes legítimas: registro
   de vendas/suporte, reviews públicos, entrevista, experiência declarada
   do dono do negócio. Critério: cada afirmação com origem anotada;
   hipótese entra marcada como hipótese.
2. **Formular o job (JTBD).** Uma frase: "Quando [situação], quero
   [progresso], para [resultado]" — nos três registros quando couber:
   funcional (a tarefa), emocional (o medo que some/a sensação buscada) e
   social (como quer ser visto). Critério: job é progresso, não feature;
   "quero um app" não é job, "quero treinar com constância sem montar
   planilha" é.
3. **Listar objeções e critérios de decisão.** Mínimo 6 antes de gerar
   ideias, nas famílias: preço/valor, risco (e se não funcionar?),
   esforço de troca/migração, tempo até resultado, confiança/prova,
   adequação ao meu caso, suporte/onboarding. Cada uma vira candidata a
   conteúdo; objeção sem conteúdo possível vai para a página de vendas/FAQ.
4. **Gerar ideias a partir do catálogo de formatos BOFU** (ver Método),
   cruzando formato × objeção: cada ideia nasce respondendo a uma objeção
   nomeada da etapa 3. Gere em excesso (25–30) para selecionar 15.
   Critério de rejeição imediata: ideia que serviria igual para quem nunca
   ouviu falar do problema (isso é topo de funil, fora do escopo).
5. **Amarrar a busca.** Para cada ideia, anote a query comercial que ela
   captura ("[produto] vs [concorrente]", "[concorrente] alternatives",
   "[produto] pricing", "[categoria] for [público]") ou declare "sem
   busca — peça de apoio à venda/nutrição". As duas são legítimas; o que
   não é legítimo é fingir intenção de busca que não existe.
6. **Checar a prova de cada ideia.** Caso precisa de cliente real; review,
   de uso real; comparativo, de critérios verificáveis e honestos (incluir
   onde o concorrente é melhor e para quem ele é a escolha certa);
   pricing, de números reais ou faixas reais. Sem prova → mover para a
   lista de bloqueados com a providência necessária.
7. **Selecionar o recorte final (padrão 15) com cobertura de decisão:**
   ao menos uma ideia para cada família presente no negócio — comparar,
   preço, risco, migração, validação. Se uma família ficar de fora,
   declarar por quê (ex.: "sem concorrente direto nomeável").
8. **Entregar tabela + agrupamento + bloqueados**, com CTA por ideia
   coerente com o estágio: testar, agendar, pedir orçamento, falar com
   humano, baixar comparativo — nunca "comprar agora" genérico em tudo.

## Método e frameworks

### O catálogo BOFU — cada formato tem um trabalho distinto

- **Comparativo (X vs Y):** decide entre duas opções nomeadas. Exige
  tabela de critérios, veredito por perfil ("para quem cada um serve") e
  honestidade sobre onde você perde.
- **Página de alternativas ("X alternatives"):** captura quem está saindo
  de um concorrente; explica quem deve trocar, quem deve ficar e o que a
  troca envolve.
- **Pricing explicado:** não é a tabela de preços, é o conteúdo que a
  justifica — o que muda o preço, o que está incluído, custo do problema
  sem resolver, comparação com o custo da alternativa.
- **Estudo de caso / história de cliente:** prova por semelhança — alguém
  como o comprador, com o mesmo job, obteve resultado mensurável. Fonte
  do número sempre identificável.
- **Reviews e depoimentos organizados:** validação por terceiros, agrupada
  pelas objeções que respondem (não um mural genérico de elogios).
- **Redução de risco:** garantia e como aciona, trial/demo, onboarding
  passo a passo, migração assistida, cancelamento/saída sem armadilha,
  segurança e conformidade quando o setor exige.
- **FAQ de decisão e página de "para quem NÃO é":** responder a objeção
  final e desqualificar com honestidade aumenta conversão dos certos.

### Jobs-to-Be-Done na decisão

Na teoria de Christensen (Competing Against Luck), pessoas não compram
produtos: "contratam" produtos para fazer progressos (jobs) numa
circunstância específica, e "demitem" os que não fazem o trabalho. O
concorrente real inclui a não-compra e os arranjos improvisados. Aplicado
ao BOFU: a ideia de conteúdo certa nomeia a circunstância, o progresso e
o arranjo que ela substitui — e responde ao que quase impede a "contratação"
(a objeção), nos registros funcional, emocional e social do job.

### A métrica certa

BOFU se mede por conversão assistida, demos/agendamentos, orçamentos e
receita influenciada — não por pageviews. Uma página "X vs Y" com pouco
tráfego e alta conversão vale mais que um guia de topo com mil visitas.
Isso muda a seleção: volume baixo não reprova ideia BOFU (conexão com a
regra "intenção > volume" da SKILL-HERMES-MKT-019).

## Fontes

Nota de acesso (2026-11-29): as buscas retornaram o conteúdo destas fontes
com URLs completas; a abertura individual de páginas foi bloqueada por
rate-limit (429) do serviço de navegação nesta execução — URLs abaixo são
exatamente as retornadas pelas buscas, sem edição.

1. Foundation Inc. — What Is Bottom of Funnel (BoFu)? (estágio de decisão; case studies, pricing, comparações, demos, ROI): https://foundationinc.co/learn/bottom-of-funnel/
2. StoryChief — What Is BOFU Content? 5 Examples (comparação, alternativas, casos, histórias de cliente, demos): https://storychief.io/blog/bofu-content-examples?id=264541871&type=4
3. Perceptric — What Is BOFU (Bottom of the Funnel)? A Guide for B2B SaaS (tópicos nascem das objeções ouvidas em vendas; comparativo justo; pricing utilizável; prova junto da decisão): https://perceptric.com/glossary/bofu/
4. Knowledge at Wharton — Why Marketers Often Miss the Mark (resenha de Competing Against Luck, de Clayton Christensen: "what job is the customer hiring it to do?"): http://knowledge.wharton.upenn.edu/article/marketers-often-miss-mark-product-innovations/
5. Google Search Central — Creating helpful, reliable, people-first content (prova, autoria e confiança como régua do conteúdo): https://developers.google.com/search/docs/fundamentals/creating-helpful-content

## Exemplo trabalhado

Negócio do Felipe: serviços locais em Miami — limpeza de turnover de STR.
Comprador: host de Airbnb. Job: "Quando um hóspede sai e outro entra no
mesmo dia, quero o imóvel pronto e conferido, para não perder a próxima
reserva nem a avaliação." Amostra (5 de 15):

| Ideia | Formato | Objeção que responde |
|---|---|---|
| Turnover garantido: o que acontece se a limpeza atrasa no dia do check-in | Redução de risco | "E se falhar justo no dia crítico?" |
| Quanto custa turnover em Miami — e o que muda o preço | Pricing explicado | "Não sei se cabe no meu repasse" |
| Limpeza comum vs. turnover de STR: a diferença que o hóspede nota | Comparativo | "Por que não uso minha faxineira?" |
| Checklist de virada com foto: como o host confere sem ir ao imóvel | Onboarding/prova | "Como confio sem estar presente?" |
| Trocar de equipe de limpeza sem perder uma reserva: plano de migração | Migração | "Trocar agora é arriscado demais" |

Nota: nenhum caso/depoimento foi usado como ideia executável porque ainda
não há cliente real documentado — esse item iria para "bloqueados".

## Limites e riscos

- Prova inventada (caso, review, número, garantia inexistente) invalida a
  entrega e cria risco legal/reputacional. Bloquear é o comportamento certo.
- Comparativo deve ser verificável e justo; afirmação falsa sobre
  concorrente é risco jurídico e destrói confiança.
- Objeções presumidas sem origem declarada viram ficção: marcar hipótese
  e sugerir validação (perguntar a 3 clientes, ler reviews) é obrigatório.
- BOFU sem distribuição morre: muitas dessas buscas têm volume baixo ou
  zero; a peça pode precisar de link a partir da página de vendas, e-mail
  e atendimento — declarar o canal quando não há busca.
- Setores regulados (saúde, finanças) exigem revisão de claims; a skill
  gera ideias, não aprova alegações.

## Critérios de aceite

- [ ] Recorte pedido entregue (ou famílias ausentes declaradas com motivo).
- [ ] Toda ideia com formato BOFU, objeção/critério nomeado e job em 1 frase.
- [ ] Toda ideia com busca alvo declarada ou marcada "sem busca — apoio à venda".
- [ ] Prova necessária indicada por ideia; sem prova → lista de bloqueados.
- [ ] Nenhum caso, review ou número inventado em nenhuma ideia.
- [ ] Comparativos previstos com critério de honestidade (onde o outro ganha).

## Evidências e testes

TESTED em 2026-12-08 pelo programa horário — lista BOFU completa (recorte padrão de 15 ideias) gerada para negócio real do Felipe (turnover STR Miami, pré-lançamento), a partir de insumos documentados das rodadas avatar/concorrentes de 2026-12-08: decisão real reconstruída com origem por afirmação, JTBD nos 3 registros, 8 objeções com origem (6 documentadas + 2 marcadas HIPÓTESE), geração em excesso 27→15 com 6 rejeitadas pelo critério anti-topo-de-funil, busca declarada ou "sem busca" por ideia, cobertura das 5 famílias de decisão, 4 itens bloqueados por falta de prova real (caso/reviews próprias/taxa medida/depoimento) em vez de prova inventada, honestidade explícita nos comparativos; QC por script 108/108 contra os Critérios de aceite. Entregável: ~/workspace/skill-testing/buyer-focused-content-test/CONTENT.md; relatório: ~/workspace/skill-testing/buyer-focused-content-test/REPORT.md

---

## Auditoria Olympus — estrutura SKILL MODE (Auto-auditoria 2026-12-03)

- **ID:** SKILL-HERMES-MKT-021 · **Versão:** 1.0.1 · **Status:** DOCUMENTED (não promovida a TESTED nesta auditoria).
- **Ferramentas/permissões:** nenhuma ferramenta própria; usa somente o material que o usuário fornecer (oferta, provas, reviews, dados de busca) em leitura. Não publica conteúdo, não altera páginas e não aprova claims de setores regulados — gera ideias e marca as bloqueadas por falta de prova.

### Changelog
- 2026-12-03 — Auto-auditoria lote 3: adicionada a única lacuna SKILL MODE (Ferramentas/permissões); demais seções conferidas e íntegras. Versão 1.0.0 → 1.0.1.
