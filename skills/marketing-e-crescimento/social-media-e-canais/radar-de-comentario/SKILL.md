# SKILL-HERMES-MKT-039 — Radar de Comentário

- **ID:** SKILL-HERMES-MKT-039
- **Versão:** 1.2 (2026-12-10; poda de descrição, lições do teste real e fronteiras delimitadas — ver Changelog)
- **Status:** TESTED (homologada em 2026-12-09 — teste real com entregável e QC aprovados; ver Evidências e testes)
- **Fonte:** proposta nº 5 da lista de Social Media Manager do Hades (Meta AI), 2026-12-09 — usada só como TEMA. Método: classificação de comentários reais em 4 classes com critérios de fronteira e resposta sugerida por classe.
- **Origem:** ordem do Felipe (2026-12-09, "Mesmo pipeline").

## Propósito

Comentário não é número: é dúvida real, hater, lead quente ou crise começando — e cada um pede uma resposta diferente (ou nenhuma). A skill lê os comentários REAIS de um post/conta, classifica um a um nas 4 classes com o critério escrito, e sugere a resposta exata por classe, na voz do canal. O que ela nunca faz: inventar comentário, responder por conta própria, ou tratar crise como engajamento.

## Quando usar

- Após publicar (janela de leitura definida: ex. 24h e 7d do post).
- Ao abrir um post e encontrar volume de comentários sem leitura.
- Quando um comentário específico gera dúvida: responder, ignorar, escalar?

## Quando NÃO usar

- Para atendimento comercial multicanal (WhatsApp, e-mail, DM de venda) — isso é o atendimento-ao-cliente (NEG-001). O Radar é da COMUNIDADE DO POST (comentários públicos); DM e inbox comercial são do atendimento.
- Para RESPONDER de fato: a skill classifica e SUGERE o texto. Publicar a resposta é ato externo — social-publishing/conector, com aprovação do Felipe.
- Sobre comentários imaginados ou de exemplo: sem comentário real lido na fonte, não há radar — há teatro. Volume insuficiente se declara, não se completa com ficção.

## Entradas

- **Fonte real:** post(s) e comentários lidos via conector (Instagram/Facebook/Threads) ou export fornecido pelo Felipe — com post, autor e texto exatos.
- **Ficha de voz do canal** (guardião-de-voz) para as respostas sugeridas.
- **Contexto do post:** tema, promessas feitas na peça (o que a marca se comprometeu a responder).

## Pré-classificação (antes das 4 classes)

Nem todo comentário é item de triagem. Antes das 4 classes, separe:
- **PRÓPRIA CONTA** — comentário da própria conta do canal (fixado de evidência, pergunta de engajamento, agradecimento): fora do radar, mas CONTADO e declarado na entrega (ele infla o total bruto e distorce qualquer leitura se for escondido).
- **REAÇÃO** — emoji solto, elogio ou apoio sem pergunta, sem intenção e sem fato ("🔥🔥", "Amazing!"): é sinal de comunidade, não item de triagem. Registra-se na contagem por classe como REAÇÃO, sem resposta sugerida (responder emoji com texto é ruído) — e NUNCA se força uma reação para dentro das 4 classes para "completar" a tabela.

Só o que sobra entra nas 4 classes abaixo.

## As 4 classes (critérios de fronteira)

1. **DÚVIDA REAL** — pergunta cuja resposta está na peça, no produto ou é respondível com fato do canal. Inclui pedido de detalhe ("tem em português?", "a partir de que idade?").
2. **HATER** — ataque sem pergunta respondível: ofensa, deboche, provocação genérica. Fronteira: crítica COM fato/pergunta embutida NÃO é hater — é dúvida real ou crise, conforme o conteúdo.
3. **LEAD QUENTE** — sinal de intenção: pergunta de preço/onde comprar/como acessar, "quero", pedido de link, marcação de outra pessoa com intenção. Em canal com Gate de compra fechado (OA antes do Gate 2), lead quente NÃO recebe CTA de venda — recebe resposta de relação + registro.
4. **CRISE COMEÇANDO** — alegação de fato grave (erro no produto, promessa quebrada, dano, acusação com detalhe verificável), ou cluster: 3+ comentários independentes com a mesma queixa no mesmo post. Fronteira com hater: crise tem FATO alegado; hater tem só tom.

## Saídas

- **Tabela de classificação:** comentário (texto exato + autor) → classe → critério aplicado → resposta sugerida (ou "não responder", com motivo).
- **Alertas:** crise começando vai destacada no topo, com o fato alegado e a recomendação (responder já / escalar pro Felipe / aguardar mais sinal) — nunca enterrada na tabela.
- **Resumo por classe:** contagens e o que elas dizem do post (alimenta a autópsia-de-post).

## Procedimento

1. **Leia os comentários na fonte** (conector, leitura apenas) e registre post/autor/texto exatos. Comentário editado/resumo não serve.
2. **Classifique um a um** pelos critérios de fronteira. Na dúvida entre hater e crise, vale CRISE (o custo de ignorar crise é maior). Na dúvida entre dúvida e lead, vale o sinal mais forte presente no texto.
3. **Escreva a resposta sugerida por classe, na voz do canal:**
   - Dúvida real: responde o fato, curto, sem vender o que não foi perguntado.
   - Hater: padrão é NÃO responder (ou uma linha seca e gentil, se a marca responde). Nunca debater, nunca ironia de volta.
   - Lead quente: acolhe + próximo passo permitido pelo estágio do canal (Gate fechado = relação e registro, não link de compra).
   - Crise: NÃO improvisar defesa pública. A sugestão é: reconhecimento curto sem admitir fato não verificado + escalada imediata pro Felipe (e freio-de-crise, MKT-043, se for virar post/resposta pública).
4. **Marque o que exige decisão do Felipe** (crise, lead em canal com gate, qualquer resposta que prometa algo).
5. **Entregue tabela + alertas + resumo.** Nada é postado por esta skill.

## Relação com as primas (fronteiras)

- **atendimento-ao-cliente (NEG-001):** opera o atendimento comercial multicanal (WhatsApp/e-mail/redes) com SLA e fechamento. O Radar classifica comentários PÚBLICOS de post e sugere resposta; a conversa que vira atendimento (DM, venda, suporte) migra pro atendimento.
- **freio-de-crise (MKT-043):** julga peças ANTES de publicar e respostas públicas em crise. O Radar DETECTA a crise começando; o Freio decide a comunicação dela.
- **autópsia-de-post (MKT-040):** recebe o resumo por classe como um dos sinais de leitura do post.
- **social-community-management / community-management (library):** primas genéricas. Esta skill é a classificação em 4 classes com fronteiras escritas, pros canais do Felipe.

## Limites e riscos

- Comentário lido fora de contexto (sem o post) classifica errado: sempre ler com o post junto.
- Ironia e idioma: comentário em outro idioma ou com ironia ambígua deve ser marcado como incerto, não forçado numa classe.
- A skill lê e sugere; qualquer resposta publicada sem aprovação do Felipe viola a regra da casa.

## Ferramentas e permissões

Leitura via conectores sociais (Instagram/Facebook/Threads) — SOMENTE leitura, somente o necessário (posts e comentários do escopo). PROIBIDO por esta skill: comentar, responder, curtir, esconder ou apagar qualquer coisa. Respostas sugeridas são texto em arquivo/chat, para aprovação do Felipe.

## Critérios de aceite

- [ ] 100% dos comentários do escopo classificados, com texto e autor exatos da fonte.
- [ ] Cada classificação com o critério de fronteira citado.
- [ ] Resposta sugerida por comentário (ou "não responder" fundamentado), na voz do canal.
- [ ] Crises destacadas no topo com fato alegado e recomendação; nenhuma enterrada.
- [ ] Zero comentários inventados; volume insuficiente declarado quando for o caso.

## Evidências e testes

- **Teste de homologação (2026-12-09):** classificação de 20 comentários REAIS do @hub.hercules via conector (leitura apenas): 7 PRÓPRIA CONTA, 13 REAÇÃO, 0 nas 4 classes de triagem; a lacuna da taxonomia (reações/própria conta) foi achada neste dado real e corrigida na v1.1 antes do teste formal Entregável: `/home/hatch/workspace/hades-10-skills-social/testes/radar-de-comentario/CLASSIFICACAO.md`; QC completo em `/home/hatch/workspace/hades-10-skills-social/testes/radar-de-comentario/REPORT.md`. Scan SkillSpector SAFE (score 0). **Veredito: PASSOU → TESTED.**


### Lições do teste real (v1.2, 2026-12-10)

- O dado real quebrou a taxonomia original: dos 20 comentários reais do @hub.hercules, 7 são da própria conta e 13 são reações (emoji/elogio) — a pré-classificação PRÓPRIA CONTA / REAÇÃO nasceu desse achado e entrou na v1.1 antes do teste formal. Entregável do teste: `CLASSIFICACAO.md` (20/20 classificados, soma fechada).
- Relatório “nada a responder” é resultado válido: 0 itens nas 4 classes de triagem, “Alertas de crise: NENHUM” destacado no topo, sem inventar comentário nem sugerir resposta pra emoji.
- Limite declarado no teste: escopo de 6 de 37 posts e divergência de contagem (4 na listagem × 3 na leitura de um post) registrados, não escondidos.

## Changelog

- 2026-12-10 — v1.2: poda de descrição (≤500 caracteres), lições do teste real incorporadas, fronteiras delimitadas.

- 2026-12-09 — v1.1: auditoria de conteúdo contra o Protocolo Universal (SKILL MODE completo conferido: ID/versão, entradas, saídas, procedimento com critérios, fronteiras com as primas, limites, ferramentas/permissões, critérios de aceite) + scan SkillSpector SAFE (score 0, 0 issues, cobertura 100% — relatório em ~/workspace/tools/skillspector-reports/hades-social/radar-de-comentario.json). Ajuste aplicado nesta versão: ver o passo/regra nova no Procedimento (melhoria registrada no CONTINUAR do lote).
- 2026-12-09 — Homologação: status promovido a TESTED após o teste real acima (entregável + QC em REPORT.md). Conteúdo inalterado nesta promoção.
- 2026-12-09 — v1.0: criação a partir da proposta nº 5 do Hades (lista Social Media Manager).
