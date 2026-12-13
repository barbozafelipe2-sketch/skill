# SKILL-HERMES-FIN-007 — Alavancagem Financeira Controlada

- **ID:** SKILL-HERMES-FIN-007
- **Versão:** 1.0 (2026-12-12)
- **Status:** DOCUMENTED (criada na Missão Faz Tudo — Frente D, 2026-12-12, a partir das 37 propostas do Hades fora do pipeline; ainda não testada em tarefa real — não é TESTED)
- **Fonte:** proposta temática do Hades (lista de 2026-12-09, tema "alavancagem"), dedupada contra o catálogo de 574 skills e as 60 do Hades já criadas; procedimento escrito na casa.

## Objetivo
Avaliar e usar alavancagem (crédito, financiamento, parcelamento) como ferramenta com trava numérica: só entra dívida cuja parcela cabe no caixa projetado com folga, cujo custo total é conhecido antes de assinar, e cuja saída (quitação antecipada) está escrita antes de entrar.

## Quando usar
- Antes de qualquer financiamento/parcelamento relevante (carro, curso, equipamento, capital de giro).
- Ao comparar duas ofertas de crédito pelo custo total, não pela parcela.
- Ao decidir entre pagar à vista com desconto × parcelar preservando caixa.

## Quando NÃO usar
- Pra dívida técnica de software → `arquiteto-de-divida` (DEV-006) — homônimo, outro assunto.
- Pra limpar nome/reparar crédito → `credit-repair-us` e `credit-cards-utilization` (catálogo).
- Pra dívida já em cobrança: verificar direto com o credor original antes de qualquer acordo (regra da casa) — esta skill não negocia com cobrador.

## Entradas
- Oferta completa: valor, taxa, prazo, parcela, custo total (CET ou equivalente), multas e condições de quitação antecipada.
- Projeção de caixa (FIN-006) ou, no mínimo, renda e saídas fixas confirmadas.
- Finalidade da dívida e o retorno esperado dela, em número ou declarado 'sem retorno financeiro'.

## Procedimento
### Etapa 1 — Custo total antes da parcela
1. Calcular/exigir o custo total da operação (soma de tudo que sai do bolso até quitar). Oferta sem custo total legível = oferta recusada até esclarecer.
### Etapa 2 — Teste de folga
1. Parcela ÷ renda líquida mensal e parcela no pior mês da projeção de caixa: trava da casa = parcela total de dívidas ≤ 30% da renda líquida e nenhuma semana de caixa negativa por causa dela.
2. Fora da trava → reduzir entrada/prazo ou não fazer; registrar o número que estourou.
### Etapa 3 — Comparação e saída
1. Comparar ofertas pelo custo total e pela flexibilidade de quitação antecipada (desconto por antecipação entra na conta).
2. Escrever, antes de assinar: gatilho de quitação antecipada (quando sobrar X, quita) e o que acontece se a renda cair 30%.
### Etapa 4 — Registro
1. Arquivar contrato, custo total e plano de saída juntos; revisar a cada rolagem do caixa (FIN-006).

## QC / Critérios de aceite
- [ ] Custo total calculado e comparado entre ofertas (nunca só a parcela)
- [ ] Teste de folga com os dois números (30% e pior semana) explícitos
- [ ] Plano de saída/quitação escrito antes da assinatura
- [ ] Finalidade declarada, inclusive quando é 'sem retorno financeiro'

## Limites
- **Não é aconselhamento financeiro regulado:** é método de decisão do próprio Felipe sobre o próprio dinheiro; produto complexo vai a profissional.
- Taxa 'a partir de' não é taxa: só vale a do contrato concreto.
- Alavancagem pra investir (risco de mercado) fica fora do cenário-base: exige dossiê próprio (DEC-001).

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** o procedimento rodar completo numa operação real do Felipe, com entregável conferido contra o QC acima e veredito dele registrado.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Changelog
- **v1.0 (2026-12-12):** criação da skill (Missão Faz Tudo — Frente D). Nasce DOCUMENTED.
