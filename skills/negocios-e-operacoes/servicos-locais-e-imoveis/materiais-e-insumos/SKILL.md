# SKILL-HERMES-LOCAL-004 — Materiais e Insumos (especificar, comparar e comprar certo pra obra e operação)

- **ID:** SKILL-HERMES-LOCAL-004
- **Versão:** 1.0 (2026-12-12)
- **Status:** DOCUMENTED (criada na Missão Faz Tudo — Frente D, 2026-12-12, a partir das 37 propostas do Hades fora do pipeline; ainda não testada em tarefa real — não é TESTED)
- **Fonte:** proposta temática do Hades (lista de 2026-12-09, tema "materiais (operações)"), dedupada contra o catálogo de 574 skills e as 60 do Hades já criadas; procedimento escrito na casa.

## Objetivo
Especificar materiais e insumos de obra/operação por desempenho e custo total (não pelo menor preço da etiqueta): ficha por aplicação com 2–3 opções comparáveis, custo por unidade de uso, durabilidade esperada e onde comprar — pra kitnet, reforma ou operação não pagar duas vezes pelo barato que falha.

## Quando usar
- Ao orçar obra/reforma (compõe com `imobiliario-brasil-kitnets`, LOCAL-002).
- Ao trocar um insumo recorrente que está falhando ou encarecendo.
- Ao comparar orçamentos de fornecedores item a item (eles raramente orçam o mesmo material).

## Quando NÃO usar
- Pra orçamento estrutural/projeto → profissional habilitado define especificação técnica de estrutura e instalações; aqui é comparação e compra dos itens especificados.
- Pra negociar a compra → `negociador-de-fornecedor` (BIZ-009) negocia a lista que sai daqui.
- Pra controlar saldo em prateleira → `estoque-vivo` (NEG-009) cuida do inventário.

## Entradas
- Aplicação concreta por item (onde vai, exposição, uso esperado).
- Especificação mínima exigida (norma, projeto ou fabricante de referência), quando houver.
- Orçamentos/cotações com marca e modelo exatos — 'similar' sem modelo não compara.

## Procedimento
### Etapa 1 — Ficha da aplicação
1. Por aplicação: função, condições (umidade, sol, tráfego), vida útil esperada e consequência da falha (trocar um piso ≠ trocar uma torneira).
### Etapa 2 — Comparação comparável
1. Montar tabela com 2–3 opções de mesma classe: marca/modelo, preço, rendimento (m²/L, unidades/m²), garantia declarada, disponibilidade local.
2. Converter tudo pra **custo por unidade de uso** (por m² aplicado, por ano de vida útil esperada) — é esse número que decide, não o preço da embalagem.
### Etapa 3 — Decisão registrada
1. Escolha por item com o motivo em uma linha (menor custo/ano, garantia, disponibilidade); item crítico de falha cara pesa durabilidade sobre preço.
2. 'Equivalente' sugerido por vendedor só entra se a ficha técnica confirmar a classe — registrar a ficha consultada.
### Etapa 4 — Compra e conferência
1. Lista final vai pra compra (BIZ-009) com marca/modelo travados; na entrega, conferir modelo e quantidade contra a lista antes de aceitar.
2. Falha em uso real volta pra ficha como evidência (data, modo de falha) e rebaixa a opção no próximo ciclo.

## QC / Critérios de aceite
- [ ] Toda comparação na mesma classe, com marca/modelo exatos
- [ ] Decisão pelo custo por unidade de uso/ano, com o cálculo visível
- [ ] Equivalentes só com ficha técnica conferida
- [ ] Entrega conferida contra a lista antes do aceite

## Limites
- **Especificação estrutural não é desta skill:** viga, laje, elétrica e hidráulica seguem projeto e norma do responsável técnico — material 'mais forte por conta própria' não existe.
- Disponibilidade e preço são locais e datados: cotação velha não decide compra nova.
- Garantia de fabricante tem condição de instalação; instalar fora da condição anula a vantagem que justificou a escolha.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** o procedimento rodar completo numa operação real do Felipe, com entregável conferido contra o QC acima e veredito dele registrado.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Changelog
- **v1.0 (2026-12-12):** criação da skill (Missão Faz Tudo — Frente D). Nasce DOCUMENTED.
