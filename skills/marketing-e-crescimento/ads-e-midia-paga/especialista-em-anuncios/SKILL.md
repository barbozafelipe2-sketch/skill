# Especialista em Anúncios — SKILL-HERMES-MKT-032

- **ID:** SKILL-HERMES-MKT-032
- **Status:** DOCUMENTED (criada em 2026-12-08 a pedido do Felipe; homologação no primeiro ciclo real — ver Critérios de homologação)
- **Versão:** 1.0
- **Ideia central:** esta skill é o **orquestrador** da família de anúncios do Felipe: ela decide *onde* anunciar (mapa de tipos), *com que evidência* (pesquisa de marketing e tendência) e *como provar que funciona* (plano + teste disciplinado) — e roteia cada etapa para a skill especializada certa. Ela não duplica nenhuma skill da família; ela sequencia todas.

## Quando usar

- Felipe pede campanha paga nova, em qualquer plataforma, ou "anúncios" sem plataforma definida.
- É preciso escolher entre plataformas/formatos para uma oferta (ticket, público e criativo disponíveis).
- Uma frente dele (Hercules Hub, Olympus Adventures, oferta de Miami/STR, Blue Blood) vai entrar em mídia paga pela primeira vez ou trocar de canal.
- Revisão periódica de onde o dinheiro de mídia está e se o mix continua fazendo sentido.

## Quando NÃO usar

- Criar um anúncio em vídeo específico → `anuncios-em-video` (SKILL-HERMES-VID-003).
- Diagnosticar anúncio que já roda mal → `fix-underperforming-ad` (SKILL-HERMES-MKT-017).
- Rodar campanha Meta com Gate 2 do Olympus Adventures já aprovado → `meta-ads` (SKILL-SL-054), que esta skill invoca na etapa de execução.
- Copy orgânica, posts e conteúdo não pago → fora do escopo (skills de social/conteúdo).

## Entradas

- Oferta concreta: o que vende, preço/ticket, margem ou CPA máximo tolerável, quem compra.
- Ativos disponíveis: criativos existentes (ou capacidade de produzir), página de destino, base de medição instalada (pixel/tag/eventos) — sem medição, o plano começa por ela.
- Orçamento total de teste e prazo — sem esses dois números, o plano sai marcado como RASCUNHO com os campos em aberto; nada é inventado.

## Saídas

- **Mapa de decisão**: plataformas/formatos escolhidos e descartados, com o porquê de cada um (critérios da seção 1).
- **Dossiê de pesquisa**: concorrentes (anúncios reais observados), dores/objeções com lastro, sinais de tendência com data e fonte.
- **Plano de campanha**: objetivo → público → ângulo → criativo → divisão de orçamento → convenção de nome/tracking → kill rules escritas ANTES do lançamento.
- **Desenho de teste + log de testes**: hipótese, variável única, janela, métrica de decisão e critério de parada por teste; o log é artefato permanente do projeto.

## A família que esta skill orquestra

| Etapa | Skill | ID |
|---|---|---|
| Avatar do comprador | `build-customer-avatar` | SKILL-HERMES-MKT-004 |
| Posicionamento da marca | `clarify-brand-positioning` | SKILL-HERMES-MKT-010 |
| Dores do público | `find-customer-pain-points` | SKILL-HERMES-MKT-001 |
| Objeções de compra | `find-buying-objections` | SKILL-HERMES-MKT-005 |
| Mensagem dos concorrentes | `analyze-competitor-messaging` | SKILL-HERMES-MKT-003 |
| Ângulos de anúncio | `find-ad-angles` | SKILL-HERMES-MKT-016 |
| CTAs | `create-ctas` | SKILL-HERMES-MKT-015 |
| Criativo em vídeo | `anuncios-em-video` | SKILL-HERMES-VID-003 |
| Retargeting | `create-retargeting-ads` | SKILL-HERMES-MKT-018 |
| Execução Meta (pós-Gate 2) | `meta-ads` | SKILL-SL-054 |
| Desenho/leitura de A/B | `ab-testing` | (instalada, sem ID Hermes) |
| Diagnóstico de anúncio fraco | `fix-underperforming-ad` | SKILL-HERMES-MKT-017 |
| Leitura de dados | `analyze-marketing-data` | SKILL-HERMES-MKT-028 |

Sequência padrão: avatar + posicionamento → dores + objeções → concorrentes → ângulos → criativo/CTA → plano → teste → leitura → diagnóstico/escala.

---

## 1. Mapa de tipos de anúncio

> **Revisado em: 2026-12-08** (pesquisa web datada; fontes no fim do arquivo).
> **Gatilho de revisão:** reler esta seção a cada trimestre, ou imediatamente quando uma plataforma anunciar mudança de formato/campanha — benchmark e formato envelhecem rápido; critério de decisão envelhece devagar.

### 1.1 Como ler o mapa

Cada tipo é avaliado por **critérios de encaixe**, nunca por benchmark solto:

- **Estágio do funil**: prospecção (criar demanda) × captura (demanda existente) × retargeting × retenção.
- **Ticket e ciclo**: ticket baixo/impulso tolera leilão caro em social; ticket alto/B2B pede intenção (busca, LinkedIn) ou ciclo longo com nutrição.
- **Demanda criativa**: vídeo curto nativo (TikTok/Reels/Shorts) exige pipeline de vídeo; busca exige página e copy; CTV exige peça de TV.
- **Orçamento mínimo viável — lógica, não número mágico**: o orçamento de teste precisa comprar o **volume mínimo de decisão** definido no plano (a quantidade de conversões — ou, se o CPA esperado inviabiliza, de eventos-proxy do estágio — necessária para o critério de parada funcionar). Se o orçamento não compra esse volume, o desenho do teste muda (métrica mais acima no funil, janela maior, menos variantes), nunca se finge precisão com amostra de ruído. Recomendações de plataforma existem e são tratadas como *recomendação da plataforma, não lei*: ex. Google sugere que Demand Gen acumule ~50 conversões e orçamento ≥10× o CPA-alvo; TikTok sugere Smart+ rodando ≥7 dias com orçamento de campanha em múltiplos do CPA histórico (fontes datadas no fim).

### 1.2 Plataformas e formatos (mapa atual — fim de 2026)

**Meta (Facebook · Instagram · Threads · WhatsApp · Messenger · Audience Network)** — compra via Ads Manager; automação padrão = Advantage+.
- Formatos: feed (imagem/vídeo/carrossel), Stories, Reels, coleção, instant forms, click-to-WhatsApp/Messenger, catálogo/DPA.
- **Novo vs. mapa clássico**: anúncios no **Threads** abertos globalmente (jan/2026); **WhatsApp Status ads e Promoted Channels** lançados globalmente em 2026 (aba Atualizações, nunca dentro de conversas privadas); Advantage+ Audience substituiu na prática a segmentação detalhada manual.
- Encaixe: prospecção e retargeting de consumidor final; produto visual/demonstrável; ticket baixo a médio; também é a casa do retargeting de quem engajou em qualquer superfície Meta.

**Google (Search · YouTube · Display · Discover/Gmail · Maps · Play)** — compra via Google Ads; estrutura atual = "Power Pack".
- Tipos: **AI Max for Search** (saiu do beta; intenção sem gestão manual de palavra-chave), Search clássico (RSA sobre palavra-chave), **Performance Max** (todo o inventário Google a partir de ativos + feed), **Demand Gen** (YouTube/Discover/Gmail — substituiu as campanhas Discovery), YouTube (in-stream pulável/não-pulável, Shorts, bumper), Display responsivo, Shopping (via PMax/feed).
- **Novo**: anúncios de Search/Shopping/PMax elegíveis automaticamente dentro de **AI Overviews e AI Mode** (sem opt-out separado) — o leilão agora compete também dentro da resposta de IA.
- Encaixe: captura de demanda existente (busca = intenção declarada), e-commerce com feed, lead gen de alta intenção.

**TikTok** — In-Feed, TopView, Spark Ads (impulsionar post orgânico), Search Ads, **Smart+** (automação), **GMV Max** (TikTok Shop).
- Encaixe: prospecção com vídeo curto nativo; público jovem/descoberta; produto demonstrável em vídeo. Exige criativo nativo — anúncio "de TV" cortado não funciona aqui.
- Contexto 2026: operação americana reorganizada em joint venture de maioria americana no início de 2026, reduzindo a incerteza regulatória que pairava sobre a plataforma.

**LinkedIn** — Sponsored Content (imagem/vídeo/carrossel/documento), Sponsored Messaging/Conversation Ads, Text Ads, Lead Gen Forms.
- Encaixe: B2B, ticket alto, decisor identificável por cargo/empresa. Leilão caro por clique — só fecha com ticket e ciclo compatíveis.

**X (Twitter)** — Promoted Posts, vídeo, formatos de resposta/lead.
- Encaixe: nichos de conversa em tempo real (finanças, tech, mídia); volume e brand safety variam — testar pequeno e medir.

**Pinterest** — Pins promovidos, Shopping, vídeo/ideia pins.
- Encaixe: descoberta visual com intenção de planejamento/compra (casa, moda, eventos, DIY); ciclo de consideração longo.

**Snapchat** — Snap Ads, Story, AR Lenses patrocinadas, Dynamic Product Ads.
- Encaixe: público 13–34, câmera/AR; varejo com catálogo para público jovem.

**Reddit** — Promoted Posts (in-feed em comunidades), conversa patrocinada.
- Encaixe: comunidades de nicho com cultura própria; copy precisa soar nativa da comunidade ou é rejeitada pelo público.

**Amazon Ads** — Sponsored Products, Sponsored Brands, Sponsored Display, Amazon DSP (inclui CTV/Prime Video).
- Encaixe: quem vende dentro da Amazon (intenção de compra no ponto de venda) e retail media em geral — segmento entre os que mais crescem (Walmart Connect é o paralelo fora da Amazon).

**Apple Search Ads (App Store)** — Today tab, Search tab, resultados de busca, páginas de produto.
- Encaixe: apps — captura de intenção de instalação no momento da busca na loja.

**Microsoft Advertising** — Search (Bing), Audience Network, Performance Max próprio.
- Encaixe: alcance incremental de busca, público desktop/profissional; normalmente entra como extensão do Google, não como canal primário.

**Nativa (Taboola · Outbrain · MGID)** — widgets de "conteúdo recomendado" em portais de notícia.
- Encaixe: advertorial/conteúdo educativo para ticket médio, públicos mais velhos leitores de portal; exige página de conteúdo, não página de produto direta.

**Programática / Display (DSPs: The Trade Desk, DV360, Amazon DSP)** — display, vídeo online, áudio e DOOH comprados por leilão em inventário aberto.
- Encaixe: escala e cobertura fora dos jardins murados, com segmentação por dados; exige volume e gestão — raramente é o primeiro canal de um negócio pequeno.

**CTV / OTT** — anúncios em streaming (via DSPs, Amazon DSP/Prime Video, inventário das plataformas de streaming), formatos interativos (QR code, pause ads, shoppable).
- Encaixe: impacto de TV com segmentação digital; ticket e awareness; medição é por household/modelada — critério de sucesso diferente do clique.

**Áudio / Podcast** — spots e host-read em podcasts, streaming de música (ex.: Spotify), rádio digital — compra direta ou programática.
- Encaixe: atenção em contexto sem tela, nichos de podcast com host de confiança; medição por alcance e lift, não por clique.

**DOOH programático** — painéis digitais (rua, trânsito, aeroportos, shoppings, academias) comprados via DSP, com gatilhos por horário/local/contexto.
- Encaixe: presença local e reforço geográfico (ex.: entorno de um negócio físico); combina com campanha local em Meta/Google.

**Emergente — anúncios dentro de assistentes de IA**: placements patrocinados dentro de respostas conversacionais (ex.: testes de ads no ChatGPT, citados em guias de plataformas de 2026) e a elegibilidade automática em AI Overviews/AI Mode do Google. Tratar como **território de observação**: registrar no dossiê de tendência, não planejar orçamento sobre formato sem acesso, preço e medição públicos confirmados.

### 1.3 Regra de escolha (resumo operacional)

1. Há demanda existente pesquisável? → busca (Google/Microsoft/Amazon/Apple) captura.
2. Não há demanda, mas o produto se demonstra? → Meta/TikTok criam demanda; Pinterest se a compra é planejada visualmente.
3. Decisor é profissional identificável e o ticket paga o clique caro? → LinkedIn.
4. Já há tráfego/engajamento sem conversão? → retargeting (Meta/Google) antes de qualquer prospecção nova.
5. Escala e cobertura além disso → programática/CTV/DOOH entram por último e com medição própria.

---

## 2. Pesquisa de marketing e tendência (protocolo pré-campanha)

Nenhuma campanha nasce sem dossiê. Quatro frentes, nesta ordem:

### 2.1 Espionagem de concorrentes (anúncio real, não memória)

Ferramentas oficiais e gratuitas — **verificadas existentes nesta revisão (2026-12-08)**:

| Ferramenta | Cobre | Mostra | NÃO mostra |
|---|---|---|---|
| **Meta Ad Library** | Facebook, Instagram, Messenger, Audience Network, Threads, WhatsApp | criativo, copy, botão, link de destino, data de início, plataformas, status | gasto, impressões, segmentação e resultado de anúncios comerciais comuns |
| **Google Ads Transparency Center** | Search, YouTube, Display, Shopping, Maps, Play | criativo, formato, última data exibida, anunciante verificado e pagador | gasto, cliques, palavras-chave, lances, resultados |
| **TikTok Creative Center (Top Ads) + Ad Library** | TikTok | Top Ads = vitrine curada de anúncios autorizados, com sinais de engajamento/CTR por indústria/região; biblioteca regional (EEE/Reino Unido/Suíça) com alcance e segmentação resumidos | a conta inteira de um concorrente (Top Ads é curadoria, não arquivo completo) |
| **LinkedIn Ad Library** | LinkedIn | criativo, botão, pagador, link de destino | gasto e resultados |

Método: buscar por marca E por domínio do concorrente; registrar criativo, ângulo, oferta, página de destino e **tempo em veiculação** (anúncio velho é sinal fraco de que algo funciona — sinal, não prova: biblioteca mostra o que roda, nunca o que vendeu). A leitura de mensagem/gap sai pela `analyze-competitor-messaging` (MKT-003) sobre esse material real.

### 2.2 Dores e objeções (lastro antes de copy)

- Dores: `find-customer-pain-points` (MKT-001) — só dor com citação/comportamento observado entra no plano.
- Objeções: `find-buying-objections` (MKT-005) — objeção declarada × objeção real separadas; a resposta a cada objeção vira insumo de ângulo e de retargeting.
- Avatar e posicionamento: `build-customer-avatar` (MKT-004) e `clarify-brand-positioning` (MKT-010) fecham quem é o comprador e contra o quê ele compara — sem isso, "público" do plano é chute.

### 2.3 Sinais de tendência (com data, ou não é tendência)

- Fontes: Top Ads e relatórios de formato do TikTok Creative Center; anúncios novos/recorrentes na Meta Ad Library do setor; mudanças oficiais de plataforma (changelog/blog oficial do Google Ads, Meta for Business, TikTok for Business); guias de mercado datados.
- Um sinal só vira "tendência" no dossiê com: **o quê + onde foi observado + data + link**. "Vídeo vertical está em alta" sem evidência datada é vibes — proibido.
- Tendência orienta **o que testar**, nunca o que escalar: formato em alta entra na fila de testes com o mesmo critério de parada de qualquer hipótese.

### 2.4 Saída da pesquisa

Dossiê com três blocos rotulados: **FATO OBSERVADO** (anúncio/dado com fonte e data), **INFERÊNCIA** (o que aquilo sugere), **HIPÓTESE DE TESTE** (o que será provado ou morto na seção 4). Misturar os três blocos invalida o dossiê.

---

## 3. Plano de campanha

Estrutura obrigatória, nesta ordem — campo vazio = plano incompleto, declarado como tal:

1. **Objetivo único** por campanha (venda, lead, instalação, reserva) e a métrica que o representa no mundo real (pedido, lead qualificado), não só na plataforma.
2. **Público**: avatar (MKT-004) + estágio do funil; prospecção e retargeting são campanhas separadas, sempre.
3. **Ângulo(s)**: de `find-ad-angles` (MKT-016) — um ângulo por conjunto; ângulo é razão de compra diferente, não adjetivo trocado.
4. **Criativo**: formato por plataforma (seção 1); vídeo por `anuncios-em-video` (VID-003); CTA por `create-ctas` (MKT-015), com o nível de compromisso do estágio.
5. **Divisão de orçamento**: total de teste separado de qualquer verba de escala; dentro do teste, divisão por hipótese (não por palpite de canal) — cada hipótese recebe o volume mínimo de decisão da seção 1.1.
6. **Nome e tracking**: convenção `Projeto_Objetivo_Publico_Criativo_Data` (herdada da SKILL-SL-054), UTMs consistentes, evento de conversão testado de ponta a ponta antes do primeiro real gasto.
7. **Kill rules escritas ANTES do lançamento**: para cada hipótese — métrica, limiar, janela e ação (matar / iterar / escalar). Kill rule escrita depois que o dinheiro saiu não é kill rule, é racionalização.
8. **Aprovação**: plano inteiro sobe para o Felipe antes de qualquer gasto (ver Regras duras).

---

## 4. Teste

A disciplina que separa especialista de apostador:

1. **Uma variável por vez** — ângulo, criativo, público ou página: mudou dois, o teste não diz qual funcionou. Desenho e leitura estatística pela `ab-testing`.
2. **Janela mínima** definida no plano antes de rodar: cobre pelo menos um ciclo completo do comportamento de compra do público (inclui fim de semana quando o negócio é de fim de semana) e o volume mínimo de decisão da seção 1.1. Parar no dia 2 porque "está caro" é ler ruído.
3. **Métrica de decisão por estágio**: prospecção decide por custo/qualidade do evento do seu estágio (clique qualificado, lead, início de checkout); fundo de funil decide por pedido/lead real. Não se mata prospecção por ROAS de venda direta nem se escala retargeting por CTR bonito.
4. **Diagnóstico antes de reescrita**: anúncio fraco entra em `fix-underperforming-ad` (MKT-017) — gargalo causal primeiro (anúncio, página, oferta ou leilão), reescrita depois, atacando uma variável.
5. **Leitura de dados** por `analyze-marketing-data` (MKT-028): o que os dados mostram × o que não provam × o que verificar — antes de qualquer realocação.
6. **Log de testes permanente**: data, hipótese, variável, criativo, público, gasto, resultado **reconciliado com o mundo real** (pedidos/leads de verdade) e decisão (kill/iterate/scale). O log é do projeto, sobrevive à campanha.
7. **Escala só do que sobreviveu**: aumento gradual de orçamento sobre hipótese vencedora com resultado reconciliado — **nunca** sobre atribuição da plataforma sozinha; em divergência entre plataforma e livro de pedidos, o livro vence (regra herdada da SKILL-SL-054).

---

## 5. Regras duras (lei do Felipe — não negociáveis)

1. **Nenhuma claim sem lastro**: promessa, número, prazo, cura, renda ou resultado só entra em anúncio com prova real do produto. Claim sem prova não é "copy agressiva", é mentira com orçamento.
2. **Nenhuma fala, CTA ou peça é publicada sem aprovação do Felipe** — roteiro e claims de anúncio são aprovados por ele antes de renderizar/veicular.
3. **Olympus Adventures: nenhum CTA de compra antes do Gate 2** (prova física aprovada + checkout testado ponta a ponta). Antes disso, mídia paga do OA não roda venda — e mudança de preço/formato/fulfillment reinicia o gate.
4. **Produto infantil anuncia para o adulto comprador** (pais/avós), nunca segmentado para a criança.
5. **Política da plataforma conferida antes do lançamento**, por plataforma: categorias especiais de anúncio (moradia, emprego, crédito — relevante para a oferta de serviços locais/STR), conteúdo infantil, claims de saúde e atributos pessoais. Anúncio reprovado por política se corrige na causa, não reescrevendo a mesma claim com outras palavras.
6. **Gasto é ato externo**: lançar campanha, ativar orçamento ou escalar verba exige aprovação do Felipe por campanha. Esta skill planeja e desenha; não gasta.

## 6. Limites honestos

- **Planejar ≠ veicular**: a execução real acontece pelo conector da plataforma (hoje existe o conector `meta_ads` para Meta) ou pelo navegador com o Felipe aprovando; para as demais plataformas, esta skill entrega plano e desenho prontos para execução assistida.
- **Benchmarks envelhecem**: qualquer número de mercado citado num plano carrega fonte e data, ou é rotulado HEURÍSTICA. A seção 1 tem data de revisão e gatilho de re-checagem — plano montado sobre revisão vencida deve dizer isso.
- **Biblioteca de anúncios não mostra resultado**: concorrente rodando anúncio há meses é indício, não evidência de lucro. O dossiê separa observação de inferência exatamente por isso.
- **Automação das plataformas (Advantage+, PMax, Smart+) decide micro-otimização, não estratégia**: objetivo, oferta, ângulo, medição e kill rule continuam sendo decisão humana registrada no plano.
- **Sem medição, sem mídia**: pixel/tag/evento quebrado ou inexistente transforma qualquer teste em leitura de ruído — o plano para na etapa de medição até corrigir.

## 7. Critérios de homologação (→ TESTED)

Um ciclo real completo, ponta a ponta, para um negócio real do Felipe (ex.: Hercules Hub ou a oferta de turnover STR em Miami):

1. Dossiê de pesquisa produzido com as quatro frentes da seção 2 (anúncios reais de concorrentes com fonte/data, dores e objeções com lastro, tendência com evidência datada).
2. Plano de campanha completo na estrutura da seção 3, aprovado pelo Felipe.
3. Desenho de teste na disciplina da seção 4, com kill rules escritas antes e log de testes aberto como artefato do projeto.
4. (Veiculação e gasto, se houver, são etapa separada e dependem de aprovação específica do Felipe — a homologação desta skill é do ciclo pesquisa → plano → desenho de teste.)

## Evidências

_(vazia — nenhum ciclo executado ainda; a primeira execução real preenche esta seção e promove a skill a TESTED)_

## Fontes da revisão do mapa (2026-12-08)

- Scandiweb, "Pay-Per-Click Advertising in 2026: Platforms, Costs, and What Still Converts" — AI Overviews comprimindo CTR pago; Performance Max como padrão; participação do Google em search ads (eMarketer 2026).
- MetricFixer, "Dropshipping Advertising Strategies and Ad Formats in 2026" — recomendações de plataforma citadas (Demand Gen ~50 conversões e ≥10× CPA-alvo; TikTok Smart+ ≥7 dias e múltiplos de CPA); automação como modelo operacional padrão (PMax, Demand Gen, Microsoft PMax, Smart+).
- Pixel Movers, "Performance Marketing in 2026: The Complete Playbook" — Google Power Pack (PMax/AI Max/Demand Gen), Meta Advantage+, criativo como alavanca principal, atribuição da plataforma superestimando resultado.
- StoreFries Blog, "Advertising Platforms: 17 Best Options for 2026" — anúncios em AI Overviews/AI Mode sem opt-out; WhatsApp Status ads e Promoted Channels globais em 2026; Threads ads abertos globalmente (jan/2026); AI Max fora do beta; retail media entre os segmentos que mais crescem.
- Madgicx / Brooks Venters / Tomako / Flixr (guias de pesquisa de anúncios de concorrentes, 2026) — existência, cobertura e limites das bibliotecas oficiais: Meta Ad Library, Google Ads Transparency Center, TikTok Creative Center/Ad Library, LinkedIn Ad Library.
- Sandhill Digital, "Best Paid Advertising Platforms for Businesses in 2026 & 2027" — panorama de plataformas (incl. CTV, DOOH e placements emergentes em assistentes de IA); reorganização da operação americana do TikTok no início de 2026.
