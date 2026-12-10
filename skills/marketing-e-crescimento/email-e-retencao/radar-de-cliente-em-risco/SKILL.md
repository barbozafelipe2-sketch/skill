# SKILL-HERMES-BIZ-007 — Radar de Cliente em Risco

- **ID:** SKILL-HERMES-BIZ-007
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (criada por ordem do Felipe em 2026-12-09, a partir da proposta nº 7 do lote business tool do Hades; nasce documentada — vira TESTED após a primeira tabela de sinais real aplicada a uma frente, com QC aprovado, conforme homologacao-real)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "detecta cliente que vai embora antes dele ir: queda de uso, silêncio, reclamação não resolvida; reter é mais barato que conquistar de novo".

## Propósito
Cliente raramente cancela do nada: ele esfria antes — usa menos, some, reclama e não é resolvido. Esta skill define e opera o **radar de risco de saída** das frentes do Felipe (assinaturas, clientes recorrentes, alunos): uma tabela de **sinais observáveis** (uso, silêncio, reclamação, pagamento), cada sinal com **limiar**, **janela** e o **gesto de retenção** correspondente — pra agir enquanto ainda é conversa, não depois que virou cancelamento. Sem dado real de cliente, a skill entrega a **especificação operacional** (sinais, limiares e gestos prontos pra instrumentar), rotulada como especificação — nunca uma lista fabricada de "clientes em risco".

## Quando usar (gatilho)
- Ao desenhar ou revisar a retenção de uma frente com clientes recorrentes/assinantes.
- Quando houver base de clientes com sinais coletáveis (uso, contato, cobrança) e a frente quiser a varredura do ciclo.
- Quando um cancelamento acontece: o pós-morte alimenta o radar (que sinal existia e foi ignorado?).
- Quando o diagnóstico da frente aponta uma causa de saída (ex.: dificuldade de seguir a rotina no Hub) — o radar transforma a causa em sinais vigiáveis.

## Quando NÃO usar
- Pra contatar o cliente: o gesto de retenção é executado por `atendimento-ao-cliente` dentro da política aprovada; o radar detecta e prescreve o gesto, não o envia.
- Pra prometer retenção: sinal é probabilidade, não certeza — o radar prioriza conversa, não garante salvamento.
- Com base inexistente ou sem instrumentação: a entrega é a especificação (sinais + como coletar), declarada como tal.

## Relação com as primas (sem duplicar)
- **motor-de-reputacao (NEG-006):** cuida da reputação pública (avaliações, respostas, presença). O radar é **privado e preventivo**: comportamento do cliente antes da saída, não a imagem pública depois dela. Reclamação pública pode ser um sinal que alimenta o radar; responder a ela é do motor.
- **atendimento-ao-cliente (NEG-001):** executa o contato (inclusive o gesto de retenção) nos canais e na política aprovada. O radar decide **quem** precisa do gesto e **qual** gesto cabe ao sinal; não escreve nem envia a conversa.
- **automacao-de-follow-up (AUTO-003):** cadência automática de contato comercial. Gesto de retenção sensível (cliente esfriando) não é cadência automática: o radar pode apontar o cliente, mas a abordagem de retenção segue o NEG-001 com aprovação quando a política exigir.
- **guardiao-de-pipeline (BIZ-002):** vigia quem ainda **não** comprou (funil). O radar vigia quem **já** comprou e pode sair — o funil termina onde o radar começa.
- **build-kpi-dashboard:** pode exibir os agregados do radar (quantos em risco por sinal); o radar é a definição dos sinais e a fila de ação, não o painel.
- **Delimitação explícita:** Use o radar quando o objeto é o risco de perda de um **cliente específico** (sinal, gesto, fila); use guardiao-de-pipeline quando o objeto é a **saúde do funil inteiro** de quem ainda não comprou.

## Ferramentas e permissões
- **Ferramentas:** dados de uso/cobrança/contato da frente quando existirem (sistema da frente, planilhas, relatórios), diagnósticos documentados da frente (ex.: diagnóstico de retenção do Hercules Hub).
- **Permissões:** leitura dos dados da frente e escrita da tabela/fila do radar. Nenhuma permissão de contato, desconto ou concessão — gesto que custa dinheiro ou muda termo é decisão do Felipe executada pelo NEG-001.

## Entradas
- **A frente e seu ciclo:** o que é "cliente ativo", qual o ciclo natural (semana/mês), quando a saída costuma acontecer (ex.: 2º mês no Hub).
- **O diagnóstico de saída conhecido:** causas documentadas de cancelamento da frente — a fonte dos sinais; sem diagnóstico, os sinais nascem genéricos e rotulados como tal.
- **Os dados coletáveis hoje:** quais sinais a frente já mede (uso, login, pagamento, contato) e quais exigem instrumentação.

## Saídas
- **Tabela de sinais:** sinal × definição observável × limiar × janela × gesto de retenção × canal do gesto.
- **Fila de risco do ciclo** (quando há dados): clientes/sinais ativos, ordenados por força do sinal × valor do cliente, cada um com o gesto prescrito.
- **Mapa de instrumentação:** sinais que a frente ainda não coleta e o que falta pra coletar — a fronteira honesta entre radar real e especificação.
- **Pós-morte de cancelamento** (quando houver): o sinal que existia, quando apareceu e o gesto que cabia — insumo pra recalibrar limiares.

## Procedimento
### Etapa 1 — Ancorar no diagnóstico real da frente
1. Levantar as causas documentadas de saída da frente (diagnóstico, pós-mortes, suporte). Sinal sem causa documentada entra como genérico rotulado.
2. Definir o momento de risco do ciclo (quando a saída se concentra) — é nele que os limiares apertam.

### Etapa 2 — Definir os sinais
1. Pra cada causa, derivar sinais observáveis em 4 famílias: **uso** (queda de frequência/intensidade), **silêncio** (tempo sem contato/retorno), **reclamação** (aberta, repetida ou resolvida sem confirmação), **pagamento** (falha, atraso, downgrade).
2. Cada sinal ganha limiar numérico e janela ("uso cai ≥50% vs. média das 4 semanas anteriores", "reclamação aberta há >72h") — sinal sem limiar não entra na tabela.

### Etapa 3 — Amarrar o gesto
1. Pra cada sinal, o gesto de retenção proporcional: do toque leve (mensagem de ajuda) à intervenção (ajuste de plano/rotina, conversa humana) — com o canal e o dono do gesto.
2. Gesto que custa (desconto, cortesia, mudança de termo) entra marcado "exige decisão do Felipe" — o radar prescreve, não concede.

### Etapa 4 — Rodar ou especificar
1. Com dados: gerar a fila do ciclo (sinais ativos por cliente), ordenada e com gestos.
2. Sem dados: entregar tabela + mapa de instrumentação como ESPECIFICAÇÃO, com o rótulo explícito de que nenhum cliente foi avaliado.

## Travas (invioláveis)
- **Nenhum cliente inventado:** fila de risco só com dados reais da frente; sem dados, o entregável é a especificação rotulada.
- **Sinal sem limiar não é sinal:** impressão ("parece desanimado") não entra — só comportamento observável com número e janela.
- **O radar não concede:** desconto, cortesia ou mudança de termo prescritos são propostas; a concessão é decisão do Felipe via NEG-001.
- **Dado de cliente é mínimo e interno:** a fila usa o necessário pra agir; nada de expor dado de cliente fora da frente.

## Checklist do radar
- [ ] Causas de saída documentadas da frente levantadas (ou ausência declarada)
- [ ] Momento de risco do ciclo definido
- [ ] Sinais nas 4 famílias (uso, silêncio, reclamação, pagamento) — ou família ausente justificada
- [ ] Cada sinal com limiar numérico e janela
- [ ] Cada sinal com gesto proporcional, canal e dono
- [ ] Gestos que custam marcados "exige decisão do Felipe"
- [ ] Fila real (com dados) OU especificação rotulada (sem dados) — nunca mistura
- [ ] Mapa de instrumentação com o que falta coletar

## Critérios de aceite
- A tabela permitiria a um operador novo identificar um cliente em risco sem perguntar a ninguém.
- Cada gesto é proporcional ao sinal e executável pelo canal nomeado.
- O entregável não afirma sobre clientes reais nada que os dados não sustentem.

## Limites
- **Radar não lê mente:** sinal forte com cliente feliz e sinal fraco com cancelamento súbito vão acontecer; o pós-morte recalibra, não elimina o erro.
- **Frente pré-lançamento não tem churn:** o radar nasce como especificação e só vira operação com base real e instrumentação — prometer detecção sem dado é a falha que esta skill existe pra evitar.
- **Retenção tem teto ético e econômico:** insistir além do gesto proporcional vira assédio e queima reputação; a tabela define o gesto máximo por sinal.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** uma frente real do Felipe tiver a tabela de sinais construída do diagnóstico real dela, com limiares, gestos e mapa de instrumentação (ou fila real, se houver dados) — com o relatório de QC registrado.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Diagnóstico de retenção do Hercules Hub (2026-11-29)** — cancelamento no 2º mês por dificuldade de seguir a rotina, não por preço; caso de referência e do primeiro teste.
2. **Dados de cada frente, quando existirem** — citados por sinal; nenhum sinal usa dado sem fonte nomeada.

## Changelog
- **v1.0 (2026-12-09):** criação da skill — lote business tool das propostas do Hades, ordem do Felipe ("mesmo pipeline"). Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo contra o Protocolo Universal (skill mode completo: ID/versão, entradas, saídas, ferramentas, permissões, limites, critérios, testes, evidências — todos presentes) e contra as fronteiras com as primas declaradas; SkillSpector estático (--no-llm): **SAFE, score 0, 0 issues** (relatório em ~/workspace/tools/skillspector-reports/hades-10-business/radar-de-cliente-em-risco.json). Nenhuma correção estrutural necessária; versão promovida pelo ciclo de auditoria.
- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.

## Evidências de homologação
- **TESTED em 2026-12-09** (teste real do pipeline do lote business): especificação de sinais do Hercules Hub a partir do diagnóstico real de retenção (RADAR-HUB.md) — 8 sinais em 4 famílias com limiar/janela/gesto, rotulada especificação, mapa de instrumentação com a pré-condição do login. Relatório: ~/workspace/hades-10-skills-business/testes/radar-de-cliente-em-risco/REPORT.md.

### Lições do teste real (v1.2, 2026-12-10)
- Entregável do teste: RADAR-HUB.md — especificação operacional rotulada do Hercules Hub (nenhum cliente avaliado, declarado na abertura), construída do diagnóstico real de retenção de 2026-11-29.
- Ajuste de desenho descoberto: como a causa documentada de cancelamento no 2º mês é a dificuldade de seguir a rotina — não o preço — os sinais de aderência pesam mais que os de preço; momento de risco definido nas semanas 5–8, com aperto de limiares.
- A tabela fechou com 8 sinais nas 4 famílias (uso S1–S2, silêncio S3–S4, reclamação S5–S6, pagamento S7–S8), cada um com limiar, janela e gesto; teto de insistência: 1 intervenção/14 dias, e desconto nunca automático.
- Limite descoberto: a pré-condição nº 1 do mapa de instrumentação é o login — o beta do Hub não tem login, logo não há dado de uso por cliente pra operar o radar ainda.
