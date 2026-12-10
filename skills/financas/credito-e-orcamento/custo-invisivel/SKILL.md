# SKILL-HERMES-FIN-002 — Custo Invisível

- **ID:** SKILL-HERMES-FIN-002
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (2026-12-09 — pipeline completo ordenado pelo Felipe: criar → melhorar → catalogar → testar; teste real executado com QC contra os critérios desta skill: pré-estimativa da Fase 4 registrada ANTES da execução (20:43 EST) e pós-confronto estimado × real ao fim da fase, no REPORT do teste; entregável e QC em ~/workspace/hades-10-skills/testes/custo-invisivel/REPORT.md)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "mostra o preço real da decisão, não só o preço da chamada" — somada à regra anti-swarm do Felipe (2026-12-03: nenhum processo multi-agente sem teto de custo pré-calculado).

## Propósito
Antes de executar trabalho não trivial, estimar o **custo total real** — tokens, chamadas de API e gerações pagas, tempo de agente, tempo do Felipe, e custo provável de retrabalho — e confrontar a estimativa com o teto aprovado. Depois da execução, confrontar estimado × real e registrar o desvio: é esse confronto repetido que calibra as próximas estimativas. A skill impede o agente de ser caro sem perceber — inclusive em dinheiro que não aparece em nenhuma fatura de API (tempo, gerações refeitas, contexto gigante).

## Quando usar (gatilho)
- Antes de qualquer processo multi-agente, lote de gerações (vídeo/imagem), varredura grande ou migração — sempre com teto pré-calculado (regra anti-swarm).
- Antes de tarefa cuja execução pode passar de ~30 min de agente ou envolver serviço pago.
- Quando o Felipe pergunta "quanto custa fazer X?" — a resposta sai desta skill, não de chute.
- No fechamento de missões grandes: estimado × real registrado no CONTINUAR.md da missão.

## Quando NÃO usar
- Tarefa trivial de uma ou duas chamadas: estimar custaria mais que executar.
- Custo já fixado por contrato/assinatura sem variação por uso (aí o custo invisível é só tempo — registrar em uma linha, sem ritual).
- Pra vetar trabalho barato e urgente: a skill **informa** o custo; quem decide gastar é o Felipe ou a frente autorizada.

## Relação com as primas (sem duplicar)
- **Regra anti-swarm / VIGIA (2026-12-03):** a regra **exige** teto pré-calculado pra processo multi-agente; esta skill é o **método** de calcular esse teto (e o de qualquer outra tarefa cara). Sem ela, o teto da regra era um número solto.
- **dossie-de-decisao (DEC-001):** o dossiê precifica **decisões do Felipe** (opções e custo de não decidir). Esta skill precifica **execuções do agente** (o trabalho em si). Quando uma execução nasce de uma decisão, o dossiê cita o custo da opção; esta skill detalha o custo de executá-la.
- **zeus-proxy-telemetria-de-provedores-e-custos:** telemetria real de uso dentro do produto Zeus. Esta skill é estimativa prévia e confronto pós-execução, em qualquer frente — a telemetria do Zeus, quando existe, é uma das fontes do "real".

- **precificador-vivo:** Use custo-invisivel quando quer o custo escondido de uma decisão ou execução do agente (antes de executar, com teto); use precificador-vivo quando está precificando um serviço próprio para vender.

## Ferramentas e permissões
- **Ferramentas:** histórico de custos observados (relatórios de missões anteriores, CONTINUAR.md), tabelas de preço dos serviços quando públicas, contagem de chamadas/gerações planejadas, relógio da execução.
- **Permissões:** estimar, registrar e reportar. Nenhuma permissão de gastar: a estimativa não autoriza a despesa; teto aprovado é o limite, e estourar teto exige parar e reportar (VIGIA).

## Entradas
- **O plano de execução:** etapas, chamadas/gerações previstas, agentes envolvidos, serviços pagos no caminho.
- **O teto aprovado** (quando houver): valor em dinheiro, tempo ou chamadas — e quem aprovou.
- **Histórico comparável:** custo real de missões parecidas já executadas.

## Saídas
- **Pré-estimativa:** faixa (otimista / provável / pessimista) por componente — tokens, API/gerações, tempo de agente, tempo do Felipe, retrabalho provável — e o total provável comparado ao teto.
- **Pós-confronto:** estimado × real por componente, desvio % e a causa do desvio, registrado no CONTINUAR.md da missão.
- **Alerta de teto:** quando o provável pessimista passa do teto, a execução nem começa sem decisão do Felipe.

## Procedimento
### Etapa 1 — Decompor o plano
1. Listar as etapas da execução com as chamadas de cada uma: gerações de mídia (unidades), chamadas de API/CLI, sub-agentes, varreduras.
2. Marcar o que é pago por uso, o que é assinatura (custo marginal zero) e o que é tempo puro.

### Etapa 2 — Estimar por componente
1. Tokens/contexto: estimar pela duração e pelo tamanho de contexto da missão; na dúvida, usar o comparável mais recente.
2. Dinheiro: unidades previstas × preço unitário conhecido; preço desconhecido entra como `a verificar`, nunca como zero.
3. Retrabalho: aplicar a taxa observada em missões parecidas (ex.: gerações de vídeo rejeitadas em QC) como % explícita.
4. Montar a faixa tripla e o total provável.

### Etapa 3 — Confrontar com o teto e executar
1. Provável ≤ teto → executar, registrando a estimativa antes de começar.
2. Pessimista > teto ou sem teto definido pra trabalho caro → parar e levar ao Felipe com a faixa e a recomendação.
3. Durante a execução, se o consumo real apontar estouro do teto, parar no ponto seguro e reportar (não "terminar pra ver").

### Etapa 4 — Pós-confronto e calibração
1. Ao fim, registrar estimado × real por componente no CONTINUAR.md da missão, com a causa de cada desvio relevante.
2. Desvio sistemático (mesma causa 2+ vezes) vira ajuste permanente do método de estimativa, anotado no changelog desta skill.

## Travas (invioláveis)
- **Estimativa antes, nunca depois:** estimativa escrita após a execução não é estimativa — é racionalização, e não conta.
- **Preço desconhecido não é zero:** entra como `a verificar` e pesa na faixa pessimista.
- **Teto é teto:** apontando estouro, para e reporta; não pede perdão com o gasto já feito.
- **Retrabalho entra na conta:** plano que ignora a taxa histórica de rejeição/retrabalho está mentindo o custo.

## Checklist do custo
- [ ] Plano decomposto em etapas e chamadas
- [ ] Componentes estimados (tokens, dinheiro, tempo, retrabalho) com fonte ou comparável
- [ ] Faixa tripla e total provável calculados
- [ ] Confronto com o teto registrado antes de executar
- [ ] Pós-confronto estimado × real registrado com causas de desvio

## Critérios de aceite
- Toda missão acima do gatilho tem pré-estimativa registrada antes da execução e pós-confronto ao fim.
- Nenhum estouro de teto descoberto só no relatório final: o alerta acontece durante, no ponto seguro.
- Desvios têm causa nomeada; causa repetida vira ajuste do método.

## Limites
- **Estimativa é faixa, não profecia:** modelo de geração e comportamento de API mudam; a calibração vem do pós-confronto, não da precisão inicial.
- **Tempo do Felipe é o componente mais incerto:** aprovações e vereditos dependem da agenda dele; a faixa declara essa premissa em vez de escondê-la.
- **Nem tudo que custa aparece:** desgaste de contexto e atenção têm custo real sem número confiável — a skill os nomeia qualitativamente quando forem o componente dominante.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** uma missão real não trivial rodar com pré-estimativa registrada antes e pós-confronto ao fim — estimado × real por componente, com desvios explicados — e o Felipe der o veredito sobre a utilidade da estimativa.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Proposta do Hades (2026-12-09):** texto da skill nº 3 da lista das 10.
2. **Regra anti-swarm do Felipe (2026-12-03, INEMA):** nenhum processo multi-agente sem teto de custo pré-calculado; swarm custa ≈15× um chat único (Anthropic, jun/2025); bater o teto = parar e reportar.
3. **VIGIA (2026-12-03):** jobs longos com CONTINUAR.md, portão humano antes de gastar/publicar e retomada do estado — o pós-confronto mora no CONTINUAR.md da missão.

## Changelog
- **v1.0 (2026-12-09):** criação da skill por ordem do Felipe ("Cria as 10"). Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo da Fase 2 do pipeline (Protocolo Universal — skill mode completo conferido item a item: ID/versão, entradas, saídas, ferramentas, permissões, limites, critérios, testes, relação com as primas — tudo presente) + SkillSpector SAFE (score 0, 0 issues; relatório em ~/workspace/tools/skillspector-reports/hades-10/custo-invisivel.json). Correção aplicada: adicionada a seção "Evidências de homologação" (padrão das skills de referência HOM-001/DEC-001), que faltava na v1.0.

- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.

## Evidências de homologação
- 2026-12-09: TESTED — pré-estimativa da Fase 4 registrada ANTES da execução (20:43 EST) e pós-confronto estimado × real ao fim da fase, no REPORT do teste. Entregável e QC: ~/workspace/hades-10-skills/testes/custo-invisivel/REPORT.md. Scan SkillSpector SAFE (score 0) arquivado em ~/workspace/skill-intake/vereditos.json.

### Lições do teste real (v1.2, 2026-12-10)
- Teste real (entregáveis: `PRE-ESTIMATIVA.md` + `~/workspace/hades-10-skills/testes/custo-invisivel/REPORT.md`): ciclo completo sobre a Fase 4 — pré-estimativa registrada antes da execução (2026-12-09 20:43 EST), confronto estimado × real ao fim; teto não estourado em nenhum componente, dinheiro US$ 0.
- Ajuste descoberto: tempo real ≈6 min contra 55 min prováveis (−89%) — a faixa ancorada em missões com mídia superestima fase só de texto/CLI; fases sem geração de mídia nem varredura grande ancoram no comparável "só texto/CLI" (≈10 min).
- O que segurou: chamadas −20% (dentro da faixa) porque as fontes estavam nos caminhos previstos; o único retrabalho (correção cosmética, ≈8% das chamadas) ficou dentro dos 15% previstos.
