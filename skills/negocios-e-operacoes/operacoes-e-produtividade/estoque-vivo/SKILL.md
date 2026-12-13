# SKILL-HERMES-NEG-009 — Estoque Vivo (inventário que se atualiza sozinho no processo)

- **ID:** SKILL-HERMES-NEG-009
- **Versão:** 1.0 (2026-12-12)
- **Status:** DOCUMENTED (criada na Missão Faz Tudo — Frente D, 2026-12-12, a partir das 37 propostas do Hades fora do pipeline; ainda não testada em tarefa real — não é TESTED)
- **Fonte:** proposta temática do Hades (lista de 2026-12-09, tema "estoque vivo"), dedupada contra o catálogo de 574 skills e as 60 do Hades já criadas; procedimento escrito na casa.

## Objetivo
Manter o inventário de uma operação pequena (insumos de turnover, produtos, materiais) sempre igual ao físico, embutindo a baixa e a reposição no próprio processo de uso — com ponto de reposição por item e divergência caçada na semana em que nasce.

## Quando usar
- Operação que consome insumos recorrentes (limpeza/turnover, obra, produção, revenda).
- Quando 'acabou no meio do serviço' ou 'comprou o que já tinha' virar padrão.
- Ao montar a lista de compras periódica a partir do consumo real.

## Quando NÃO usar
- Pra operação de e-commerce completa (marketplace, fulfillment) → `shopify-operations`/`store-operations` (catálogo); aqui é o estoque físico da operação própria.
- Pra precificar o produto → `precificador-vivo` (BIZ-004).
- Pra compra em si → `negociador-de-fornecedor` (BIZ-009) recebe a lista pronta daqui.

## Entradas
- Lista de itens com unidade de consumo e onde ficam.
- Consumo médio por serviço/semana (medido, ou primeira estimativa rotulada).
- Prazo de reposição de cada fornecedor.

## Procedimento
### Etapa 1 — Cadastro mínimo
1. Um registro por item: nome, unidade, estoque atual contado (não presumido), consumo médio, prazo de reposição.
2. Ponto de reposição = consumo médio × prazo de reposição × 1,5 (fator de segurança declarado).
### Etapa 2 — Baixa no ato
1. Toda saída de item é registrada no momento do uso (checklist do serviço já inclui a baixa — ex.: turnover registra insumos consumidos).
2. Entrada só conta com a nota/conferência física junto.
### Etapa 3 — Alerta e compra
1. Item bateu no ponto de reposição → entra na lista de compras com quantidade = consumo de 2 ciclos.
2. Lista vai pra compra (BIZ-009); estoque não compra sozinho.
### Etapa 4 — Contagem de divergência
1. Contagem física rotativa (1/4 dos itens por semana): divergência >10% num item = investigar a causa (baixa não feita, perda, furto) e corrigir o processo, não só o número.

## QC / Critérios de aceite
- [ ] Todo item com ponto de reposição calculado de consumo e prazo reais
- [ ] Baixa registrada no ato do uso (amostra conferida contra checklist de serviço)
- [ ] Contagem rotativa em dia e divergências com causa registrada
- [ ] Nenhuma compra gerada sem item ter batido o ponto de reposição (exceto urgência declarada)

## Limites
- **Sistema é o registro, não a prateleira:** se a baixa no ato falhar, o número mente com confiança — a contagem rotativa é a trava, não burocracia.
- Operação grande (centenas de SKUs, múltiplos depósitos) pede software de inventário; esta skill cobre a operação enxuta do Felipe.
- Item perecível exige campo de validade; sem ele, não entra no cadastro.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** o procedimento rodar completo numa operação real do Felipe, com entregável conferido contra o QC acima e veredito dele registrado.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Changelog
- **v1.0 (2026-12-12):** criação da skill (Missão Faz Tudo — Frente D). Nasce DOCUMENTED.
