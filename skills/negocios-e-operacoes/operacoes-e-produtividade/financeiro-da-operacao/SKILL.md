# SKILL-HERMES-NEG-004 — Financeiro da Operação

**Status:** DOCUMENTED (criada em 2026-12-08; ainda não homologada)
**Versão:** 1.0

## Ideia central

Trocar estimativa por número real, turnover a turnover. Cada serviço nasce com custo previsto, é executado com tempo e consumo registrados, é reconciliado na semana e fecha o mês num P&L simples que o Felipe consegue ler em minutos. A garantia tem fundo próprio, regra de alerta e regra de pausa — nunca é uma promessa solta dentro da margem.

A base inicial é o DOSSIÊ TURNOVER v2. Todos os custos abaixo são **ESTIMATIVA até serem substituídos por medição/cotação**, e a skill existe justamente para fazer essa substituição com ritual e data.

## Quando usar

- Ao lançar cada turnover no livro de serviços.
- Na reconciliação semanal de caixa, faturas e custos.
- No fechamento mensal e na revisão de preço/margem.
- Quando claims, tempo de execução ou custo de lavanderia mudarem o suficiente para exigir decisão.

## Entradas

- Pacotes e preços de `create-service-packages`, lidos pela correção do DOSSIÊ v2.
- Registro operacional de `operacao-de-campo-turnover`: tempo, equipe, deslocamento, consumo, lavanderia, QC e claims.
- Escala e forma de pagamento definidas por `equipe-de-campo`.
- Extratos, recibos, faturas e comprovantes do período.
- Painel e metas de `build-kpi-dashboard`.

## Modelo inicial (ESTIMATIVA v2 — Better, US$150)

Custo operacional previsto por turnover Better, sem a reserva: **US$100**.

| Linha | Estimativa | Validação que a substitui |
|---|---:|---|
| Mão de obra — 2,5h × US$24/h | US$60 | Taxa real cotada + tempo cronometrado em 3 turnovers piloto |
| Insumos | US$10 | Carrinho/fornecedor datado com a lista do checklist |
| Lavanderia — coordenação | US$12 | Preço por libra e peso real do enxoval com 2 lavanderias |
| Deslocamento | US$10 | Rota-piloto medida em km/tempo |
| QA + relatório | US$8 | Tempo real de conferência e envio |
| **Subtotal operacional** | **US$100** | — |
| Transferência para a reserva da garantia | **US$8** | Taxa real de claims após os primeiros 30 turnovers cobertos |
| **Custo total previsto** | **US$108** | Margem planejada: US$42 (28,0%) |

Não confundir as duas leituras: a reserva recebe US$8 por turnover coberto; no P&L, claims são reconhecidos pelo custo real/esperado deles, sem contar a mesma perda duas vezes.

## Método

### 1. Livro por turnover (um registro por serviço)

Campos mínimos: data, cliente/unidade, pacote, preço, janela, executante/lead, horas reais, custo de mão de obra, insumos, lavanderia, deslocamento, QA, status de cobrança, claim (sim/não), custo do claim, retrabalho e link para o relatório de `operacao-de-campo-turnover`.

Sem registro completo, o serviço não entra como “lucro” no fechamento — entra como pendência.

### 2. Fundo de reserva da garantia

- Conta contábil separada (idealmente subconta real; no mínimo ledger separado e auditável).
- Entrada: **US$8 por turnover coberto** Better/Best, no ato do faturamento.
- Saída: apenas custo de claim conforme os termos únicos da v2. Registrar separadamente (a) custo real do retorno corretivo e (b) receita renunciada quando o turnover não é cobrado. Os dois afetam economia, mas não são o mesmo tipo de saída de caixa.
- Saldo, taxa de claims e custo médio por claim aparecem em todo fechamento.
- Modelo de referência da v2: custo esperado por claim de **US$77** é HIPÓTESE (70% corrigível a US$46; 30% não corrigível a US$150). Substituir pelos dados reais assim que houver amostra.

### 3. Regras de alerta e pausa

Calcular a taxa de claims em janela móvel dos últimos 30 turnovers cobertos e também acumulada, sempre mostrando o tamanho da amostra:

- **<10%:** operação normal; continuar substituindo estimativas por reais.
- **=10%:** **ALERTA.** Revisão obrigatória de causa (unidade, equipe, janela, checklist, lavanderia) antes de vender mais garantia como diferencial.
- **>15%:** **PAUSA de novas vendas com garantia** até a causa ser corrigida e a taxa voltar a cair. Claims de clientes já cobertos continuam honrados pelos termos vendidos.
- Amostra pequena não vira falsa precisão: com menos de 30 turnovers, toda taxa vem com o “n=” ao lado.

Critério de parada herdado da v2: após 30 turnovers piloto, **margem realizada do Better <15%** exige reprice/redesenho antes de escalar.

### 4. Reconciliação semanal

1. Conferir livro de serviços × faturas emitidas × recebimentos.
2. Conferir recibos e pagamentos de equipe/lavanderia/insumos contra os lançamentos.
3. Listar serviços executados sem custo completo, faturas sem recebimento e recebimentos sem serviço.
4. Atualizar saldo da reserva e claims da semana.
5. Registrar uma única divergência principal e seu dono de correção; divergência sem dono se repete.

### 5. Fechamento mensal e P&L

P&L por mês e por pacote/cliente quando houver volume:

- Receita faturada e receita recebida (separadas).
- Custos diretos por turnover e margem de contribuição.
- Claims e custo da garantia.
- Custos fixos reais (seguro/COI, registro/licenças, software, comunicação, contabilidade) — nunca estimativa disfarçada de real.
- Resultado operacional e caixa.
- Mix e ticket: referência v2 de **US$148** no mix planejado; na meta de 20 clientes × ~6 turnovers/mês = **120 turnovers/mês** e **US$17.760/mês** de receita no mix (derivado, não promessa).
- Faixa verde interina de margem blended: **25–30%** até os custos serem validados; acima/abaixo exige explicação, não comemoração automática.

### 6. Ritual estimativa → real

1. **Passo 0 da v2:** validar taxa de mão de obra, lavanderia, insumos e rota antes da venda recorrente.
2. Nos primeiros 30 turnovers, cronometrar e pesar/medir tudo; usar mediana real por tipo de unidade, não o melhor dia.
3. Toda sexta de reconciliação, substituir no máximo as linhas com evidência nova e registrar: valor antigo, valor novo, fonte, data e quem aprovou.
4. Se o custo real mudar a margem do Better para fora da faixa interina, a decisão é reprice, redesenho de escopo ou pausa — nunca “apertar a planilha” até o número ficar bonito.
5. Preço vendido não muda retroativamente; nova tabela vale para proposta nova ou renovação conforme contrato.

## Saídas

- Livro de turnovers completo e reconciliado.
- Saldo e extrato do fundo de garantia.
- P&L mensal com margem por pacote e divergências nomeadas.
- Tabela viva ESTIMATIVA → REAL com fonte e data de cada substituição.
- Decisões financeiras pendentes do Felipe (reprice, pausa, contratação, compra) separadas dos fatos.

## Encadeamento

- Recebe preço/escopo de `create-service-packages`, execução de `operacao-de-campo-turnover` e escala/custos de pessoal de `equipe-de-campo`.
- Alimenta `build-kpi-dashboard` com margem, claims, receita e North Star financeira; a meta continua sendo 20 clientes recorrentes, com rampa v2 de ≥+3,3/mês em jan–jun/2027.
- Usa `atendimento-ao-cliente` para cobrança e comunicação financeira dentro da política aprovada; desconto, perdão de fatura ou compromisso novo fora da política escala para o Felipe.
- Conversas de preço com cliente usam `vendas-psicologia-do-cliente`; leitura de valor percebido usa `psicologia-do-consumidor`. Nenhuma das duas muda número sem evidência.

## Regras

- Estimativa nunca é renomeada para “real” sem fonte, data e medição.
- Caixa e competência não se misturam: faturado, recebido e renunciado são linhas distintas.
- Reserva da garantia não paga custo comum; se faltar para claim, o buraco aparece no P&L.
- Nenhum desconto, reembolso ou waiver fora dos termos aprovados é lançado como “ajuste” sem decisão registrada.
- Dado financeiro do cliente e da equipe fica restrito ao necessário para operar e fechar o mês.

## Limites honestos

- Esta skill organiza a disciplina financeira; não substitui contador, payroll ou orientação fiscal. Estrutura tributária, classificação de trabalhadores e obrigações da Flórida/EUA exigem profissional habilitado.
- Com zero turnovers, o P&L é simulação. A skill rotula simulação como simulação.
- O modelo da garantia depende de hipóteses até haver claims reais; a regra de pausa existe porque o modelo pode estar errado.

## Critérios de homologação (→ TESTED)

- Fechar um mês real — ou um mês simulado explicitamente a partir dos cenários do DOSSIÊ v2 — com livro de turnovers, reconciliação e P&L completos.
- Mostrar a reserva da garantia como fundo separado, com entradas, claims e aplicação das regras de 10%/>15%.
- Entregar a tabela ESTIMATIVA → REAL com pelo menos as linhas principais substituídas por fonte datada ou marcadas como ainda estimativas, sem lacuna escondida.

## Evidências

- Nenhuma ainda. Skill DOCUMENTED na criação.
