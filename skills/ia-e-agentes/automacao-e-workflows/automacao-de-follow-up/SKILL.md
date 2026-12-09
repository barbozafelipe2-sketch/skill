# SKILL-HERMES-AUTO-003 — Automação de Follow-Up (cadência comercial com condição de parada)

**Status:** DOCUMENTED (criada em 2026-12-08 — conhecimento documentado, não capacidade certificada)
**Versão:** 1.0

## Ideia central

Follow-up é onde venda morre por esquecimento, não por rejeição. Esta skill desenha a cadência: estágios do lead, sequências temporizadas por canal (WhatsApp, e-mail, DM), e — o coração dela — **condições de parada que funcionam**: respondeu, parou; pediu pra parar, parou na hora; fechou, parou. Automação de follow-up sem condição de parada confiável é máquina de spam com cronograma.

## Constituição das automações (vale pra toda a família AUTO)

1. **Portão humano** antes de enviar em escala: sequência nova ou lista nova entra no ar com aprovação do Felipe; lead individual quente sai da cadência e vira conversa humana.
2. **Idempotência** — o mesmo lead nunca recebe a mesma etapa duas vezes: estado por lead, checado antes de cada envio.
3. **Log auditável** — cada envio registrado (lead, etapa, canal, horário, resultado); cada parada registrada com o motivo.
4. **Kill switch** — pausar a sequência inteira em 1 ação; opt-out de um lead é kill switch individual e imediato.

## A fronteira com o atendimento (quem faz o quê)

- `atendimento-ao-cliente` (SKILL-HERMES-NEG-001) é dona do **atendimento vivo**: cliente que chega, pergunta, reclama — conversa reativa, dentro do envelope de autonomia dela.
- Esta skill é dona da **cadência**: mensagens programadas que perseguem um próximo passo comercial (responder proposta, agendar, retomar conversa fria).
- Quando um lead RESPONDE no meio da cadência, a cadência para e a conversa passa a ser atendimento/conversa humana — nunca os dois sistemas falando com a mesma pessoa ao mesmo tempo.

## Quando usar

- Funil com leads esfriando por falta de retorno sistemático (propostas enviadas e nunca cobradas, orçamentos sem resposta, contatos de prospecção).
- Pra desenhar a sequência de um funil novo antes do primeiro envio.
- Pra auditar cadência existente: sem estágio, sem parada, ou com cara de spam.

## Entradas

- Funil e estágios nomeados (ex.: novo → contatado → respondeu → proposta → negociação → fechado/perdido) com o critério de entrada e saída de cada um.
- Origem e consentimento dos leads (de onde vieram, o que autorizaram) — lead sem origem declarada não entra em cadência.
- Oferta e próximo passo único que a cadência persegue (uma cadência = um objetivo).

## Método

1. **Estágios antes de mensagens.** Desenhar o funil e as transições primeiro; sequência escrita antes do funil vira texto solto sem critério de parada.
2. **Sequência por canal, com tempero de canal.** WhatsApp: curto, pessoal, horário comercial do fuso do lead, poucos toques. E-mail: permite mais contexto e mais toques, assunto honesto (nada de "Re:" falso). DM social: só onde houve interação prévia. Cada etapa tem objetivo único e CTA único.
3. **Tempos declarados.** Intervalos entre toques escritos no desenho (ex.: D+1, D+3, D+7) com justificativa pelo tipo de negócio — intervalo copiado de template genérico sem justificativa é achado de auditoria.
4. **Condições de parada (testar todas).** Resposta do lead (qualquer resposta, inclusive negativa) → para e entrega pra humano. Opt-out ("para", "sair", unsubscribe) → para NA HORA e registra supressão permanente. Fechou negócio → sai e entra no pós-venda. Lead inválido (número errado, bounce repetido) → sai com motivo. Fim da sequência sem resposta → sai pro destino definido (arquivo, nutrição longa ou descarte) — nunca reinicia a mesma sequência em loop.
5. **Teto de toques.** Número máximo por cadência declarado no desenho; estourar o teto é falha de desenho, não persistência.
6. **Aprovação e piloto.** Sequência nova roda primeiro num lote pequeno com revisão dos envios e das respostas antes de escalar — e a escala é decisão do Felipe.
7. **Leitura de resultado.** Taxa de resposta por etapa, paradas por motivo, conversões. Etapa com resposta ~zero e reclamação subindo é reescrita ou cortada — dado manda, apego ao texto não.

## Saídas

- Mapa de estágios do funil, sequências por canal com tempos e teto, lista de condições de parada testadas, log de envios/paradas e leitura de resultado por etapa.

## Base legal anti-spam (itens de conferência, não conselho jurídico)

Desenho nenhum entra no ar sem conferir, na fonte oficial e na data do envio: consentimento e regras do canal (política de mensagens do WhatsApp/Meta pra contato iniciado pela empresa), CAN-SPAM/TCPA quando o público for EUA, LGPD quando for Brasil, e regra de opt-out da plataforma usada. Lei e política de plataforma mudam — esta skill manda conferir, não memoriza o texto por ninguém. Sem consentimento verificável, o lead não entra.

## Encadeia (não duplica)

- `atendimento-ao-cliente` (NEG-001) na fronteira acima; `automacoes-sem-codigo` (AUTO-001) constrói a cadência na plataforma escolhida.
- `vendas-psicologia-do-cliente` e `psicologia-do-consumidor` alimentam o CONTEÚDO das etapas (estágio de consciência, objeções) — esta skill é o trilho e o relógio, não a copy.

## Regras

- Opt-out é sagrado e instantâneo: nenhum "último toque de despedida" depois de um pedido de parada.
- Nada de disfarce: assunto enganoso, remetente falso ou urgência inventada invalidam a sequência inteira.
- Dado de lead é dado pessoal: lista fica onde o negócio guarda seus dados, com acesso de quem opera — nada de planilha solta circulando.

## Limites honestos

- Cadência recupera esquecimento, não cria interesse: lead sem fit responde à cadência mais bem desenhada com silêncio — a leitura de resultado precisa dizer isso em vez de culpar o intervalo.
- Plataformas punem automação abusiva com bloqueio de número/conta; o desenho conservador (consentimento, teto, parada) é também proteção do ativo do negócio.
- Esta skill desenha e audita; disparar sequência real é envio externo — segue aprovação do Felipe por sequência/lista.

## Critérios de homologação (→ TESTED)

- Uma sequência completa desenhada pro funil real de prospecção do turnover STR em Miami (estágios, toques por canal, tempos, teto e as 5 condições de parada testadas no papel), revisada e aceita pelo Felipe.

## Evidências

- (vazia — nasce DOCUMENTED em 2026-12-08)
