# SKILL-HERMES-MKT-028 — Analyze Marketing Data

- **ID:** SKILL-HERMES-MKT-028
- **Versão:** 1.0.1 (2026-12-03)
- **Status:** TESTED (2026-12-08 — ver Evidências e testes)
- **Fonte:** prompt nº 28 de Chase Dimond, "30 Marketing ChatGPT Prompts" (Threads, 28/11/2026) — usado só como TEMA. Método construído por pesquisa própria (fontes citadas na seção Fontes).
- **Origem:** encomenda do Felipe (2026-11-29) via Radar Skill Factory: transformar os 30 prompts em skills com método pesquisado.

## Propósito

Transformar um conjunto bruto de métricas de marketing numa leitura disciplinada em três camadas — o que os dados **mostram**, o que eles **não provam** e o que **verificar a seguir** — antes de qualquer conclusão ou recomendação de orçamento. A skill existe para impedir o erro mais comum em analytics: pular do número direto para a decisão, sem checar qualidade do dado, sem segmentar e sem separar correlação de causalidade.

## Quando usar

- Felipe (ou um cliente dele) entrega métricas de campanha, funil, site, redes sociais ou vendas e pede "o que isso significa?".
- Antes de aumentar, cortar ou realocar orçamento com base num relatório.
- Quando um número agregado sobe ou cai e ninguém sabe se é efeito real, mudança de mix ou artefato de tracking.
- Como etapa prévia obrigatória antes de usar a skill `reports-to-decisions` (SKILL-HERMES-MKT-030).

## Quando NÃO usar

- Para montar a estrutura permanente de medição (isso é a skill `build-kpi-dashboard`, SKILL-HERMES-MKT-029).
- Para decidir e agir sobre um relatório já analisado (isso é a SKILL-HERMES-MKT-030).
- Quando não há dado nenhum — só opinião. Nesse caso, a saída correta é listar o dado que falta, não analisar.
- Para prometer causalidade a partir de dado observacional sem experimento, grupo de controle ou teste de incrementalidade.

## Entradas

1. **Os dados** (obrigatório): tabela, print, export ou texto com métricas, período e, se houver, comparativo (período anterior, meta, benchmark).
2. **Contexto de negócio** (obrigatório, perguntar se faltar): objetivo da campanha/canal, público, oferta e o que mudou no período (preço, landing page, verba, sazonalidade, site).
3. **Definições** (desejável): como cada métrica é calculada, fonte (GA4, Meta Ads, CRM, planilha), janela de atribuição e moeda/fuso.
4. **Eventos do período** (desejável): lançamentos, feriados, quedas de site, mudanças de tracking, campanhas de concorrentes.

Se faltar período, fonte ou definição de alguma métrica central, declarar a lacuna na saída — nunca preencher com suposição silenciosa.

## Saídas

Um documento curto (1–2 páginas) com exatamente esta estrutura:

1. **Resumo em 3 linhas** — a leitura principal, com nível de confiança (alto / médio / baixo) e o motivo.
2. **Qualidade do dado** — veredito: utilizável / utilizável com ressalvas / não utilizável, com os problemas encontrados.
3. **O que os dados mostram** — achados descritivos, sempre segmentados, cada um com número, período e comparação.
4. **O que os dados NÃO provam** — afirmações que o dado não sustenta (causalidade, intenção, qualidade, futuro), uma a uma.
5. **Armadilhas checadas** — correlação≠causalidade, paradoxo de Simpson, atribuição, amostra pequena: o que foi testado e o resultado.
6. **Verificar a seguir** — lista priorizada de checagens, cada uma com: o que verificar, onde, e que decisão ela destrava.
7. **Teste "so what?"** — para cada achado principal, a cadeia de três "e daí?" até chegar (ou não) a uma ação.

## Procedimento

### Etapa 1 — Congelar o escopo antes de olhar os números
1. Registrar: pergunta de negócio, período, comparativo, fontes e definições.
2. Escrever, antes da análise, 2–3 hipóteses plausíveis para o resultado esperado (ex.: "a queda é sazonal", "a queda é do canal X"). Isso protege contra narrar qualquer número como se fosse esperado.
3. **Critério de qualidade:** se você não consegue escrever a pergunta de negócio numa frase, pare e pergunte ao solicitante. Análise sem pergunta vira descrição.

### Etapa 2 — Auditoria de qualidade do dado (antes de interpretar qualquer coisa)
Checar, nesta ordem, e registrar cada item como OK / problema / desconhecido:
1. **Tracking íntegro?** Houve mudança de tag, consentimento, site ou app no período? Queda brusca em TODOS os canais ao mesmo tempo sugere quebra de medição, não de mercado.
2. **Janelas consistentes?** Períodos com o mesmo número de dias, mesmos dias da semana, mesma janela de atribuição entre canais comparados?
3. **Definições estáveis?** A métrica mudou de cálculo no meio da série (ex.: troca de modelo de atribuição no GA4/Meta)?
4. **Amostra suficiente?** Conversões por segmento são dezenas/centenas ou unidades? Com amostra pequena, variação percentual grande é ruído esperado — tratar como inconclusivo.
5. **Duplicação e bots:** picos sem correspondente em vendas/CRM, tráfego de referência estranho, sessões de duração zero em massa.
6. **Reconciliação:** o total da plataforma fecha (aproximadamente) com a fonte de verdade do negócio (CRM, gateway, caixa)? Divergência grande = relatar antes de interpretar.
7. **Critério de qualidade:** nenhum achado da Etapa 4 pode ter confiança "alta" se qualquer item 1–4 estiver como "problema" ou "desconhecido".

### Etapa 3 — Descrever sem concluir (o agregado primeiro, o segmento logo depois)
1. Para cada métrica principal: valor atual, variação vs. comparativo, e contribuição para o resultado (não só % — número absoluto também).
2. Decompor variações grandes: resultado = volume × taxa × ticket (adaptar ao caso). Ex.: receita caiu porque caiu o tráfego, a conversão ou o ticket? Só um dos três costuma explicar a maior parte.
3. **Critério de qualidade:** proibido apresentar variação percentual sem o número absoluto e o período ao lado.

### Etapa 4 — Segmentar antes de concluir (regra de Kaushik)
1. Repetir a leitura principal nos segmentos que importam ao negócio: canal, campanha, dispositivo, geografia, público novo vs. recorrente, produto/oferta.
2. Kaushik, no teste do "so what?", mostra que o KPI que funciona (taxa de conversão das principais palavras-chave) só funciona porque foi segmentado entre orgânico e pago; no nível agregado, nenhum KPI entrega insight sozinho [1].
3. Se o segmento inverte o agregado, aplicar a checagem do paradoxo de Simpson (Etapa 5) antes de escrever qualquer conclusão.
4. **Critério de qualidade:** toda conclusão da seção "mostra" precisa citar pelo menos um recorte segmentado que a sustente — ou ser rebaixada para hipótese.

### Etapa 5 — Checar as quatro armadilhas
1. **Correlação ≠ causalidade.** Duas métricas subirem juntas não prova que uma causou a outra. Listar pelo menos duas explicações alternativas para cada associação forte (terceira variável, causalidade reversa, coincidência/sazonalidade). Só falar em causa com experimento, controle ou evidência externa forte.
2. **Paradoxo de Simpson.** Quando o mix muda (mais verba num canal de conversão naturalmente maior, mais tráfego mobile, nova geografia), o agregado pode melhorar enquanto TODOS os segmentos pioram — e vice-versa. Teste prático: recalcular o resultado mantendo o mix do período anterior; se o sinal inverte, a conclusão correta é sobre o mix, não sobre a performance.
3. **Limites de atribuição.** Last-click credita 100% ao último toque e, por construção, superestima canais de fundo de funil (busca de marca, retargeting, direto) e subestima os de descoberta (vídeo, social, display), que raramente recebem o último clique. Nunca concluir "canal X não funciona" só com last-click: cruzar com first-touch/assistências, busca de marca e, se houver, teste de desligamento/geográfico.
4. **Vaidade vs. acionável.** Aplicar o teste das três camadas de "so what?" (Etapa 6) a cada métrica de destaque. Alcance, impressões e seguidores que não chegam a uma ação são contexto, não achado.

### Etapa 6 — Teste "so what?" em cada achado principal
Para cada achado, perguntar "e daí?" três vezes seguidas, escrevendo as respostas:
1. 1º "so what?" = o que o número significa.
2. 2º "so what?" = por que isso importa para o negócio (de preferência amarrado a receita, custo ou retenção).
3. 3º "so what?" = que ação específica ele sugere.
Se na terceira pergunta não houver ação, o achado é rebaixado: sai de "mostra" e vai para contexto ou é cortado. É exatamente o critério de Kaushik: se ao terceiro "so what" não surge uma recomendação de ação, a métrica está errada para aquele relatório [1].

### Etapa 7 — Escrever "não prova" e "verificar a seguir"
1. Para cada conclusão tentadora, escrever a versão honesta: "estes dados não provam que ___ porque ___".
2. Montar a lista de verificações priorizada pelo impacto na decisão: primeiro o que pode inverter a conclusão, depois o que só refina.
3. Cada verificação precisa destravar algo: escrever "se confirmar X, fazemos A; se não, fazemos B". Verificação sem decisão atrelada é curiosidade — cortar.

### Etapa 8 — Fechar com confiança e limites
1. Atribuir confiança por achado (alto/médio/baixo) com o motivo em meia frase.
2. Listar o que NÃO foi possível checar (acesso, dado ausente, período curto).
3. **Critério final:** outra pessoa, lendo só a saída, consegue dizer o que se sabe, o que não se sabe e qual é a próxima checagem? Se não, reescrever.

## Método e frameworks

### O teste das três camadas de "so what?" (Kaushik)
Avinash Kaushik, no blog Occam's Razor, propõe perguntar "so what?" três vezes a cada métrica relatada; cada resposta levanta a próxima pergunta, e se ao terceiro nível não emerge uma recomendação de ação, a métrica deve ser eliminada do relatório [1]. Nos exemplos dele, "% de visitantes recorrentes" e "principais páginas de saída" reprovam (não geram ação), enquanto "taxa de conversão das principais palavras-chave" aprova já na primeira pergunta — porque estava segmentada entre orgânico e PPC e apontava realocação concreta de verba [1]. Ele resume o segredo em duas frases que esta skill adota como regra: nenhum KPI entrega insight no nível agregado — segmentação é o que entrega — e amarrar a métrica a receita tende a produzir ação [1].

### Métrica acionável vs. métrica de vaidade
Decorre do mesmo teste: métrica de vaidade é a que sobe/desce sem mudar nenhuma decisão (impressões, alcance bruto, pageviews isolados). Métrica acionável é a que, ao mudar, muda um comportamento nomeado de alguém. A classificação não é da métrica em si, é da métrica naquele negócio e naquele período — a mesma métrica pode aprovar num contexto e reprovar noutro, como o próprio Kaushik ressalva no exemplo dos visitantes recorrentes [1].

### Correlação, causalidade e o paradoxo de Simpson
- **Correlação** descreve co-movimento; **causalidade** exige descartar confundidores, causalidade reversa e viés de seleção, idealmente com experimento. Na prática de marketing, a postura padrão desta skill é: dado observacional gera hipótese; experimento (ou quase-experimento: geo-teste, holdout, antes/depois com controle) gera conclusão causal.
- **Paradoxo de Simpson:** uma tendência presente no agregado pode desaparecer ou inverter dentro de cada subgrupo quando um terceiro fator (o mix) está distribuído de forma desigual entre os grupos. Em marketing, o caso típico é mudança de mix de canais/dispositivos/coortes. Por isso a Etapa 4 (segmentar) vem antes de qualquer conclusão, e a Etapa 5 manda recalcular com mix constante.

### Atribuição: o que um modelo é (e não é)
Um modelo de atribuição é uma **regra de distribuição de crédito**, não uma medição de causa. Last-click/last-non-direct ignora todos os toques anteriores; first-click ignora os posteriores; modelos data-driven estimam crédito a partir dos caminhos observados na própria conta, mas continuam cegos para o que não gera clique registrável (exposição sem clique, offline, boca a boca) e para jornadas quebradas por consentimento, bloqueadores e troca de dispositivo. Uso correto nesta skill: comparar modelos para gerar perguntas ("que canal ganha crédito quando saímos do last-click?"), nunca para decretar o valor "real" de um canal.

### Qualidade do dado como pré-condição
A Etapa 2 operacionaliza um princípio simples: interpretação sobre dado quebrado produz decisão quebrada com aparência de precisão. Tracking rompido, janela trocada e amostra pequena são as três causas mais frequentes de "insights" falsos em relatórios de marketing de pequenos negócios — por isso a auditoria precede a análise, e o veredito de qualidade limita o teto de confiança de tudo o que vem depois.

## Ferramentas/permissões

- Leitura dos dados que o usuário entregar (tabelas, prints, exports) e, quando conectado, das fontes citadas por ele (GA4, Meta Ads, CRM, planilhas) — somente leitura.
- Nenhuma alteração em campanhas, orçamentos ou tracking: esta skill analisa e recomenda verificações; agir sobre o relatório é a SKILL-HERMES-MKT-030.
- Sem dado acessível, a saída é a lista do dado que falta — nunca análise simulada.

## Fontes

Nota de pesquisa (2026-11-29): as fontes abaixo foram localizadas via busca e **abertas** nesta sessão; o texto da skill apoia-se no conteúdo efetivamente lido delas. Fontes complementares sobre Balanced Scorecard e atribuição foram localizadas na busca, mas a abertura de páginas adicionais foi interrompida por limite de taxa (HTTP 429) do serviço de leitura — por isso não são citadas com URL aqui, e os trechos sobre Simpson/atribuição estão formulados como método geral, sem citação numérica atribuída.

1. Avinash Kaushik, "Kill Useless Web Metrics: Apply The 'Three Layers Of So What' Test", Occam's Razor (kaushik.net) — https://www.kaushik.net/avinash/kill-useless-web-metrics-apply-so-what-test/
2. Amplitude, "Every Product Needs a North Star Metric: Here's How to Find Yours" (amplitude.com) — https://amplitude.com/blog/product-north-star-metric?ref=https://product-frameworks.com — usado aqui pelo contraste leading vs. lagging: receita mensal e ARPU são indicadores atrasados, que contam o passado em vez de prever receita futura.

## Exemplo trabalhado

**Caso: serviços locais em Miami — limpeza de turnover de STR (curta temporada).**
Dados de 30 dias: leads +40% vs. mês anterior; custo por lead −15%; fechamentos −10%; receita estável.

- **Qualidade do dado:** CRM mostra que no dia 12 a campanha passou a contar "clique no WhatsApp" como lead (antes era formulário). Definição mudou no meio da série → utilizável só com ressalva, comparando antes/depois separadamente.
- **Mostra:** segmentando por bairro, o aumento de leads concentra-se numa geografia nova, com taxa de fechamento muito menor; nos bairros antigos, leads e fechamentos ficaram estáveis. A receita estável com menos fechamentos indica ticket médio maior nos contratos fechados.
- **Não prova:** não prova que "a campanha piorou" (o agregado mistura duas definições de lead e dois mixes geográficos — risco clássico de Simpson), nem que o canal novo seja ruim (pode ser oferta/preço desalinhados para aquela geografia).
- **So what? (achado principal):** leads sobem → e daí? São leads de outra geografia e outra definição → e daí? O funil comparável não mudou; o que mudou foi a composição → e daí? Ação: separar a régua por geografia e restaurar uma definição única de lead antes de mexer na verba.
- **Verificar a seguir:** (1) taxa de resposta e de visita por geografia (destrava: manter ou pausar a expansão); (2) motivo de perda registrado no CRM dos leads novos (destrava: ajustar oferta ou segmentação); (3) reconciliar leads do Meta com o CRM (destrava: confiar no custo por lead).

## Limites e riscos

- A skill não cria dado: sem acesso a CRM/vendas, a camada "não prova" cresce e a confiança cai — isso é o comportamento correto, não uma falha.
- Amostras de negócio pequeno são pequenas por natureza; a skill manda rotular como inconclusivo em vez de forçar leitura — quem usa precisa aceitar "ainda não sabemos" como resultado válido.
- Nenhum modelo de atribuição disponível a um pequeno negócio mede incrementalidade de verdade; tratar qualquer número de canal como estimativa com viés conhecido.
- Risco de uso indevido: usar a seção "não prova" para paralisar toda decisão. A skill exige, em compensação, a lista "verificar a seguir" com decisão atrelada a cada item.

## Critérios de aceite

- [ ] Saída segue as 7 seções, na ordem, sem seção vazia (se não há achado, escrever "nenhum" e o porquê).
- [ ] Toda conclusão de "mostra" tem número absoluto, período, comparativo e pelo menos um recorte segmentado.
- [ ] Toda métrica de destaque passou pelo teste dos três "so what?" — as que reprovaram foram rebaixadas ou cortadas.
- [ ] As quatro armadilhas (causalidade, Simpson, atribuição, amostra) foram checadas explicitamente, mesmo que o resultado seja "sem indício".
- [ ] Veredito de qualidade do dado presente e coerente com os níveis de confiança atribuídos.
- [ ] Nenhuma afirmação causal sustentada só por correlação observacional.
- [ ] Cada item de "verificar a seguir" declara a decisão que destrava.

## Evidências e testes

TESTED em 2026-12-08 — dataset fictício de turnover STR Miami (2 períodos de 14 dias, 2 canais) com as 4 armadilhas embutidas: Simpson confirmado por recálculo com mix constante (agregado 3,6%→7,4% com Search 10,0%→9,0% e Social 2,0%→1,0%; P2 a mix de P1 = 2,6%), atribuição last-click × first-touch divergentes, amostra pequena rotulada inconclusiva (Coral Gables n=12), vaidade reprovada no 3º "so what?"; hipóteses pré-registradas antes do cálculo (H2 confirmada, H3 refutada, H1 não-testável); qualidade "utilizável com ressalvas" com teto de confiança aplicado; saída nas 7 seções com verificações que destravam decisões; QC por script 13/13 conferindo números contra o CSV — falha real de consistência na atribuição (68/6 vs CSV 72/2) pega e corrigida com regressão. Evidência: ~/workspace/skill-testing/analyze-marketing-data-test/REPORT.md + ANALYSIS.md + data.csv + HYPOTHESES.md

---

### Changelog
- 2026-12-03 — Auto-auditoria lote 1: adicionada a seção Ferramentas/permissões (única lacuna SKILL MODE); demais seções conferidas e íntegras. Versão 1.0.0 → 1.0.1. Status segue DOCUMENTED.
