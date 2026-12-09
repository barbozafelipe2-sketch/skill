# SKILL-HERMES-MKT-020 — Find Content Gaps

- **ID:** SKILL-HERMES-MKT-020
- **Versão:** 1.0.1 (2026-11-29)
- **Status:** TESTED (2026-12-08 — execução real registrada na seção Evidências e testes)
- **Fonte:** prompt nº 20 de Chase Dimond, "30 Marketing ChatGPT Prompts" (Threads, 28/11/2026) — usado só como TEMA. Método construído por pesquisa própria (fontes citadas na seção Fontes).
- **Origem:** encomenda do Felipe (2026-11-29) via Radar Skill Factory: transformar os 30 prompts em skills com método pesquisado.

## Propósito

Comparar a sua página (ou site) com páginas concorrentes e identificar o que
falta: tópicos não cobertos, perguntas não respondidas e provas que o leitor
e o Google esperam e não encontram. O prompt original pede "compare estas
páginas"; esta skill transforma isso num método em três camadas — gap de
keyword, gap de tópico e gap de prova/qualidade — com ação definida para
cada achado (criar página, expandir seção, adicionar prova, ou ignorar).

## Quando usar

- Ao atualizar uma página que ranqueia abaixo de concorrentes no mesmo tema.
- Ao planejar pauta nova a partir do que concorrentes já validaram em busca.
- Antes de reescrever conteúdo: saber se o problema é ausência de tópico,
  de profundidade ou de prova.
- Em auditoria de site: mapear temas inteiros que o site não cobre.

## Quando NÃO usar

- Para copiar concorrente: gap analysis aponta o que o mercado cobre; a
  página resultante precisa de valor próprio (ver E-E-A-T), não de réplica.
- Com concorrentes errados (gigantes genéricos, Wikipedia, Reddit,
  YouTube): a comparação gera ruído, não sinal. Troque os concorrentes.
- Como lista automática de "escreva tudo isso": a maioria dos gaps brutos
  é irrelevante; sem a etapa de qualificação, a skill foi mal executada.
- Para decidir sozinha investimento grande de conteúdo: ela prioriza, mas
  custo de produção e estratégia continuam decisão humana.

## Entradas

- Sua página ou domínio (URL) e o tema/keyword-alvo principal.
- Páginas/domínios concorrentes (2–5), ou pedido para identificá-los na SERP.
- Opcional: export de Ahrefs Content Gap ou Semrush Keyword Gap (CSV),
  dados de Search Console (consultas com impressões e posição fraca).
- Objetivo da página: ranquear, converter, ou ambos — muda o peso da prova.

## Saídas

- Tabela de gaps classificados, colunas: gap | tipo (keyword/tópico/prova) |
  nível (domínio/página) | concorrente(s) que cobrem | evidência (seção,
  pergunta ou prova presente neles e ausente em você) | ação recomendada
  (nova página / nova seção / expandir / adicionar prova / ignorar) |
  prioridade e justificativa de 1 linha.
- Lista curta "top 5 para fazer primeiro" com o porquê.
- O que foi descartado e por quê (irrelevante, marca de terceiro,
  inviável, fora da oferta) — descarte registrado é parte da entrega.

## Procedimento

1. **Escolher concorrentes de busca, não de organograma.** São os sites que
   ranqueiam para as suas keywords e disputam o mesmo público com modelo
   parecido. Em ferramenta: domínios com muitas keywords em comum e
   autoridade comparável. Critério: 2–5 concorrentes; excluir portais
   genéricos e marcas inalcançáveis.
2. **Rodar a camada de keyword (o gap bruto).** Com Ahrefs: Competitive
   Analysis / Site Explorer → Content Gap, seu domínio como "não ranqueia",
   concorrentes como alvos, interseção "pelo menos 2 concorrentes" e pelo
   menos um deles no top 10. Com Semrush: Keyword Gap, abas Missing (todos
   os concorrentes ranqueiam, você não), Weak (você ranqueia abaixo de
   todos) e Untapped (ao menos um ranqueia, você não). Sem ferramenta:
   método manual da etapa 4 cobre o essencial em escala menor.
   Filtre de saída: fora marcas de concorrentes, fora dificuldade muito
   acima da autoridade do site, fora o irrelevante para a oferta.
3. **Agrupar keywords em tópicos antes de julgar.** Keywords que dividem o
   mesmo tema-pai e a mesma SERP são UM gap de tópico, não dez briefs.
   Critério: se duas keywords retornam praticamente as mesmas páginas,
   elas pedem a mesma página/seção.
4. **Fazer a comparação estrutural página a página (camada de tópico).**
   Para sua página e cada concorrente no mesmo tema, inventarie: seções/
   subtítulos, perguntas respondidas (incl. People Also Ask da SERP),
   profundidade por seção, formatos (tabela, passo a passo, vídeo,
   calculadora, FAQ). Marque: o que todos têm e você não (gap provável),
   o que só um tem (pode ser diferencial dele ou ruído), o que você tem e
   eles não (seu diferencial — proteger, não apagar numa reescrita).
5. **Fazer a camada de prova/qualidade (E-E-A-T).** Para cada página,
   registre as provas presentes: dados originais ou fonte primária citada,
   exemplo real/caso, experiência de primeira mão demonstrada, autor
   identificado e qualificado, data/atualização, mídia própria (foto,
   print, vídeo), depoimento verificável. Gap de prova = concorrente
   sustenta a afirmação com evidência e a sua página só afirma.
6. **Classificar cada achado nos três tipos e dois níveis** (ver Método):
   keyword/tópico/prova × domínio (você não tem nada sobre o tema) /
   página (você tem a página, mas ela é mais fraca). A classificação decide
   a ação: domínio → página nova; página → expandir/melhorar a existente.
7. **Priorizar.** Pontue cada gap por: nº de concorrentes que cobrem (2+
   é sinal forte), aderência à oferta e à conversão, esforço estimado e
   viabilidade na SERP (tipo de página que ranqueia é um que você pode
   produzir?). Critério de corte: gap sem aderência comercial sai, por
   maior que seja o volume.
8. **Entregar tabela + top 5 + descartes**, cada item com ação e dono
   sugerido (redação, produto, design) quando aplicável.

## Método e frameworks

### Os três tipos de gap (não confundir)

- **Gap de keyword:** termo concreto que concorrentes ranqueiam e você
  não (ou ranqueia muito abaixo). É o dado bruto das ferramentas.
- **Gap de tópico:** tema/subtema inteiro ausente ou raso na sua página —
  a keyword gap agrupada e lida editorialmente. É onde mora a decisão.
- **Gap de prova/qualidade:** a página cobre o tópico, mas sem a evidência
  que sustenta confiança: sem dados, sem exemplo, sem experiência real,
  sem autor. Ferramenta nenhuma mede isso; só a leitura comparada mede.

### Os dois níveis (Ahrefs)

- **Domain-level:** concorrente tem conteúdo sobre um tema e você não
  tem nada → candidato a página nova.
- **Page-level:** ambos têm página do tema, mas a dele ranqueia para mais
  keywords por ir mais fundo → candidato a expansão da sua página.

### Semrush Keyword Gap — vocabulário das interseções

Missing = todos os concorrentes ranqueiam, você não. Weak = todos
ranqueiam e você está abaixo de todos. Untapped = ao menos um ranqueia,
você não. Shared/Strong/Unique completam o mapa (onde você já ganha).
Missing e Weak são o ponto de partida; Untapped é o garimpo mais ruidoso.

### E-E-A-T como régua de prova

Nas diretrizes do Google, E-E-A-T é Experience (experiência de primeira
mão), Expertise (conhecimento), Authoritativeness (ser fonte reconhecida)
e Trust (confiabilidade — o elemento central). O Google afirma que E-E-A-T
não é um fator de ranking direto, mas seus sistemas buscam sinais que se
alinham a ele, e a página oficial de "conteúdo útil e people-first" pede:
informação original, autoria transparente, evidência da expertise e
demonstração de experiência real (ter usado o produto, visitado o lugar).
Na prática desta skill: ao fechar um gap de tópico, feche junto o de prova
— seção nova sem prova nova é gap pela metade.

## Fontes

Nota de acesso (2026-11-29): as buscas retornaram o conteúdo destas fontes
com URLs completas; a abertura individual de páginas foi bloqueada por
rate-limit (429) do serviço de navegação nesta execução — URLs abaixo são
exatamente as retornadas pelas buscas, sem edição.

1. Ahrefs Blog — How to Do a Content Gap Analysis [With Template] (domain-level vs page-level, Competitive Analysis, interseções): https://ahrefs.com/blog/content-gap-analysis/
2. Ahrefs — Content Gap Analysis (glossário): https://ahrefs.com/seo/glossary/content-gap-analysis
3. Semrush Blog — Keyword Gap Analysis: What It Is & How to Do It (Missing, Weak, Untapped): https://www.semrush.com/blog/keyword-gap-analysis/
4. Semrush Knowledge Base — How to use Keyword Gap? (definições das interseções Shared/Missing/Weak/Strong/Untapped/Unique): https://www.semrush.com/kb/28-keyword-gap?ref=4694120180
5. Google Search Central — Creating helpful, reliable, people-first content (originalidade, expertise, experiência de primeira mão): https://developers.google.com/search/docs/fundamentals/creating-helpful-content
6. Google Search Central Blog — E-A-T gets an extra E for Experience: https://developers.google.com/search/blog/2022/12/google-raters-guidelines-e-e-a-t

## Exemplo trabalhado

Negócio do Felipe: Olympus Adventures — página de venda do workbook
infantil em inglês "Zeus and the First Spark" vs. páginas de workbooks
concorrentes. Comparação estrutural hipotética de método (o que procurar):

- Gap de tópico (página): concorrentes mostram página por página do miolo
  (amostra das atividades) e a sua só mostra a capa → ação: seção de
  amostra com páginas reais.
- Gap de pergunta: SERP e concorrentes respondem "para que idade é?" e
  "é imprimível ou físico?" e a sua não → ação: FAQ com idade (5 anos) e
  formato, sem inventar especificação não decidida.
- Gap de prova: concorrentes exibem foto do workbook impresso em uso por
  criança e depoimento de pai/mãe; a sua só tem arte digital → ação:
  produzir prova real após a prova física (Gate 2), nunca depoimento
  fabricado.

## Ferramentas e permissões

Ferramentas de SEO (Ahrefs Content Gap, Semrush Keyword Gap, Google Search Console) são opcionais e só são usadas nas contas/exportações que o Felipe fornecer ou autorizar; sem elas, vale o método manual (leitura das páginas e da SERP pública via navegador). A skill só lê e compara conteúdo público ou fornecido: não publica, não edita páginas do site e não compra ferramenta/assinatura — qualquer dessas ações é separada e exige autorização explícita.

## Limites e riscos

- Gap ≠ obrigação: concorrente pode ranquear por autoridade de domínio,
  não pela seção que você atribuiu ao sucesso dele. Correlação, não causa.
- Dados de ferramenta são estimativas de terceiros (volume, dificuldade,
  posições) e variam entre Ahrefs e Semrush; trate como sinal, não fato.
- Copiar a estrutura alheia sem valor próprio viola a régua people-first
  do Google e apaga seu diferencial (etapa 4 manda protegê-lo).
- Prova fabricada (depoimento, número, caso inventado) é proibida nesta
  skill: gap de prova se fecha com evidência real ou fica declarado aberto.
- Páginas em outro idioma/mercado: gaps podem refletir diferenças de
  público, não falhas suas. Validar aderência antes de agir.

## Critérios de aceite

- [ ] Concorrentes são rivais de busca comparáveis (2–5), sem gigantes genéricos.
- [ ] Cada gap classificado por tipo (keyword/tópico/prova) e nível (domínio/página).
- [ ] Cada gap com evidência concreta do que o concorrente tem e você não.
- [ ] Cada gap com ação definida; descartes registrados com motivo.
- [ ] Top 5 priorizado por aderência e viabilidade, não só por volume.
- [ ] Nenhuma recomendação de prova que exija inventar dado ou depoimento.

## Evidências e testes

TESTED em 2026-12-08 pelo programa horário — método manual completo (etapas 1–8, sem Ahrefs/Semrush) aplicado à página de venda ainda não publicada do Book 01 do Olympus Adventures contra 3 concorrentes reais comparáveis coletados ao vivo (Baby Zeus/ChatStick no Google Play, Greek Mythology for Kids de Matt Clayton via resenha Cambridge/Journal of Classics Teaching, Greek Legends For Kids/History Brought Alive na Amazon; Greeking Out/NatGeo descartado como marca inalcançável): 10 gaps classificados tipo×nível com evidência, ação e prioridade, Top 5 por aderência/viabilidade, 5 descartes com motivo, gaps de prova (formato e prova física) condicionados a decisão/prova real sem nada fabricado — QC por script 12/12. Entregável: ~/workspace/skill-testing/find-content-gaps-test/GAPS.md; relatório: ~/workspace/skill-testing/find-content-gaps-test/REPORT.md

**Changelog:** 2026-12-03 — auditoria estrutural (lote 6): adicionada a seção Ferramentas e permissões (única lacuna contra o SKILL MODE); demais seções conferidas e íntegras. Versão 1.0.0 → 1.0.1.
