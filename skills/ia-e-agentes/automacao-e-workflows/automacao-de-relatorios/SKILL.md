# SKILL-HERMES-AUTO-008 — Automação de Relatórios (fonte fixa, template fixo, entrega no horário)

**Status:** DOCUMENTED (criada em 2026-12-08 — conhecimento documentado, não capacidade certificada)
**Versão:** 1.0

## Ideia central

Relatório recorrente bom é chato de propósito: mesmas fontes, mesmo template, mesmo horário — o que muda é o conteúdo, nunca a estrutura nem o critério. Esta skill desenha e opera relatórios periódicos (briefing das 9h, relatório diário das 23h, fechamentos semanais/mensais) sob a regra que sustenta todos eles: **fonte que faltou vira lacuna declarada no relatório, nunca número preenchido**. Relatório que inventa pra parecer completo destruiu a única coisa que ele vende: confiança.

## Constituição das automações (vale pra toda a família AUTO)

1. **Portão humano** antes de gastar, publicar ou enviar em escala — e, nesta skill, antes de um relatório novo entrar em circulação ou mudar de template: o dono aprova o formato uma vez; as edições rodam dentro dele.
2. **Idempotência** — a mesma edição nunca é gerada ou entregue duas vezes: estado por edição (período, fontes coletadas, entregue), checado antes de cada rodada.
3. **Log auditável** — cada edição registra fontes consultadas, lacunas encontradas e horário de entrega; edição atrasada ou pulada aparece no log, não some.
4. **Kill switch** — pausar o relatório em 1 ação; fonte que passa a mentir (mudou formato, quebrou acesso) tira a seção do ar com aviso, não com número velho reciclado.

## Os exemplos vivos (o que esta skill generaliza)

- **Briefing das 9h** e **relatório diário das 23h** do Olympus já rodam nesse padrão: fontes nomeadas, formato estável, entrega no chat/Doc conforme o combinado. Esta skill é a generalização deles — relatório novo (de negócio, de cliente, de frente) nasce desenhado aqui em vez de improvisado.

## A fronteira com o monitoramento (relatório ≠ alerta)

- `automacao-de-monitoramento` (AUTO-004) é dona do **alerta**: evento definido que dispara na hora ("alertar SE e SOMENTE SE X").
- Esta skill é dona do **relatório**: o retrato periódico que chega no horário marcado, tenha ou não novidade.
- Urgência que aparece no meio da coleta NÃO espera o relatório: vira alerta pelo monitoramento. Relatório que tenta ser alerta chega tarde; alerta que tenta ser relatório vira ruído.

## Quando usar

- Qualquer retrato que se repete: dia, semana, mês, ciclo de cliente, fechamento de frente.
- Pra formalizar relatório que hoje é montado na mão (ou na memória) toda vez.
- Pra auditar relatório existente: fonte sem nome, template que muda a cada edição, número sem lastro.

## Entradas

- Fontes fixas nomeadas por seção (sistema, arquivo, caixa, agenda, métrica) — seção sem fonte nomeada não entra no template.
- Template fixo: seções, ordem, formato de cada número (com unidade e período), e o que cada seção faz quando a fonte falta.
- Cadência e destino: horário, fuso, canal e formato de entrega (chat, documento, os dois), e quem recebe.
- Regra de comparação: contra o quê cada número é comparado (edição anterior, meta, mesmo período) — número sem comparação é decoração.

## Método

1. **Desenhar antes de automatizar.** Fontes, template e cadência escritos e aprovados numa edição manual assistida; automatizar relatório que nunca foi feito à mão é automatizar um formato desconhecido.
2. **Coletar com conferência.** Cada fonte é lida de verdade na rodada (nada de cache da edição passada); dado com data é conferido contra o período do relatório — número de outro período entrando na edição é falha crítica.
3. **Montar declarando lacunas.** Fonte inacessível, vazia ou ambígua: a seção sai com a lacuna escrita ("fonte X indisponível nesta edição — motivo") e o resto do relatório segue íntegro. Lacuna declarada preserva confiança; lacuna disfarçada destrói.
4. **Comparar e destacar.** A edição destaca o que MUDOU contra a comparação definida (subiu, caiu, novo, sumiu) — relatório que só lista o estado sem dizer o que mudou obriga o leitor a fazer o trabalho da máquina.
5. **Entregar no horário, no destino.** Atraso é registrado e, se a edição não sai, o dono é avisado da edição perdida — silêncio nunca é o substituto de uma edição.
6. **Revisar o template com o uso.** Seção que o dono nunca lê em 4 edições seguidas é candidata a corte; fonte que falha repetido é candidata a troca. A revisão é proposta ao dono, não aplicada sozinha.

## Saídas

- Edições entregues no formato e horário combinados, com lacunas declaradas e mudanças destacadas; log de edições (fontes, lacunas, entregas, atrasos).

## Encadeia (não duplica)

- `automacao-de-monitoramento` (AUTO-004) na fronteira acima; `automacao-de-email` (AUTO-006) e `automacao-de-agenda` (AUTO-007) são fontes vivas de vários relatórios.
- `vigia` (SKILL-HERMES-VIGIA-001) opera a execução longa/agendada com CONTINUAR.md e retomada; esta skill define O QUE o relatório é — a VIGIA garante que ele aconteça.
- `automacao-de-documentos` (AUTO-005) é o motor de geração quando o relatório é documento formal por template; relatório de chat/briefing é desta skill.

## Regras

- Nenhum número sem fonte nomeada e período conferido. Estimativa só entra rotulada ESTIMATIVA, com o método em 1 linha.
- Relatório de cliente/terceiro só contém o que aquele destinatário pode ver — a coleta interna e a edição externa são artefatos diferentes.
- Template é contrato: mudança de seção, fonte ou formato é versão nova aprovada pelo dono, nunca edição silenciosa no meio do ciclo.

## Limites honestos

- Relatório é retrato, não diagnóstico: ele mostra o que mudou; o porquê continua sendo trabalho de análise (e de outras skills) quando o número pede.
- A qualidade do relatório é teto da pior fonte: fonte ruim declarada é honesto; fonte ruim "tratada" até parecer boa é fraude — a skill escolhe a lacuna.
- Cadência ambiciosa demais (diário onde o dado é semanal) gera edições vazias que treinam o leitor a ignorar o relatório; a skill prefere a cadência do dado, não a da ansiedade.

## Critérios de homologação (→ TESTED)

- Um ciclo completo de um relatório real produzido por esta skill a partir de fontes reais: template estável, pelo menos uma lacuna tratada pela regra (declarada ou comprovadamente ausente) e entrega no horário — aceito pelo Felipe.

## Evidências

- (vazia — nasce DOCUMENTED em 2026-12-08)
