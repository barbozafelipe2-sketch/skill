# SKILL-HERMES-NEG-008 — Folha de Pagamento Operacional (custo total e calendário)

- **ID:** SKILL-HERMES-NEG-008
- **Versão:** 1.0 (2026-12-12)
- **Status:** DOCUMENTED (criada na Missão Faz Tudo — Frente D, 2026-12-12, a partir das 37 propostas do Hades fora do pipeline; ainda não testada em tarefa real — não é TESTED)
- **Fonte:** proposta temática do Hades (lista de 2026-12-09, tema "folha de pagamento"), dedupada contra o catálogo de 574 skills e as 60 do Hades já criadas; procedimento escrito na casa.

## Objetivo
Operar a folha de uma equipe pequena sem surpresa: custo total real por pessoa (salário + encargos + benefícios + provisões), calendário de obrigações com datas, e conferência pré-pagamento — pra folha nunca ser descoberta no dia de pagar.

## Quando usar
- Ao contratar a primeira pessoa ou revisar o custo da equipe atual.
- Antes do fechamento de cada ciclo de pagamento (conferência prévia).
- Ao simular contratação: 'quanto custa de verdade essa vaga por mês?'

## Quando NÃO usar
- Pra contabilidade trabalhista formal, impostos e filings → contador/payroll provider da jurisdição; esta skill organiza e confere, não declara.
- Pra recrutamento e gestão de pessoas → `rh-operacional` (NEG-010); pra onboarding documental → `automacao-de-onboarding` (AUTO-010).
- Pra escala de campo em si → `equipe-de-campo` (NEG-005).

## Entradas
- Roster atual: nome/função, tipo de vínculo (W-2, 1099, CLT etc.), salário/taxa, jornada.
- Encargos e benefícios aplicáveis por jurisdição (fonte oficial ou contador — nunca de memória).
- Datas de pagamento e de recolhimento de cada obrigação.

## Procedimento
### Etapa 1 — Custo total por pessoa
1. Pra cada pessoa: salário base + encargos do empregador + benefícios + provisões (férias/13º/bônus quando aplicável) = **custo total mensal**.
2. Percentual de encargo sem fonte oficial datada entra marcado 'a confirmar com contador' — nunca chutado.
### Etapa 2 — Calendário de obrigações
1. Listar cada obrigação (pagamento, recolhimento, declaração) com data, valor estimado e responsável.
2. Cruzar o calendário com a projeção de caixa (FIN-006): folha é saída fixa e entra lá primeiro.
### Etapa 3 — Conferência pré-pagamento
1. Antes de pagar: conferir horas/escala do período, alterações (admissão, desligamento, reajuste) e total contra o ciclo anterior; variação >5% sem causa registrada = parar e apurar.
### Etapa 4 — Arquivo
1. Guardar por ciclo: roster usado, conferência, comprovantes. Desligamento/admissão atualiza o roster no mesmo dia.

## QC / Critérios de aceite
- [ ] Custo total por pessoa com encargos discriminados e fonte datada (ou marca 'a confirmar')
- [ ] Calendário de obrigações completo e cruzado com o caixa projetado
- [ ] Conferência pré-pagamento feita, com variações explicadas
- [ ] Roster atualizado no mesmo dia de qualquer mudança

## Limites
- **Jurisdição manda:** percentuais e obrigações variam (FL/EUA × Brasil); a skill exige a fonte da jurisdição concreta e não transporta número de uma pra outra.
- Não substitui contador nem software de payroll: prepara e confere o que eles processam.
- Dados de funcionários são sensíveis: mínimo necessário, sem circular fora da operação.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** o procedimento rodar completo numa operação real do Felipe, com entregável conferido contra o QC acima e veredito dele registrado.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Changelog
- **v1.0 (2026-12-12):** criação da skill (Missão Faz Tudo — Frente D). Nasce DOCUMENTED.
