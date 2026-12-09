# SKILL-HERMES-MKT-017 — Fix Underperforming Ad

- **ID:** SKILL-HERMES-MKT-017
- **Versão:** 1.0.1 (2026-11-29)
- **Status:** TESTED (2026-12-08 — homologada no programa horário de testes; evidência na seção Evidências e testes)
- **Fonte:** prompt nº 17 de Chase Dimond, "30 Marketing ChatGPT Prompts" (Threads, 28/11/2026) — usado só como TEMA. Método construído por pesquisa própria (fontes citadas na seção Fontes).
- **Origem:** encomenda do Felipe (2026-11-29) via Radar Skill Factory: transformar os 30 prompts em skills com método pesquisado.

## Propósito

Diagnosticar um anúncio com desempenho fraco a partir das suas métricas, identificar as 3 maiores fraquezas **em ordem causal**, e reescrevê-lo atacando o gargalo diagnosticado — não reescrever por gosto nem trocar tudo de uma vez. A reescrita é a última etapa; a primeira é descobrir onde o funil quebra.

## Quando usar

- Anúncio ou conjunto rodando com CTR, CVR, CPM ou custo por resultado fora da meta.
- Criativo antigo que degradou ao longo das semanas (suspeita de fadiga).
- Antes de pausar uma campanha: para decidir se o problema é anúncio, página, oferta ou leilão.

## Quando NÃO usar

- Sem dados: anúncio com pouquíssimas impressões/cliques não tem diagnóstico, tem ruído. Aguarde volume mínimo ou declare inconclusivo.
- Para criar ângulos do zero — isso é a SKILL-HERMES-MKT-016.
- Quando o problema é técnico e anterior ao anúncio (pixel/evento quebrado, página fora do ar, produto sem estoque): corrija a base antes de reescrever copy.
- Para "consertar" anúncio reprovado por política copiando a mesma claim com outras palavras.

## Entradas

- O anúncio completo: texto primário, headline, criativo (imagem/vídeo e os 3 primeiros segundos), CTA e destino (URL).
- Métricas do período e, se houver, do período anterior e da média da conta: impressões, alcance, frequência, CTR (link), CPC, CPM, cliques → landing page views, CVR da página, custo por resultado, rankings de qualidade/engajamento/conversão (Meta).
- Contexto: objetivo da campanha, audiência (tamanho, fria/morna), orçamento, há quanto tempo roda sem edição.
- Meta numérica: qual custo por resultado / ROAS tornaria o anúncio aceitável.

## Saídas

- Diagnóstico em tabela: métrica → leitura → causa provável → evidência.
- As 3 maiores fraquezas, ordenadas por impacto causal (gargalo primeiro).
- Anúncio reescrito, com cada mudança amarrada a uma fraqueza numerada.
- Plano de teste da reescrita: o que fica constante, duração e critério de vitória/derrota.

## Procedimento

1. **Congelar o retrato antes de opinar.** Registre métricas atuais × baseline (o próprio anúncio nas primeiras 1–2 semanas e/ou média da conta). Critério: benchmarks externos servem só como referência; o diagnóstico principal é contra o histórico do próprio anúncio/conta [1][2].
2. **Checar a base técnica (5 min, elimina falsos diagnósticos).** Evento de conversão disparando? Página abre rápido e no celular? Produto em estoque e preço igual ao do anúncio? Critério: qualquer "não" aqui vira fraqueza nº 1 e a reescrita espera.
3. **Percorrer a árvore de diagnóstico por métrica** (ver Método) na ordem: conversão da página → CPM/leilão → CTR/hook → frequência. Guias de fadiga recomendam ler CVR primeiro, CPM depois, CTR por último, porque CTR isolado engana [1]. Critério: cada fraqueza precisa de pelo menos um padrão de métricas, não de uma impressão estética.
4. **Separar fadiga de anúncio fraco desde o nascimento.** Frequência subindo + CTR caindo + CPM estável + custo por resultado subindo = fadiga; anúncio que nunca performou = conceito fraco [1][2]. Critério: fadiga pede conceito novo ao lado do antigo; conceito fraco pede substituição — tratamentos diferentes.
5. **Escolher UM gargalo para atacar primeiro.** O mais a montante que esteja quebrado: sem clique não há o que converter; sem message match, CTR bom só compra bounce. Critério: escreva a frase "o gargalo é ___ porque ___ (métricas)"; se não couber, o diagnóstico não fechou.
6. **Listar as 3 fraquezas ordenadas.** Nº 1 = gargalo; nº 2 e nº 3 = contribuintes comprovados nas métricas. Critério: fraqueza sem métrica correspondente sai da lista e vira "hipótese a testar".
7. **Reescrever orientado pelo diagnóstico.** Cada alteração cita a fraqueza que corrige: hook novo para CTR, promessa/página para CVR, nova audiência/consolidação para CPM, conceito novo para fadiga. Critério: proibido mudar hook, oferta, audiência e página no mesmo teste — uma variável por vez [3].
8. **Relançar como teste, não como substituição cega.** Manter o original como controle quando houver verba; rodar pelo menos 7 dias em teste A/B formal quando a decisão for estrutural [3]. Critério: definir antes o que é vencer (ex.: custo por resultado ≤ meta por X dias) e o que é perder (pausar e registrar o aprendizado).

## Método e frameworks

### A árvore de diagnóstico por métrica

| Padrão observado | Leitura provável | Primeira ação |
|---|---|---|
| CTR baixo desde o início, CPM normal | Hook/criativo não para o scroll, ou audiência errada para a mensagem | Novo hook e novo conceito; revisar casamento mensagem×audiência |
| CTR ok, CVR da página baixa | Message match quebrado: página não repete promessa, oferta e visual do anúncio; ou oferta fraca | Corrigir a página/oferta antes de tocar no anúncio [4][5] |
| CPM alto, CTR e CVR estáveis | Pressão de leilão: sazonalidade, concorrência, audiência estreita/sobreposta | Ampliar/consolidar conjuntos, revisar calendário e lances — não é problema de copy [1] |
| Frequência ↑, CTR ↓, custo/resultado ↑ | Fadiga criativa / saturação de audiência | Conceito novo; ampliar audiência se o pool for pequeno [1][2] |
| Cliques ≫ landing page views | Página lenta, erro mobile ou clique acidental | Corrigir página/infraestrutura; medir LPV/cliques |
| Gasto não entrega, "learning limited" | Poucos eventos para o orçamento, conjuntos demais | Consolidar estrutura antes de julgar o criativo [2] |
| Rankings (Meta) abaixo da média cedo | Criativo percebido como fraco pela audiência comparável | Trocar conceito, não só enfeitar [1][4] |

### Message match — o gargalo invisível

Message match é a página repetir, acima da dobra, a promessa, a oferta e a pista visual do anúncio que gerou o clique [4][5]. Auditoria em 4 pontos: (1) produto — a página mostra o produto do anúncio? (2) promessa — o headline repete o benefício nas palavras do anúncio? (3) oferta — preço/desconto do anúncio aparece sem rolar? (4) visual — mesma imagem/cena? Cada "não" é uma fraqueza candidata quando o CTR está bom e a CVR está ruim. A lógica econômica: depois de pago o clique, só a página decide quanto ele rende [4].

### Qual gargalo primeiro — a regra de decisão

1. **Base técnica quebrada** (tracking, página, estoque) invalida todo o resto: conserte primeiro.
2. **CVR baixa com CTR saudável**: o vazamento é pós-clique; reescrever o anúncio piora a conta (mais cliques para a mesma página ruim).
3. **CPM anômalo**: problema de leilão/audiência; copy nova não baixa CPM de forma confiável.
4. **CTR baixo com o resto são**: aí sim, o anúncio é o gargalo — hook, conceito, formato.
5. **Fadiga confirmada**: não "otimize" o anúncio cansado; lance conceito novo e deixe o antigo como controle até ser superado.

### A regra de ouro: não mexer em tudo ao mesmo tempo

Guias de teste A/B da Meta convergem: uma variável por teste, versões idênticas no resto, ferramenta formal de A/B (que separa as audiências) em vez de ligar/desligar conjuntos manualmente, e duração mínima recomendada de 7 dias [3]. Quem troca tudo aprende nada: se melhorar, não sabe o porquê; se piorar, não sabe o que reverter. Editar um anúncio em veiculação também pode reiniciar o aprendizado da entrega — outro motivo para testar em paralelo, não por cima.

### Reescrita orientada pelo diagnóstico

- Fraqueza de hook → reescreva só os 3 primeiros segundos / primeira linha, mantendo oferta e prova.
- Fraqueza de prova → insira prova real (número, depoimento autorizado, garantia) ou reduza a promessa.
- Fraqueza de clareza → uma ideia por frase, benefício antes de feature, CTA único e igual ao da página.
- Fraqueza de política/relevância → descreva o produto, nunca o atributo pessoal do leitor (ver SKILL-HERMES-MKT-016).
- Entregue a reescrita com um changelog: linha antiga → linha nova → fraqueza nº X.

## Fontes

Nota de pesquisa (2026-11-29): páginas localizadas e lidas via busca com trechos extensos; a abertura direta (browser.open) retornou erro 429 do serviço nesta sessão — limitação registrada aqui e no relatório.

1. Whathead — Facebook Ad Fatigue: Spot It, Refresh It, Alert on It (definição de fadiga da Meta, tabela de diagnóstico por padrão de métricas): https://blog.whathead.com/facebook-ad-fatigue
2. Synter Media AI (GitHub) — Meta Ads Diagnostics skill (limiares de referência de CPM/CTR/frequência/hook rate, fase de aprendizado ~50 eventos/semana): https://github.com/synter-media-ai/free-skills/blob/HEAD/skills/meta-ads-diagnostics/SKILL.md
3. The Automate — Meta Ads A/B Testing: How to Run a Test in Ads Manager (uma variável por vez, ≥7 dias, ferramenta formal): https://theautomate.ai/blog/meta-ads-ab-testing/
4. NudgeNow — Message Match for Meta Ads: Fix the Page, Not the Creative (4 camadas do message match; leilão da Meta = lance × taxas estimadas × qualidade): https://www.nudgenow.com/blogs/message-match-meta-ads-landing-page
5. Replo — How landing pages affect ad conversion rate (relevância anúncio→página; headline a partir do hook): https://www.replo.app/blog/how-landing-pages-affect-ad-conversion-rate
6. AdPlay — Facebook Ad Fatigue: Spot and Fix It (cluster de sinais: frequência ↑, CTR ↓, CPM ↑, custo/resultado ↑): https://adplay.ai/blog/facebook-ad-fatigue

## Exemplo trabalhado

Anúncio do Hercules Hub (app de fitness): CTR 0,6% (conta costuma ~1,5%+ em vídeo), frequência 4,8 subindo há 3 semanas, CPM estável, CVR da página dentro do normal, mesmo criativo há 40 dias.

- Diagnóstico: padrão clássico de fadiga [1][6] — não é a página (CVR ok), não é o leilão (CPM estável).
- Fraquezas: (1) conceito saturado pela frequência; (2) hook já memorizado pela audiência; (3) pool quente pequeno demais para o orçamento.
- Reescrita: conceito novo (mesma oferta, cena e hook diferentes — ex.: primeiro treino filmado em vez de depoimento), original mantido como controle, orçamento do pool revisto. Nada de trocar a página nem a oferta neste teste.

## Ferramentas e permissões

A skill trabalha sobre as métricas e o criativo que o Felipe exportar ou mostrar da plataforma de anúncios; acesso direto a uma conta de anúncios (Meta Ads ou outra) só com autorização explícita para aquela conta. A skill diagnostica e reescreve o texto: não pausa, não edita e não publica campanha, e não altera orçamento — qualquer mudança na conta é ação separada e autorizada.

## Limites e riscos

- Diagnóstico com dados insuficientes é adivinhação: declare "inconclusivo" quando faltar volume.
- Benchmarks de mercado variam por setor, país e objetivo; nunca condene um anúncio só por benchmark externo.
- Atribuição pós-iOS é parcialmente modelada: parte da "queda" pode ser medição, não desempenho real.
- Reescrever não resolve oferta sem demanda, preço fora do mercado ou produto com avaliações ruins.

## Critérios de aceite

- [ ] Tabela de diagnóstico com baseline do próprio anúncio/conta.
- [ ] Base técnica checada antes da análise de copy.
- [ ] 3 fraquezas ordenadas, cada uma com padrão de métricas que a sustenta.
- [ ] Reescrita com changelog amarrado às fraquezas; uma variável por teste.
- [ ] Plano de teste com duração, métrica de decisão e critério de parada definidos antes do relançamento.

## Erros comuns (reprova na revisão)

- Reescrever o anúncio inteiro e relançar por cima do original: perde o controle e o aprendizado.
- Diagnosticar por benchmark externo sem comparar com o histórico do próprio anúncio.
- Culpar o criativo por CPM de leilão ou por CVR de página — gargalo errado, conserto errado.
- Declarar fadiga só pela frequência alta, sem o cluster completo (CTR caindo + custo por resultado subindo).
- Otimizar CTR com clickbait: clique barato que não converte piora CVR e os rankings de conversão.

## Checklist operacional rápido

1. Retrato congelado: período atual × baseline do próprio anúncio/conta? □
2. Base técnica (evento, página, estoque, preço) verificada antes da copy? □
3. Árvore percorrida na ordem CVR → CPM → CTR → frequência? □
4. Fadiga diferenciada de conceito fraco desde o nascimento? □
5. Gargalo nº 1 escrito numa frase com as métricas que o sustentam? □
6. Changelog da reescrita amarrando cada mudança a uma fraqueza? □
7. Teste com uma variável, controle preservado e critério de parada prévio? □

## Registro do diagnóstico (modelo de uma linha por anúncio)

`[data] | anúncio: [id/nome] | padrão: [ex.: freq↑ CTR↓ CPM→] | gargalo: [___] | fraquezas: 1) ___ 2) ___ 3) ___ | mudança testada: [uma variável] | resultado em 7+ dias: [___] | aprendizado: [___]`

Manter esse registro por anúncio é o que transforma diagnósticos isolados em memória da conta: na próxima queda, o histórico diz se o padrão já aconteceu e o que funcionou.

## Evidências e testes

TESTED em 2026-12-08 pelo programa horário — caso fictício rotulado HH-VIDEO-014 (Hercules Hub), fraco desde o nascimento: retrato congelado atual × primeiros 3d × baseline de vídeo da conta, base técnica 4/4 PASS em landing fixture local (evento/preço/mobile/disponibilidade), árvore na ordem CVR→CPM→CTR→frequência separando conceito fraco de fadiga, gargalo em uma frase com métricas, 3 fraquezas ordenadas com padrão de métricas cada, reescrita de UMA variável (hook) com changelog amarrado, plano A/B ≥7 dias com métrica de decisão e parada prévios; QC por script 16/16 recalculando CTR/CVR/LPV das contagens brutas. Ressalva: dataset fictício verificável, não conta real — resultado comparativo de 7+ dias não existe (nada veiculado). Entregável: ~/workspace/skill-testing/fix-underperforming-ad-test/DIAGNOSIS.md, relatório: ~/workspace/skill-testing/fix-underperforming-ad-test/REPORT.md. Sem espelho em ~/workspace/skill-repo/ (verificado em 2026-12-08).

**Changelog:** 2026-12-03 — auditoria estrutural (lote 6): adicionada a seção Ferramentas e permissões (única lacuna contra o SKILL MODE); demais seções conferidas e íntegras. Versão 1.0.0 → 1.0.1.
