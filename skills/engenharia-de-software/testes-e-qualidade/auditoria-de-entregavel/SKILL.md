# SKILL-HERMES-AUD-001 — Auditoria de Entregável (Código Completo)

**Status:** TESTED (homologada em 2026-12-08 — primeira auditoria real executada com relatório arquivado; ver Evidências)
**Versão:** 1.0

## Ideia central

Auditar um entregável de código contra o que foi PROMETIDO — lendo o código COMPLETO do escopo, não uma amostra. Cada afirmação da promessa vira uma linha de auditoria com veredito e evidência `arquivo:linha`. O relatório separa o que está implementado, parcial, ausente ou contradito pelo próprio código. Auditoria NÃO corrige: relata primeiro; correção é etapa separada e autorizada.

## Quando usar

- Uma feature, app, PR ou fase foi entregue e alguém precisa saber se entrega o que a spec/brief/mockup prometeu.
- Antes de um flip de produção, merge grande ou aceite de trabalho de outro agente/IA (é a versão em código da Auditoria Cruzada do Olympus).
- Quando há suspeita de resquício: telas demo ligadas como reais, placeholder, dado falso, código morto de geração anterior.

## Entradas

1. **O entregável**: caminho local, repo+branch/commit ou PR — com o escopo exato (pastas/arquivos).
2. **A promessa**: spec, brief, checklist de aceite, mockups aprovados, ou a mensagem do Felipe que encomendou. Sem promessa escrita, a auditoria começa extraindo as afirmações verificáveis do que existir (commits, README, comentários) e DECLARA que a promessa foi reconstruída, não original.
3. **Critérios de aceite** da promessa, quando existirem (checklist de release, testes esperados).

## Saídas

Relatório de auditoria (Markdown) com:
- Registro do escopo lido (lista de arquivos + tamanhos; corte declarado se houver).
- Tabela de afirmações: promessa × veredito (IMPLEMENTADO / PARCIAL / AUSENTE / CONTRADITO) × evidência `arquivo:linha`.
- Achados fora da promessa: resquícios, placeholders, TODOs, dados falsos, código morto, divergência doc×código.
- Resultado do que foi executado (testes/build/lint) com saída real, ou a declaração de que não roda neste ambiente.
- Veredito global: **APROVADO / APROVADO COM RESSALVAS / REPROVADO**, com severidade por achado (bloqueante / maior / menor).

## Método

1. **Fixar a promessa.** Extrair dela afirmações verificáveis, uma por linha. Afirmação vaga ("interface moderna") vira pergunta registrada, não veredito inventado.
2. **Ler o código completo do escopo.** Inventariar os arquivos antes de ler. Se o escopo for grande demais pro contexto, declarar o corte (o que ficou de fora e por quê) — nunca amostrar em silêncio fingindo cobertura total.
3. **Verificar afirmação por afirmação no código.** Cada veredito cita `arquivo:linha` ou a ausência demonstrada (grep pelo símbolo/rota/texto em todo o escopo, com o comando registrado).
4. **Caçar resquícios.** Placeholders, dados demo, rotas órfãs, arquivos não referenciados, gerações antigas de UI/código convivendo com a atual, nomes/branding velhos em strings visíveis.
5. **Executar o que dá pra executar.** Testes, build, sintaxe (`node --check`, equivalente). Registrar a saída real; se o ambiente não roda (ex.: suíte que exige login), declarar o limite em vez de presumir que passa.
6. **Confrontar doc × código.** README, comentários e telas de ajuda afirmando o que o código não faz = achado próprio.
7. **Veredito e severidades.** Global derivado das linhas, não de impressão geral: qualquer afirmação central AUSENTE ou CONTRADITA → REPROVADO; centrais ok com achados maiores → APROVADO COM RESSALVAS.

## Regras

- **Evidência ou não aconteceu**: nenhum veredito sem `arquivo:linha`, saída de comando ou grep registrado.
- **Independência declarada**: se quem audita construiu o entregável, o relatório abre dizendo isso (na Auditoria Cruzada do Olympus, quem audita é outra IA; aqui, no mínimo, a declaração é obrigatória).
- **Auditoria não corrige.** Achado não vira patch na mesma passada; correção pede autorização e vira etapa própria, com re-auditoria do trecho corrigido.
- **Promessa reconstruída ≠ promessa original**: quando a spec não existe, o relatório diz isso na primeira linha e os vereditos valem contra a reconstrução declarada.
- Nada de publicar, commitar ou enviar o relatório sem ordem do Felipe; o relatório é interno por padrão.

## Limites honestos

- Cobertura é do escopo declarado: código fora do escopo (config de provedor, painel externo, env vars) não é auditável daqui e entra como "não verificado", nunca como aprovado.
- Auditoria estática não prova comportamento em produção: homologação ao vivo (deploy, login real, dispositivo) é outra etapa (skill `homologacao-real`).
- Escopos muito grandes exigem corte declarado ou divisão em lotes; a skill prefere 2 auditorias completas de metade do escopo a 1 "completa" amostrada.

## Critérios de homologação (→ TESTED)

- Rodar sobre um entregável real com promessa identificável.
- Relatório arquivado com tabela de afirmações, evidências `arquivo:linha` e veredito global derivado.
- Pelo menos um achado confirmado por evidência executável (grep, teste, build) — não só leitura.

## Evidências

- **2026-12-08 — Auditoria da casca Zeus (Fase C), repo `barbozafelipe2-sketch/zeus-proxy` @ `c08b24f1`:** promessa = relatórios das Etapas 1–3 da Fase C + checklist de release. Escopo lido integralmente (zeus-app.html 551 linhas, zeus-app.css 1.029, zeus-app.js 1.949 — sem amostragem). 46 afirmações: 38 IMPLEMENTADO · 4 PARCIAL · 2 AUSENTE · 2 CONTRADITO; veredito global derivado **APROVADO COM RESSALVAS**. Achados confirmados por evidência executável: `node --check` OK (módulo ES); greps provaram a chave nova de `localStorage` (`zeus.mobile.pending-chat.v1`, quebra posterior da promessa "sem storage novo"), a ausência dos actions `approve`/`mark_reviewed` prometidos, a dormência da tela `call` (nenhum `callState.active = true`) e CSS morto (`.pill-exemplo`). Relatório: `~/workspace/skill-testing/auditoria-de-entregavel-test/AUDITORIA.md`. Declaração de independência registrada no relatório (o auditor construiu a Fase C). **Sem espelho em `~/workspace/skill-repo/`** — esta skill não tem cópia de catálogo local; a promoção vale só sobre a cópia instalada.
