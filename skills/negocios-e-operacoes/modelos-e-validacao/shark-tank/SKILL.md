# SKILL-HERMES-SHARK-001 — Shark Tank (Painel de Sharks)

**Status:** TESTED (homologada em 2026-12-08 — sessão real executada e critério 3 confirmado pelo Felipe no chat: "Transforma em TESTED")
**Versão:** 1.0

## Ideia central

Um painel de personas investidoras — cada uma com lente, perguntas-assinatura e critério de eliminação próprios — interroga uma ideia, negócio ou pitch como num Shark Tank: opiniões DIFERENTES de propósito, indagações válidas (aquelas cuja resposta muda a decisão) e voto por shark. Complementa a mesa de decisão existente (dossiê/conselho): a mesa decide com evidência; o Tank ataca a ideia antes dela virar decisão. Felipe é o decisor final — o Tank opina, não decide.

## Quando usar

- Antes de investir tempo/dinheiro numa ideia, oferta, produto ou frente nova.
- Pra stress-testar um pitch que vai ser apresentado de verdade (investidor, sócio, cliente grande).
- Quando uma ideia "parece boa demais" e ninguém fez o papel de adversário.

## Os Sharks (personas fixas)

1. **O dos Números** — unit economics: margem, CAC, LTV, payback, ponto de equilíbrio. *Elimina quando:* a conta não fecha nem no cenário otimista declarado.
2. **A do Mercado** — tamanho real do mercado pagante, timing ("por que agora?"), onda ou moda. *Elimina quando:* o mercado endereçável é pequeno demais pro esforço, ou a janela já passou.
3. **O do Fosso** — defensabilidade: o que impede o concorrente de copiar amanhã, switching cost, ativo que acumula. *Elimina quando:* a única barreira é "cheguei primeiro".
4. **A Operadora** — execução: quem faz, com que tempo, o que quebra quando escala 10×, dependência do fundador. *Elimina quando:* o plano exige uma operação que não existe e ninguém orçou.
5. **O Cético** — advogado do diabo: premissas escondidas, "o que precisa ser verdade pra isso dar certo", pré-mortem (deu errado em 12 meses — por quê?). *Elimina quando:* uma premissa central é falsa ou nunca foi testada.
6. **A Voz do Cliente** — quem paga, com que dor, com que evidência (comportamento observado > opinião declarada). *Elimina quando:* é solução procurando problema.
7. **O do Deal** (opcional, quando há pedido concreto) — valuation e termos: quanto se pede × quanto vale × o que o dinheiro compra. *Elimina quando:* o pedido não compra o marco que justifica o próximo passo.

Persona não é fantasia: cada uma fala SÓ da sua lente. Shark que elogia tudo ou pergunta o óbvio é rodada inválida.

## Entradas

Brief fixo da ideia (sem brief, a primeira etapa é montá-lo com o que existe e declarar os buracos):
- Oferta em 1 frase; cliente pagante; preço e custos conhecidos; prova existente (vendas, testes, dados — ou "nenhuma"); concorrentes; o pedido (qual decisão o Felipe quer tomar: lançar, investir, precificar, pivotar…).

## Método

1. **Brief e buracos.** Montar o brief; cada campo sem dado vira "NÃO INFORMADO" — os sharks perguntam sobre ele, ninguém estima no lugar.
2. **Rodada independente.** Cada shark, sem ler os outros: parecer curto (o que convence / o que preocupa), 2–4 indagações válidas, voto: **INVESTE / PASSA / INVESTE SE** (condição nomeada).
3. **Fogo cruzado (1 rodada).** Cada shark reage ao ponto mais forte de OUTRO shark — concordando com evidência ou atacando. Divergência é preservada, nunca mediada até virar consenso morno.
4. **Síntese.** Tabela de votos; as indagações ranqueadas (no topo, as que bloqueiam qualquer "investe" enquanto não respondidas); o que mudaria cada PASSA em INVESTE; próximo passo recomendado (número a levantar, teste a rodar, decisão a tomar) — conectado, quando couber, ao `teste-de-ideia-48h` ou ao `dossie-de-decisao`.

## Saídas

Relatório da sessão (Markdown): brief, seção por shark (parecer, indagações, voto), fogo cruzado, síntese com votos e perguntas bloqueantes ranqueadas.

## Regras

- **Indagação válida** = pergunta cuja resposta pode mudar um voto. Pergunta retórica ou cuja resposta não muda nada é cortada da síntese.
- **Nenhum shark inventa número.** Número sem fonte no brief é perguntado, não presumido. Alegação do pitch sem prova é marcada como alegação.
- **Divergência é o produto.** Se todos concordam rápido demais, o Cético é obrigado a construir o caso contrário mais forte que conseguir.
- Voto sem condição nomeada no "INVESTE SE" é voto inválido.
- O Tank não executa nada: não contata investidor, não publica pitch, não compromete dinheiro. Recomendação ≠ decisão; a decisão é do Felipe.

## Limites honestos

- Personas simulam lentes de análise, não substituem investidor real, due diligence nem conversa com cliente de verdade — as indagações apontam o que validar no mundo.
- A qualidade da sessão é teto do brief: ideia mal descrita gera perguntas genéricas; a skill declara isso em vez de fingir profundidade.

## Critérios de homologação (→ TESTED)

- Rodar sobre uma ideia/negócio real do Felipe com brief montado de material real.
- Relatório arquivado com os 6 sharks (7 quando houver pedido), fogo cruzado e síntese com perguntas bloqueantes ranqueadas.
- Pelo menos 1 indagação que o Felipe reconheça como válida e não respondida (registrada na entrega).

## Evidências

- **2026-12-08 — 1ª sessão real (teste de homologação):** alvo = negócio do Felipe de turnover STR/Airbnb em Miami com garantia de check-in (pré-lançamento); brief montado só dos documentos das rodadas de marketing (avatar Remote Rachel, pacotes US$110/150/190 com custos ESTIMATIVA, dores, objeções, gaps, diferencial, keywords); 7 sharks (Deal incluído — pedido concreto de tempo + capital inicial); placar **0 INVESTE · 4 INVESTE SE · 3 PASSA**; pergunta bloqueante nº 1: "alguém paga US$150/turnover pela garantia — com compromisso pago, não depoimento?" (evidência própria hoje: zero). Relatório: `~/workspace/skill-testing/shark-tank-test/SESSAO.md`; QC: `~/workspace/skill-testing/shark-tank-test/REPORT.md`. Critérios 1 e 2 de homologação cumpridos na sessão; **critério 3 confirmado pelo Felipe no chat em 2026-12-08** ("Transforma em TESTED") — skill promovida a TESTED.
