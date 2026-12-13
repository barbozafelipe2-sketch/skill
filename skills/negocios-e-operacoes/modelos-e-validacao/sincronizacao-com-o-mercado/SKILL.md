# SKILL-HERMES-BIZ-013 — Sincronização com o Mercado (ciclo curto de sinais e ajustes)

- **ID:** SKILL-HERMES-BIZ-013
- **Versão:** 1.0 (2026-12-12)
- **Status:** DOCUMENTED (criada na Missão Faz Tudo — Frente D, 2026-12-12, a partir das 37 propostas do Hades fora do pipeline; ainda não testada em tarefa real — não é TESTED)
- **Fonte:** proposta temática do Hades (lista de 2026-12-09, tema "sincronização com o mercado"), dedupada contra o catálogo de 574 skills e as 60 do Hades já criadas; procedimento escrito na casa.

## Objetivo
Manter preço, oferta e calendário da operação sincronizados com o mercado por um ciclo curto e fixo: coletar poucos sinais verificáveis (preço de concorrente real, demanda sazonal, custo de insumo), decidir ajustes pequenos e registrá-los — em vez de reagir a cada ruído ou acordar defasado uma vez por ano.

## Quando usar
- Revisão mensal (ou por temporada) de preço/oferta dos serviços e produtos do Felipe.
- Quando um sinal forte aparece fora do ciclo (insumo subiu, concorrente mudou, temporada virou).
- Antes de temporada alta/baixa conhecida (ex.: alta temporada em Miami).

## Quando NÃO usar
- Pra análise de mercado profunda/pontual → `find-market-gaps` (MKT-002) e `analyze-competitor-messaging` (MKT-003); aqui é o ciclo contínuo, raso e repetido.
- Pra mudar preço sozinha → `precificador-vivo` (BIZ-004) recalcula; esta skill só levanta o sinal e agenda o ajuste, quem aprova é o Felipe.
- Pra seguir tendência de rede social → `radar-de-trend-viva` é o radar de conteúdo, outro domínio.

## Entradas
- Lista curta e fixa de sinais (3–7): concorrentes nomeados, insumos-chave, marcos sazonais.
- Preço/oferta atuais com data da última revisão.
- Fonte de cada sinal (página oficial, anúncio público, nota do fornecedor) — sinal sem fonte não entra.

## Procedimento
### Etapa 1 — Coleta datada
1. No dia do ciclo, coletar cada sinal na fonte e registrar: sinal, valor, fonte, data. Print/página arquivados quando o sinal é preço de concorrente.
### Etapa 2 — Leitura de variação
1. Comparar com o ciclo anterior: o que mudou de verdade (>5% em preço/custo, entrada/saída de concorrente, marco sazonal a ≤45 dias).
2. Ruído abaixo do limiar é registrado como 'sem ajuste' — registrar o não-ajuste é parte do ciclo.
### Etapa 3 — Proposta de ajuste
1. Pra cada variação real: proposta concreta (ajustar preço em X, montar pacote de temporada, antecipar compra de insumo) com impacto estimado no caixa (FIN-006).
2. Felipe aprova/recusa; ajuste aprovado vai pra execução na skill dona (preço → BIZ-004; compra → BIZ-009).
### Etapa 4 — Histórico
1. Manter a série dos ciclos: sinal × ajuste × resultado no ciclo seguinte. Ajuste que nunca é medido vira superstição — o histórico é o antídoto.

## QC / Critérios de aceite
- [ ] Todos os sinais com fonte e data; nenhum sinal de memória ou de 'ouvi dizer'
- [ ] Variações abaixo do limiar registradas como 'sem ajuste' (não somem)
- [ ] Toda proposta com impacto estimado e aprovação registrada do Felipe
- [ ] Histórico de ciclos contínuo, sem buraco de mês

## Limites
- **Amostra pequena enxerga mal:** 3–7 sinais são bússola, não censo; decisão grande pede a análise profunda (MKT-002) antes.
- Preço público de concorrente pode ser isca/promção: sinal isolado não move preço; dois ciclos ou confirmação direta, sim.
- O ciclo não vira vigilância de concorrente em tempo real: é mensal/temporada por desenho — mais que isso é custo sem decisão nova.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** o procedimento rodar completo numa operação real do Felipe, com entregável conferido contra o QC acima e veredito dele registrado.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Changelog
- **v1.0 (2026-12-12):** criação da skill (Missão Faz Tudo — Frente D). Nasce DOCUMENTED.
