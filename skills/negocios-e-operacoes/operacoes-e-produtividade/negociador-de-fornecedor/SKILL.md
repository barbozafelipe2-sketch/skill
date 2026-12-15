# SKILL-HERMES-BIZ-009 — Negociador de Fornecedor

- **ID:** SKILL-HERMES-BIZ-009
- **Versão:** 1.3 (2026-12-10)
- **Status:** TESTED (criada por ordem do Felipe em 2026-12-09, a partir da proposta nº 9 do lote business tool do Hades; nasce documentada — vira TESTED após a primeira comparação real por custo total com QC aprovado, conforme homologacao-real)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "compara fornecedor por custo total, não só preço: prazo, falha, retrabalho e risco entram na conta; compra barata que não sai cara depois".

## Propósito
Preço é a parte visível do custo; o resto — frete, prazo, taxa de falha, retrabalho, risco de ficar na mão — é onde a compra barata sai cara. Esta skill compara fornecedores e prestadores **recorrentes ou relevantes** das frentes do Felipe pela **conta de custo total**: preço + frete/entrega + custo do prazo + custo esperado de falha e retrabalho + risco (dependência, troca, descontinuidade) — cada componente com fonte ou rótulo de estimativa, e o veredito mostrando **onde o preço sozinho enganaria**. Ela compara e recomenda com rótulo; quem contrata é o Felipe.

## Quando usar (gatilho)
- Antes de contratar, renovar ou trocar um fornecedor/prestador recorrente (lavanderia, insumos, software, serviço).
- Quando o fornecedor atual falha, atrasa ou sobe de preço e a troca entra em pauta.
- Quando uma compra relevante tem 2+ opções reais comparáveis.
- Na revisão periódica dos fornecedores críticos de uma frente.

## Quando NÃO usar
- Pra compra pessoal pontual: isso é `shopping` (e `freio-de-compra` no impulso). Esta skill é B2B/recorrente, onde o custo se repete e compõe.
- Pra negociar de fato (pedir desconto, fechar condição): a conversa é do Felipe ou de `atendimento-ao-cliente` dentro da política; esta skill entrega a comparação e os argumentos com número.
- Com uma opção só e sem alternativa real: sem comparação possível, a skill devolve a análise de custo total da opção única + o que procurar como alternativa — não finge disputa.

## Relação com as primas (sem duplicar)
- **shopping (skill de sistema):** compra pessoal e pontual, com carrinho e checkout. O negociador é a camada B2B: relação recorrente, custo total no tempo e risco de dependência — nenhuma compra é executada aqui.
- **freio-de-compra (FIN-004, lote pessoal):** freia o impulso **pessoal** simulando 72h com o objeto. O negociador é frio e contábil: planilha de custo total entre fornecedores de uma operação.
- **financeiro-da-operacao (NEG-004):** registra o custo real dos fornecedores na operação (a fonte histórica de falha e preço). O negociador usa esse histórico pra comparar e projetar; a contratação decidida volta pro NEG-004 como custo vigente.
- **precificador-vivo (BIZ-004):** precifica o que o Felipe **vende**. O negociador precifica o que ele **compra** — custo de fornecedor é insumo direto dos cenários do BIZ-004.
- **Delimitação explícita (comprar × vender):** Use o negociador quando é custo total de fornecedor/prestador de uma frente de negócio (comprar bem); use o precificador-vivo quando é formar o preço do serviço/produto próprio do Felipe (vender bem) — o custo apurado aqui é insumo dele.
- **Delimitação explícita (fornecedor × impulso pessoal):** Use o negociador quando o objeto é fornecedor/prestador de frente de negócio, comparado por custo total; use freio-de-compra quando é uma compra pessoal por impulso do Felipe.
- **dossie-de-decisao (DEC-001):** troca de fornecedor com prazo/dinheiro em risco vira decisão da fila do DEC-001, com esta comparação como miolo.

## Ferramentas e permissões
- **Ferramentas:** cotações e páginas dos fornecedores (com data), histórico real de uso (faturas, registros de falha/atraso da frente), contratos/termos quando existirem.
- **Permissões:** leitura das fontes e escrita da comparação. Nenhuma permissão de cotar em nome do Felipe, contratar, cancelar ou pagar — atos dele, com a comparação como insumo.

## Entradas
- **A necessidade:** o que se compra, em que volume/frequência, pra qual frente — a unidade de comparação (por serviço, por mês, por kg, por unidade).
- **As opções reais:** 2+ fornecedores identificáveis, com preço e condições apuráveis.
- **O histórico disponível:** falhas, atrasos e retrabalhos do fornecedor atual (com registros) — ou a declaração de que não há histórico.

## Saídas
- **Tabela de custo total** por opção, na mesma unidade: preço | frete/entrega | custo do prazo | custo esperado de falha/retrabalho | **total comparável**.
- **Linha de risco** por opção: dependência, facilidade de troca, risco de descontinuidade/interrupção — em texto curto com base (não em número inventado).
- **Onde o preço engana:** a frase que mostra a inversão (ou a confirmação) do ranking quando o custo total entra.
- **Recomendação rotulada:** a opção que a conta sustenta, com a condição que a derrubaria ("se a taxa de falha real for metade da estimada, a opção B volta a vencer").
- **Buracos:** componentes sem fonte (estimados com hipótese escrita, ou marcados não apurados).

## Procedimento
### Etapa 1 — Fixar a unidade e o período
1. Definir a unidade de comparação que a operação realmente consome e o período (mês típico, por serviço) — comparações em unidades diferentes são refeitas até coincidirem.
2. Registrar volume/frequência da fonte da frente; volume chutado invalida a tabela.

### Etapa 2 — Apurar os componentes
1. **Preço:** cotação/página com data, na unidade fixada.
2. **Frete/entrega:** valor real por período ou por entrega × frequência; "frete grátis" entra como 0 com a condição escrita (mínimo de pedido etc.).
3. **Custo do prazo:** o que o prazo maior/menor custa à operação (capital parado, risco de faltar, janela perdida) — número só com base na operação; sem base, entra qualitativo na linha de risco.
4. **Falha/retrabalho:** taxa do histórico real × custo de cada falha. Sem histórico: estimativa com hipótese escrita e sensibilidade (o que muda se for metade/dobro).

### Etapa 3 — Montar e inverter o ranking
1. Somar o total comparável por opção e ordenar por ele; ao lado, o ranking só-por-preço.
2. Escrever a frase "onde o preço engana" a partir da diferença dos dois rankings.

### Etapa 4 — Recomendar com condição de queda
1. Recomendação rotulada como recomendação, com a condição que a derrubaria e o que medir nos primeiros 30–60 dias pra confirmar.
2. Componentes não apurados listados como buracos — a tabela nunca parece mais sólida do que é.

## Travas (invioláveis)
- **Componente sem fonte ganha rótulo ou sai da soma:** número inventado na tabela invalida a comparação inteira.
- **Unidade única:** opções comparadas em unidades diferentes não entram no mesmo ranking.
- **Risco não vira número falso:** o que não se mede (dependência, descontinuidade) fica em texto fundamentado, fora da soma.
- **A skill não contrata:** nenhuma cotação formal em nome do Felipe, contato ou fechamento sai daqui — comparação e argumento, só.

## Checklist da comparação
- [ ] Unidade e período de comparação fixados e iguais pras opções
- [ ] Volume/frequência da fonte da frente (não chutado)
- [ ] Preço e frete apurados com data por opção
- [ ] Custo de falha/retrabalho do histórico real ou estimado com hipótese + sensibilidade
- [ ] Custo do prazo com base, ou movido pra linha de risco qualitativa
- [ ] Total comparável somado; ranking por preço × ranking por custo total lado a lado
- [ ] Frase "onde o preço engana" escrita
- [ ] Recomendação rotulada com condição de queda e o que medir depois
- [ ] Buracos listados

## Critérios de aceite
- A tabela é refeita e confere: totais somam, unidades coincidem, fontes datadas.
- O Felipe vê em uma página por que o mais barato pode não ser o mais barato.
- Nenhuma conclusão depende de número sem fonte ou hipótese escrita.

## Limites
- **Custo total projeta, não garante:** taxa de falha futura de fornecedor novo é estimativa até o uso real medir — a condição de queda e a medição pós-troca são parte da entrega por isso.
- **Qualidade que não vira número:** parte do valor (capricho, comunicação, confiança) entra na linha de risco em texto; a skill não finge que a soma captura tudo.
- **Mercado muda:** cotação tem data; comparação velha é reapurada antes de decidir, não reutilizada como atual.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** uma decisão real de fornecedor/compra recorrente do Felipe for comparada com o checklist completo, totais conferidos e a inversão (ou não) do ranking demonstrada — com o relatório de QC registrado.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Cotações, páginas e históricos de cada comparação** — citados por componente e com data; componente sem fonte é rotulado na própria tabela.
2. **Comparativo de cafés de cogumelo (2026-12-07/08)** — Everyday Dose US$45 × RYZE US$50 × MUD\WTR US$50, com o veredito documentado do Felipe; caso de referência e do primeiro teste.

## Changelog
- **v1.0 (2026-12-09):** criação da skill — lote business tool das propostas do Hades, ordem do Felipe ("mesmo pipeline"). Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo contra o Protocolo Universal (skill mode completo: ID/versão, entradas, saídas, ferramentas, permissões, limites, critérios, testes, evidências — todos presentes) e contra as fronteiras com as primas declaradas; SkillSpector estático (--no-llm): **SAFE, score 0, 0 issues** (relatório em ~/workspace/tools/skillspector-reports/hades-10-business/negociador-de-fornecedor.json). Nenhuma correção estrutural necessária; versão promovida pelo ciclo de auditoria.
- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.

## Mediação e redação diplomática (quando o conflito não é sobre preço)

Negociação distribui valor; mediação destrava uma relação travada. Usar esta seção quando há desentendimento, cobrança atravessada, promessa descumprida ou clima ruim — e o objetivo é resolver sem romper.

**Diagnóstico antes da mensagem (nunca responder no impulso):**
1. Separar os três fios: **fato** (o que aconteceu, com data e registro), **interpretação** (o que cada lado acha que significou) e **interesse** (o que cada lado precisa daqui pra frente). Mensagem que mistura os três fios vira acusação.
2. Identificar o que a OUTRA parte precisa poder dizer que ganhou — acordo onde um lado só perde não se sustenta.
3. Definir o seu limite antes de escrever: o que é inegociável, o que é moeda, e qual a alternativa se não houver acordo (BATNA da negociação clássica).

**Estrutura da mensagem diplomática (nesta ordem):**
1. **Fato neutro:** o ocorrido, sem adjetivo e sem culpado ("a entrega de terça chegou com 2 itens a menos", não "vocês erraram de novo").
2. **Impacto concreto:** o efeito real no seu lado, em 1 frase — impacto legitima o pedido sem precisar de tom.
3. **Reconhecimento do outro lado:** uma frase verdadeira sobre a posição/interesse dele. Não é bajulação: é a prova de que você entendeu, e é o que destrava a leitura do resto.
4. **Proposta com saída honrosa:** o caminho concreto, com prazo e o que cada um faz — desenhado pra outra parte poder aceitar sem perder a face.
5. **Porta aberta com data:** próximo passo e quando a conversa continua se não houver resposta ("se não funcionar pra vocês, me digam o que funciona até sexta").

**Regras:**
- Nunca escrever em nome do dono mensagem de conflito sem ele aprovar o texto final — mediação é ato externo irreversível.
- Ameaça só se for verdade e se for pra cumprir; ultimato vazio destrói a próxima negociação.
- Registrar o acordo final por escrito (e-mail/mensagem de confirmação) — acordo verbal de conflito resolvido volta como conflito novo.

**Critério de aceitação:** a mensagem separa fato, impacto e proposta; contém reconhecimento verdadeiro do outro lado; e termina em próximo passo datado — sem adjetivo acusatório em nenhuma linha.

> **Emenda aplicada em 2026-12-14 — Programa 100 Capacidades, capacidade 59:** seção incorporada de `capacidades-100/melhorias/EMENDA-negociador-de-fornecedor--cap59-mediacao-e-negociacao.md`, mescla aprovada pelo Felipe.

## Evidências de homologação
- **TESTED em 2026-12-09** (teste real do pipeline do lote business): comparação por custo total dos cafés de cogumelo (COMPARACAO-CAFES.md) — empate falso RYZE×MUD exposto, componentes não apurados declarados como buracos, recomendação com condição de queda quantificada. Relatório: ~/workspace/hades-10-skills-business/testes/negociador-de-fornecedor/REPORT.md.

### Lições do teste real (v1.2, 2026-12-10)
- Entregável do teste: COMPARACAO-CAFES.md — comparação por custo total dos cafés de cogumelo (Everyday Dose US$45 × RYZE US$50 × MUD\WTR US$50, unidade = mês de 30 porções).
- Achado central: o empate de US$50 entre RYZE e MUD\WTR é falso — exposto por 3 mecanismos na frase "onde o preço engana" (empate falso, dominância invisível e a 4ª opção já paga: as cápsulas que o Felipe já tem).
- Ajuste descoberto: frete não apurado foi tratado como buraco, nunca como zero; a recomendação saiu com condição de queda quantificada (frete > US$5/mês de diferença derruba a recomendação).
- Limite: custo de falha entrou como falha de adequação (MUD\WTR não é café pra necessidade declarada) e o custo do prazo foi pra linha de risco — a soma não finge capturar o que a fonte não mede.
