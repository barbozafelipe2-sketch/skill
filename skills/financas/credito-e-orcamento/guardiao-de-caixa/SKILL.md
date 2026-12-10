# SKILL-HERMES-BIZ-006 — Guardião de Caixa

- **ID:** SKILL-HERMES-BIZ-006
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (criada por ordem do Felipe em 2026-12-09, a partir da proposta nº 6 do lote business tool do Hades; nasce documentada — vira TESTED após a primeira visão de caixa real com QC aprovado, conforme homologacao-real)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "mostra o caixa de verdade, não o faturamento: o que entra, o que sai, o que vence essa semana e o que não pode esperar; empresa que não quebra vendendo muito".

## Propósito
Faturamento bonito com caixa vazio quebra empresa que vende muito. Esta skill produz a **visão semanal de liquidez** do Felipe (pessoal + frentes, separadas): o que há disponível **hoje** (com a data de cada saldo), o que **entra** com data e confiança, o que **sai e vence** nesta semana e na próxima, e **o que não pode esperar** — os itens cuja consequência de atraso é real (serviço cortado, taxa, perda de janela). A régua central é a honestidade temporal: número velho é rotulado velho, número desconhecido é declarado desconhecido — a visão nunca finge uma precisão que as fontes não têm.

## Quando usar (gatilho)
- Na revisão semanal de caixa (ritual fixo, mesmo dia da semana).
- Antes de uma decisão de gasto relevante (assinatura, top-up, compra, aplicação).
- Quando um pagamento falha ou um vencimento se aproxima sem cobertura confirmada.
- Felipe pergunta "como está o caixa?", "o que vence agora?" ou "posso gastar X?".

## Quando NÃO usar
- Pra pagar, transferir ou gastar: execução é ato do Felipe (ou da frente com a autorização dele). A skill mostra; não movimenta.
- Pra contabilidade/fiscal: isto é visão operacional de liquidez, não escrituração — limites declarados abaixo.
- Com zero fontes de saldo: sem nenhuma fonte datada, a entrega é a lista do que falta conectar/apurar, não uma visão fabricada.

## Relação com as primas (sem duplicar)
- **financial-planning (skill de sistema):** constrói orçamento, testa compra e planeja dívida a partir de gastos reconciliados. Esta skill é a **foto semanal operacional** (entra/sai/vence/não-pode-esperar); o planejamento consome a foto, não a substitui.
- **financeiro-da-operacao (NEG-004):** é o financeiro **da operação de campo** do turnover (livro por serviço, reserva da garantia, P&L). O guardião de caixa olha a **liquidez consolidada** do Felipe e das frentes na semana — o P&L do NEG-004 é uma das fontes, não o entregável.
- **radar-de-trials-e-renovacoes (FIN-001):** vigia trials e renovações de assinaturas (o que vai cobrar e quando). Os vencimentos que ele detecta **alimentam** a lista de saídas desta skill; a decisão de renovar/cancelar continua sendo item do radar + Felipe.
- **espelho-de-gasto (FIN-003, lote pessoal):** mostra o custo de 30 dias dos hábitos. O guardião é caixa (disponibilidade × vencimento), não comportamento de gasto.
- **dossie-de-decisao (DEC-001):** gasto com prazo e consequência que exige decisão vira item da fila do DEC-001 com esta visão como anexo factual.
- **espelho-de-gasto (FIN-003) — delimitação explícita:** Use o guardião de caixa quando é a liquidez das frentes de negócio (e do pessoal consolidado) com frescor de dado datado por fonte; use o espelho-de-gasto quando é o gasto pessoal lido de extratos/Plaid como comportamento de consumo.
- **tradutor-de-dado-bruto (BIZ-001):** lê **uma tabela específica sob demanda** e devolve a leitura de dono dela. Use o guardião quando é vigiar o caixa continuamente, semana a semana; use o tradutor quando é interpretar um relatório/extrato pontual.

## Ferramentas e permissões
- **Ferramentas:** fontes de saldo e movimentação disponíveis (conector Plaid quando acessível, e-mails de cobrança/falha, memória registrada, extratos que o Felipe fornecer).
- **Permissões:** leitura das fontes e escrita da visão. Nenhuma permissão de movimentar dinheiro, atualizar cartão ou renegociar — atos do Felipe.

## Entradas
- **Saldos:** por conta, com **valor e data da leitura** — saldo sem data não entra como saldo, entra como "último conhecido em <data>".
- **Entradas previstas:** fonte, valor, data esperada e confiança (confirmada / esperada / incerta).
- **Saídas e vencimentos:** item, valor (ou "valor não informado na fonte"), vencimento, consequência do atraso quando documentada.
- **Falhas e alertas vivos:** pagamentos recusados, cartões a atualizar, serviços em risco — com a data do alerta.

## Saídas
- **Foto de hoje:** saldos por conta com a data de cada um e o total **somente** se as datas forem compatíveis (senão, saldos listados sem soma fingida).
- **Entra:** lista datada da semana e da próxima, com confiança por item.
- **Sai/vence:** lista datada da semana e da próxima, com valor ou "não informado" e consequência do atraso quando documentada.
- **Não pode esperar:** os 1–3 itens cuja consequência é real e próxima, nomeados com o porquê.
- **Velho/desconhecido:** a seção obrigatória — tudo que está defasado, sem data ou sem fonte, com o que falta pra atualizar.

## Procedimento
### Etapa 1 — Coletar com data
1. Reunir saldos, entradas, saídas e alertas das fontes disponíveis, registrando **a data de cada dado** ao lado do valor.
2. Fonte que não responde (conector fora, e-mail sem valor): item entra como desconhecido nomeado — nunca omitido em silêncio.

### Etapa 2 — Montar a semana
1. Janela: esta semana e a próxima (datas explícitas). Item sem data de vencimento conhecida vai pra "velho/desconhecido" ou "sem data apurada", nunca distribuído por chute.
2. Separar pessoal × frentes quando a fonte permite; misturar só com o rótulo de que está misturado.

### Etapa 3 — Apontar o que não pode esperar
1. Cruzar vencimentos × saldos datados × consequências documentadas e nomear no máximo 3 itens críticos, cada um com: vence quando, consequência se atrasar, cobertura conhecida ou desconhecida.
2. Cobertura desconhecida é dita como desconhecida — "não sei se tem saldo" é uma resposta válida e obrigatória quando é a verdade.

### Etapa 4 — Entregar datada
1. A visão sai com a data de emissão e a data de cada fonte — visão sem data de fonte é rascunho, não entregável.
2. Decisão de gasto pendente vira referência ao DEC-001 ou ao radar, sem a skill decidir.

## Travas (invioláveis)
- **Saldo sem data não é saldo:** é "último conhecido", rotulado com a data dele em qualquer uso.
- **Nenhuma soma de datas incompatíveis:** total consolidado só com leituras da mesma janela; fora dela, lista-se sem somar.
- **Desconhecido declarado, nunca preenchido:** valor, vencimento ou cobertura que a fonte não dá aparecem como desconhecidos — estimar em silêncio invalida a visão.
- **A skill não movimenta dinheiro:** não paga, não transfere, não atualiza cartão, não cancela — mostra e nomeia.

## Checklist da visão
- [ ] Cada saldo com valor **e** data da leitura
- [ ] Entradas com data esperada e confiança por item
- [ ] Saídas/vencimentos com valor (ou "não informado") e consequência quando documentada
- [ ] "Não pode esperar" com no máximo 3 itens, cada um fundamentado
- [ ] Seção velho/desconhecido presente e honesta
- [ ] Nenhuma soma misturando datas incompatíveis sem rótulo
- [ ] Data de emissão e datas das fontes no documento

## Critérios de aceite
- O Felipe sabe, ao ler: quanto há (e de quando é esse número), o que vence antes do próximo dinheiro certo, e o que não pode esperar.
- Todo número é reabrível na fonte citada, com a data dela.
- Zero precisão fingida: o que é velho parece velho; o que é desconhecido está nomeado.

## Limites
- **Foto, não filme:** a visão vale no instante das fontes; saldo muda no dia seguinte e a visão não se atualiza sozinha.
- **Depende de acesso:** sem conector bancário acessível, a visão vive de e-mails, memória e o que o Felipe informar — e o limite aparece na seção de desconhecidos, não escondido.
- **Não é contabilidade nem aconselhamento financeiro regulado:** é organização operacional de liquidez do próprio Felipe.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** uma visão semanal real for produzida só de fontes documentadas, com datas em cada número, desconhecidos nomeados e o checklist completo — com o relatório de QC registrado.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Fontes de cada visão** (conector bancário, e-mails de cobrança, memória registrada) — citadas item a item com suas datas; a visão nunca usa número sem fonte datada.
2. **~/MEMORY.md** — itens documentados do Felipe (pagamentos falhados, renovações, saldos históricos) usados como ponto de partida do primeiro teste, sempre com a data original do registro.

## Changelog
- **v1.0 (2026-12-09):** criação da skill — lote business tool das propostas do Hades, ordem do Felipe ("mesmo pipeline"). Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo contra o Protocolo Universal (skill mode completo: ID/versão, entradas, saídas, ferramentas, permissões, limites, critérios, testes, evidências — todos presentes) e contra as fronteiras com as primas declaradas; SkillSpector estático (--no-llm): **SAFE, score 0, 0 issues** (relatório em ~/workspace/tools/skillspector-reports/hades-10-business/guardiao-de-caixa.json). Nenhuma correção estrutural necessária; versão promovida pelo ciclo de auditoria.
- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.

## Evidências de homologação
- **TESTED em 2026-12-09** (teste real do pipeline do lote business): visão de caixa da semana só de itens documentados de ~/MEMORY.md (VISAO-CAIXA.md) — saldo velho rotulado (Wells Fargo 2026-12-02), total consolidado deliberadamente não calculado, desconhecidos nomeados. Relatório: ~/workspace/hades-10-skills-business/testes/guardiao-de-caixa/REPORT.md.

### Lições do teste real (v1.2, 2026-12-10)
- Entregável do teste: VISAO-CAIXA.md — visão da semana construída só de itens documentados em ~/MEMORY.md, com data de emissão e data de cada fonte.
- Disciplina provada: o saldo do Wells Fargo (US$1,05, leitura de 2026-12-02) foi rotulado VELHO e o total consolidado foi deliberadamente NÃO calculado, porque somar datas incompatíveis fingiria precisão.
- A skill recusou somar dado velho: Capital One entrou como desconhecido nomeado e o salário como entrada incerta (pergunta de 2026-12-02 sem resposta registrada) — desconhecido declarado, nunca estimado.
- Mesmo sem precisão, a visão entregou o acionável: 3 itens que não podem esperar (cartão do ChatGPT Plus, apurar a conta de luz, confirmar o salário), com vencimentos documentados (DashPass US$9,99; ElevenLabs até 2026-12-23).
