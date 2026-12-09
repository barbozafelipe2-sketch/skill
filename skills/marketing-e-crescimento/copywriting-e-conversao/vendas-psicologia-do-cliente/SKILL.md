# SKILL-HERMES-MKT-033 — Vendas: Psicologia do Cliente-Alvo e Marketing de Produto

- **ID:** SKILL-HERMES-MKT-033
- **Status:** DOCUMENTED (criada em 2026-12-08 a pedido do Felipe; homologação no primeiro uso real completo — ver Critérios de homologação)
- **Versão:** 1.0

## Ideia central

Vender é encaixar o produto na cabeça que o cliente já tem — não empurrar o produto até a cabeça ceder. Esta skill monta o **mapa psicológico do cliente-alvo** (o que ele sente, teme, deseja e como decide) a partir de evidência real, e constrói o marketing do produto **sobre esse mesmo mapa**: posicionamento, oferta, mensagem e processo de venda são derivados do mapa, nunca inventados ao lado dele. Ela roteia para as skills da família (avatar, dores, objeções, posicionamento, FAB, pacotes, CTAs) em vez de duplicá-las — o valor próprio dela é a camada psicológica que amarra todas: **por que esta pessoa, neste estágio, com este medo, diria sim — e o que a trava.**

## Quando usar

- Antes de vender um produto/serviço novo do Felipe (Hercules Hub, oferta STR/Miami, Olympus Adventures, Blue Blood) ou de reescrever a venda de um existente.
- Quando há tráfego/cliques mas a compra não acontece e ninguém sabe em que camada quebrou.
- Pra montar roteiro de venda (página, pitch, conversa, sequência de mensagens) ancorado na psicologia real do comprador.
- Pra decidir preço, oferta e garantia com arquitetura psicológica honesta — não com truque.

## Quando NÃO usar

- Só falta um anúncio pago ou a escolha de canal → `especialista-em-anuncios` (MKT-032).
- Só falta o avatar demográfico/JTBD de uma página → `build-customer-avatar` (MKT-004) direto.
- Só falta traduzir feature em benefício → `features-to-benefits` (MKT-008) direto.
- O produto ainda não existe ou a decisão é "vale construir?" → `shark-tank` / `teste-de-ideia-48h` antes; esta skill vende o que existe.

## Entradas

- Produto/serviço real: o que é, preço (ou faixa), custo conhecido, formato de entrega.
- Evidência de cliente que existir: reviews, comentários, calls, tickets, mensagens, "não comprei porque…" — **sem evidência, o mapa nasce rotulado HIPÓTESE e a primeira saída é o plano de obtê-la** (entrevistas, mineração), não um mapa fingido.
- Prova existente do produto: vendas, resultados, depoimentos reais, números verificáveis — ou "nenhuma" declarado.

## Método

### 1. Mapa psicológico do cliente-alvo (antes de qualquer pitch)

Montar o mapa em 7 campos, cada um com fonte (evidência) ou selo HIPÓTESE:

1. **Estágio de consciência (Schwartz, via `find-ad-angles` MKT-016):** inconsciente → consciente do problema → consciente da solução → consciente do produto → mais consciente. O estágio decide a mensagem inteira: quem não conhece o problema não compra solução; quem já compara produtos quer prova e diferenciação, não educação.
2. **Dores, desejos e medos nas palavras DELE** — rotear para `build-customer-avatar` (MKT-004) e `find-customer-pain-points` (MKT-001). Regra dura: a voz do cliente vem de citação real ou comportamento observado; **nunca inventar a frase que o cliente "diria"**.
3. **Identidade:** quem a pessoa **se torna** ao comprar (o anfitrião profissional, o pai presente, o atleta consistente). Compra de identidade é mais forte que compra de função — mas a identidade tem que ser a que o cliente quer, não a que o vendedor acha bonita.
4. **Status e pertencimento:** o que a compra sinaliza pros outros e pro grupo dele; quem ele não quer parecer ser.
5. **Enquadramento perda × ganho:** o mesmo fato rende mensagens diferentes — aversão à perda move mais que ganho equivalente, mas só com perda **real e nomeável** (ver Linhas éticas).
6. **Estilo de decisão:** analítico (quer dados, comparativo, tempo), emocional (quer a cena, o resultado sentido), ou prova-social (quer saber quem mais comprou e o que aconteceu). O estilo decide o formato da prova e o ritmo da venda.
7. **Gatilhos × bloqueadores:** o que faz agir agora (evento, dor aguda, janela real) × o que trava (preço, desconfiança, timing, "preciso pensar") — bloqueadores detalhados via `find-buying-objections` (MKT-005).

### 2. Psicologia aplicada — só com lastro

Cada princípio abaixo só entra com a condição de verdade ao lado. Princípio sem lastro é manipulação e está proibido (ver Linhas éticas):

| Princípio | Uso honesto | Condição |
|---|---|---|
| Reciprocidade | Entregar valor real antes (diagnóstico, conteúdo útil, amostra) | O valor é real e sem armadilha de dívida |
| Prova social | Depoimentos, números de clientes, casos | **Só prova real e verificável**; zero depoimento inventado |
| Autoridade | Mostrar competência demonstrada (resultado, método, credencial real) | Demonstrada, nunca apenas alegada |
| Escassez/urgência | Prazo, vagas, lote | **Só quando é verdade**; escassez falsa = proibida |
| Compromisso/consistência | Pequenos sins que a própria pessoa escolheu (quiz, diagnóstico, trial) | Cada passo é escolha livre, sem dark pattern |
| Ancoragem | Arquitetura de preço real (pacotes good-better-best via `create-service-packages` MKT-009) | Os preços comparados são preços reais da oferta |
| Contabilidade mental / framing de preço | Preço por dia/por uso, custo da inação, comparação com a alternativa real | Números do **próprio cliente** ou da oferta real; nada de custo inventado |
| Pico-fim (peak-end) | Desenhar o melhor momento e o encerramento da experiência de compra/entrega | O pico é experiência real entregue, não promessa |
| Viés do status quo | Quantificar o custo de continuar como está | Só com os números do cliente, ditos por ele ou medidos |

### 3. Marketing do produto sobre o mesmo mapa

- **Posicionamento primeiro** — rotear para `clarify-brand-positioning` (MKT-010): quem servimos primeiro, contra o quê, com que valor único **provado**.
- **Escada feature → benefício → identidade** — via `features-to-benefits` (MKT-008): a feature vira benefício concreto e sobe até a identidade do campo 3 do mapa. Copy que para na feature não vende; copy que pula direto pra identidade sem benefício concreto não convence.
- **Construção da oferta:** núcleo (o que resolve a dor central) + **reversão de risco** (garantia real que a operação aguenta cumprir — garantia é item de produto, não frase de efeito) + bônus com valor real e nomeável. Bônus inflado pra "parecer" valer mais = fluff, cortar via `remove-marketing-fluff` (MKT-014).
- **Mensagem por estágio de consciência:** uma mensagem por estágio (campo 1), não uma mensagem média pra todos. CTA calibrado pro compromisso que o estágio comporta, via `create-ctas` (MKT-015).
- **Inventário de prova:** listar o que existe (usável hoje) × o que precisa ser **CONQUISTADO** antes de usar (primeiros clientes, resultados, números). Prova não conquistada entra no material rotulada **HIPÓTESE DE PROVA** e fora de qualquer peça pública até existir.

### 4. Processo de venda

1. **Descoberta:** perguntas que revelam a psicologia — compatíveis com o Mom Test: comportamento passado e fatos ("me conta a última vez que…", "o que você já tentou?", "quanto isso te custou?") vencem opinião e promessa futura ("você compraria?"). A descoberta alimenta o mapa; mapa sem descoberta é chute.
2. **Apresentação ancorada:** apresentar **nas dores que o próprio cliente declarou**, na ordem dele, ligando cada ponto da oferta a uma dor nomeada por ele. Feature sem dor correspondente fica de fora da apresentação.
3. **Objeções por tipo** — via `find-buying-objections` (MKT-005), separando objeção declarada de objeção real:
   - *Preço* → quase sempre valor percebido ou framing: voltar à dor e ao custo da inação (números dele); desconto é a última ferramenta, não a primeira.
   - *Confiança* → prova e reversão de risco; sem prova, a resposta honesta é piloto/trial pequeno, não pressão.
   - *Timing* → distinguir "não agora" real (evento, caixa) de adiamento por medo; o primeiro ganha follow-up datado, o segundo ganha a objeção real tratada.
   - *Necessidade* → se a dor não existe, **não há venda a fazer** (ver Linhas éticas).
   Resposta a objeção é evidência ou reframe honesto — nunca pressão, culpa ou urgência fabricada.
4. **Fechamento:** o próximo passo natural da conversa (agendar, pilotar, assinar), nomeado e pequeno. Fechamento não é técnica de encurralar: é remover a fricção de um sim que já faz sentido.
5. **Follow-up:** retomar com valor novo (prova nova, resposta à objeção pendente, janela real) — nunca "só passando pra saber".
6. **Pós-venda:** onboarding que **confirma a decisão** (a pessoa revê por que comprou e vê o primeiro resultado cedo — pico-fim aplicado à entrega), e gatilhos de indicação plantados no momento de maior satisfação real, não pedidos no escuro.

### 5. Diagnóstico — quando a venda trava

Localizar a camada quebrada pela evidência, nesta ordem:

| Camada | Sintoma | Evidência que a condena |
|---|---|---|
| Psicologia do público errada | Cliques/visitas sem conversa, ou conversa com quem não tem a dor | Quem chega ≠ avatar; dores do mapa não aparecem nas conversas reais |
| Prova fraca/ausente | Interesse declarado, "vou pensar", pede desconto cedo | Objeções de confiança dominam; nenhum ativo de prova usável no inventário |
| Oferta | Entende, confia, mas não fecha | Compara com alternativa mais barata/simples; garantia/reversão ausente ou fraca |
| Framing de preço | "Caro" sem pedir detalhe do que inclui | Preço visto antes do valor; âncora ausente; custo da inação nunca quantificado |
| Follow-up/processo | Leads mornos somem; ciclo longo sem retomada | Nenhum follow-up registrado; retomada sem valor novo |

Corrigir **uma camada por vez** e medir de novo — trocar tudo ao mesmo tempo destrói a leitura do que funcionou.

## Saídas

- **Mapa psicológico do cliente-alvo** (1–2 páginas): os 7 campos da etapa 1, cada um com fonte ou selo HIPÓTESE.
- **Ficha de marketing do produto:** posicionamento, escada feature→benefício→identidade, oferta (núcleo + reversão de risco + bônus), mensagens por estágio, inventário de prova (existente × a conquistar).
- **Roteiro de venda:** perguntas de descoberta, apresentação ancorada, respostas às objeções mapeadas, fechamento e follow-up.
- **Diagnóstico** (quando a venda já roda): camada quebrada + evidência + correção única proposta.

## Linhas éticas duras (lei do Felipe)

- **Sem dark patterns**: nada de contagem regressiva falsa, checkbox pré-marcado, cancelamento escondido, "restam 2 vagas" sem vagas reais.
- **Sem prova inventada**: depoimento, número, resultado e escassez só entram se forem reais e verificáveis.
- **Sem explorar vulnerabilidade**: apelo ao medo só onde o risco é real e documentado (ex.: anfitrião que perde reserva por turnover falho) — nunca medo fabricado sobre saúde, família ou finanças.
- **Psicologia é pra encaixe e clareza, não pra vencer resistência legítima.** Se o mapa mostrar que o produto não serve àquela pessoa, a saída da skill é **"não venda"**, com o motivo registrado. Vender o que não serve destrói a prova futura — é prejuízo, não vitória.
- Nenhuma fala, claim ou CTA vai a público sem aprovação do Felipe (regra permanente dele), e produto infantil anuncia pro adulto comprador.

## Limites honestos

- O mapa é tão bom quanto a evidência: sem contato com cliente real, ele é um plano de hipóteses bem organizado — a skill rotula isso em vez de disfarçar.
- Princípios psicológicos são tendências médias de comportamento, não botões: funcionam em taxa, não em indivíduo garantido. Quem prometer conversão certa está vendendo fluff.
- Esta skill não substitui conversa real com cliente (Mom Test/entrevista continuam sendo a fonte primária), nem pesquisa de mercado formal quando a decisão é grande — ela diz quando escalar pra isso.

## Critérios de homologação (→ TESTED)

- Rodar o mapa completo sobre um produto real do Felipe (ex.: Hercules Hub ou a oferta de turnover STR) a partir de evidência existente, com os selos HIPÓTESE onde a evidência faltar.
- Produzir o mapa psicológico + **um ativo de venda real** (roteiro ou seção de página) derivado dele, arquivados como evidência.
- Pelo menos 1 decisão de venda/mensagem mudada pelo mapa (registrada: era X, virou Y, porque o campo Z do mapa mostrou…).

## Evidências

- (vazia — skill criada em 2026-12-08; homologação no primeiro uso real conforme os critérios acima.)

## Skills encadeadas (roteia, não duplica)

- `build-customer-avatar` (MKT-004) e `find-customer-pain-points` (MKT-001) — avatar e dores com evidência (etapa 1).
- `find-ad-angles` (MKT-016) — estágios de consciência de Schwartz e ângulos por estágio.
- `clarify-brand-positioning` (MKT-010) — posicionamento (etapa 3).
- `features-to-benefits` (MKT-008) — escada feature→benefício→identidade (etapa 3).
- `create-service-packages` (MKT-009) — arquitetura de preço/ancoragem honesta (etapas 2–3).
- `create-ctas` (MKT-015) — CTA por nível de compromisso/estágio (etapa 3).
- `find-buying-objections` (MKT-005) — taxonomia e tratamento de objeções (etapas 1 e 4).
- `remove-marketing-fluff` (MKT-014) — poda de claim vazio em qualquer peça produzida.
- `especialista-em-anuncios` (MKT-032) — quando a venda vira mídia paga: canal, plano e teste são dele.
