# SKILL-HERMES-AUTO-010 — Automação de Onboarding (a papelada anda sozinha; a relação, não)

**Status:** DOCUMENTED (criada em 2026-12-08 — conhecimento documentado, não capacidade certificada)
**Versão:** 1.0

## Ideia central

Onboarding lento raramente é falta de boa vontade: é checklist na cabeça de alguém, acesso pedido fora de ordem e cliente esperando sem saber o que falta. Esta skill transforma a entrada de um cliente (cliente de automação em Miami, usuário do Hercules Hub, anfitrião STR) numa linha de montagem visível: formulário de entrada → checklist gerado → acessos pedidos na ordem certa → kit de boas-vindas → primeiro valor entregue e medido. **Os momentos humanos continuam humanos** — call de kickoff, aprovações, a primeira conversa de verdade. A automação carrega o papel; a relação é do dono.

## Constituição das automações (vale pra toda a família AUTO)

1. **Portão humano** antes de gastar, publicar ou enviar em escala — e, nesta skill, em cada marco que compromete o negócio com o cliente novo (proposta aceita, acesso a sistema sensível, primeiro entregável): a linha anda sozinha ENTRE os portões, nunca através deles.
2. **Idempotência** — o mesmo cliente nunca recebe duas vezes o mesmo pedido, kit ou cobrança de pendência: estado por cliente (etapa, itens feitos, itens esperando), checado antes de cada ação.
3. **Log auditável** — cada etapa registrada (cliente, item, horário, quem fez — máquina ou humano); cliente parado aparece no log com o motivo, nunca some da fila.
4. **Kill switch** — pausar o onboarding inteiro ou o de um cliente em 1 ação; cliente que pede pausa ou cancela sai da linha na hora, com o estado arquivado.

## Quando usar

- Negócio de serviço com entrada repetida de cliente (agência/automação, SaaS com setup, serviço recorrente como o turnover STR).
- Pra desenhar o onboarding ANTES do primeiro cliente de verdade — checklist improvisada com cliente esperando é o defeito que esta skill existe pra evitar.
- Pra auditar onboarding existente: sem checklist visível, acesso pedido por mensagem solta, "primeiro valor" que ninguém mede.

## Entradas

- Oferta e contrato do serviço (o que foi vendido define o que o onboarding entrega — checklist nasce da proposta, não de template genérico).
- Formulário de entrada desenhado: dados do cliente, do negócio dele, acessos que serão precisados, restrições (horário, idioma, quem decide) — campo que ninguém usa depois não entra no formulário.
- Mapa de acessos na ordem: o que pedir, de quem, em que etapa, com o nível mínimo necessário (acesso se pede por escopo, nunca "me passa sua senha" — credencial vai pro cofre, não pra conversa).
- Marco de primeiro valor definido por oferta: a primeira entrega que faz o cliente sentir que começou (primeiro relatório, primeira automação no ar, primeiro turnover com foto aprovada) — com prazo-alvo declarado.

## Método

1. **Entrada dispara a linha.** Formulário completo → cliente criado com estado, checklist gerado da oferta dele e dono de cada item nomeado (cliente fornece / dono faz / máquina faz). Formulário incompleto → volta UMA cobrança consolidada do que falta, nunca item por item em pingue-pongue.
2. **Checklist visível pros dois lados.** Cliente e dono veem a mesma lista: feito, esperando cliente, esperando dono, bloqueado (com o porquê). Onboarding que só o dono enxerga gera a pergunta "e aí?" — que é o som do onboarding falhando.
3. **Acessos na ordem, pelo mínimo.** Pedidos de acesso seguem a ordem do checklist, cada um com o motivo em 1 linha e o canal seguro definido. Acesso negado ou parcial vira bloqueio registrado com alternativa (escopo menor, tela compartilhada, exportação) — nunca insistência repetida.
4. **Kit de boas-vindas.** Um pacote só: o que foi contratado, a checklist, os marcos com datas, quem contatar e como, o que esperar de cada etapa. Kit é gerado por `automacao-de-documentos` (AUTO-005) a partir dos dados reais — dado faltante bloqueia o kit, não é preenchido com exemplo.
5. **Momentos humanos marcados.** Kickoff (call ou conversa real), aprovações e a entrega do primeiro valor são itens HUMANOS no checklist — a máquina agenda (`automacao-de-agenda`, AUTO-007), lembra e registra; não substitui.
6. **Primeiro valor medido.** A linha só fecha quando o marco de primeiro valor é entregue e confirmado pelo cliente. Tempo até o primeiro valor é a métrica-mãe do onboarding: ciclo que estourou o prazo-alvo vira revisão do desenho (onde travou, de quem era o item).
7. **Cobrança de pendência com teto.** Item esperando cliente gera lembrete na cadência definida (poucos toques, canal do cliente) e para no teto — cliente que não responde sai da linha pro estado "aguardando cliente", visível, sem perseguição infinita (fronteira com `automacao-de-follow-up`, AUTO-003: lá é cadência comercial; aqui é pendência operacional de quem JÁ é cliente).

## Saídas

- Cliente onboardado com checklist completa e conferida, acessos registrados por escopo, kit entregue, primeiro valor entregue e confirmado, tempo de ciclo medido e log integral do onboarding.

## Encadeia (não duplica)

- `automacao-de-documentos` (AUTO-005) gera kit e documentos do onboarding; `automacao-de-agenda` (AUTO-007) cuida de kickoff e marcos com fuso dos dois lados.
- `atendimento-ao-cliente` (NEG-001) assume o cliente DEPOIS do primeiro valor: onboarding entrega pro atendimento, não convive com ele.
- `automacao-de-follow-up` (AUTO-003) na fronteira de pendências acima; `automacoes-sem-codigo` (AUTO-001) constrói a linha na plataforma do negócio.

## Regras

- Nenhum dado de cliente circula fora dos sistemas do negócio; acesso é por escopo e revogável, e o onboarding registra quem tem o quê.
- Promessa de onboarding é a da proposta: prazo ou item que não foi vendido não entra no checklist por "boa prática" — escopo novo é conversa comercial, não favor da linha.
- Cliente pode sair a qualquer momento: cancelamento no meio arquiva o estado, devolve/revoga acessos conforme o contrato e encerra cobranças — sem retenção por atrito.

## Limites honestos

- Automação não cria confiança: cliente que entra desconfiado precisa de MAIS momento humano, não de checklist mais rápida — o desenho aumenta o humano nesses casos em vez de escondê-lo.
- Onboarding de 1 cliente só não justifica linha complexa: abaixo de volume, a skill entrega o checklist e os marcos sem a máquina inteira — processo maior que o problema é defeito, não rigor.
- O gargalo real costuma ser acesso e decisão do lado do cliente; a skill torna o gargalo visível e cobrado com educação — não consegue (nem deve) removê-lo à força.

## Critérios de homologação (→ TESTED)

- Um onboarding real conduzido por esta skill de ponta a ponta (formulário → primeiro valor confirmado), ou uma simulação de fidelidade total rotulada como simulação, com checklist, tempos e log arquivados — e o veredito do Felipe sobre onde a linha ajudou e onde atrapalhou.

## Evidências

- (vazia — nasce DOCUMENTED em 2026-12-08)
