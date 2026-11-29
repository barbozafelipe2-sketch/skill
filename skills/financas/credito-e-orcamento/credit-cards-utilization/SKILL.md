# SKILL-SL-082 — Credit Cards & Utilization

- **ID:** SKILL-SL-082
- **Fonte:** Skills Library (Hermes) — manual local `Credit Cards & Utilization`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a gerenciar cartões de crédito e utilização dentro de um plano de limpeza de crédito: medir utilização por cartão e total a partir dos relatórios oficiais, usar timing de pagamento em relação à data de fechamento e limites como alavancas, e proteger a sequência de pagamentos em dia — trabalhando apenas com um resumo seguro, nunca com números de conta.

## Quando usar (gatilho)
- Ao montar ou atualizar o inventário de cartões de um plano de crédito.
- Ao decidir ordem de paydown, pedidos de aumento de limite ou timing de pagamentos.
- Antes de qualquer aplicação de crédito relevante, para medir utilização real reportada.

## Quando NÃO usar
- Para carregar juros deliberadamente "para construir crédito" — pagar juros nunca é estratégia de construção de crédito; gestão de utilização é timing e limites.
- Para trocar um pagamento em dia por ganho de utilização — utilização não tem memória, histórico de pagamento tem.
- Para trabalhar com números de conta — por desenho, apenas o resumo seguro.
- Para tratar "abaixo de 30%" como limiar de scoring — é regra de bolso; menor é geralmente melhor, em contínuo.

## Entradas
- Os três relatórios de AnnualCreditReport.com e um score gratuito de banco/emissor.
- Resumo seguro apenas: faixa de score, collections abertas (credor, valor, idade), utilização por cartão e total, pagamentos atrasados exibidos.
- Para cada cartão: emissor, limite, saldo reportado, data de fechamento, data de vencimento, status de autopay.

## Saídas
- Inventário de cartões com utilização por cartão e total, calculado dos relatórios.
- Ordem de paydown definida e datas de fechamento/vencimento agendadas por cartão.
- Resumo mensal de cinco linhas datado (score e fonte, collections, utilização total, maior utilização por cartão, atrasos do ciclo).

## Procedimento
1. Puxe os três relatórios gratuitos em AnnualCreditReport.com (Equifax, Experian, TransUnion) e um score gratuito de banco ou emissor.
2. Envie apenas o resumo seguro: faixa de score, collections abertas, utilização por cartão e total, atrasos exibidos — nunca números de conta.
3. Monte o inventário de cartões a partir dos relatórios: emissor, limite, saldo reportado, percentual de utilização e status — calculado das figuras do relatório, não de memória.
4. Verifique cada collection diretamente com o credor original (site/telefone obtidos independentemente, nunca os contatos da carta do cobrador) antes de qualquer contato com cobrador.
5. Ranqueie as alavancas: pagar primeiro o cartão de maior utilização; pedir aumento de limite em cartões em boa situação (perguntando antes se gera hard inquiry); ajustar timing para que saldos de fechamento reportem menores.
6. Ative autopay de pelo menos o mínimo em cada cartão — um atraso de 30 dias causa mais dano do que a otimização de utilização desfaz rapidamente (histórico de pagamento é a maior categoria do FICO).
7. Re-puxe e remeça em cadência (relatórios atualizam; scores defasam um ciclo) e atualize o plano com figuras datadas, não impressões.
8. Quality check do inventário: confirme que cada figura é o saldo reportado do relatório — não o saldo atual do app, que mistura compras ainda não reportadas. Se divergirem, vale a figura do relatório.
9. Decida a ordem de paydown com caixa limitado: maior utilização primeiro (melhor para o score) vs maior juro primeiro (melhor para custo). Com objetivo de aplicação de empréstimo, a ordem do score costuma vencer em saldos pequenos; em saldos grandes, rode os dois números e decida com o custo de juros explícito.
10. Defina âncoras de calendário por cartão: registre a data de fechamento e programe pagamentos alguns dias antes dela quando gerenciar saldo reportado; confirme que o autopay cobre ao menos o mínimo antes do vencimento. Duas datas, dois propósitos, ambas agendadas.
11. Proteja a sequência: após cada paydown, verifique no ciclo seguinte se o saldo menor realmente reportou e a utilização se moveu; se não, a causa provável é pagamento após o fechamento ou novas compras no mesmo ciclo — corrija o timing, não o valor.

## Ferramentas/permissões
- AnnualCreditReport.com para os relatórios; score gratuito de banco/emissor.
- Publicações do CFPB, FICO e VantageScore como referência de fatores.
- Nenhum acesso a números de conta — por desenho, apenas o resumo seguro.

## Limites e riscos
- Pagar juros nunca é estratégia de construção de crédito; gestão de utilização é timing e limites, não saldos revolventes.
- Utilização não tem memória, histórico de pagamento tem — nunca trocar um atraso por ganho de utilização.
- Aumento de limite só reduz utilização se o gasto ficar estável; limite gasto é pior que nenhum aumento.
- "Abaixo de 30%" é regra de bolso, não limiar de scoring — menor é geralmente melhor, em contínuo.
- Saldo promocional 0% ainda reporta utilização e pode ter juros retroativos se prazo for perdido — entra no mesmo inventário com data-fim agendada.
- Fechar cartões antigos pode elevar utilização total ao encolher limites somados.

## Critérios de aceite
- Três relatórios puxados de AnnualCreditReport.com, não de site imitador.
- Apenas o resumo seguro compartilhado — faixa de score, contagem de collections, utilização.
- Utilização por cartão e total calculada das figuras dos relatórios.
- Toda collection verificada com o credor original antes de contato com cobrador.
- Cartão de maior utilização identificado como primeiro alvo de paydown.
- Pedidos de aumento de limite checados quanto a hard inquiry antes de pedir.
- Autopay (mínimo ou total) ativo em cada cartão aberto.
- Datas de fechamento conhecidas dos cartões com saldo reportado gerenciado.
- Nenhum juro carregado deliberadamente "para construir crédito".
- Progresso remedido com pulls datados, não estimado.
- Datas de fechamento e vencimento registradas por cartão, sem confundi-las.
- Checagem de ciclo seguinte feita após cada paydown: o saldo menor reportou?
- Pedidos de limite escalonados, com política de inquiry do emissor perguntada antes.
- Um resumo mensal de cinco linhas arquivado com data e fonte do score.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
