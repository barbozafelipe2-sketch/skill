# SKILL-HERMES-BIZ-004 — Precificador Vivo

- **ID:** SKILL-HERMES-BIZ-004
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (criada por ordem do Felipe em 2026-12-09, a partir da proposta nº 4 do lote business tool do Hades; nasce documentada — vira TESTED após o primeiro teste de preço real com QC aprovado, conforme homologacao-real)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "testa preço com número real, não com achismo; mostra quanto subir sem perder cliente e quanto descer sem perder lucro; preço que cresce o caixa, não só o volume".

## Propósito
Preço definido por achismo é margem doada ou cliente perdido sem saber qual dos dois. Esta skill testa preço com **número real**: pega a oferta, o custo conhecido (com a fonte e a data dele) e a faixa praticada, e devolve **cenários calculados** — o que acontece com margem e caixa em cada preço candidato, onde está o piso que não pode ser furado, quanto subir é defensável e quanto descer custa — sempre separando o que é **medido**, o que é **estimativa rotulada** e o que **falta validar** antes de confiar no cenário.

## Quando usar (gatilho)
- Antes de lançar ou mudar o preço de qualquer oferta (serviço, produto, assinatura).
- Quando um custo real muda e a margem precisa ser re-testada.
- Quando surge pressão pra descontar: a skill mostra o custo do desconto em volume necessário pra empatar.
- Na revisão periódica de preço de uma frente ativa.

## Quando NÃO usar
- Pra decidir o preço: a skill calcula cenários; quem fixa o preço é o Felipe.
- Pra negociar com o cliente: conversa de preço é de `atendimento-ao-cliente`/`vendas-psicologia-do-cliente`, armada com os números daqui.
- Com custo desconhecido e sem estimativa rotulável: sem base de custo, a skill devolve "o que falta medir" em vez de cenário fictício.

## Relação com as primas (sem duplicar)
- **diagnostico-4l-e-ficha-de-precos (LOCAL-001):** é a ficha de preços **do nicho de limpeza/turnover** (diagnóstico 4L + ficha). Esta skill é o **método geral** de teste de preço, válido pra qualquer oferta; quando a oferta é do nicho, a ficha fornece os insumos e esta skill roda os cenários.
- **psicologia-do-consumidor / vendas-psicologia-do-cliente:** cuidam da percepção e da conversa de valor. Esta skill é a matemática: percepção não muda conta; se a psicologia sugere um preço, é aqui que ele é testado contra custo e margem.
- **financeiro-da-operacao (NEG-004):** mantém custo real e P&L da operação — é a **fonte** dos custos que esta skill consome, e recebe de volta o preço testado pra virar tabela. Precificador sem NEG-004 usa estimativa rotulada e diz isso.
- **dossie-de-decisao (DEC-001):** mudança de preço com prazo e dinheiro em risco vira decisão da fila do DEC-001; os cenários daqui são o miolo factual do dossiê.
- **custo-invisivel (FIN-002):** revela o custo escondido **dentro de uma decisão ou execução** já em curso. Use esta skill quando é formar/testar o preço de uma oferta com margem (piso e cenários); use custo-invisivel quando é expor o custo oculto que uma decisão específica carrega.

## Ferramentas e permissões
- **Ferramentas:** documentos da oferta (dossiês, fichas, propostas), custos da frente (NEG-004 ou fonte primária), cálculo refeito e conferido.
- **Permissões:** leitura das fontes e escrita dos cenários. Nenhuma permissão de publicar preço, alterar tabela ou comunicar cliente — preço novo só vale por decisão do Felipe executada pela frente.

## Entradas
- **A oferta:** o que é vendido, unidade de cobrança, escopo incluído (e o que está fora).
- **O custo por unidade:** real medido (com fonte/data) ou estimativa (rotulada, com a hipótese) — separando custo direto, reserva/fundo quando houver, e custo fixo rateado quando a frente o usa.
- **A faixa de referência:** preço atual e/ou faixa praticada no mercado, com a fonte de cada número.
- **As restrições:** piso de margem da frente, compromissos já vendidos no preço antigo, termos que o preço carrega (garantia, prazo, escopo).

## Saídas
- **Piso calculado:** o preço abaixo do qual a unidade perde dinheiro, com a conta mostrada.
- **Cenários (3–5 preços candidatos):** pra cada um — margem por unidade (valor e %), margem no volume de referência da frente, e o que precisa ser verdade pra ele funcionar (volume, taxa de problema/claim, conversão).
- **Leitura de subida:** quanto subir é defensável e por quê (custo, escassez, garantia, posicionamento) — sem prometer reação de cliente que não foi medida.
- **Leitura de descida:** o custo do desconto — quanto volume extra é preciso só pra empatar a margem atual (conta mostrada).
- **O que falta validar:** a lista do que é estimativa e como vira número real (medição, cotação, piloto) — o "Step 0" do preço.

## Procedimento
### Etapa 1 — Fixar a base de custo
1. Levantar o custo por unidade da fonte mais primária disponível; cada linha com fonte e data, ou rótulo ESTIMATIVA com a hipótese escrita.
2. Linha sem fonte nem hipótese: fora da conta, listada em "falta validar" — nunca chutada.

### Etapa 2 — Calcular o piso e os cenários
1. Piso = custo total por unidade (direto + reservas/fundos da oferta) ÷ (1 − margem mínima da frente, se houver); sem margem mínima definida, piso = custo total (margem zero), declarado como tal.
2. Montar 3–5 candidatos: piso, preço atual/referência, 1–2 acima, 1 abaixo se houver pressão real de desconto.
3. Pra cada candidato: margem unitária, margem no volume de referência, e a condição de verdade ("funciona se claims ≤ X%", "se converter ≥ Y de Z").

### Etapa 3 — Refazer a conta por outro caminho
1. Conferir cada cenário por uma segunda via (ex.: margem mensal ÷ volume = margem unitária) — divergência para o relatório, nunca se resolve em silêncio.
2. Arredondamentos declarados; nenhum cenário sai com precisão maior que a da sua base de custo.

### Etapa 4 — Entregar com as validações pendentes
1. Apresentar cenários, piso e leituras de subida/descida em uma página.
2. Fechar com "o que falta validar" nomeando a medição/cotação que transforma cada estimativa em real — e o que NÃO concluir antes disso.

## Travas (invioláveis)
- **Estimativa nunca vira real sem rótulo trocado:** cenário calculado sobre estimativa carrega o rótulo em cada número derivado.
- **Reação de cliente não se inventa:** "subir X perde Y clientes" só com dado medido da frente; sem dado, o cenário mostra margem e declara a reação como desconhecida.
- **Preço vendido não muda retroativamente:** cenário aprovado vale pra proposta nova/renovação conforme contrato — a skill nunca sugere reprecificar o que já foi vendido.
- **A conta aparece:** cenário sem a conta mostrada não é entregável — número solto é achismo com formatação.

## Checklist do teste de preço
- [ ] Oferta e unidade de cobrança definidas, escopo e exclusões claros
- [ ] Cada linha de custo com fonte/data ou rótulo ESTIMATIVA + hipótese
- [ ] Piso calculado com a conta mostrada
- [ ] 3–5 cenários com margem unitária e no volume de referência
- [ ] Condição de verdade escrita por cenário
- [ ] Custo do desconto calculado (volume pra empatar), quando houver cenário de descida
- [ ] Conferência por segunda via feita; divergências reportadas
- [ ] "O que falta validar" nomeado, com o caminho de validação

## Critérios de aceite
- Toda a matemática é refeita e confere por duas vias.
- Nenhum número sem fonte, rótulo ou conta.
- O Felipe consegue dizer, ao fim da página: o piso, o preço recomendado pelos números (como cenário, não decisão) e o que falta validar.

## Limites
- **Cenário não é previsão de demanda:** a skill precifica a oferta, não o mercado; elasticidade real só aparece vendendo/pilotando.
- **Custo de operação nova é hipótese estruturada:** até a frente medir (ex.: Step 0 do turnover), os cenários são mapa de decisão, não verdade — e dizem isso.
- **Preço é também posicionamento:** a conta não captura tudo (marca, escassez, relação); a skill entrega a matemática e nomeia o que está fora dela.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** uma oferta real do Felipe for precificada com o checklist completo, matemática conferida por duas vias e validações pendentes nomeadas — com o relatório de QC registrado.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Dossiê Turnover v2** (`~/workspace/skill-testing/turnover-audit/DOSSIE-TURNOVER-v2.md`) e **financeiro-da-operacao (NEG-004)** — oferta, faixa US$125–175/unidade, modelo de custo e reserva de US$8 usados como caso de referência e do primeiro teste.
2. **Documentos de cada oferta testada** — citados em cada relatório de cenário.

## Changelog
- **v1.0 (2026-12-09):** criação da skill — lote business tool das propostas do Hades, ordem do Felipe ("mesmo pipeline"). Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo contra o Protocolo Universal (skill mode completo: ID/versão, entradas, saídas, ferramentas, permissões, limites, critérios, testes, evidências — todos presentes) e contra as fronteiras com as primas declaradas; SkillSpector estático (--no-llm): **SAFE, score 0, 0 issues** (relatório em ~/workspace/tools/skillspector-reports/hades-10-business/precificador-vivo.json). Nenhuma correção estrutural necessária; versão promovida pelo ciclo de auditoria.
- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.

## Evidências de homologação
- **TESTED em 2026-12-09** (teste real do pipeline do lote business): teste de preço do Better do STR turnover (TESTE-PRECO-TURNOVER.md) — pisos calculados (US$108/US$144/US$154,29), 7 cenários conferidos por duas vias contra o Dossiê §3–§4, custo do desconto quantificado, validações do Step 0 nomeadas. Relatório: ~/workspace/hades-10-skills-business/testes/precificador-vivo/REPORT.md.

### Lições do teste real (v1.2, 2026-12-10)
- Entregável do teste: TESTE-PRECO-TURNOVER.md — teste de preço do Better do STR turnover (US$150, faixa US$125–175, reserva de US$8) com 7 cenários conferidos por duas vias contra o Dossiê §3–§4.
- Achado central: o piso pra margem de 30% é US$154,29 — acima do preço atual de US$150 (piso margem zero US$108; 25% → US$144,00); o achado foi reportado, não escondido.
- Custo do desconto quantificado: 150→125 exige 2,47× o volume só pra empatar; 150→110 exige 21× — desconto sem essa conta é doação de margem.
- Limite descoberto: toda a base é ESTIMATIVA/MODELO e a mão de obra (A6) não tem lastro; a confiança dos cenários depende do Step 0 (6 itens nomeados, incl. a decisão §4.3), e a reação de cliente foi declarada desconhecida onde não há dado.
