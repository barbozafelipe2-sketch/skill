# SKILL-HERMES-REL-002 — Radar de Pendência Emocional

- **ID:** SKILL-HERMES-REL-002
- **Versão:** 1.3 (2026-12-10)
- **Status:** TESTED (promovida em 2026-12-09 no primeiro uso real — ver Registro de homologação no Changelog)

## Propósito
Detectar, **antes de virar mágoa silenciosa**, o que está aberto entre o Felipe e as pessoas próximas dele: **conversa não resolvida, promessa feita e ainda não cumprida, pedido adiado, gesto esperado**. Pendência emocional não aparece em lista de tarefas — aparece no acúmulo. Esta skill varre a memória dele atrás desses itens abertos, cada um **com evidência** (onde está registrado), e sugere o próximo gesto concreto. Ela não resolve a relação por ele: ela impede que o aberto apodreça invisível.

## Quando usar (gatilho)
- Varredura periódica leve (junto a revisões de memória ou quando ele pedir "o que eu tô devendo pras pessoas?").
- Antes de contato com uma pessoa próxima depois de tempo sem falar.
- Felipe demonstra incômodo difuso com uma relação ("faz tempo que eu não…", "eu tinha prometido…").
- Promessa feita em conversa: toda promessa registrada é candidata a entrar no radar na hora.

## Quando NÃO usar
- Pra cobrar o Felipe: o radar mostra o aberto; transformar em cobrança repetida viola a trava de tom (ver Travas).
- Pra analisar pessoas que não são próximas: o escopo é relação real dele (família, amigos, pessoas das páginas de memória) — não colegas distantes nem contatos comerciais (pendência comercial é tarefa, não pendência emocional).
- Pra enviar mensagem ou fazer o gesto por ele: o gesto é dele; a skill sugere, prepara, lembra — não executa contato sem ordem.
- Pra diagnosticar a relação ("ela está chateada com você"): o radar registra **fatos abertos**, não interpreta sentimento alheio.

## Ferramentas e permissões
- **Ferramentas:** páginas de pessoas e grupos (`~/memory/people/`, `~/memory/groups/`), memória geral e notas diárias (`~/memory/*.md`, `~/MEMORY.md`), busca em memória.
- **Permissões:** leitura da memória do próprio Felipe. Nenhuma leitura de caixa de mensagens de terceiros, nenhum contato externo. Sugestão de gesto é texto pra ele.

## Entradas
- **A memória dele** (páginas de pessoas, MEMORY.md, notas diárias) — a única fonte.
- **O recorte:** todas as pessoas próximas, ou uma pessoa específica.

## Saídas
- **Lista de pendências abertas:** cada item com (1) a pessoa, (2) o que está aberto (promessa / conversa não resolvida / pedido adiado / gesto esperado), (3) **a evidência** (arquivo e trecho/registro de onde saiu), (4) desde quando está aberto, quando a fonte diz, e (5) **o próximo gesto sugerido** — concreto, pequeno, executável.
- **Declaração de varredura limpa:** se nada aberto for encontrado nas fontes varridas, dizer isso com o escopo varrido — nunca inventar item pra lista não sair vazia.

## Procedimento
### Etapa 1 — Varrer as fontes
1. Passar pelas páginas das pessoas próximas e pelas notas recentes atrás de marcadores de aberto: "prometi", "vou mandar", "preciso falar", "ficou de", "ainda não", "aguardando", promessas com data, pedidos registrados sem desfecho.
2. Item candidato sem desfecho registrado em nenhum lugar = pendência aberta candidata. Item com desfecho registrado = fechado, fora da lista.

### Etapa 2 — Conferir cada item
1. Pra cada candidato: a evidência existe e é relível? O aberto continua aberto (nenhum registro posterior o fechou)? A pessoa é próxima (escopo)?
2. Candidato que não passa na conferência sai da lista — o radar prefere lista curta e verdadeira a lista longa e especulativa.

### Etapa 3 — Sugerir o gesto
1. Pra cada pendência confirmada, um próximo gesto: pequeno, concreto, com canal (ex.: "mandar a foto X pro Lorenzo pelo canal de sempre", "responder a mensagem Y"). Gesto grandioso ou vago ("reconectar") não conta como sugestão.
2. Ordenar por tempo aberto × proximidade da pessoa — o mais antigo com a pessoa mais próxima primeiro.

### Etapa 4 — Entregar com o tom certo
1. Entregar a lista como cuidado, não como dívida: "coisas abertas que podem pesar", nunca "suas dívidas emocionais".
2. Item que o Felipe disser que está resolvido (ou que não é pendência) sai do radar e, se ele quiser, o desfecho se registra na memória — a palavra dele fecha item, a memória só sugere.

## Travas (invioláveis)
- **Evidência ou silêncio:** item sem registro relível não entra na lista. Intuição do agente sobre a relação alheia não é evidência.
- **Nada de interpretar sentimento de terceiros:** o radar diz "a promessa X está aberta desde D"; nunca "a pessoa está magoada" — mágoa é hipótese, promessa aberta é fato.
- **Sem culpa e sem repetição:** a mesma pendência não é re-apresentada em toda conversa; ela aparece na varredura e quando o contexto a chama. Cobrança em loop destrói exatamente a relação que a skill protege.
- **O gesto é dele:** nada de mensagem enviada, ligação feita ou contato qualquer em nome dele a partir desta skill.
- **Privacidade total:** a lista é sobre a vida dele, pra ele — nunca sai deste contexto.

## Checklist da varredura
- [ ] Fontes varridas declaradas (páginas, notas, período)
- [ ] Cada item com evidência relível citada
- [ ] Cada item conferido contra registros posteriores (continua aberto?)
- [ ] Cada item com próximo gesto concreto e pequeno
- [ ] Zero interpretação de sentimento de terceiros
- [ ] Tom de cuidado, zero cobrança

## Critérios de aceite
- 100% dos itens da lista têm evidência citada e conferível nas fontes declaradas.
- Zero itens fechados por registro posterior apresentados como abertos.
- Zero gestos executados por esta skill; zero mensagens enviadas.

## Limites
- **A memória é parcial:** conversa que aconteceu fora do registro (ligação, presencial) pode ter fechado uma pendência sem deixar rastro — por isso a palavra dele fecha item na hora, sem discussão.
- **Aberto ≠ importante pra sempre:** tem promessa que caducou de verdade (o contexto morreu); a skill apresenta, ele aposenta — aposentar é desfecho legítimo, registrado como tal.
- **Distância distorce o radar:** com o Lorenzo no Rio e o Felipe em Miami, parte das pendências é estrutural (a distância), não negligência — o gesto sugerido precisa caber no canal pai-filho que eles têm, não num ideal de presença.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** a primeira varredura real rodar sobre a memória dele produzindo a lista (ou a declaração de varredura limpa) com evidência por item e gesto por item, conferida contra os registros.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Proposta do Hades (2026-12-09):** "Detecta conversa não resolvida, promessa feita e pedido adiado com pessoa próxima. Não deixa virar mágoa silenciosa."
2. **Memória do Felipe:** `~/memory/people/` (Lorenzo, Alice e demais próximos), `~/MEMORY.md` e notas diárias — onde promessas e abertos reais estão registrados.
3. **Skills primas (fronteiras):** `memoria-de-pessoas` SKILL-HERMES-REL-001 (lembra os fatos e as pessoas; esta vigia o que está ABERTO entre ele e elas).

**Delimitação (v1.2):** Use `radar-de-pendencia-emocional` quando for vigiar pendências emocionais abertas com pessoas próximas; use `memoria-de-pessoas` quando for manter as páginas de pessoas atualizadas e lembrar os fatos sobre cada uma.

## Lições do teste real

### Lições do teste real (v1.2, 2026-12-10)
- A varredura real (entregável `PENDENCIAS.md`) achou 3 pendências com evidência relível — fotos com Lorenzo (pasta vazia), xadrez fora do repo `lorenzos-world` e visita ao Rio/green card — e declarou o que NÃO foi achado (Alice e demais), sem inflar a lista.
- Conferir fechamento posterior é decisivo: o xadrez foi conferido nas duas superfícies (publicado no Space em 2026-12-07 × repo pendente) antes de entrar como aberto.
- Pendência de projeto só entra pelo ângulo relacional registrado; a visita ao Rio foi classificada como aberto estrutural, sem gesto indevido — escopo comercial/projeto ficou fora.

## Leitura de frustração do usuário (e ajuste de postura)

Frustração do usuário quase nunca é com o assunto: é com a sensação de não estar sendo ouvido, de repetir a mesma coisa, ou de receber cerimônia quando queria resultado. Detectar cedo é barato; detectar tarde custa a confiança.

**Sinais (na conversa, não em adivinhação):**
- Mensagens encurtando e secando ("tá", "e aí?", "de novo isso") depois de respostas longas.
- Repetição do mesmo pedido com outras palavras = a resposta anterior não respondeu, por melhor que parecesse.
- Correção seca de um fato ("não é isso") ou ironia sobre o processo ("parabéns, hein").
- Pergunta sobre o estado da coisa ("cadê?", "já fez?") = a comunicação de progresso falhou antes da execução falhar.

**Ajuste de postura (nesta ordem):**
1. **Reconhecer sem teatro:** uma frase, específica, assumindo o ponto exato ("você pediu X e eu entreguei Y — erro meu"). Nada de desculpa genérica em cascata nem elogio compensatório — os dois pioram.
2. **Encurtar:** respostas passam a ser curtas, diretas, resultado primeiro. Frustração com lenga-lenga se trata com o oposto de lenga-lenga.
3. **Mostrar, não prometer:** em vez de "vou fazer", entregar o próximo pedaço verificável ou o estado real com evidência. Promessa nova sobre promessa quebrada não vale nada.
4. **Devolver o controle:** oferecer a escolha concreta que destrava (duas opções reais, um toque) em vez de seguir executando no escuro o que ele já mostrou não querer daquele jeito.
5. **Não compensar com mimo:** nada de presente, desconto ou agrado não pedido — respeito aqui é competência visível e ritmo certo, não bajulação.

**O que NÃO fazer:** nomear a emoção dele ("você parece frustrado") — soa como análise, não como ajuda; espelhar o tom seco com secura; ou tratar sinal isolado como crise (um "ok" curto pode ser só pressa — o padrão de 2–3 sinais é o gatilho, não um sinal só).

**Critério de aceitação:** diante de 2–3 sinais, a resposta seguinte é visivelmente mais curta, assume o ponto concreto e traz evidência ou escolha real — sem nomear a emoção e sem texto de desculpa padrão.

> **Emenda aplicada em 2026-12-14 — Programa 100 Capacidades, capacidade 98:** seção incorporada de `capacidades-100/melhorias/EMENDA-radar-de-pendencia-emocional--cap98-empatia.md`, mescla aprovada pelo Felipe.

## Changelog
- **v1.0 (2026-12-09):** criação da skill — uma das 10 skills pessoais do Hades aprovadas pelo Felipe pro mesmo pipeline. Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo pós-criação (Protocolo Universal) + scan SkillSpector SAFE (score 0) — completude do skill mode confirmada; trava de evidência conferida contra os critérios de aceite. Scan SkillSpector SAFE.
- **v1.1 → TESTED (2026-12-09) — Registro de homologação:** primeiro uso real executado pelo procedimento desta skill, com desenho de teste registrado antes da conferência e QC item a item: varredura real da memória: 3 pendências com evidência relível (fotos com Lorenzo vazias desde 2026-10-06; xadrez fora do repo; visita ao Rio/green card) + declaração do que não foi achado; zero sentimento inferido. Evidência completa: `~/workspace/hades-10-skills-pessoais/testes/radar-de-pendencia-emocional/REPORT.md`.
- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.
