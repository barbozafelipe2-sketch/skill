# SKILL-HERMES-MKT-018 — Create Retargeting Ads

- **ID:** SKILL-HERMES-MKT-018
- **Versão:** 1.0.1 (2026-12-03)
- **Status:** TESTED (2026-12-08 — execução real com evidência registrada; ver Evidências e testes)
- **Fonte:** prompt nº 18 de Chase Dimond, "30 Marketing ChatGPT Prompts" (Threads, 28/11/2026) — usado só como TEMA. Método construído por pesquisa própria (fontes citadas na seção Fontes).
- **Origem:** encomenda do Felipe (2026-11-29) via Radar Skill Factory: transformar os 30 prompts em skills com método pesquisado.

## Propósito

Escrever anúncios de retargeting segmentados pelo estágio e pela recência do visitante — cada segmento recebendo a mensagem que responde à objeção daquele estágio — com teto de frequência, exclusões obrigatórias e leitura honesta do resultado. Um único anúncio genérico para "quem visitou o site" desperdiça o que o retargeting tem de melhor: contexto.

## Quando usar

- Visitantes chegam a uma página (produto, preço, checkout, conteúdo) e não concluem a ação.
- Lançar ou revisar a camada de remarketing de uma conta Meta/Google já com tráfego de prospecção.
- Carrinho/checkout abandonado, página de preço visitada, lead que abriu proposta e sumiu.

## Quando NÃO usar

- Sem tráfego: retargeting amplifica prospecção, não a substitui; pool pequeno demais não sustenta segmentação fina.
- Sem base de medição instalada (pixel/tag, eventos, consentimento): conserte a medição antes.
- Para perseguir quem já comprou o mesmo produto — exclusão é obrigatória, não opcional.
- Para públicos sensíveis com regras especiais (saúde, crédito, emprego, moradia) sem revisar as regras da plataforma e da jurisdição.

## Entradas

- Página(s) de origem e ação desejada não concluída (compra, cadastro, agendamento, download).
- Eventos disponíveis: viu conteúdo, engajou, viu produto, adicionou ao carrinho, iniciou checkout, comprou.
- Ciclo de consideração do produto (impulso: horas/dias; alto valor/B2B: semanas/meses).
- Oferta e provas reais por estágio (frete, devolução, garantia, avaliações, suporte).
- Plataforma(s), orçamento de retargeting e tamanho estimado de cada pool.

## Saídas

- Mapa de segmentos: estágio × janela de recência × objeção presumida × mensagem × CTA.
- Um anúncio (ou roteiro de sequência) por segmento prioritário, com headline, texto e CTA.
- Checklist de configuração: exclusões, tetos de frequência, janelas mutuamente exclusivas e critério de leitura de resultado.

## Procedimento

1. **Confirmar a base.** Pixel/tag disparando os eventos certos, modo de consentimento ativo, lista de compradores atualizada. Critério: sem evento de compra confiável, não existe exclusão confiável — pare aqui.
2. **Segmentar por estágio (intenção), não só por visita.** Viu conteúdo → engajou → viu produto/preço → adicionou ao carrinho → iniciou checkout [1][2]. Critério: cada segmento precisa de um comportamento observável distinto; "visitantes 30 dias" sozinho é o segmento de reserva, não o plano.
3. **Atribuir janela de recência por estágio.** Quanto mais quente, mais curta a janela e mais direta a mensagem: carrinho/checkout em dias, produto em 1–4 semanas, conteúdo em 30–90 dias — sempre calibrado pelo ciclo real de compra do negócio [1][2][3]. Critério: justifique cada janela com o tempo típico visita→conversão dos dados do cliente; sem dados, use os pontos de partida da tabela e marque como hipótese.
4. **Tornar as janelas mutuamente exclusivas.** Cada janela longa exclui as mais curtas, para cada pessoa estar num segmento só e não receber duas mensagens nem disputar leilão consigo mesma [1][2]. Critério: desenhe as exclusões no mapa antes de escrever qualquer anúncio.
5. **Escrever a mensagem pela objeção do estágio.** Carrinho: fricção (frete, prazo, devolução, pagamento). Produto: dúvida (prova, avaliação do item exato, comparação). Conteúdo: relevância (aprofundar o tema, apresentar a categoria). Critério: se a mensagem serve igual para todos os estágios, ela não responde a objeção nenhuma — reescreva [2].
6. **Montar a sequência, não a repetição.** Ao longo da janela, a mensagem avança: lembrete → prova → resposta à objeção → oferta/prazo (só se real). Critério: proibido o mesmo criativo em todos os dias da janela; fadiga em pool pequeno é o modo padrão de fracasso [1][2].
7. **Definir teto de frequência e orçamento por segmento.** Pools quentes toleram mais exposição por poucos dias; pools frios, 1–2 vezes por semana como ponto de partida [1][2]. Onde a plataforma não dá teto rígido em campanha de conversão, o controle é orçamento ÷ tamanho do pool [2]. Critério: frequência subindo junto com custo por resultado = saturação; corte primeiro as janelas longas e frias.
8. **Aplicar as exclusões obrigatórias** (ver Método) e só então ativar. Critério: checklist de exclusões assinado na entrega; anúncio sem exclusão de compradores não está pronto.
9. **Definir a leitura honesta do resultado.** Retargeting recebe crédito view-through e captura quem converteria de qualquer jeito; julgue por cliques, incrementalidade/holdout quando possível e custo marginal — não pelo ROAS bruto da plataforma [2]. Critério: escreva o critério de sucesso antes de ligar a campanha.

## Método e frameworks

### Segmentação por estágio × recência (pontos de partida)

| Segmento | Sinal | Janela inicial | Objeção típica | Mensagem |
|---|---|---|---|---|
| Iniciou checkout | Checkout sem compra | 1–7 dias | Pagamento, confiança, custo final | Tranquilizar: pagamento seguro, suporte, concluir onde parou |
| Carrinho | AddToCart sem compra | 1–14 dias | Frete, prazo, devolução, preço total | Remover fricção; mostrar o item exato |
| Viu produto/preço | ViewContent / página de preço | 7–30 dias | "Vale isso? É pra mim?" | Prova do item, avaliações, comparação, garantia |
| Engajou | Vídeo, salvou, interagiu, várias páginas | 14–60 dias | Interesse sem urgência | Aprofundar benefício, caso de uso, prova social |
| Viu conteúdo | Blog, vídeo educativo, 1 visita | 30–90 dias | Nem lembra da marca | Reapresentar categoria/problema; convite leve |

As janelas são pontos de partida das fontes [1][2][3], não benchmarks universais: o ciclo do produto manda — impulso pede janelas de horas/dias; B2B e alto valor, de 30–180 dias [3].

### Mensagem sequencial

A sequência conta uma progressão, não repete um grito: (1) lembrete específico do que a pessoa viu; (2) prova de que funciona para gente como ela — sem afirmar atributo pessoal dela no texto (política da Meta, ver SKILL-HERMES-MKT-016); (3) resposta à objeção do estágio; (4) motivo para agir agora, apenas se houver prazo/oferta reais. Cada etapa pressupõe a anterior; por isso as janelas exclusivas do passo 4 são estruturais, não burocracia.

### Teto de frequência

- Frequência = impressões ÷ alcance. Em retargeting, repetição é parte do mecanismo — até virar irritação e custo.
- Pontos de partida das fontes: quente (0–3 dias) até ~2–3 impressões/dia; morno (4–14 dias) 1–2/dia; frio (15–30+ dias) poucas por semana [1][2].
- Google Display/Video permite teto por pessoa/dia/semana/mês; ao atingir o teto, a campanha para de exibir para aquela pessoa [4]. Na Meta, campanhas otimizadas para conversão nem sempre expõem teto rígido: controle por orçamento relativo ao pool [2].
- Monitore semanalmente: frequência ↑ + custo por resultado ↑ juntos = pool saturado.

### Exclusões obrigatórias

- **Compradores recentes** — pelo menos pela duração do ciclo típico de recompra (para o mesmo produto, excluir é definitivo enquanto a oferta for a mesma) [1][2][4].
- **Clientes atuais** em campanhas de aquisição (salvo campanha separada e declarada de cross-sell/upsell).
- **Janelas mais curtas** dentro das mais longas (exclusividade mútua).
- **Convertidos de outros canais** quando a lista é sincronizada (CRM/e-mail) — a pessoa não deve receber "volte!" depois de já ter voltado.
- Funcionários, candidatos e públicos internos quando identificáveis.

### Privacidade atual — o que mudou de verdade

- **Apple ATT (iOS 14.5, 2021):** apps pedem permissão para rastrear; quem não autoriza não cede o IDFA, e a junção determinística impressão→conversão se perde para essa parcela. Sínteses de 2026 estimam opt-in em torno de 25–30% e tratam o ATT como o maior rompedor de atribuição — maior que o tema dos cookies [5][6].
- **Cookies de terceiros:** Safari (ITP) e Firefox já bloqueiam; no Chrome, o Google **reverteu** o plano de depreciação — não houve o "fim" anunciado para 2024 [5]. Não escreva nesta skill (nem para o cliente) que "os cookies acabaram": o correto é sinal reduzido e desigual por navegador/dispositivo.
- **Consequência prática:** pools menores e atribuição parcialmente modelada. A resposta durável é dado primário: eventos server-side (Conversions API / Enhanced Conversions), consentimento bem implementado, listas de clientes coletadas licitamente e janelas baseadas no comportamento no próprio site/app [5][6].
- **Conformidade:** respeite consentimento e opt-outs, as políticas de publicidade personalizada do Google e as Advertising Standards da Meta, e a legislação aplicável (ex.: LGPD/GDPR/CCPA conforme o público). Retargeting não é licença para copy invasiva: "vimos que você olhou X" em tom de vigilância destrói confiança e pode violar política de atributos pessoais.

## Fontes

Nota de pesquisa (2026-11-29): páginas localizadas e lidas via busca com trechos extensos; a abertura direta (browser.open) retornou erro 429 do serviço nesta sessão — limitação registrada aqui e no relatório.

1. Synter Media AI (GitHub) — Retargeting Sequence Designer skill (estágios, janelas 1/7/30/90 dias, sequência educação→prova→urgência→oferta, exclusões): https://github.com/synter-media-ai/free-skills/blob/HEAD/skills/retargeting-sequence-designer/SKILL.md
2. Can Elmas — Retargeting Strategy: Audiences, Frequency and Cutoffs (intenção×recência, janelas mutuamente exclusivas, objeção por segmento, leitura por holdout/cliques): https://www.canelmas.com/blog/retargeting-strategy-guide/
3. Skills.lc — Retargeting skill (janelas por ciclo de consideração; recência; exclusões; mensagem sequencial): https://skills.lc/brainbytes-dev/everything-claude-marketing/brainbytes-dev-everything-claude-marketing-skills-paid-ads-retargeting-skill-md
4. MiningWells — Retargeting tips: how it works and where it goes wrong (Google: segmentos de dados, teto de frequência Display/Video, excluir convertidos): https://miningwells.com/blog/retargeting
5. Arcalea — Privacy-First Advertising in 2026 (ATT vs. cookies: Google reverteu a depreciação no Chrome; ATT como maior impacto): https://arcalea.com/blog/digital-advertising-after-third-party-cookies
6. IAPP — How Google and Apple are shaking up adtech (ATT/iOS 14.5 e o contexto regulatório): https://iapp.org/news/a/how-google-and-apple-are-shaking-up-adtech

## Exemplo trabalhado

Negócio: Olympus Adventures — workbook infantil em inglês (compra feita pelo adulto).

- **Segmento quente (1–7 dias):** adulto que viu a página do Book 01 e não comprou. Objeção: "será que meu filho usa?" Mensagem: o que há dentro (tipos de atividade por idade), páginas reais, garantia/devolução do canal de venda. CTA: "Ver por dentro".
- **Segmento morno (8–30 dias):** viu conteúdo/Reels e salvou post. Mensagem: bastidores de uma página sendo feita + depoimento de outro pai/mãe (só com autorização real).
- **Exclusões:** quem já comprou o Book 01 sai dos dois segmentos (pode entrar, separado, em lista de clientes para o próximo livro — nunca no anúncio de "volte e compre" do mesmo livro).
- **Frequência:** quente máx. ~2/dia por poucos dias; morno 2–3/semana. Gate comercial do projeto continua valendo: nenhum CTA de compra antes das validações aprovadas pelo Felipe.

## Ferramentas e permissões

A skill produz o mapa de segmentos e os textos dos anúncios; não acessa nem altera contas de anúncios. Conferir pixel/eventos e tamanhos de pool exige acesso de leitura à plataforma (Meta/Google) e às analytics do cliente — só com autorização. Criar, ativar ou pausar campanhas e mexer em orçamento são ações separadas, fora desta skill, e exigem aprovação explícita do dono da conta.

## Limites e riscos

- Pool pequeno + segmentação fina = aprendizado fraco e frequência explosiva; consolide segmentos vizinhos quando o volume não sustentar a divisão.
- ROAS de retargeting é estruturalmente inflado (view-through, conversões que ocorreriam anyway) [2]: não prometa nem reporte esse número como incremental.
- Sinal pós-ATT/ITP é parcial: parte do público quente é invisível para as plataformas; complemente com e-mail/CRM lícito.
- Categorias sensíveis e público infantil exigem cuidado extra: no exemplo, quem compra é o adulto — segmente e fale com o adulto, dentro das regras de cada plataforma para produtos infantis.

## Critérios de aceite

- [ ] Mapa estágio × janela × objeção × mensagem × CTA entregue, com janelas justificadas pelo ciclo do produto.
- [ ] Janelas mutuamente exclusivas desenhadas; exclusões obrigatórias listadas e aplicadas.
- [ ] Teto de frequência (ou controle por orçamento/pool) definido por segmento.
- [ ] Sequência com progressão real — nenhum criativo repetido em toda a janela.
- [ ] Critério honesto de leitura (cliques/holdout/custo marginal) definido antes da ativação.
- [ ] Copy sem atributo pessoal afirmado e sem tom de vigilância.

## Erros comuns (reprova na revisão)

- Um único conjunto "visitantes 30 dias" com o mesmo anúncio para carrinho e para blog.
- Não excluir compradores e depois comemorar "conversões" de quem já tinha comprado.
- Janelas sobrepostas: a mesma pessoa em três segmentos recebendo três mensagens no mesmo dia.
- Desconto automático para todo abandonador de carrinho, treinando o público a abandonar para ganhar cupom.
- Julgar a campanha pelo ROAS bruto da plataforma, sem olhar cliques, holdout ou custo marginal.
- Copy de vigilância ("sabemos que você olhou...") em vez de copy de ajuda ("ficou alguma dúvida sobre...?").

## Checklist operacional rápido

1. Eventos (conteúdo, carrinho, checkout, compra) disparando e conferidos? □
2. Segmentos definidos por comportamento observável, não só por visita? □
3. Janelas calibradas pelo ciclo real de compra e marcadas como hipótese se sem dados? □
4. Exclusões mútuas entre janelas desenhadas no mapa? □
5. Compradores/clientes excluídos, com janela ≥ ciclo de recompra? □
6. Teto de frequência ou controle orçamento÷pool por segmento? □
7. Critério honesto de sucesso escrito antes da ativação? □

## Registro da sequência (modelo)

`segmento: [estágio + janela] | pool estimado: [___] | objeção: [___] | criativo/etapa: [lembrete/prova/objeção/oferta] | teto: [___] | exclusões: [___] | leitura em [data]: [cliques/CPA marginal/holdout] | decisão: [manter/consolidar/cortar]`

## Evidências e testes

TESTED em 2026-12-08 pelo programa horário — plano completo de retargeting real para o Olympus Adventures Book 01 pelo procedimento da skill: base conferida com parada honesta (sem evento de compra confiável, segmentos carrinho/checkout DORMENTES), mapa de 5 segmentos estágio×janela×objeção×mensagem×CTA com janelas do ciclo marcadas HIPÓTESE, cascata de exclusividade mútua S1→S5, sequência S3 em 4 etapas com progressão real e sem desconto/urgência inventados, tetos de frequência por segmento com regra de saturação, 6 exclusões obrigatórias assinadas, leitura honesta pré-registrada (cliques/custo marginal + holdout 10%, ROAS bruto rejeitado), copy sem atributo pessoal/vigilância, gate do projeto respeitado (sem CTA de compra antes do Gate 2) — QC por script 16/16 — ~/workspace/skill-testing/create-retargeting-ads-test/REPORT.md + PLAN.md

**Changelog:** 2026-12-03 — auditoria estrutural (lote 4): adicionada a seção Ferramentas e permissões (única lacuna contra o SKILL MODE); demais seções conferidas e íntegras. Versão 1.0.0 → 1.0.1.
