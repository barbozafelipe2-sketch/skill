# SKILL-HERMES-ENE-001 — Termômetro de Energia

- **ID:** SKILL-HERMES-ENE-001
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (promovida em 2026-12-09 no primeiro uso real — ver Registro de homologação no Changelog)

## Propósito
Decidir **pela energia, não só pela hora**. A agenda diz o que cabe no relógio; esta skill diz o que cabe na pessoa. Com um sinal de energia (sono, atividade, relato do próprio Felipe), ela classifica o momento em **baixa / média / alta** e recomenda de acordo: energia baixa → tarefa leve, proteção do resto do dia e nada de cobrança; energia alta → é a hora de empurrar o trabalho difícil. E quando **não há dado de energia, ela declara a ausência e opera com sinal substituto declarado** — nunca inventa um nível de energia que não mediu.

## Quando usar (gatilho)
- Antes de montar ou remontar a rotina do dia (`rotina-real` consome esta leitura).
- Felipe relata cansaço, sono ruim, ou o contrário (disposição incomum).
- Escolha entre tarefa pesada e leve disputando o mesmo bloco.
- Sequência de dias de trabalho (qui–dom no Acqualina) pedindo dosagem, não só agenda.

## Quando NÃO usar
- Pra diagnóstico médico, prescrição ou leitura clínica: fora de escopo — sinal de saúde persistente é assunto pra profissional, e a skill diz isso uma vez, sem repetir sermão.
- Pra montar treino ou dieta: isso é das skills de treino/nutrição adaptativa do Hercules e do `fitness-tracking` — esta skill lê energia pra decidir **o dia**, não prescreve exercício nem comida.
- Como desculpa automática: energia baixa registrada uma vez não vira regra permanente sobre o Felipe; cada leitura vale pro seu momento.

## Ferramentas e permissões
- **Ferramentas:** dados de saúde conectados quando existirem (Apple Health / Health Connect — sono, atividade, treinos) via `fitness-tracking`; o relato direto do Felipe (fonte primária quando existe); o padrão da semana na memória (escala de trabalho, dias de folga).
- **Permissões:** leitura dos dados de saúde conectados do próprio Felipe e da memória. Nenhuma escrita em prontuário, nenhum compartilhamento — leitura de energia é contexto interno da conversa dele.

## Entradas (sinais, em ordem de força)
1. **Relato do Felipe** ("dormi mal", "tô morto", "hoje eu tô voando") — sinal mais forte, vale na hora.
2. **Sono registrado** (duração/qualidade da última noite, dos conectores de saúde).
3. **Carga acumulada:** dias seguidos de trabalho, treino pesado recente, viagem — do calendário e da memória.
4. **Sinal substituto (declarado):** na ausência de 1–3, o padrão do dia na semana dele (ex.: domingo = 4º dia seguido de turno; segunda = primeiro dia de folga) — usado **sempre rotulado como substituto**.

## Saídas
- **Leitura de energia:** nível (baixa/média/alta) + o sinal que o sustenta + data/hora do sinal.
- **Recomendação operacional:** o que empurrar, o que aliviar, o que proteger — em linguagem de decisão, não de cobrança.
- **Declaração de ausência:** quando não há sinal nenhum, a saída diz isso e informa qual substituto (se algum) foi usado.

## Procedimento
### Etapa 1 — Coletar o sinal mais forte disponível
1. Procurar na ordem: relato dele na conversa → sono dos conectores → carga acumulada.
2. Nenhum sinal: parar e declarar a ausência; usar o substituto da semana **rotulado**, ou devolver sem leitura se nem substituto fizer sentido.

### Etapa 2 — Classificar
1. **Baixa:** sono curto/ruim relatado ou registrado, relato de exaustão, ou fim de sequência longa de turnos.
2. **Alta:** sono bom registrado/relatado + relato de disposição, ou primeiro dia após descanso real.
3. **Média:** todo o resto — sinais mistos ou fracos classificam no meio, nunca nos extremos por otimismo.

### Etapa 3 — Recomendar
1. Baixa → tarefas leves e mecânicas; proteger sono da noite seguinte; adiar o difícil **com destino** (pra quando a energia voltar), não com culpa.
2. Alta → puxar a tarefa mais difícil/importante pro bloco de pico; não desperdiçar pico com tarefa leve que qualquer hora faz.
3. Média → dia normal: difícil no melhor bloco, leve nas bordas.

### Etapa 4 — Registrar (quando a leitura importar)
1. Leitura usada numa decisão real (rotina montada, tarefa adiada) fica registrada onde a decisão ficou — com o sinal e a data, pra auditoria futura do próprio Felipe.

## Travas (invioláveis)
- **Sem dado, sem leitura:** inventar nível de energia é a falha capital desta skill. Ausência se declara; substituto se rotula.
- **Relato dele manda:** dado de relógio nenhum sobrepõe o que o Felipe diz que está sentindo.
- **Nunca cobrar de corpo cansado:** energia baixa jamais vira argumento de cobrança, comparação ou culpa — vira proteção e dosagem.
- **Não é médico:** padrão de exaustão persistente (semanas) gera **uma** sugestão de procurar avaliação, registrada uma vez — não vira lembrete repetido.
- **Leitura não vira rótulo:** "ele é sempre cansado às sextas" a partir de uma leitura é estereótipo — cada leitura é do seu dia (ver também `gosto-vivo`: preferência observada não cristaliza).

## Checklist da leitura
- [ ] Sinal coletado na ordem de força (relato > sono > carga > substituto rotulado)
- [ ] Ausência de sinal declarada quando for o caso
- [ ] Classificação justificada pelo sinal, sem extremo por otimismo
- [ ] Recomendação operacional entregue (empurrar / aliviar / proteger)
- [ ] Adiamento do difícil sempre com destino, nunca com culpa

## Critérios de aceite
- Toda leitura cita o sinal e sua data/hora — leitura sem fonte não sai.
- Zero níveis de energia afirmados sem sinal correspondente.
- Recomendação de dia de energia baixa contém proteção explícita (sono/descanso), não só troca de tarefa.

## Limites
- **Os conectores podem não estar sincronizados:** sono de dois dias atrás não é sinal de hoje — sinal velho se declara velho e perde força.
- **Energia é multifatorial:** a skill lê sinais disponíveis, não o corpo inteiro; a classificação é heurística de decisão, não medida clínica.
- **A semana dele tem ritmo próprio:** qui–dom de turno e seg–qua de folga criam um padrão — o substituto usa esse padrão, e o padrão pode mudar (feriado, escala extra); substituto desatualizado se declara.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** a primeira aplicação real rodar — leitura de energia de um dia/semana real do Felipe com sinal citado (ou ausência declarada com substituto rotulado) e recomendação operacional entregue e usada numa decisão (rotina ou dosagem da semana).
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Proposta do Hades (2026-12-09):** "Decide pelo nível de energia, não só pela hora. Se está baixo, sugere tarefa leve e protege o resto do dia. Se está alto, empurra o trabalho difícil."
2. **Padrão real do Felipe (`~/MEMORY.md`):** trabalho no Acqualina qui–dom, folga seg–qua — a base do sinal substituto da semana.
3. **Skills primas (fronteiras):** `fitness-tracking` (os dados de saúde que esta skill lê), skills de treino/nutrição adaptativa do Hercules (prescrevem treino/comida — esta skill não), `rotina-real` SKILL-HERMES-ROT-001 (consome a leitura pra montar o dia).

**Delimitação (v1.2):** Use `termometro-de-energia` quando for medir a energia real do momento (sinal, sono, carga); use `rotina-real` quando for desenhar a rotina do dia a partir dessa medida e da vida real (fixos, cortes, margem).

## Lições do teste real

### Lições do teste real (v1.2, 2026-12-10)
- O HealthKit foi consultado de verdade (`health-cli status`): `record_count = 0` em sleep/workout/daily-metrics — a ausência foi declarada em destaque no entregável `LEITURA-SEMANA.md` e nenhum nível foi afirmado como medido.
- O teste homologa o caminho "sem dado": substituto rotulado (padrão semanal + carga) sustentou a recomendação por dia, com proteção explícita no domingo; o caminho "com dado" (sono registrado/relato) fica como evidência futura.
- Health Connect não foi consultado porque o aparelho dele é iPhone — a fonte aplicável é o HealthKit, e a ausência vale sobre a fonte consultada, declarada como tal.

## Changelog
- **v1.0 (2026-12-09):** criação da skill — uma das 10 skills pessoais do Hades aprovadas pelo Felipe pro mesmo pipeline. Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo pós-criação (Protocolo Universal) + scan SkillSpector SAFE (score 0) — completude do skill mode confirmada; ordem de força dos sinais explicitada nas Entradas. Scan SkillSpector SAFE.
- **v1.1 → TESTED (2026-12-09) — Registro de homologação:** primeiro uso real executado pelo procedimento desta skill, com desenho de teste registrado antes da conferência e QC item a item: leitura da semana real com coleta real de sinais (HealthKit consultado: 0 registros) — ausência declarada, substituto rotulado, zero energia inventada, proteção no dia de baixa. Evidência completa: `~/workspace/hades-10-skills-pessoais/testes/termometro-de-energia/REPORT.md`.
- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.
