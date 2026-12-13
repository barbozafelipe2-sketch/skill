# SKILL-HERMES-BIZ-012 — Canais de Distribuição (escolher, testar e gerir quem vende por você)

- **ID:** SKILL-HERMES-BIZ-012
- **Versão:** 1.0 (2026-12-12)
- **Status:** DOCUMENTED (criada na Missão Faz Tudo — Frente D, 2026-12-12, a partir das 37 propostas do Hades fora do pipeline; ainda não testada em tarefa real — não é TESTED)
- **Fonte:** proposta temática do Hades (lista de 2026-12-09, tema "distribuidores"), dedupada contra o catálogo de 574 skills e as 60 do Hades já criadas; procedimento escrito na casa.

## Objetivo
Escolher e gerir canais de distribuição (distribuidor, revendedor, marketplace, parceiro local) com conta fechada por canal: margem que sobra depois de todas as taxas, esforço real de gestão, e teste pequeno com critério de corte antes de qualquer exclusividade.

## Quando usar
- Ao avaliar um distribuidor/revendedor ou um marketplace novo pra um produto/serviço do Felipe.
- Ao renegociar ou encerrar um canal existente.
- Ao comparar canal direto × intermediado com números, não com promessa.

## Quando NÃO usar
- Pra vender direto (funil próprio) → `guardiao-de-pipeline` (BIZ-002) e `operacao-comercial-ponta-a-ponta` (NEG-007).
- Pra programa de afiliados → `affiliate-marketing`/`affiliate-partnerships` (catálogo) têm o desenho próprio.
- Pra precificar → `precificador-vivo` (BIZ-004) define o preço; aqui ele entra como dado do canal.

## Entradas
- Produto/serviço com preço e custo conhecidos (BIZ-004 + NEG-004).
- Proposta do canal: comissões, taxas, prazos de repasse, exigências (estoque mínimo, exclusividade, marketing).
- Volume realista esperado (cenário conservador declarado).

## Procedimento
### Etapa 1 — Conta do canal
1. Pra cada canal candidato: preço final − custo − comissão − taxas − logística − custo do prazo de repasse = **margem líquida por unidade** e margem %.
2. Canal que só fecha no cenário otimista está reprovado no papel — registrar o cenário usado.
### Etapa 2 — Teste pequeno
1. Piloto com volume/prazo limitados e métricas escritas antes: unidades, margem realizada, inadimplência/atraso de repasse, esforço de gestão (horas).
2. **Exclusividade nunca no piloto** — exclusividade só depois de piloto aprovado e com cláusula de saída por performance.
### Etapa 3 — Decisão e contrato
1. Piloto aprovado → contrato com: tabela de taxas fechada, prazo de repasse, meta mínima, saída por descumprimento (passa pela triagem NEG-011).
2. Piloto reprovado → encerrar registrando o número que matou o canal.
### Etapa 3 — Gestão contínua
1. Revisão mensal por canal: margem realizada × projetada, repasses em dia, reclamações.
2. Canal abaixo da meta por 2 ciclos seguidos entra em renegociação ou saída — sem terceiro ciclo de tolerância silenciosa.

## QC / Critérios de aceite
- [ ] Margem líquida por canal calculada com TODAS as taxas e o prazo de repasse
- [ ] Piloto com métricas e critério de corte escritos antes de começar
- [ ] Zero exclusividade antes de piloto aprovado
- [ ] Revisão mensal registrada, com decisão nos canais abaixo da meta

## Limites
- **Distribuidor não cria demanda sozinho:** canal distribui o que já tem tração ou teste próprio; esperar que ele 'faça o produto acontecer' é a falha clássica que esta skill existe pra evitar.
- Números do canal são autorreportados: repasse e venda se conferem no extrato, não no relatório do parceiro.
- Regras de marketplace mudam: taxa usada na conta tem data e fonte (página oficial da plataforma).

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** o procedimento rodar completo numa operação real do Felipe, com entregável conferido contra o QC acima e veredito dele registrado.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Changelog
- **v1.0 (2026-12-12):** criação da skill (Missão Faz Tudo — Frente D). Nasce DOCUMENTED.
