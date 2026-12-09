# SKILL-HERMES-MKT-003 — Analyze Competitor Messaging

- **ID:** SKILL-HERMES-MKT-003
- **Versão:** 1.0.1 (2026-12-03)
- **Status:** TESTED (2026-12-08 — executada em tarefa real com evidência registrada; ver Evidências e testes)
- **Fonte:** prompt nº 3 de Chase Dimond, "30 Marketing ChatGPT Prompts" (Threads, 28/11/2026) — usado só como TEMA. Método construído por pesquisa própria (fontes citadas na seção Fontes).
- **Origem:** encomenda do Felipe (2026-11-29) via Radar Skill Factory: transformar os 30 prompts em skills com método pesquisado.

## Propósito

Comparar a mensagem de concorrentes a partir das páginas e anúncios reais deles — não de memória ou de resumos de terceiros — e identificar os gaps que nenhum deles está ocupando: promessas repetidas por todos (e portanto invisíveis), provas que faltam, valores que clientes elogiam/reclamam nas reviews e nenhuma headline reivindica, e alternativas reais do cliente que a mensagem ignora. A entrega termina em implicações para a oferta do Felipe, separando o que é fato observado, inferência e recomendação.

## Quando usar

- Antes de escrever ou reescrever headline, página de vendas, pitch ou campanha.
- Ao entrar num mercado com 2–6 concorrentes diretos identificáveis.
- Quando a suspeita é "todo mundo fala a mesma coisa" e é preciso provar onde está a repetição.
- Para preparar um exercício de posicionamento (Dunford) com material de campo.
- Para auditar a própria mensagem contra o campo competitivo.

## Quando NÃO usar

- Para perfil completo de concorrente (preço, operação, funding, produto) — esta skill cobre mensagem e posicionamento percebido, não inteligência competitiva total.
- Para descobrir dores do público sem recorte competitivo — use a SKILL-HERMES-MKT-001.
- Para decidir lacuna de mercado/oferta nova — use a SKILL-HERMES-MKT-002; aqui a lacuna é de mensagem e de valor reivindicado.
- Com base em páginas que você não abriu: sem URL acessada e trecho registrado, não há análise — declare o bloqueio.
- Para copiar criativo, claim ou texto de concorrente: a skill extrai ângulos e estruturas; claim alheio não vira claim próprio sem prova própria.

## Entradas

- **Obrigatórias:** lista de concorrentes (2–6) com URLs das páginas principais (home, página de vendas/produto, pricing quando houver); a oferta do Felipe para contraste (ou a indicação "ainda sem oferta — só mapear o campo").
- **Recomendadas:** páginas do Facebook/Instagram dos concorrentes (para a Meta Ad Library); onde estão as reviews deles (G2, Capterra, Amazon, App Store, Google, Trustpilot); segmento-alvo de cada um, se conhecido.
- **Opcionais:** período de interesse dos anúncios; mercados/países (a Ad Library é filtrada por país); palavras-chave da categoria.
- Se algum concorrente não tiver página acessível, registre a ausência e siga com os demais — não preencha com suposição.

## Saídas

1. Matriz de mensagem por concorrente: categoria declarada, promessa central (headline literal), promessas secundárias, provas apresentadas, público implícito, tom, chamada para ação — cada célula com o trecho/URL de onde saiu.
2. Mapa Dunford do campo: alternativas competitivas que os clientes realmente têm, atributos reivindicados por cada um, valor prometido e quais atributos são únicos de verdade vs. reivindicados por todos.
3. Análise de anúncios ativos (Meta Ad Library): ângulos em uso, há quanto tempo cada criativo roda, formatos e o que a biblioteca não mostra.
4. Mineração de reviews dos concorrentes: elogios recorrentes (= valor percebido real) e reclamações recorrentes (= gap explorável), com citações.
5. Lista de gaps de mensagem priorizada + implicações: 3–5 territórios de mensagem livres ou mal defendidos, com o risco de cada um (fácil de copiar, exige prova que ainda não temos, etc.).

## Procedimento

1. **Congelar o corpus.** Abra cada página indicada e registre: URL, data de acesso, headline e subheadline literais, promessa principal, bullets de benefício, provas (números, depoimentos, logos, garantias), preço/âncora se visível e CTA. Critério: toda afirmação da matriz precisa apontar para um trecho registrado; o que não foi visto não entra.
2. **Extrair a hierarquia de mensagem de cada concorrente.** Classifique em 3 níveis: (a) promessa — o resultado grande prometido; (b) diferenciais — por que ele, e não outro; (c) provas — evidência de que a promessa é verdade. Marque desbalanceamentos: promessa sem prova, diferencial que é na verdade requisito da categoria, prova forte escondida no fim da página. Critério: cite literalmente pelo menos a promessa de cada concorrente.
3. **Separar posicionamento de mensagem.** Anote a categoria que cada concorrente declara ("somos um X para Y") e o contexto que ela cria: contra quem ele passa a ser comparado, o que se presume que ele tem e quanto deveria custar. Concorrente na categoria errada compete contra o líder errado — isso é um achado, não um detalhe.
4. **Rodar a sequência de Dunford sobre o campo.** (a) Alternativas competitivas: o que o cliente faria se nenhum desses existisse — inclua planilha/processo manual, contratar alguém, concorrente indireto e não fazer nada. (b) Atributos únicos: para cada concorrente, o que ele tem que as alternativas não têm — teste cada "único" contra os demais; se dois reivindicam o mesmo, não é único, é disputa. (c) Valor: traduza cada atributo em benefício concreto ("e daí?" até chegar num resultado que o cliente valoriza). (d) Quem se importa muito: características de quem mais valoriza esse valor. (e) Categoria: o enquadramento que torna o valor óbvio. Critério: atributo sem valor traduzido não entra no mapa final.
5. **Levantar os anúncios ativos na Meta Ad Library.** Para cada concorrente: acesse facebook.com/ads/library, selecione o país do mercado, busque pela Página (não só por palavra-chave), registre nº de anúncios ativos, data de início dos mais antigos, ângulos/hooks recorrentes, formatos e CTA. Interprete duração como sinal fraco de que o criativo "segura" — nunca como prova de desempenho. Registre explicitamente o que a biblioteca não mostra para anúncios comerciais comuns: gasto, alcance, conversão (ver Método).
6. **Minerar as reviews dos concorrentes.** Colete reviews recentes (priorize extremos informativos e reviews longas com história) na plataforma adequada ao setor. Extraia dois baldes: elogios recorrentes — o valor que o cliente percebe de verdade, às vezes diferente do que a headline vende; reclamações recorrentes — dor repetida que nenhuma mensagem do campo endereça. Mantenha citações literais com fonte. Critério mínimo: 15–20 reviews por concorrente principal, ou declare a limitação.
7. **Montar o mapa de convergência.** Cruze matriz (passo 2), Dunford (passo 4), anúncios (passo 5) e reviews (passo 6). Liste: promessas ditas por ≥3 concorrentes (= ruído de categoria, não diferencial), provas que todos usam, valores elogiados nas reviews que ninguém reivindica na headline, reclamações repetidas que ninguém responde, alternativas reais (passo 4a) que nenhuma mensagem menciona.
8. **Formular os gaps.** Gap válido precisa de 3 pernas: (i) está ausente ou fraco na mensagem observada; (ii) importa para o cliente (evidência de review, dor ou valor); (iii) a oferta do Felipe pode reivindicá-lo com prova — ou a entrega diz claramente que a prova ainda precisa ser construída. Gap sem a perna (iii) vira "território a construir", não recomendação imediata.
9. **Priorizar e recomendar.** Ordene os gaps por força da evidência × defensabilidade × distância da promessa atual do Felipe. Para cada um dos 3–5 finais: território em 1 frase, promessa-modelo (rascunho, marcada como rascunho), prova necessária e primeiro teste sugerido (headline, anúncio ou conversa de venda).
10. **Separar fato, inferência e recomendação na entrega.** Fato = trecho observado com URL. Inferência = leitura sua a partir de ≥2 fatos. Recomendação = o que fazer com isso. Misturar os três sem rótulo reprova a entrega.

## Método e frameworks

### Posicionamento segundo April Dunford (Obviously Awesome)

Dunford define posicionamento como definir como o produto é líder em entregar algo que um conjunto bem definido de clientes valoriza muito — e insiste que posicionamento não é mensagem, tagline nem história de marca: é o contexto que faz o valor ser entendido [1]. A categoria escolhida dispara presunções: dizer "somos um CRM" faz o cliente presumir concorrentes (o líder da categoria), funcionalidades e faixa de preço antes de ler o resto [1]. Por isso esta skill lê a categoria declarada de cada concorrente como dado estratégico, não como rótulo.

Os cinco componentes, trabalhados nesta ordem porque cada um depende do anterior: (1) alternativas competitivas — o que o cliente faria se a solução não existisse; (2) atributos únicos/diferenciados; (3) valor (e prova) que esses atributos geram; (4) características do mercado-alvo que mais se importa com esse valor; (5) categoria de mercado que torna o valor óbvio — mais, como bônus, tendências relevantes [1][3]. A ordem é o método: atributo só é "único" em relação às alternativas reais, e valor só existe como consequência de atributo de verdade [1].

Duas consequências práticas para análise de concorrentes. Primeira: alternativas incluem "contratar um estagiário", "usar uma planilha" e "sofrer com o problema e não fazer nada" — concorrente de mensagem não é só a empresa parecida [3]. Segunda: no exercício de posicionamento, Dunford manda abandonar a bagagem histórica (a categoria onde o produto nasceu) e isolar a unicidade antes de julgar valor; empresas presas à categoria de origem acabam comparadas ao líder errado, com seu diferencial tratado como acessório [2]. Ao analisar um concorrente, pergunte se ele está preso à própria categoria de origem — é um gap clássico.

Sobre declaração de posicionamento pronta: Dunford considera o template de preencher lacunas inútil e perigoso, porque presume uma única resposta e dá falsa sensação de trabalho concluído [2]. Esta skill, coerentemente, não entrega "positioning statement" de concorrente; entrega os componentes observados.

### Hierarquia de mensagem: promessa → diferenciais → provas

Camada operacional desta skill para ler qualquer página: toda mensagem se decompõe em promessa (resultado), diferenciais (por que este fornecedor) e provas (por que acreditar). A leitura cruzada com Dunford é direta: promessa corresponde ao valor, diferenciais aos atributos únicos e provas são o que sustenta o componente "valor (e prova)" [3]. Gap típico detectável só com essa lente: concorrente com atributo único real cuja promessa genérica o esconde — ele tem o diferencial e não o reivindica.

### Meta Ad Library como fonte primária de anúncios

A Meta Ad Library (facebook.com/ads/library) é a base pública e gratuita da Meta com os anúncios ativos nas tecnologias Meta; qualquer pessoa pode buscar sem login em conta de anúncios, por anunciante/Página ou palavra-chave, filtrando por país e categoria [4]. Cada registro mostra criativo (inclusive versões), Página anunciante, data de início, plataformas e ID da biblioteca [4]. Limites que mudam a interpretação: anúncios comerciais comuns fora da UE/Reino Unido somem da biblioteca quando param de rodar (é um retrato ao vivo, não um arquivo); gasto e faixas de impressão só aparecem para anúncios de temas sociais, eleições ou política, arquivados por 7 anos; anúncios entregues na UE ficam 1 ano após a última impressão; conversão, CTR e ROAS nunca aparecem [4]. Logo: longevidade de criativo é indício, volume de anúncios pode ser só teste barato, e ausência na biblioteca não prova ausência de publicidade (outra Página, outro país, outro canal).

### Mineração de reviews de concorrentes

Reviews são a única fonte desta skill em que o cliente fala sem ser perguntado pela empresa. A prática de Voice of Customer documenta o que cada fonte entrega: G2/Capterra concentram avaliação de quem pagou por software/serviço, com extremos (1 e 5 estrelas) mais informativos que o meio; Amazon concentra linguagem emocional pós-uso; Reddit/fóruns concentram reclamação e recomendação entre pares [5]. Para mensagem, a leitura é invertida em relação à venda: elogio recorrente revela o valor percebido que a headline deveria reivindicar; reclamação recorrente revela a objeção que nenhuma headline está respondendo. Frequência conta fontes independentes, e citação se mantém literal.

## Template da matriz de mensagem (uma linha por concorrente, sem célula vazia sem explicação)

| Campo | Concorrente A | Concorrente B | Concorrente C | Nossa oferta |
|---|---|---|---|---|
| Categoria declarada (literal) |  |  |  |  |
| Promessa central (headline literal) |  |  |  |  |
| Promessas secundárias |  |  |  |  |
| Diferenciais reivindicados |  |  |  |  |
| Provas exibidas (nº, depoimento, garantia, logo) |  |  |  |  |
| Público implícito |  |  |  |  |
| CTA principal |  |  |  |  |
| Ângulo dominante nos anúncios ativos |  |  |  |  |
| Elogio recorrente nas reviews |  |  |  |  |
| Reclamação recorrente nas reviews |  |  |  |  |
| URL + data da coleta |  |  |  |  |

Regra da matriz: se um campo não existe na página (ex.: nenhuma prova), escreva "ausente — verificado em [URL] em [data]". Ausência registrada é dado; célula em branco é trabalho incompleto.

## Ficha de leitura Dunford por concorrente

1. Alternativas reais dos clientes dele (incluir manual, interno, indireto e nada): __
2. Atributos que ele reivindica como únicos: __ → teste de unicidade: quem mais reivindica o mesmo? __
3. Valor traduzido de cada atributo ("e daí?" até o resultado): __
4. Quem se importa muito com esse valor (característica identificável, não "empresas médias"): __
5. Categoria declarada e presunções que ela dispara (líder presumido, features presumidas, preço presumido): __
6. Ele está preso à categoria de origem? (o diferencial real aparece como acessório de outra categoria?) __
7. Tendência que ele usa como urgência — e se a ligação com o produto é clara ou forçada: __

## Ficha da Meta Ad Library (uma por concorrente)

- Página buscada (nome exato) e país selecionado: __
- Data da consulta: __ · Anúncios ativos encontrados: __
- Anúncio mais antigo ainda ativo (data de início + ID da biblioteca): __
- Ângulos/hooks que se repetem (listar com 1 exemplo de texto de cada): __
- Formatos (imagem/vídeo/carrossel) e CTA dos anúncios: __
- O que NÃO foi concluído (obrigatório): sem gasto, alcance ou conversão para anúncios comerciais comuns [4]; longevidade tratada apenas como indício fraco.

## Como classificar um gap (rubrica)

- **Força da evidência:** forte = aparece em reviews + mensagem (ausência) + anúncios (ausência); média = 2 das 3 fontes; fraca = 1 fonte só (não recomendar como território principal).
- **Defensabilidade:** alta = exige processo/prova que concorrente não copia em 1 semana; baixa = é só uma frase melhor (útil, mas rotule como vantagem temporária).
- **Custo de ocupar:** já temos a prova / prova construível em ≤30 dias / prova exige operação nova. Só os dois primeiros viram recomendação imediata.
- Gap final = evidência (forte ou média) + defensabilidade declarada + custo de ocupar declarado. Sem rubrica preenchida, o gap não entra na lista final.

## Erros comuns e correção

- **Analisar de memória ou de artigo de terceiros:** volte ao corpus; página não aberta não existe para esta skill.
- **Tratar todo concorrente direto como alternativa:** inclua o "fazer na mão" e o "não fazer nada" de Dunford [3] — muitas mensagens perdem para o nada, não para outra empresa.
- **Confundir requisito de categoria com diferencial:** se todos têm/reivindicam, é custo de entrada, não posicionamento.
- **Ler Ad Library como relatório de performance:** ver limites na seção Método; não afirme ROAS, gasto ou "anúncio vencedor".
- **Gap sem prova possível:** reclassifique como "território a construir" e proponha a construção da prova antes da promessa.
- **Recomendação disfarçada de fato:** rotule fato, inferência e recomendação até o fim da entrega.

## Ferramentas/permissões

- Navegador/leitura de páginas públicas dos concorrentes e Meta Ad Library (facebook.com/ads/library) — apenas conteúdo público, sem login em contas de terceiros.
- Plataformas de reviews públicas (G2, Capterra, Amazon, App Store, Google, Trustpilot) nos termos de uso de cada uma; sem reproduzir dados pessoais de avaliadores.
- Nenhuma ferramenta paga nem escrita em sistemas externos; a entrega é um documento de análise.

## Fontes

1. April Dunford — A Quickstart Guide to Positioning (ideias de Obviously Awesome) — https://www.aprildunford.com/post/a-quickstart-guide-to-positioning?ref=productmarketingalliance.com
2. April Dunford — A Product Positioning Exercise — https://www.aprildunford.com/post/a-product-positioning-exercise
3. Nat Eliason — Obviously Awesome by April Dunford: Notes and Review (componentes e passos do método) — https://www.nateliason.com/notes/obviously-awesome-april-dunford
4. PandaWM — Facebook Ads Library: How to Search and Use It (2026) (guia baseado nas fontes oficiais da Meta — Business Help Center e Transparency Center — consultadas em 28/10/2026) — https://www.pandawm.com/blog/facebook-ads-library-how-to-use-what-it-shows-en.html
5. Brevvi — Voice of Customer Examples: 7 Sources for Finding Customer Language — https://brevvi.ai/blog/where-to-find-customer-language

## Exemplo trabalhado

**Pedido:** comparar a mensagem de empresas de limpeza de turnover de STR em Miami para posicionar a oferta do Felipe.

- Corpus: home + página de serviço de 3 empresas locais; Páginas delas na Ad Library (país: Estados Unidos); reviews do Google dessas empresas.
- Leitura típica que o método força (a confirmar no corpus real): todas prometem a mesma coisa no nível da promessa ("limpeza profissional para Airbnb, rápida e confiável") — convergência; os diferenciais citados são requisitos da categoria (equipe uniformizada, produtos inclusos); as provas são fracas (estrelas sem número de turnovers, depoimentos sem nome/bairro).
- Reviews (a minerar): elogio recorrente provável a pontualidade; reclamação recorrente provável a "disseram que limparam e o hóspede achou cabelo/louça" — valor real (confiança verificável) que nenhuma headline reivindica.
- Gap no formato da skill: território "prontidão provada, não prometida" — promessa-modelo (rascunho): relatório com fotos por cômodo e garantia de retorno antes do check-in; prova necessária: processo de checklist + fotos operando em pilotos reais; alternativa ignorada por todos: o anfitrião limpar ele mesmo ou depender de faxineira avulsa — a mensagem deveria vender contra o risco dessa alternativa, não só contra outras empresas.

Nota: exemplo de formato e de raciocínio; promessas, reviews e anúncios reais devem vir do corpus coletado no caso concreto.

## Limites e riscos

- Página muda e anúncio sai do ar: registre data de acesso e, quando possível, o ID da biblioteca do anúncio; conclusões valem para a data da coleta.
- Mensagem pública não é estratégia interna: concorrente pode vender bem com mensagem fraca (canal, relacionamento, preço). Não infira desempenho de negócio a partir de copy.
- Ad Library não mostra gasto nem resultado de anúncio comercial: proibido afirmar que um anúncio "funciona" só porque está ativo há meses — é indício fraco, rotule como tal.
- Reviews têm viés de extremo e de plataforma; reclamação recorrente é sinal de mensagem/oferta, não veredito sobre a empresa.
- Não copie claims, números ou criativos de concorrentes. Se um gap exigir uma prova que o Felipe ainda não tem, a recomendação é construir a prova, não anunciar antes.
- Respeite termos de uso das plataformas na coleta e não reproduza dados pessoais de avaliadores nas entregas.

## Critérios de aceite

- [ ] Corpus registrado com URL e data para cada concorrente; nenhuma célula da matriz sem trecho-fonte.
- [ ] Promessa de cada concorrente citada literalmente e classificada na hierarquia promessa/diferenciais/provas.
- [ ] Sequência de Dunford completa, incluindo alternativas não-comerciais e "não fazer nada".
- [ ] Ad Library consultada por Página e país corretos, com limites da ferramenta declarados na análise.
- [ ] Reviews mineradas nos dois baldes (elogios/reclamações recorrentes) com citações literais.
- [ ] Cada gap com as 3 pernas: ausência observada, importância evidenciada e prova própria existente (ou plano para construí-la).
- [ ] Fato, inferência e recomendação rotulados e separados na entrega.

## Evidências e testes

TESTED em 2026-12-08 — caso real do Felipe (turnover STR Miami): corpus primário de 3 concorrentes (Clearline Works, Vacation Home Help, Clean & Collected) com headlines literais, matriz completa, Dunford com alternativas não-comerciais, Meta Ad Library ao vivo (VHH 4 ativos desde 2026-11-01; demais 0), reviews VHH via Trustindex com citações e limitação declarada p/ os demais, convergência e 3 gaps com rubrica — Gap 1 'garantia do check-in' como território a construir; QC 6/7 PASS + 1 parcial declarado conforme o critério da skill — ~/workspace/skill-testing/analyze-competitor-messaging-test/REPORT.md + ANALYSIS.md

---

### Changelog
- 2026-12-03 — Auto-auditoria lote 1: adicionada a seção Ferramentas/permissões (única lacuna SKILL MODE); demais seções conferidas e íntegras. Versão 1.0.0 → 1.0.1. Status segue DOCUMENTED.
