# SKILL-HERMES-COACH-009 — Hercules: Treino Adaptativo Baseado em Evidência

- **ID:** SKILL-HERMES-COACH-009
- **Fonte:** Ordem direta do Felipe (2026-12-08): skill específica do Hercules que adapta o treino à rotina real do usuário, monta séries — e é "especialmente embasada em documentos fundamentados". Referências-âncora verificadas na web na criação (ver tabela).
- **Versão:** 1.0
- **Status:** DOCUMENTED (criada em 2026-12-08; vira TESTED só após a homologação da seção própria)

## Ideia central

Esta é a skill de **programação de treino do Hercules Hub**: ela monta e ajusta séries de exercícios a partir de duas âncoras inseparáveis — (1) a **rotina real** do usuário (o que ele de fato fez no período anterior, não o que foi planejado) e (2) **documentos fundamentados** (position stands, revisões sistemáticas e meta-análises nomeados na tabela de referências). Sem as duas âncoras, não há série: plano que ignora a aderência morre no segundo mês — esse é o diagnóstico de retenção do próprio Felipe para o Hercules — e plano sem lastro documental é bro-science com logo.

Ela é **programação, não voz**: o tom amigável do Coach (padrão ElevenLabs do produto) é camada de entrega; esta skill decide o conteúdo do treino. Anatomia e cues de execução vêm da `anatomia-funcional-exercicios` (COACH-001) e do `mapa-musculo-exercicio-objetivo` (COACH-002); o porquê fisiológico vem da `fisiologia-do-exercicio-coach` (COACH-004). Nutrição é de outra família de skills — fora do escopo aqui.

## Disciplina de fundamentação (a regra que governa todas as outras)

- **Toda prescrição carrega a fonte.** Cada parâmetro do programa (volume, frequência, intensidade, progressão, descanso, deload, seleção) aponta pra uma linha da tabela de referências. Parâmetro sem linha na tabela não entra na série.
- **Classificação Olympus por parâmetro:** **DOCUMENTED** = sustentado por position stand ou meta-análise nomeada; **HYPOTHESIS** = heurística de prática compatível com a evidência, mas sem documento que a fixe (ex.: volume "ótimo" exato por músculo, gatilhos precisos de deload, marcos MEV/MAV/MRV). HYPOTHESIS se apresenta como heurística ajustável — **nunca** como diretriz.
- **Citação errada é pior que citação vaga.** Documento cuja edição/ano não foi verificado entra pelo nome, sem ano inventado. Na dúvida entre citar errado e não citar, não cita — e o parâmetro desce pra HYPOTHESIS.
- **Diagnóstico de produto ≠ evidência científica.** A tese de retenção do Felipe (o cancelamento no 2º mês é dificuldade de seguir a rotina, não preço) é fato de produto que governa o desenho da adaptação; ela não é apresentada ao usuário como achado científico.

## Tabela de referências (verificada em 2026-12-08)

| # | Documento | Decisão que fundamenta | Força |
|---|-----------|------------------------|-------|
| R1 | **ACSM Position Stand — "Progression Models in Resistance Training for Healthy Adults"** (Medicine & Science in Sports & Exercise, 2009; DOI 10.1249/MSS.0b013e3181915670) | Frequência semanal por nível (iniciante 2–3×, intermediário 3–4×, avançado 4–5×); zonas de carga (iniciante 8–12RM; hipertrofia com ênfase em 6–12RM); ordem dos exercícios (grandes grupos antes dos pequenos, multiarticulares antes de isoladores, mais intensos antes); descanso (1–2 min hipertrofia; 3–5 min força pesada); regra de progressão (+2–10% de carga ao superar a meta por 1–2 repetições); princípio da variação/periodização | DOCUMENTED |
| R2 | **Schoenfeld, Ogborn & Krieger (2017)** — "Dose-response relationship between weekly resistance training volume and increases in muscle mass", Journal of Sports Sciences 35(11) (DOI 10.1080/02640414.2016.1210197); corroborado por Baz-Valle et al. (2022), revisão sistemática | Dose-resposta de volume: mais séries semanais por músculo → mais hipertrofia, com a faixa ~10+ séries/músculo/semana superando volumes menores; séries contam como séries duras (perto da falha). Faixa prática de trabalho ~10–20 séries/músculo/semana pra treinados; o "ótimo" individual exato permanece em aberto | DOCUMENTED (faixa) / HYPOTHESIS (ponto ótimo individual) |
| R3 | **Robinson et al. (2024)** — "Exploring the Dose-Response Relationship Between Estimated Resistance Training Proximity to Failure, Strength Gain, and Muscle Hypertrophy: A Series of Meta-Regressions", Sports Medicine (DOI 10.1007/s40279-024-02069-2); corroborado pelo ECR de Refalo et al. (PMID 38393985) | Intensidade por RIR/RPE: hipertrofia cresce ao aproximar da falha; força ganha de forma semelhante numa faixa ampla de RIR. Síntese prática: trabalho de hipertrofia majoritariamente em RIR 1–3 (1–2 RIR ≈ falha, com menos fadiga); força pesada não precisa viver na falha. Os autores declaram a relação exata incerta — a síntese é DOCUMENTED com essa ressalva | DOCUMENTED (com ressalva declarada pelos autores) |
| R4 | **Riebe et al. (2015)** — "Updating ACSM's Recommendations for Exercise Preparticipation Health Screening", Medicine & Science in Sports & Exercise 47(11) (DOI 10.1249/MSS.0000000000000664) | Lógica de triagem pré-participação: 3 fatores — nível atual de atividade, doença cardiovascular/metabólica/renal conhecida ou sinais/sintomas, e intensidade desejada. Assintomático sem doença conhecida não precisa de liberação médica pra intensidade leve-moderada; com doença conhecida ou sintomas, liberação antes de vigoroso | DOCUMENTED |
| R5 | **Schumann et al. (2022)** — "Compatibility of Concurrent Aerobic and Strength Training for Skeletal Muscle Size and Function", Sports Medicine 52(3) (DOI 10.1007/s40279-021-01587-7) | Treino concorrente: aeróbio + força **não** compromete hipertrofia nem força máxima; força explosiva pode atenuar, sobretudo na mesma sessão — separar por ≥3h quando potência importa. Funda o posicionamento do cardio na semana | DOCUMENTED |
| R6 | **Fragala et al. (2019)** — "Resistance Training for Older Adults: Position Statement from the National Strength and Conditioning Association", Journal of Strength and Conditioning Research 33(8) | População idosa: 2–3×/semana; iniciantes idosos sem diferença entre 1 série e múltiplas (começar simples); treinar até a falha **não** mostrou benefício adicional nessa população; componente de potência a 40–60% de 1RM; progressão individualizada e periodizada | DOCUMENTED |
| R7 | **ACSM — Guidelines for Exercise Testing and Prescription (GETP)** e **NSCA — Essentials of Strength Training and Conditioning** (edições correntes; citados pelo nome, sem edição fixada) | Estrutura geral de prescrição e variáveis de desenho de programa (seleção, técnica, progressão) quando os documentos específicos silenciam | DOCUMENTED (estrutura) |
| R8 | **OMS/WHO — Guidelines on Physical Activity and Sedentary Behaviour (2020)** | Piso de saúde pública que enquadra o programa: adultos — 150–300 min/semana de aeróbio moderado (ou 75–150 vigoroso) + fortalecimento muscular ≥2×/semana. O treino de força do Hercules conta pro segundo componente; o primeiro é contexto, não promessa do app | DOCUMENTED |
| R9 | Marcos de volume MEV/MAV/MRV e gatilhos finos de deload (tradição de prática, ex.: literatura aplicada de programação) | Organização prática da progressão de volume dentro do bloco e do momento de descarregar — **compatível** com R1/R2, mas nenhum position stand fixa esses números | **HYPOTHESIS** — sempre rotulado como heurística |

## Quando usar

- Montar a primeira série de um usuário do Hercules ou o bloco seguinte de quem já treina.
- Ajustar um programa em curso a uma mudança de rotina (menos dias, menos tempo, troca de equipamento, viagem).
- Revisão de período: transformar o histórico de aderência do ciclo anterior na prescrição do próximo.
- Responder "por que esse volume/essa progressão?" dentro do produto — a resposta sai da tabela de referências, não de opinião.

## Quando NÃO usar

- Sintoma ou sinal de alerta presente (ver Segurança): não é programação, é encaminhamento — esta skill para e roteia.
- Reabilitação, pós-operatório, condição clínica em tratamento: fora do escopo; profissional habilitado conduz.
- Promessa estética com prazo ("X kg em Y semanas"): a skill não emite; ela programa processo, não milagre.
- Nutrição, suplementação e hormônios: famílias próprias de skills; aqui, silêncio.

## Entradas (sem entrada completa, sem série)

1. **Objetivo** declarado (força, hipertrofia, condicionamento/saúde, retorno após pausa) — um objetivo primário por bloco.
2. **Idade de treino** (nunca treinou / <6 meses / 6–24 meses / >2 anos consistentes) — define o degrau de R1.
3. **A rotina real — a restrição que manda:** dias disponíveis por semana, minutos reais por sessão, local e equipamento disponível, e — decisivamente — o **histórico de aderência do período anterior** (sessões feitas × planejadas, onde quebrou, por quê, quando declarado).
4. **Limitações:** lesões, dores recorrentes, movimentos que provocam dor, condições conhecidas (alimenta a triagem de Segurança).
5. **Preferências declaradas** (exercícios que odeia/adora, cardio sim/não) — preferência molda seleção dentro do padrão de movimento; não molda volume nem intensidade.

## Método

### 1. Ler o período anterior antes de escrever o próximo (regra de leitura)
Nenhuma série nova nasce do plano anterior — nasce do **executado**. Antes de programar: sessões realizadas × planejadas, exercícios trocados ou pulados, RPE/RIR registrados vs. prescritos, dores relatadas. O que o usuário fez é o dado; o que foi planejado é só a hipótese que o dado julga.

### 2. Adaptação à rotina (o diferencial Hercules)
- **Aderência alta (≥85% das sessões, RIR dentro do prescrito):** progressão normal do bloco (Método 3).
- **Sessões perdidas / aderência 50–85%:** o próximo bloco **regride um degrau** — reduz volume por músculo em ~20–30% (heurística de desenho, HYPOTHESIS) ou consolida o split em menos dias — **nunca pune**: nada de "compensar" a semana perdida dobrando carga. A mensagem do Coach enquadra como ajuste de rota, não falha do usuário.
- **Aderência <50% ou rotina encolheu:** reconstruir a partir da nova realidade (menos dias → full body; menos tempo → formatos de densidade: pares antagonistas, rest-pause só onde R3 permite, cortes de isoladores antes de cortes de compostos). Se a causa declarada é "treino longo demais", o tempo vira restrição rígida do desenho, não sugestão.
- **Versão "semana ruim" permanente:** todo bloco sai com a sua versão mínima viável — 1–2 sessões curtas, só compostos principais, volume ~40% do planejado, RIR 3–4 — pra semana de caos não virar semana zero. Semana mínima conta como aderência preservada, não como quebra.
- **Progressão conservadora por desenho:** a progressão padrão é a menor que R1 sustenta (ver Método 3). O objetivo do bloco é o usuário **continuar** no mês 3, não espremer o mês 1.

### 3. Construção da série
1. **Split pelos dias reais:** 2 dias → full body A/B (R1: iniciante 2–3×); 3 dias → full body ou upper/lower+full body; 4 dias → upper/lower ×2 (R1: intermediário 3–4×); 5+ → só com idade de treino e aderência que sustentem (R1: avançado 4–5×). Cada músculo-alvo treinado preferencialmente ≥2×/semana quando o volume sobe, distribuindo as séries do bloco (síntese prática de R1+R2).
2. **Volume por músculo dentro dos marcos documentados:** partir do piso responsivo e progredir dentro da faixa de R2 (~10–20 séries duras/músculo/semana pra treinados; iniciantes começam abaixo dela — 1 série por exercício já produz adaptação em iniciantes e idosos, R1/R6 — e sobem por tolerância e aderência, não por calendário). Marcos MEV/MAV/MRV podem organizar a progressão interna, rotulados HYPOTHESIS (R9).
3. **Seleção por padrão de movimento:** empurrar, puxar, agachar/dominante de joelho, hinge/dominante de quadril, carregar, core — cobertos conforme o split; exercício específico sai do padrão + equipamento + preferências, com anatomia e cues da COACH-001/002. Ordem dentro da sessão: R1 (grandes grupos e multiarticulares primeiro, mais intensos antes).
4. **Intensidade por RPE/RIR:** hipertrofia — séries de trabalho majoritariamente RIR 1–3; força — faixas de carga de R1 (ênfase 1–6RM pros avançados, com RIR mais folgado permitido por R3); iniciantes e idosos longe da falha por padrão (R6 explicita o não-benefício da falha em idosos). RPE registrado pelo usuário é o termômetro de ajuste da sessão seguinte.
5. **Descanso entre séries:** R1 — 1–2 min (hipertrofia), 3–5 min (força pesada); em formatos de densidade por restrição de tempo, o encurtamento é declarado como troca consciente (densidade × carga), não escondido.
6. **Progressão:** padrão = **progressão dupla** ancorada em R1 (completou o topo da faixa de repetições com 1–2 reps de folga em todas as séries → sobe 2–10% e volta ao piso da faixa); usuários avançados e exercícios-base podem usar progressão por % de 1RM/RM estimado dentro do desenho periodizado de R1. Uma variável progride por vez (carga OU volume OU densidade).
7. **Cardio posicionado:** conforme R5 — não compete com hipertrofia/força máxima; se potência/explosão é objetivo, separar do treino de força por ≥3h ou em dias distintos; o piso aeróbio de saúde é o de R8, apresentado como contexto.
8. **Deload:** gatilhos = queda de performance em 2 sessões seguidas no mesmo exercício-base, dor articular persistente que não é sinal de alerta, ou colapso de aderência com fadiga declarada. Semana de deload = volume −40–50% mantendo alguma intensidade (heurística, HYPOTHESIS — R9; o princípio de variação é R1). Deload também é **agendável** ao fim de blocos de 6–10 semanas em usuários avançados.
9. **Tabela de substituições por exercício:** cada exercício da série sai com 1–2 substitutos do mesmo padrão de movimento — por equipamento (sem barra → halteres/máquina/elástico), por dor (troca que reduz a demanda no tecido queixado, com regressão de carga), por preferência. Substituição mantém padrão, faixa de reps e RIR-alvo; anatomia conferida na COACH-001/002.

### 4. Segurança (antes de qualquer série, e durante)
- **Triagem pré-participação (R4):** aplicar os 3 fatores — atividade atual, doença cardiovascular/metabólica/renal conhecida ou sinais/sintomas, intensidade pretendida. Doença conhecida ou sintoma → liberação médica antes de intensidade vigorosa; assintomático sem doença → progressão gradual a partir de leve-moderado, sem barreira artificial. Questionário tipo PAR-Q+ pode apoiar a coleta (citado pelo nome; a lógica decisória é a de R4).
- **Sinais de alerta = parar e encaminhar, nunca programar por cima:** dor/pressão no peito, falta de ar desproporcional ao esforço, tontura ou síncope, palpitações, dor articular aguda que altera o movimento, sintomas neurológicos. Nesses casos esta skill **interrompe a programação** e roteia pelo protocolo de segurança da `fisiologia-do-exercicio-coach` (COACH-004) — sem explicação fisiológica improvisada pro sintoma.
- **Dor que não é alerta:** dor articular recorrente que muda a execução → substituição da tabela (Método 3.9) + regressão de carga; persistindo por 2 semanas, recomendação explícita de avaliação profissional.
- **Populações especiais:** idosos → parâmetros de R6 (começar simples, sem falha, potência incluída); retorno de pausa longa → tratar como degrau abaixo da idade de treino declarada na primeira quinzena (heurística de desenho sobre R1).

## Saídas (formato Hercules Hub)

1. **A série:** sessões da semana com, por exercício — nome, séries × faixa de repetições, RIR/RPE-alvo, descanso, substitutos. Nos termos do produto: sessão → exercícios → séries.
2. **Nota de adaptação:** o que mudou em relação ao período anterior e **por quê**, amarrado ao dado de aderência ("fez 5 de 12 sessões; o bloco cai de 4 pra 3 dias e o volume de pernas de 16 pra 12 séries — a restrição era tempo às quintas, não esforço").
3. **Nota de evidência:** quais linhas da tabela de referências sustentam as decisões deste bloco (ex.: "volume e progressão: R2+R1; RIR: R3; cardio aos sábados: R5") e quais parâmetros são HYPOTHESIS declarados.
4. **Versão semana ruim** do bloco (Método 2).

## Regras

- **Nenhum parâmetro órfão:** volume, intensidade, progressão ou deload sem linha na tabela de referências não entra na série — nem "porque funciona", nem "porque todo mundo faz".
- **A rotina manda no split; a evidência manda nos parâmetros.** Disponibilidade decide quantos dias e quanto tempo; documento decide o que acontece dentro deles.
- **Nunca punir aderência baixa com mais treino.** A resposta a sessão perdida é redesenho, não cobrança — no programa e no texto que o usuário lê.
- **Uma progressão por vez** e progressão mínima eficaz: quem progride devagar e continua vence quem progride rápido e cancela (diagnóstico de produto do Felipe, aplicado como regra de desenho).
- **Registrar o executado é parte do programa.** Série sem canal de registro (feito × planejado, RIR, dor) está incompleta — é esse registro que alimenta a próxima adaptação.
- Esta skill não substitui profissional de educação física ou médico; em usuário com condição clínica, ela programa **dentro** das restrições liberadas, nunca as define.

## Limites honestos

- A evidência de volume é de **grupo**, com variabilidade individual grande: a faixa de R2 é ponto de partida que o registro do próprio usuário corrige — "volume ótimo individual" não existe em documento, e a skill não finge que existe.
- Deload fino e marcos MEV/MAV/MRV são prática fundamentada, não diretriz (R9, HYPOTHESIS). Quem vender esses números como ciência quebra a disciplina desta skill.
- Robinson et al. (R3) declaram a relação RIR × resultado **incerta** nos detalhes; a síntese RIR 1–3 é a leitura prática corrente, revisável se a literatura andar.
- Adaptação à rotina é desenho de produto apoiado no diagnóstico de retenção do Felipe — plausível e coerente com a literatura de aderência, mas **não** é uma prescrição clínica validada; a homologação abaixo é o que pode promovê-la de desenho a capacidade testada.

## Critérios de homologação (→ TESTED)

- Montar **um bloco adaptativo real** (usuário real do Hercules ou perfil full-fidelity rotulado como tal) **com dados de aderência de um período anterior**, mostrando: a leitura do executado, as decisões de adaptação tomadas (e as recusadas), a série completa no formato de saída e as notas de adaptação e de evidência.
- QC: todo parâmetro da série rastreável a uma linha da tabela de referências ou rotulado HYPOTHESIS; versão semana ruim presente; triagem de segurança aplicada e registrada.
- Arquivo do bloco + QC salvos como evidência nesta seção, com data.

## Evidências

- 2026-12-08 — Criação: referências R1–R6 verificadas na web na data da criação (position stands ACSM 2009 e NSCA/Fragala 2019; atualização de triagem ACSM/Riebe 2015; meta-análises Schoenfeld 2017, Schumann 2022 e Robinson 2024 — títulos, periódicos e DOIs conferidos nas fontes). Nenhum bloco real montado ainda — homologação pendente.
