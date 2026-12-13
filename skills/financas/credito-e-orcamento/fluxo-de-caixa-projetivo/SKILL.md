# SKILL-HERMES-FIN-006 — Fluxo de Caixa Projetivo (13 semanas rolantes)

- **ID:** SKILL-HERMES-FIN-006
- **Versão:** 1.0 (2026-12-12)
- **Status:** DOCUMENTED (criada na Missão Faz Tudo — Frente D, 2026-12-12, a partir das 37 propostas do Hades fora do pipeline; ainda não testada em tarefa real — não é TESTED)
- **Fonte:** proposta temática do Hades (lista de 2026-12-09, tema "fluxo de caixa — projeção"), dedupada contra o catálogo de 574 skills e as 60 do Hades já criadas; procedimento escrito na casa.

## Objetivo
Manter uma projeção rolante de caixa de 13 semanas da operação: entradas e saídas previstas semana a semana, com premissas declaradas, pra que falta de caixa seja vista 4+ semanas antes de acontecer — nunca na véspera.

## Quando usar
- Operação com recebíveis e contas em datas diferentes (serviços locais, projetos, canais).
- Antes de assumir compromisso novo (contratação, compra grande, parcela) — testar o impacto na projeção antes de decidir.
- Revisão semanal do caixa (junto ao fechamento da semana).

## Quando NÃO usar
- Pra ver o caixa de hoje/passado → `guardiao-de-caixa` (BIZ-006) fotografa o presente; esta projeta o futuro.
- Pra contabilidade/livro-caixa formal → `business-finance` (catálogo) e o contador.
- Pra orçamento pessoal → `personal-budgeting` / `espelho-de-gasto` (FIN-003).

## Entradas
- Saldo atual confirmado (fonte: extrato/conta, com data).
- Recebíveis previstos com data e probabilidade honesta (contratado ≠ esperado ≠ chute).
- Saídas fixas e variáveis conhecidas com vencimentos.
- Calendário de obrigações (impostos, folha via NEG-008, assinaturas via FIN-001).

## Procedimento
### Etapa 1 — Montar a grade
1. Criar a tabela de 13 semanas (colunas) × linhas de entrada/saída, saldo inicial = saldo confirmado com data.
2. Classificar cada entrada prevista: **contratada** (contrato/pedido), **recorrente** (padrão histórico) ou **hipótese** (rotulada, fora do cenário-base).
### Etapa 2 — Preencher e somar
1. Lançar saídas por vencimento real (não pela data de compra).
2. Calcular saldo projetado por semana e marcar a **semana de menor saldo** e qualquer semana negativa.
### Etapa 3 — Cenários
1. Rodar cenário-base (só contratado + recorrente) e cenário-tensão (maior recebível atrasa 2 semanas; maior saída antecipa 1).
2. Se o cenário-tensão quebra, a decisão é agora: adiar saída, antecipar receita ou reservar — registrar a escolha do Felipe.
### Etapa 4 — Rolagem semanal
1. A cada semana: substituir a semana projetada pelo realizado, registrar o desvio e a causa, acrescentar uma semana nova no fim.
2. Desvio recorrente na mesma linha = premissa errada: corrigir a premissa, não o número.

## QC / Critérios de aceite
- [ ] Saldo inicial com fonte e data; nenhuma entrada sem classificação (contratada/recorrente/hipótese)
- [ ] Semana de menor saldo e semanas negativas nomeadas explicitamente
- [ ] Cenário-tensão rodado e, se quebra, decisão registrada
- [ ] Rolagem compara projetado × realizado com causa do desvio

## Limites
- **Projeção não é promessa:** recebível 'contratado' também atrasa; a skill mede exposição, não garante caixa.
- **13 semanas é o horizonte útil:** além disso a premissa vira ficção; decisão de longo prazo usa `valuation-damodaran` (FIN-005)/dossiê.
- Não movimenta dinheiro: qualquer pagamento/transferência é ato separado, autorizado pelo Felipe.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** o procedimento rodar completo numa operação real do Felipe, com entregável conferido contra o QC acima e veredito dele registrado.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Changelog
- **v1.0 (2026-12-12):** criação da skill (Missão Faz Tudo — Frente D). Nasce DOCUMENTED.
