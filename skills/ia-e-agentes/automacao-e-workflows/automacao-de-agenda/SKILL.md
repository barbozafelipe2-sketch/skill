# SKILL-HERMES-AUTO-007 — Automação de Agenda (compromisso com contexto, não alarme com título)

**Status:** DOCUMENTED (criada em 2026-12-08 — conhecimento documentado, não capacidade certificada)
**Versão:** 1.0

## Ideia central

Agenda falha de dois jeitos: compromisso que ninguém preparou e compromisso que existia em dois fusos ao mesmo tempo. Esta skill opera o ciclo inteiro do compromisso — agendar, segurar, lembrar com contexto, preparar, remarcar e cancelar com aviso — sob uma lei que o Felipe vive todo dia: **Miami × Rio são fusos diferentes e todo compromisso declara o fuso de quem participa**, nunca só o de quem criou.

## Constituição das automações (vale pra toda a família AUTO)

1. **Portão humano** antes de enviar em escala — e, nesta skill, antes de qualquer convite, remarcação ou cancelamento que afete OUTRA pessoa: a máquina propõe o movimento, o dono aprova o movimento.
2. **Idempotência** — o mesmo compromisso nunca é criado, lembrado ou remarcado duas vezes: estado por evento (id, versão, participantes), checado antes de cada ação.
3. **Log auditável** — cada criação, hold, lembrete, remarcação e cancelamento registrado (evento, quem pediu, horário, fuso usado); conflito detectado vira registro, não silêncio.
4. **Kill switch** — pausar toda a automação de agenda em 1 ação; evento individual problemático sai do automático e vira manual na hora.

## Quando usar

- Vida com compromissos em mais de um fuso (Miami × Rio é o caso permanente: trabalho, família, Lorenzo).
- Fluxo de agendamento repetido (cliente, aula, visita, onboarding) que hoje depende de memória e mensagem solta.
- Pra auditar agenda existente: eventos sem fuso declarado, lembretes que são só título, remarcações que não avisaram ninguém.

## Entradas

- Calendários envolvidos e qual é a fonte da verdade de cada frente (pessoal, trabalho, família).
- Participantes com fuso de cada um declarado (pessoa → cidade/fuso) — participante sem fuso declarado bloqueia convite externo até confirmar.
- Janelas e regras do dono: horários protegidos (sono, família, deslocamento), antecedências de lembrete por tipo de compromisso, quem pode ser convidado sem aprovação caso a caso.
- Contexto por tipo de compromisso: o que um brief de preparação precisa conter (com quem, sobre o quê, o que ficou pendente da última vez, o que levar/decidir).

## Método

1. **Agendar com fuso explícito.** Todo evento nasce com: título que diz o quê, participantes, fuso de exibição por participante e duração realista (com folga de deslocamento quando for físico). Evento criado "no fuso de quem criou" pra participante de outro fuso é defeito de nascença.
2. **Hold antes de confirmar.** Compromisso que depende de terceiros entra como HOLD (bloqueio provisório nomeado) e só vira confirmado com a confirmação real — hold vencido sem confirmação é levantado e reportado, nunca confirmado por inércia.
3. **Lembrete que carrega contexto.** Lembrete não é "reunião às 15h": é o mini-brief — com quem, onde (link/endereço), o que decidir, o que ficou aberto. Antecedência por tipo: compromisso com preparo ganha lembrete em 2 tempos (preparar / sair); compromisso simples, 1 tempo.
4. **Brief de preparação.** Antes de compromisso que decide algo, a skill monta o brief a partir do estado vivo da frente (ÂNCORA) e do histórico: última conversa, pendências, números que vão ser cobrados. Brief sem fonte vira lista de tópicos genéricos — proibido.
5. **Remarcar e cancelar com disciplina.** Remarcação propõe novo horário DENTRO das janelas de todos os participantes (nos fusos deles), avisa todos os afetados na mesma ação e registra o motivo. Cancelamento idem: aviso imediato, motivo registrado, e o que era pra ser decidido vira pendência rastreada — compromisso cancelado não some, ele se transforma.
6. **Varredura de conflito.** Antes de confirmar qualquer coisa nova: sobreposição, deslocamento impossível, fuso trocado em horário de verão (Miami e Rio mudam em datas diferentes — a varredura confere a data, não a regra decorada).

## Saídas

- Eventos criados/confirmados com fuso por participante, holds gerenciados, lembretes com contexto entregues, briefs de preparação, remarcações/cancelamentos notificados e log completo da agenda.

## Encadeia (não duplica)

- `ancora` (SKILL-HERMES-ANCORA-001) é a fonte do contexto das frentes que alimenta os briefs; `automacao-de-email` (AUTO-006) é a origem de metade dos compromissos (convite e prazo que chegam por e-mail viram extração lá e evento aqui).
- `automacao-de-relatorios` (AUTO-008) lê a agenda pros briefings recorrentes (o dia/semana no relatório vem desta skill, não de memória).

## Regras

- **Dia da semana nunca se chuta:** data que vira compromisso é validada por cálculo (dia da semana × data × fuso) antes de criar o evento — "terça que vem" ambíguo se pergunta, não se interpreta.
- Convidado externo nunca recebe convite, remarcação ou cancelamento sem o dono aprovar aquele movimento.
- Informação de agenda é informação pessoal: brief e lembrete circulam só nos canais do dono.
- Evento recorrente alterado numa ocorrência só não edita a série sem o dono dizer "a série inteira".

## Limites honestos

- A skill não controla a agenda dos outros: participante que não usa calendário digital continua dependendo de mensagem, e o desenho prevê a confirmação humana nesses casos.
- Horário de verão e regras de fuso mudam por lei; a skill confere a conversão na data do evento em vez de confiar em offset fixo — e declara quando não consegue conferir.
- Lembrete perfeito não prepara ninguém sozinho: o brief depende do estado da frente estar atualizado (ÂNCORA) — frente abandonada gera brief fraco, e a skill diz isso em vez de enfeitar.

## Critérios de homologação (→ TESTED)

- Uma semana real da agenda do Felipe operada por esta skill: eventos com fuso correto pros participantes de Miami e do Rio, holds resolvidos, briefs entregues e zero compromisso duplicado ou em fuso errado — conferido por ele.

## Evidências

- (vazia — nasce DOCUMENTED em 2026-12-08)
