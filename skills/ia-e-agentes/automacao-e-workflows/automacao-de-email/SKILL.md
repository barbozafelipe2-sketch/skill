# SKILL-HERMES-AUTO-006 — Automação de E-mail (a caixa de entrada do dono, operada como back-office)

**Status:** DOCUMENTED (criada em 2026-12-08 — conhecimento documentado, não capacidade certificada)
**Versão:** 1.0

## Ideia central

A caixa de entrada do dono mistura decisão, prazo, dinheiro e ruído no mesmo fluxo — e o custo real não é ler, é o que se perde no meio. Esta skill opera a caixa como back-office: classifica cada mensagem na chegada, arquiva e etiqueta com critério, extrai tarefas e prazos pro sistema de acompanhamento, e prepara rascunhos de resposta na voz do dono pra aprovação. A máquina organiza e propõe; **quem decide, compromete dinheiro ou assina é o dono**.

## Constituição das automações (vale pra toda a família AUTO)

1. **Portão humano** antes de gastar, publicar ou enviar em escala — e, nesta skill, antes de QUALQUER envio que comprometa o dono (decisão, dinheiro, prazo prometido, posição jurídica): rascunho sim, envio não.
2. **Idempotência** — a mesma mensagem nunca é processada duas vezes: estado por mensagem (lida/classificada/extraída/rascunhada), checado antes de cada rodada.
3. **Log auditável** — cada classificação, extração e rascunho registrado (mensagem, classe, ação, horário); o dono consegue auditar a rodada inteira depois.
4. **Kill switch** — pausar o processamento da caixa em 1 ação; regra de classificação que erra é desligada na hora, não "ajustada depois".

## A fronteira com o atendimento (quem faz o quê)

- `atendimento-ao-cliente` (SKILL-HERMES-NEG-001) é dona do **atendimento ao público**: cliente escrevendo pro negócio (WhatsApp, e-mail de suporte, redes) — conversa de serviço, dentro do envelope dela.
- Esta skill é dona da **caixa do dono**: o e-mail pessoal/profissional do Felipe, onde chega cobrança, parceiro, plataforma, família e oportunidade misturados. Triage e rascunho pro dono decidir — não é SAC.
- Mensagem de cliente que cai na caixa do dono por engano é reencaminhada pro fluxo do atendimento, não respondida por aqui.

## Quando usar

- Caixa com volume que já custa decisão atrasada (boleto vencendo no meio do spam, proposta esperando resposta há 3 dias).
- Pra desenhar a triagem de uma caixa nova (conta nova, negócio novo) antes do volume chegar.
- Pra auditar processamento existente: sem classe, sem extração de prazo, ou com rascunho que "quase envia sozinho".

## Entradas

- Acesso de LEITURA à caixa (e permissão de rascunho onde a plataforma separa os dois).
- Classes e critérios do dono: quem é remetente VIP, que assuntos são decisão, que domínios são plataforma/banco/governo, o que é ruído conhecido.
- Destino das extrações: onde tarefas e prazos moram (sistema de tracking do dono) — extração sem destino vira lista morta.
- Voz do dono: exemplos de e-mails reais dele (tom, comprimento, assinatura) — rascunho sem amostra de voz sai genérico e é achado de auditoria.

## Método

1. **Classificar na chegada, em 4 classes + exceção.** URGENTE (prazo < 24h ou consequência imediata), DECISÃO (só o dono resolve), FYI (informação que pode ser lida em lote), RUÍDO (newsletter, promoção, notificação automática sem ação). EXCEÇÃO: qualquer coisa fora do padrão das 4 classes sobe pro dono sem chute de classe.
2. **Arquivar e etiquetar com a classe.** Pasta/etiqueta por classe + por frente (negócio, finanças, família, plataformas). Nada fica na caixa de entrada depois de processado — inbox zero é o estado, não a meta.
3. **Extrair tarefa e prazo.** Toda mensagem com verbo de ação ou data vira item rastreado: o quê, de quem, pra quando, link pra mensagem original. Prazo extraído é conferido contra o texto (data no corpo > data no assunto > chute nenhum).
4. **Rascunhar na voz do dono, só onde cabe.** Respostas de rotina e confirmações ganham rascunho pronto pra 1-toque de aprovação. Decisão, dinheiro, jurídico, conflito e qualquer "não" delicado: rascunho NO MÁXIMO como sugestão marcada, ou só o resumo pro dono escrever.
5. **Resumo da rodada.** O dono recebe o lote processado em formato escaneável: urgentes no topo com prazo, decisões com contexto de 1 linha, extrações criadas, rascunhos esperando. FYI e ruído só aparecem como contagem.
6. **Aprender com a correção.** Toda reclassificação do dono vira regra nova (remetente, assunto, padrão). Classificador que não incorpora correção repete o erro pra sempre.

## Saídas

- Caixa processada (classificada, arquivada, etiquetada), itens de tarefa/prazo criados no sistema do dono, rascunhos aguardando aprovação, resumo da rodada e log da rodada.

## Encadeia (não duplica)

- `atendimento-ao-cliente` (NEG-001) na fronteira acima; `automacao-de-relatorios` (AUTO-008) consome as extrações nos relatórios recorrentes.
- `ancora` (SKILL-HERMES-ANCORA-001) guarda o estado vivo das frentes que os e-mails alimentam; esta skill é o funil de entrada, não a memória.

## Regras

- **Nunca auto-enviar** decisão, dinheiro, prazo prometido, aceite/recusa ou qualquer texto em nome do dono sem aprovação dele naquela mensagem específica.
- Anexo e link de remetente desconhecido são tratados como suspeitos até prova em contrário (cadeia com a perícia de segurança quando houver sinal de phishing) — a triagem nunca "abre pra ver".
- E-mail é dado pessoal de terceiros também: resumo e log guardam o mínimo necessário; nada de circular conteúdo de caixa em relatório que não precisa dele.
- Desinscrição/limpeza de ruído segue a mesma lei do opt-out: o que o dono mandou sair, sai — sem "última olhada" automática.

## Limites honestos

- Classificação erra nas bordas: mensagem curta de remetente novo é ambígua por natureza. O desenho assume erro e o contém (exceção sobe, nada se apaga, envio nunca é automático) — não promete precisão que não tem.
- Rascunho na voz do dono aproxima, não substitui: em assunto sensível o dono escreve do zero, e a skill sabe que seu papel ali é só o resumo.
- Regras de plataforma (filtros do Gmail, limites de API) mudam; o desenho depende de leitura + rascunho, nunca de truque de automação que a plataforma possa revogar.

## Critérios de homologação (→ TESTED)

- Um lote real da caixa do Felipe processado por esta skill: classificação conferida por ele, tarefas/prazos extraídos sem invenção, rascunhos aprovados ou corrigidos por ele — com a taxa de reclassificação registrada como evidência.

## Evidências

- (vazia — nasce DOCUMENTED em 2026-12-08)
