# SKILL-SL-083 — Personal Budgeting

- **ID:** SKILL-SL-083
- **Fonte:** Skills Library (Hermes) — manual local `Personal Budgeting`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a construir e manter um orçamento pessoal a partir de gastos reais reconciliados — separando fixo, flexível e futuro — que ensaia uma obrigação futura conhecida (como a parcela de um financiamento de treinamento) antes de ela começar, mensaliza custos irregulares e financia um buffer inicial antes de pagamentos extras agressivos de dívida.

## Quando usar (gatilho)
- Ao montar o primeiro orçamento ou recalibrar um existente (trimestralmente).
- Ao planejar um ano com obrigação futura grande (parcela de empréstimo, carro, curso).
- Na revisão mensal de planejado vs realizado ou ao alocar sobra/déficit do mês.

## Quando NÃO usar
- Para montar orçamento de intenções — tetos nascem de transações reais reconciliadas, não de aspiração.
- Para orçar renda variável pelo melhor mês — usa-se piso conservador (mês fraco recente ou média aparada).
- Para contar pagamento de cartão como categoria de gasto — é transferência; contar compras e pagamento dobra a saída.
- Para deixar mínimos descobertos em mês de emergência — ensaio e extras suspendem, os mínimos nunca.

## Entradas
- Um a três meses de transações reais (extratos de banco/cartão ou leitura via Plaid, quando conectado).
- Obrigações fixas com valores e vencimentos; dívidas com mínimos.
- Fontes de renda e sua cadência real.
- Estimativa datada da obrigação futura a ensaiar (ex.: parcela projetada do empréstimo) e custos anuais irregulares conhecidos.

## Saídas
- Orçamento mensal construído de transações reconciliadas, com fixos, mínimos, ensaio, irregulares e tetos flexíveis.
- Transferência de ensaio automatizada para pocket separado e fundo de irregulares mensalizado.
- Registro mensal dos três números e da única alavanca ajustada por revisão.

## Procedimento
1. Reúna um a três meses de transações reais e categorize; totalize cada categoria honestamente.
2. Liste obrigações fixas com valores e vencimentos, dívidas com mínimos, e fontes de renda com cadência real (por corrida, semana, mês).
3. Calcule a folga: renda − fixos − mínimos. Ela financia gasto flexível, pagamentos extras e poupança — nessa ordem de prioridade enquanto o reparo de crédito estiver ativo, com buffer primeiro até existir uma reserva inicial.
4. Insira a linha de ensaio: a parcela projetada do empréstimo futuro (estimativa datada, rederivada quando houver termos reais) como transferência mensal para uma poupança/pocket separado, começando já se a folga permitir, parcialmente se não.
5. Mensalize os irregulares: seguro, registro, manutenção e viagens familiares recebem 1/12 do custo anual a cada mês.
6. Atribua tetos às categorias flexíveis a partir dos realizados reconciliados (não de aspirações), com comida e combustível baseados no histórico real mais margem deliberada.
7. Automatize os inegociáveis: autopay de mínimos, transferência de ensaio no dia seguinte à entrada da renda e slot de calendário para a revisão mensal.
8. Na revisão: compare planejado vs realizado por categoria, mova uma alavanca (não dez) e registre os três números do mês — total gasto, dívida extra paga, saldo do buffer.
9. Quality check da categorização: amostre uma dúzia de transações e confirme a categoria — transferências entre contas mal rotuladas e pagamentos de cartão contados em dobro são os erros clássicos que inflam/deflam o gasto silenciosamente.
10. Decida a alocação de sobra antecipadamente, na ordem permanente: buffer até a reserva inicial → pagamento extra conforme ranking do plano de crédito → fundo de irregulares se atrasado. Não deixe a sobra dissolver no flexível do mês seguinte.
11. Aplique o protocolo de déficit: se o mês não cobre fixos + mínimos + ensaio, corte em ordem pré-acordada (flexível discricionário primeiro, depois o ensaio parcialmente, nunca os mínimos) e registre a causa do déficit por escrito.
12. Recalibração trimestral: a cada três meses, rederive as linhas grandes de realizados frescos — cadência de renda, seguro, modelo do empréstimo — porque um orçamento ajustado a uma vida que mudou vira ficção silenciosamente.

## Ferramentas/permissões
- Extratos bancários/de cartão ou leitura via Plaid, quando conectado.
- Planilha/documento de orçamento e conta/pocket separado para ensaio/buffer.
- Guias de orçamento do CFPB como referência.
- Nenhuma permissão de movimentação de dinheiro — apenas planejamento e registro.

## Limites e riscos
- Orçamento de intenções é ficção; tetos nascem de realizados, não de aspiração.
- Renda variável deve ser orçada por piso conservador (mês fraco recente ou média aparada), não pelo melhor mês.
- Pagamento de cartão é transferência, não categoria — contar compras e pagamento dobra a saída.
- Dinheiro e apps de pagamento entram no mesmo orçamento que o cartão.
- Frameworks percentuais (ex.: 50/30/20) são forma inicial apenas; os ratios se ajustam à pessoa e aos realizados.
- Emergência genuína suspende ensaio e extras sem culpa, mas nunca os mínimos — e a revisão registra o mês como emergência.

## Critérios de aceite
- Orçamento construído de transações reconciliadas, não de estimativas.
- Obrigações fixas listadas com vencimentos e autopay onde possível.
- Todos os mínimos de dívida cobertos antes de planejar gasto flexível.
- Meta de buffer inicial definida e financiada antes de extras agressivos.
- Parcela projetada do empréstimo ensaiada mensalmente em pocket separado.
- Custos anuais irregulares divididos por 12 e financiados mensalmente.
- Tetos flexíveis definidos do histórico real, com comida e combustível com margem.
- Renda flexível (ex.: corridas) direcionada a um alvo nomeado, ex.: a parcela.
- Revisão mensal realizada com planejado vs realizado registrados.
- Uma alavanca ajustada por revisão — sem reescritas completas.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
