# SKILL-HERMES-ROT-001 — Rotina Real

- **ID:** SKILL-HERMES-ROT-001
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (promovida em 2026-12-09 no primeiro uso real — ver Registro de homologação no Changelog)

## Propósito
Montar a rotina **possível** do dia real — não a rotina ideal. Esta skill olha o que o dia de fato contém (compromissos fixos, trabalho, energia disponível, imprevistos prováveis), encaixa o que cabe, e **corta explicitamente o que não cabe, sem culpa e sem fingir que cabe**. Uma rotina que mente sobre o dia quebra no primeiro imprevisto e gera culpa; uma rotina real sobrevive ao dia real e termina com a sensação verdadeira do que foi feito.

## Quando usar (gatilho)
- Felipe pede a rotina/agenda/plano de um dia (hoje, amanhã, uma data).
- Véspera de dia cheio (trabalho + estudo + família) ou mudança de escala.
- Dia que já começou torto e precisa ser remontado no meio.

## Quando NÃO usar
- Pra agendar um compromisso isolado: isso é da `automacao-de-agenda` (compromisso com contexto); esta skill monta o dia inteiro ao redor dos compromissos.
- Pra decidir pendências abertas com prazo e custo de espera: isso é do `relogio-de-decisao` (skill do lote de agente) — a fronteira é: o Relógio vigia **decisões**; esta skill monta **o dia**.
- Como lista de desejos: item sem hora, sem duração estimada e sem dono do tempo não entra — entra na lista de cortes ou não entra.

## Ferramentas e permissões
- **Ferramentas:** calendário conectado (Google Calendar) em leitura; memória do usuário (`~/USER.md`, `~/MEMORY.md`) pros padrões reais (escala de trabalho, horários de estudo, prioridades declaradas); sinal de energia, quando houver (ver `termometro-de-energia`).
- **Permissões:** leitura de agenda e memória; escrita apenas do plano do dia no chat ou em arquivo do workspace quando pedido. Esta skill **não cria, move nem cancela compromissos** — propor mudança de compromisso é texto pro Felipe decidir.

## Entradas
- **O dia-alvo** (data) e o que já está fixo nele: trabalho/escala, compromissos com hora, aulas.
- **O padrão real do Felipe** (da memória): trabalho no Acqualina qui–dom, folga seg–qua; estudos seg–sex às 19h; fins de semana com tempo de qualidade com a Alice como prioridade declarada.
- **Energia esperada/disponível** pro dia, quando houver sinal (termômetro de energia, sono, relato dele). Sem sinal, declarar a ausência e montar pela hora.
- **A lista do que ele quer encaixar** (tarefas, estudo, família, descanso) — com duração estimada de cada item, dele ou declarada como estimativa.

## Saídas
- **Plano do dia real:** blocos com hora, item e duração — só o que cabe de verdade.
- **Lista de cortes explícita:** o que ficou de fora, por que não coube, e pra onde vai (outro dia, nunca, ou decisão dele). Corte escondido não existe: tudo que foi pedido e não coube aparece aqui.
- **Margem declarada:** o tempo de respiro/imprevisto reservado no dia (a rotina real sempre tem margem; dia 100% alocado é rotina ideal disfarçada).

## Procedimento
### Etapa 1 — Levantar o dia real
1. Ler os compromissos fixos do dia (calendário + padrão da memória): trabalho, deslocamentos, aulas, família.
2. Somar o tempo fixo e o tempo de sono/transição realista. O que sobra é o tempo disponível de verdade — esse número manda no resto.

### Etapa 2 — Classificar o que quer entrar
1. Pra cada item candidato: duração estimada, energia que exige (alta/baixa), prazo real (hoje ou pode migrar?).
2. Item sem duração estimada recebe estimativa declarada como estimativa — nunca entra "de graça".

### Etapa 3 — Encaixar e cortar
1. Encaixar primeiro o fixo, depois o importante com prazo, depois o importante sem prazo, por último o desejável.
2. O que não couber vai pra lista de cortes com destino declarado. **Cortar é a entrega, não o fracasso**: a skill existe pra dizer o que não cabe antes do dia dizer.
3. Reservar margem (referência: 10–20% do tempo acordado) — dia sem margem é plano ideal, refazer.

### Etapa 4 — Entregar sem culpa
1. Apresentar plano + cortes + margem, em linguagem direta. Nada de tom de cobrança: corte é decisão de capacidade, não de valor.
2. Se o Felipe insistir em encaixar um corte, mostrar o que sai no lugar — troca explícita, nunca compressão mágica.

## Travas (invioláveis)
- **Nunca montar o dia ideal:** se a soma dos blocos + margem excede o tempo acordado real, o plano está errado — cortar até caber.
- **Corte nunca é silencioso:** todo item pedido e não encaixado aparece na lista de cortes com destino.
- **Sem culpa:** proibido enquadrar corte ou descanso como falha, preguiça ou dívida. Descanso é bloco legítimo.
- **Não mexe na agenda:** esta skill propõe; criar/mover/cancelar compromisso é ato separado, com a skill e a aprovação próprias.
- **Padrão da memória não é adivinhação:** compromisso que não está no calendário nem na memória não é inventado — pergunta-se ou declara-se a lacuna.

## Checklist da rotina
- [ ] Compromissos fixos do dia lidos de fonte (calendário/memória), não presumidos
- [ ] Tempo disponível real calculado (acordado − fixo − transições)
- [ ] Todo item do plano tem hora e duração
- [ ] Margem de imprevisto reservada e declarada
- [ ] Lista de cortes completa, cada corte com destino
- [ ] Energia do dia considerada ou ausência de sinal declarada
- [ ] Nenhum compromisso criado/movido/cancelado por esta skill

## Critérios de aceite
- Soma dos blocos + margem ≤ tempo acordado real do dia, sempre.
- 100% dos itens pedidos e não encaixados aparecem na lista de cortes com destino declarado.
- Zero linguagem de culpa no plano entregue.

## Limites
- **Depende da agenda estar certa:** compromisso fora do calendário e da memória não aparece — a rotina é tão real quanto as fontes dela.
- **Energia sem sinal é estimativa:** sem dado de sono/energia, a skill monta pela hora e declara isso; com o `termometro-de-energia`, monta pela energia.
- **O dia pode mudar no meio:** a rotina real é remontável (Etapa 1 de novo com o dia que restou), não um contrato — imprevisto não "estraga" o plano, ele o atualiza.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** a primeira rotina real de um dia concreto do Felipe for montada por este procedimento — fixos de fonte, cortes explícitos com destino, margem declarada — e o Felipe confirmar que o plano era executável (ou o dia, vivido, confirmar).
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Proposta do Hades (2026-12-09):** "Não monta rotina ideal, monta rotina possível. Olha o que o dia real tem, energia real e compromissos reais, e corta o que não cabe sem culpa."
2. **Memória do Felipe (`~/USER.md`, `~/MEMORY.md`):** escala Acqualina qui–dom (folga seg–qua), estudos seg–sex 19h, fins de semana com a Alice como prioridade declarada — o padrão real sobre o qual a rotina se monta.
3. **Skills primas (fronteiras):** `automacao-de-agenda` (o compromisso individual), `relogio-de-decisao` SKILL-HERMES-DEC-002 (decisões abertas, não o dia), `termometro-de-energia` SKILL-HERMES-ENE-001 (o sinal de energia que esta skill consome).

**Delimitação (v1.2):** Use `rotina-real` quando for desenhar a rotina do dia a partir da medida de energia e da vida real (fixos, cortes, margem); use `termometro-de-energia` quando for medir a energia real do momento (sinal, sono, carga) que alimenta esse desenho.

## Lições do teste real

### Lições do teste real (v1.2, 2026-12-10)
- Horário exato do turno no Acqualina não consta na memória: o plano de 2026-12-10 (entregável `ROTINA-2026-12-10.md`) usou blocos relativos ao turno e declarou a lacuna, em vez de inventar horas — a soma exata em horas não foi afirmada.
- A margem funcionou como bloco pós-turno designado ("margem viva") e a lista de cortes cobriu 100% dos candidatos não encaixados, cada um com destino declarado.
- A energia entrou via sinal substituto rotulado do `termometro-de-energia` (1º dia da sequência qui–dom); a homologação cobre o caso "dia de trabalho com estudos" — o caso "dia de folga" fica como evidência futura.

## Changelog
- **v1.0 (2026-12-09):** criação da skill — uma das 10 skills pessoais do Hades aprovadas pelo Felipe pro mesmo pipeline (criar, melhorar, catalogar, testar). Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo pós-criação (Protocolo Universal) + scan SkillSpector SAFE (score 0) — renumeração dos passos da Etapa 3 (saltava do 1 pro 3); completude do skill mode confirmada (ID/versão, entradas, saídas, ferramentas, permissões, limites, critérios, testes, evidências).
- **v1.1 → TESTED (2026-12-09) — Registro de homologação:** primeiro uso real executado pelo procedimento desta skill, com desenho de teste registrado antes da conferência e QC item a item: rotina real de qui 2026-12-10 montada dos fixos de fonte (turno Acqualina + estudos 19h com as Aulas 2 nomeadas), cortes explícitos com destino e margem declarada; lacuna do horário do turno declarada em vez de inventada. Evidência completa: `~/workspace/hades-10-skills-pessoais/testes/rotina-real/REPORT.md`.
- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.
