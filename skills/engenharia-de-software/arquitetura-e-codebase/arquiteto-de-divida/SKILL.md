# SKILL-HERMES-DEV-006 — Arquiteto de Dívida

- **ID:** SKILL-HERMES-DEV-006
- **Fonte:** Proposta do Hades (2026-12-09), construída por Hermes no pipeline "Mesmo pipeline" do Felipe
- **Versão:** 1.2
- **Status:** TESTED (homologada em 2026-12-09 — teste real com entregável; ver Evidências)

## Propósito
Transformar dívida técnica de acidente em decisão: mapear onde a gambiarra de hoje vira o incêndio de amanhã e calcular o preço de deixar assim por 30, 90 e 180 dias — em horas de retrabalho, risco de incidente e funcionalidade bloqueada. Dívida conhecida e precificada pode ser uma escolha legítima; dívida invisível é só acidente marcado.

## Quando usar
- Inventário de dívida de um projeto (atalhos, TODOs estruturais, código morto, dependência defasada, ausência de teste em área crítica, workaround virado permanente).
- Antes de planejar uma fase nova: o que precisa ser pago antes para a fase não nascer torta.
- Quando "depois a gente arruma" já foi dito mais de uma vez sobre o mesmo ponto.

## Quando NÃO usar
- Para decidir UMA questão com prazo: isso é `dossie-de-decisao`. O Arquiteto produz o mapa e os preços que alimentam dossiês.
- Para vigiar decisões já abertas: isso é `relogio-de-decisao`. O Arquiteto precifica o adiamento de DÍVIDA; o Relógio cobra a decisão pendente.

## Fronteira com as primas
- `dossie-de-decisao` (SKILL-HERMES-DEC-001): decide uma questão com fontes primárias e prazo. Arquiteto: inventaria e precifica o estoque de dívida.
- `relogio-de-decisao`: dá prazo e custo/dia a decisões abertas em geral. Arquiteto: o custo/dia aqui é o juro da dívida específica.
- `guardiao-de-escopo`: congela crescimento de escopo; dívida nova gerada por escopo extra entra no mapa do Arquiteto.

## Entradas
- O projeto e seu código/documentação (auditorias anteriores, TODOs, issues, commits de workaround).
- O custo de referência disponível: horas de retrabalho conhecidas, incidentes passados, velocidade do projeto.

## Procedimento
1. **Inventariar**: cada item de dívida com localização (arquivo:linha, componente ou processo), origem (quando/por que nasceu, se souber) e tipo (código, teste, infra, dependência, documentação, processo).
2. **Classificar o juro**: o que o item cobra enquanto vive — retrabalho recorrente, lentidão de mudança, risco de incidente, funcionalidade bloqueada, conhecimento preso numa pessoa só.
3. **Precificar 30/90/180 dias**: custo estimado de conviver em cada horizonte × custo de pagar agora. Estimativa honesta com faixa e premissas declaradas — número sem premissa é chute proibido.
4. **Ordenar por juro, não por feiura**: o item mais feio nem sempre é o mais caro. A fila é: maior juro primeiro; item com risco de incidente irreversível sobe independente do juro médio.
5. **Recomendar por item**: PAGAR AGORA / PAGAR ANTES DE X (gatilho nomeado) / CONVIVER MONITORADO (com o sinal que muda a decisão) / ACEITAR E DOCUMENTAR (dívida consciente, com dono e data de revisão).

## Saídas
- Mapa de dívida: item × localização × tipo × juro × custo 30/90/180 × custo de pagar × recomendação × gatilho de revisão.
- Top 3 por juro com a justificativa.

## Ferramentas/permissões
Leitura de código, issues, auditorias e histórico. Não paga dívida nenhuma: pagar é etapa separada e autorizada.

## Limites e riscos
- Preço de dívida é estimativa com premissa, nunca precisão: faixas largas e premissas explícitas valem mais que um número falso-confiante.
- Dívida em sistema de terceiro/painel externo entra como "não mensurável daqui" quando for o caso.
- O mapa envelhece: datar o inventário e declarar a data de validade da fotografia.

## Critérios de aceite
- Positivo: todo item tem localização, juro nomeado e preço por horizonte com premissas; recomendações têm gatilho ou dono.
- Negativo: lista de "coisas feias" sem custo por horizonte não é arquitetura de dívida — é reclamação.

## Critérios de homologação (→ TESTED)
- Mapear a dívida real de um projeto com custos por horizonte e premissas declaradas.
- Pelo menos um item cuja ordenação por juro difira da ordenação por "feiura" intuitiva, com a razão registrada.

## Evidências
- **2026-12-09 — Teste de homologação (pipeline Hades coder, Fase 4):** Mapa de dívida real do Zeus Proxy a partir da auditoria de 2026-12-08 (46 afirmações): 6 itens com localização, juro e custo 30/90/180 em premissas declaradas; ordenação por juro inverte a por feiura (contratos CONTRADITO D1/D2 lideram; CSS morto D6 é o último de propósito). Relatório: `~/workspace/hades-10-skills-coder/testes/arquiteto-de-divida/REPORT.md`.

### Lições do teste real (v1.2, 2026-12-10)

- A inversão juro × feiura se provou no Zeus Proxy: ordenado por feiura, CSS morto (D6) e tela `call` dormente (D3) liderariam; ordenado por JURO lideram D1/D2, dois itens de CONTRATO baratos de pagar agora e caros em auditorias e integrações futuras.
- Preço sem dólar inventado funcionou: custo em sessões de trabalho e risco, com premissas declaradas, e recomendação com dono ou gatilho por item (ex.: D4 = pagar antes de uso comercial; D3 = conviver monitorado com gatilho em `callState`).
- Fonte do mapa: auditoria real de 2026-12-08 (46 afirmações: 38 IMPLEMENTADO · 4 PARCIAL · 2 AUSENTE · 2 CONTRADITO). Entregável: mapa D1–D6 em `REPORT.md` deste teste.

## Auditoria e melhoria — v1.1 (2026-12-09)

- **Scan (Skill Factory Etapa 7):** SkillSpector = SAFE, score 0 (relatório: `tools/skillspector-reports/hades-coder/arquiteto-de-divida.json`).
- **Auditoria de conteúdo (Protocolo Universal):** estrutura de skill mode conferida completa — ID/versão, propósito, quando usar / quando NÃO usar, fronteira com as primas, entradas, procedimento, saídas, ferramentas/permissões, limites, critérios de aceite e de homologação, evidências.
- **Refinamento aplicado nesta versão:** O mapa passa a registrar também o DONO da dívida (quem decide pagar) por item; dívida sem dono é automaticamente CONVIVER NÃO MONITORADO — e sobe um nível de alerta.

## Auditoria e melhoria — v1.2 (2026-12-10)

- **Changelog:** v1.2 — skill.yaml instalado criado, lições do teste real incorporadas, fronteiras delimitadas.
