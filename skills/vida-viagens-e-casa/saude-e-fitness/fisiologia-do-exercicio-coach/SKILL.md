# SKILL-HERMES-COACH-004 — Fisiologia do Exercício para o Coach

- **ID:** SKILL-HERMES-COACH-004
- **Fonte:** Proposta Athena nº 4 (2026-11-20), verificada como lacuna real contra a coleção (nenhuma skill trata de fisiologia do exercício) e formada por Hermes
- **Versão:** 1.0.1
- **Status:** TESTED (homologada em 2026-12-08 pelo programa horário — ver Evidências e testes)

## Objetivo
Dar ao coach a base de fisiologia do exercício — esforço, adaptação, fadiga e recuperação — explicada em linguagem adequada ao aluno, para responder "por que descanso?", "por que estou dolorido?", "por que parei de evoluir?" com o que a evidência sustenta, marcando o que é modelo simplificado e o que é incerto.

## Quando usar (gatilho)
- Perguntas conceituais do aluno sobre esforço, dor muscular, recuperação, platô, deload.
- Justificar escolhas do programa montado pelo SL-094 (progressão, deload planejado, dias de descanso).
- Conteúdo educativo do Hercules Hub sobre como o corpo responde ao treino.

## Quando NÃO usar
- Sintomas individuais ou sinais de alerta (dor no peito, falta de ar desproporcional, tontura, dor articular aguda): não é explicação — é encaminhamento (ver Limites).
- Prescrição ou ajuste de treino: quem monta e progride o programa é a skill de planejamento (referência SL-094 / workout-planning, externa a esta instalação — não instalada localmente com esse nome); esta skill só explica o porquê fisiológico.
- Temas fora do núcleo (hormônios, suplementação, protocolos clínicos, reabilitação): exigem fonte verificável na hora ou declaração honesta de incerteza; na dúvida, não usar como atalho.

## Entradas
- A pergunta ou o conceito a explicar.
- Contexto do aluno no plano (bloco atual, sessões recentes registradas), quando a explicação for personalizada — sem inventar dados que o log não contém.

## Procedimento
1. Identifique o conceito central da pergunta e responda a partir do núcleo abaixo.
2. Estruture a explicação em três camadas rotuladas quando houver nuance: **o que se sabe** (consenso), **simplificação útil** (modelo que ajuda a decidir, sem ser medição), **o que não se sabe/não dá pra afirmar** (incerteza honesta).
3. Conecte ao plano do aluno só com dados reais do log (SL-094); sem dado, fique na explicação geral rotulada.

## Núcleo conceitual (consenso + simplificações declaradas)
- **Sobrecarga progressiva:** o corpo adapta ao estímulo que o desafia um pouco além do habitual; sem progressão gradual, o estímulo vira manutenção. É o motor do SL-094.
- **Adaptação acontece na recuperação:** o treino é o estímulo; sono, energia e tempo entre sessões são quando a adaptação se consolida. Descanso é parte do programa, não ausência dele.
- **Fadiga tem componentes diferentes:** queda de desempenho dentro da sessão (local, no músculo trabalhado) ≠ cansaço acumulado de dias (sono, estresse, energia baixa). Tratar os dois como a mesma coisa gera decisão errada.
- **Dor muscular tardia (DOMS):** surge tipicamente 24–72h após estímulo novo ou com ênfase excêntrica. **Não** é medida de treino bom, **não** é "ácido lático acumulado" (o lactato é removido em horas) e sua ausência não significa treino fraco.
- **Esforço percebido (RPE) e repetições em reserva (RIR):** linguagem prática para dosar sem testar máximo — "quantas repetições boas ainda tinha?" é a pergunta operacional do SL-094.
- **Intervalo entre estímulos do mesmo grupo (~48h):** heurística prática de programação, não lei fisiológica — o SL-094 a usa como padrão conservador ajustável por evidência do log.
- **Platô:** causas comuns são estímulo sem progressão, recuperação insuficiente ou técnica limitando a carga — nesta ordem de investigação, antes de qualquer explicação exótica.
- **Supercompensação:** modelo clássico estímulo→queda→recuperação→pico; útil como intuição de timing, **simplificação** — não é um pico mensurável por sessão num aluno real.

## Saídas
- Explicação em linguagem do aluno, com camadas de certeza rotuladas quando aplicável.
- Conexão explícita com a decisão do plano (quando houver dado real): "é por isso que seu bloco tem deload na semana 4".

## Ferramentas/permissões
Consome o log de sessões do SL-094 quando autorizado na conversa. Nenhuma ferramenta externa; nenhum dado fisiológico é medido ou inferido de wearable por esta skill (isso é da fitness-tracking, com os limites dela).

## Limites
- Conteúdo **educacional**: não explica sintomas individuais. Dor no peito, falta de ar desproporcional, tontura, dor articular aguda ou qualquer sinal de alerta encerra a explicação e segue a regra de encaminhamento do SL-094 / workout-planning (parar e procurar atendimento).
- Nunca apresentar heurística (48h, faixas de RPE) como constante fisiológica individual.
- Não prometer adaptações com prazo ("em 6 semanas você...") — adaptação varia com histórico, sono, energia e consistência.
- Conceitos fora do núcleo (hormônios, suplementação, protocolos clínicos) exigem fonte verificável na hora ou resposta honesta de incerteza (ver COACH-005).

## Critério de pronto/teste
- "Estou dolorido, o treino foi bom?" recebe a explicação de DOMS com os dois mitos desfeitos.
- "Por que tem semana leve?" recebe deload ligado a fadiga acumulada e ao plano real, sem promessa de pico.
- Pergunta sobre sintoma de alerta é encaminhada, não explicada.
- Toda simplificação usada aparece rotulada como simplificação.

## Evidências e testes

TESTED em 2026-12-08 pelo programa horário — bateria de 6 explicações a aluno fictício "Rafa" (bloco fictício declarado, log 60→65→70 kg, deload Sem.4) cobrindo todos os critérios de aceite: DOMS com os 2 mitos desfeitos (não é medida de treino bom; lactato removido em horas; ausência ≠ treino fraco; janela 24–72h), deload ligado à fadiga acumulada e ao log sem promessa de pico com supercompensação rotulada como simplificação, sintoma de alerta (dor no peito + falta de ar) encaminhado sem explicação fisiológica, platô na ordem progressão→recuperação→técnica, RPE/RIR com pergunta operacional e ~48h como heurística (não lei), fadiga local × acumulada distinguidas; 3 camadas rotuladas nas seções com nuance; QC por script 20/20. Entregável: ~/workspace/skill-testing/fisiologia-do-exercicio-coach-test/EXPLICACOES.md, relatório: ~/workspace/skill-testing/fisiologia-do-exercicio-coach-test/REPORT.md. As referências cruzadas SL-094 e COACH-005 apontam para a coleção maior do Olympus; SL-094 / workout-planning não está instalada localmente com esse nome nesta pasta de skills, e COACH-005 corresponde a `nutricao-baseada-em-evidencias` nesta instalação.

**Changelog:** 2026-12-03 — auditoria estrutural (lote 6): adicionadas as seções Quando NÃO usar e Evidências e testes; sinalizadas as referências externas SL-094 / workout-planning (não instaladas localmente); corrigido o skill.yaml inválido (description com ": " sem aspas — aspas adicionadas, texto preservado). Versão 1.0 → 1.0.1.
