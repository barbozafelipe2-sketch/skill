# SKILL-HERMES-AUTO-002 — Automação de Conteúdo (pipeline com portão de aprovação)

**Status:** DOCUMENTED (criada em 2026-12-08 — conhecimento documentado, não capacidade certificada)
**Versão:** 1.0

## Ideia central

Um pipeline único por canal que leva conteúdo da captura à publicação sem perder o controle: capturar → fila de produção → **portão de aprovação do Felipe** → agendamento → publicação → registro de performance. A automação move, organiza, lembra e registra; quem decide o que vai ao ar é o Felipe. Pipeline sem portão não é automação de conteúdo — é risco de publicação.

## Constituição das automações (vale pra toda a família AUTO)

1. **Portão humano** antes de publicar qualquer coisa — vale em dobro aqui: nada vai ao ar sem aprovação expressa do Felipe sobre AQUELE item.
2. **Idempotência** — o mesmo item agendado/publicado duas vezes é falha do pipeline, não azar: cada item tem ID único e estado na fila.
3. **Log auditável** — cada item carrega sua história: origem, quem aprovou, quando, onde foi publicado, link final.
4. **Kill switch** — pausar o pipeline inteiro (ou um canal) em 1 ação, sem apagar a fila.

## Regras permanentes do Felipe embutidas (não negociar no desenho)

- **Nada publica sem aprovação dele** — nem "só desta vez", nem item "óbvio". Aprovação é por item ou por lote explicitamente nomeado.
- **Separação de canais:** Olympus Adventures = crianças/workbook; Blue Blood = adultos/saga. Assunto, material e fila de um canal NUNCA vazam pro outro.
- Sem link de compra/CTA de venda pro Olympus Adventures antes do Gate 2 (prova física + checkout testado) — o pipeline bloqueia item com CTA de compra enquanto o gate estiver fechado.
- Produção dos Shorts da Blue Blood está PARADA por ordem dele (2026-12-03): a fila desse canal nasce pausada e só anda com ordem nova.

## Quando usar

- Pra estruturar ou auditar o fluxo de conteúdo de um canal (YouTube, Instagram, TikTok) do Felipe ou de cliente.
- Quando conteúdo se perde entre ideia, produção e postagem por falta de fila e estado.
- Pra desenhar o agendamento/publicação assistida de um canal novo.

## Entradas

- Canal e formato(s): plataforma, tipos de item (vídeo, carrossel, story, post), frequência alvo.
- Fontes de captura daquele canal (criadores monitorados, ideias do Felipe, material próprio) e o destino da fila.
- Estado dos gates daquele canal (ex.: Gate 2 do OA aberto/fechado; parada vigente da Blue Blood).

## Método

1. **Captura.** Entrada bruta cai na fila como item com origem e data — reutiliza `captura-do-radar` (SKILL-HERMES-CAP-001) quando a fonte for criador monitorado: material bruto arquivado ANTES de qualquer análise. Item sem origem registrada não entra na fila.
2. **Triagem e produção.** Item é classificado (serve / não serve / falta material) e anda pela fila de produção com estados nomeados: `capturado → em produção → pronto pra revisão → aprovado → agendado → publicado → medido`. Estado vive em arquivo/fila, não na memória de uma sessão.
3. **Portão de aprovação.** Item "pronto pra revisão" PARA e espera o Felipe. Ele aprova, pede ajuste ou mata o item — os três resultados são registrados. Silêncio dele não é aprovação: item sem ok fica parado, e o pipeline só lembra (uma vez por ciclo combinado, sem spam).
4. **Agendamento.** Item aprovado entra no calendário do canal respeitando frequência e melhor janela conhecida do canal — janela é hipótese registrada, não verdade: o log de performance é quem a corrige com o tempo.
5. **Publicação.** No horário, publica pelo conector/ferramenta oficial do canal e grava o link/ID real do post no item. Falha de publicação volta o item pra `aprovado` com o erro no log — nunca marca como publicado sem prova (link ou ID conferido).
6. **Registro de performance.** Em janelas definidas (24h/7d, conforme o canal), coletar as métricas disponíveis do item e anexar ao registro. Métrica que a plataforma não expõe não é estimada — fica "não disponível".
7. **Revisão do pipeline.** Periodicamente: taxa de aprovação do Felipe, itens mortos na fila e por quê, performance por tipo de item. O pipeline aprende com o log — ajuste de critério é decisão registrada, não deriva silenciosa.

## Saídas

- Fila do canal com estados e histórico por item, calendário de agendamento, registro de performance por item publicado.

## Encadeia (não duplica)

- `captura-do-radar` na captura; `olympus_adventures_instagram` e `social_publishing` no conteúdo e nas boas práticas por canal — esta skill é o TRILHO, elas são o CONTEÚDO.
- `vigia` (SKILL-HERMES-VIGIA-001) quando a produção de um lote virar programa longo com fila própria e retomada após falha.
- `automacao-de-monitoramento` (AUTO-004) pra coletar métricas e detectar mudanças nos canais.

## Regras

- Aprovação genérica ("pode postando aí") não abre o portão pra itens futuros: vale pro lote nomeado, e o pipeline registra o escopo do ok.
- Item de canal infantil jamais carrega CTA proibido pelo gate vigente — a checagem é do pipeline ANTES do portão, pra não gastar atenção do Felipe com item inválido.
- Conta e credencial de canal são do dono do canal; o pipeline nunca posta de conta que não foi explicitamente conectada pra isso.

## Limites honestos

- Plataformas mudam API, limite e política de automação; o que hoje agenda por conector amanhã pode exigir passo manual — o desenho marca quais trechos dependem de conector e quais são manuais assistidos.
- Agendamento não garante alcance: o pipeline controla processo, não algoritmo de plataforma.
- Esta skill desenha o trilho; publicar de verdade segue a aprovação do Felipe item a item, sempre.

## Critérios de homologação (→ TESTED)

- Um pipeline completo rodado pra um canal real: captura → produção → portão segurou um item sem aprovação (prova negativa) e um item aprovado foi agendado/publicado com link registrado no log.

## Evidências

- (vazia — nasce DOCUMENTED em 2026-12-08)
