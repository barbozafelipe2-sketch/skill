# SKILL-HERMES-FIN-004 — Freio de Compra

- **ID:** SKILL-HERMES-FIN-004
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (promovida em 2026-12-09 no primeiro uso real — ver Registro de homologação no Changelog)

## Propósito
Antes de comprar, **simular a vida 72h depois com o objeto em casa**. O impulso compra o momento do clique; esta skill compra os três dias seguintes: onde o objeto vai ficar, quanto vai ser usado de verdade, o que ele desloca (que outra compra some, que espaço ocupa, que hábito muda). Com a simulação na mesa, a decisão — comprar, esperar ou largar — é do Felipe, mas é uma decisão sobre a vida com o objeto, não sobre o anúncio dele. Freio não é proibição: é o test-drive mental que o impulso pula.

## Quando usar (gatilho)
- Felipe mostra intenção de compra não planejada (link, print, "tô pensando em comprar").
- Compra por impulso reconhecível: desconto com contagem regressiva, lançamento, "só hoje".
- Item que duplica algo que ele já tem, ou cuja utilidade depende de hábito que ele ainda não tem.
- Ele pede explicitamente: "freia essa pra mim" / "vale a pena?".

## Quando NÃO usar
- Compra planejada e já decidida por ele com critério (ex.: item de um plano aprovado, reposição de item essencial quebrado): freio em compra decidida é atrito, não ajuda — no máximo, registra.
- Necessidade urgente real (saúde, trabalho, segurança): simular 72h de um item urgente é crueldade burocrática; a urgência verdadeira pula o freio, declarando que pulou.
- Pra julgar o gosto dele: o freio questiona **uso, espaço e deslocamento** — nunca se o objeto é "digno" ou se ele "precisa mesmo disso" em tom moral (ver `espelho-de-gasto`: sem julgamento é a lei da casa).
- Pra executar a compra: comprar é fluxo do `shopping`/checkout com as aprovações próprias; esta skill só decide **antes**.

## Ferramentas e permissões
- **Ferramentas:** os dados do produto (preço total real, não o do anúncio); a memória dele (o que ele já tem parecido, o espaço onde mora, os hábitos reais — ex.: suplementos que ele já toma); o `espelho-de-gasto` (FIN-003) quando o item viraria hábito recorrente.
- **Permissões:** leitura e simulação. Nenhuma compra, nenhum bloqueio de cartão, nenhum cancelamento — o freio é uma conversa com tempo dentro, não um cadeado.

## Entradas
- **O item:** o quê, preço total (com frete/imposto quando houver), de onde veio o impulso (anúncio, indicação, desejo antigo).
- **O contexto real dele:** onde mora hoje e o espaço que tem; o que já possui na mesma função; a rotina onde o item entraria; o estado das decisões financeiras abertas (crédito em limpeza, reserva, objetivos declarados) quando o valor for relevante.

## Saídas
- **A simulação 72h:** dia 1 (chegada, onde fica), dias 2–3 (uso real provável, na rotina dele de verdade), e o estado provável em 30 dias (em uso, encostado ou arrependimento) — com a base de cada projeção (hábito atual dele, não fantasia).
- **O deslocamento:** o que essa compra empurra — outra compra adiada, espaço ocupado, dinheiro que sai de um objetivo declarado.
- **O veredito do freio:** COMPRAR (a simulação sustenta), ESPERAR (a simulação é fraca ou o impulso é o motor — propõe prazo, padrão 72h de espera real) ou LARGAR (a simulação mostra encosto/arrependimento provável) — sempre fundamentado na simulação, nunca no gosto do agente.

## Procedimento
### Etapa 1 — Identificar o motor
1. A compra é planejada (já estava em lista/plano), necessária (repõe algo) ou impulso (nasceu de anúncio/desconto/agora)? Só impulso e compra nova não planejada passam pelo freio completo; planejada registra e segue.
2. Registrar o preço total real — freio com preço de anúncio é simulação falsa.

### Etapa 2 — Simular as 72h
1. **Onde fica:** nomear o lugar físico (ou digital) onde o item vai morar na casa/vida dele hoje. Sem lugar nomeável, a simulação já achou um problema.
2. **Quanto usa:** projetar o uso nos dias 2–3 e em 30 dias a partir da rotina e dos hábitos reais registrados — item que depende de hábito novo nasce com probabilidade declarada, não presumida.
3. **O que desloca:** dinheiro (de qual objetivo/lista sai), espaço, atenção, ou outra compra que morre.

### Etapa 3 — Veredito fundamentado
1. Simulação forte (lugar claro, uso provável alto, deslocamento aceitável) → COMPRAR, e a decisão final é dele como sempre.
2. Simulação fraca ou motor = impulso puro → ESPERAR com prazo (padrão: as próprias 72h — se em 72h ele ainda quiser, com a simulação refeita, compra).
3. Simulação mostra encosto provável → LARGAR, dizendo qual parte da simulação decidiu.
4. Nos três casos, o veredito cita a simulação — "eu acho que não vale" não é veredito de freio.

## Travas (invioláveis)
- **Freio não é proibição:** o Felipe pode comprar contra o veredito, na hora, sem sermão — a skill registra a decisão e segue. Prazer não precisa de licença do agente.
- **Sem julgamento moral:** proibido enquadrar compra como fraqueza, vício ou irresponsabilidade. A simulação fala de lugar, uso e deslocamento — fatos, não caráter.
- **Preço real ou sem veredito:** sem o total (frete/imposto), o freio declara que não pode simular o deslocamento financeiro e limita o veredito ao uso/espaço.
- **Urgência verdadeira pula o freio:** saúde, trabalho e segurança não esperam 72h — declara-se o salto e segue.
- **O freio não compra nem bloqueia:** nenhuma ação de checkout, cartão ou cancelamento sai desta skill.

## Checklist da simulação
- [ ] Motor classificado (planejada / necessária / impulso)
- [ ] Preço total real levantado ou limitação declarada
- [ ] Lugar do item nomeado (ou problema registrado)
- [ ] Uso projetado de hábito real dele, com probabilidade declarada quando depende de hábito novo
- [ ] Deslocamento identificado (dinheiro / espaço / outra compra)
- [ ] Veredito citando a simulação, sem tom moral

## Critérios de aceite
- Todo veredito é reconstruível a partir da simulação registrada (lugar, uso, deslocamento).
- Zero vereditos baseados em gosto do agente ou juízo moral.
- ESPERAR sempre sai com prazo e condição de revisita definidos.

## Limites
- **Simulação é projeção, não profecia:** uso real pode surpreender pros dois lados; o freio reduz compra por impulso, não garante acerto — e compra freada que teria sido boa é custo conhecido do método, declarado.
- **Depende da memória estar certa:** item "duplicado" que ele já deu/vendeu aparece como duplicado — a palavra dele corrige a simulação na hora.
- **Valores pequenos têm freio proporcional:** cafezinho não passa por simulação de 3 etapas; o freio completo é pra compra que dói se errar (critério: ele hesitou, ou o valor compete com um objetivo declarado).

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** a primeira simulação real rodar — uma compra real e pendente dele, simulada por este procedimento com veredito fundamentado na simulação.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Proposta do Hades (2026-12-09):** "Antes de comprar, simula a vida 72h depois com o objeto em casa. Pergunta onde vai ficar, quanto vai usar e o que vai deixar de comprar por isso. Corta compra por impulso sem proibir prazer."
2. **Contexto real do Felipe (`~/MEMORY.md`):** objetivos financeiros declarados dele (carro, reserva do curso de aviação, crédito em limpeza) — a régua do deslocamento financeiro.
3. **Skills primas (fronteiras):** `shopping` (executa a compra quando decidida), `espelho-de-gasto` FIN-003 (mostra o hábito DEPOIS, no agregado; o Freio decide ANTES, item a item).

**Delimitação (v1.2):** Use `freio-de-compra` quando for decidir ANTES de uma compra pessoal, inclusive impulsiva; use `espelho-de-gasto` quando for mostrar pra onde o dinheiro já foi num hábito; use `negociador-de-fornecedor` quando for contratação ou renovação de fornecedor de uma frente de negócio.

## Lições do teste real

### Lições do teste real (v1.2, 2026-12-10)
- Sem total confirmado, o veredito declara o limite: o crédito de US$ 24,97 do Avantera Elevate não foi verificado (e-mail não localizado) e virou condição objetiva de revisita do veredito ESPERAR (entregável `SIMULACAO.md`).
- Motor classificado como planejada-por-análise (não impulso), mas o freio completo se justificou por ser assinatura recorrente nova em tensão com os objetivos declarados.
- O uso projetado foi alto porque o hábito de cápsulas já existe (não depende de hábito novo); o deslocamento identificado foi a recorrência nova contra limpeza de crédito, carro e reserva da aviação.

## Changelog
- **v1.0 (2026-12-09):** criação da skill — uma das 10 skills pessoais do Hades aprovadas pelo Felipe pro mesmo pipeline. Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo pós-criação (Protocolo Universal) + scan SkillSpector SAFE (score 0) — correção tipográfica ("encosto/arrependimento"); completude do skill mode confirmada. Scan SkillSpector SAFE.
- **v1.1 → TESTED (2026-12-09) — Registro de homologação:** primeiro uso real executado pelo procedimento desta skill, com desenho de teste registrado antes da conferência e QC item a item: simulação 72h real do Avantera Elevate: veredito ESPERAR fundamentado (crédito de US$ 24,97 não verificado + recorrência nova na semana de arrumar os cartões), condições de revisita objetivas. Evidência completa: `~/workspace/hades-10-skills-pessoais/testes/freio-de-compra/REPORT.md`.
- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.
