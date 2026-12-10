# SKILL-HERMES-MKT-044 — Conversor Silencioso

- **ID:** SKILL-HERMES-MKT-044
- **Versão:** 1.2 (2026-12-10; poda de descrição, lições do teste real e fronteiras delimitadas — ver Changelog)
- **Status:** TESTED (homologada em 2026-12-09 — teste real com entregável e QC aprovados; ver Evidências e testes)
- **Fonte:** proposta nº 10 da lista de Social Media Manager do Hades (Meta AI), 2026-12-09 — usada só como TEMA. Método: escada de CTAs por estágio do seguidor e do canal, com portão de permissão antes de qualquer CTA de venda.
- **Origem:** ordem do Felipe (2026-12-09, "Mesmo pipeline").

## Propósito

Vender sem parecer vendedor: o CTA certo, na hora certa, com a palavra certa, para quem já está pronto — e NENHUM CTA de venda para quem não está, nem onde a regra do canal proíbe. A skill monta a escada de CTAs de uma sequência de posts (relação → prova → convite → venda) respeitando o estágio do canal: no Olympus Adventures, por exemplo, Gate 2 manda ZERO CTA de compra antes dele — a skill prova seu valor justamente segurando a venda onde ela queimaria o canal, e usando CTA de relação no lugar.

## Quando usar

- Ao desenhar a sequência de CTAs de um ciclo de posts (semana, lançamento, série numerada).
- Ao revisar um post que "precisa converter": o CTA pedido é o permitido para este estágio?
- Quando todo post está terminando em "link na bio" — sintoma de escada inexistente.

## Quando NÃO usar

- Para anúncio PAGO — isso é o especialista-em-anuncios (MKT-032). O Conversor é do orgânico: a relação é o meio, não a mídia.
- Para a psicologia da decisão em si (gatilhos, objeções) — isso é a psicologia-do-consumidor/vendas; o Conversor aplica o estágio à ESCADA de CTAs, não estuda o comprador.
- Para prometer conversão: a skill desenha a escada permitida e coerente; resultado de venda não é garantido nem afirmado.
- Onde a regra do canal proíbe venda (pré-Gate 2 no OA, teaser sem CTA na Blue Blood): a skill NÃO "acha um jeitinho" — segura e substitui por relação.

## Entradas

- **A sequência de posts** (ou o plano do ciclo, via calendario-real) com tema e objetivo de cada um.
- **O estágio do canal:** gates e regras vigentes decididos pelo Felipe (ex.: OA pré-Gate 2 = sem compra; pós-Gate 2 = venda liberada nos termos do gate).
- **O estágio do seguidor** na sequência: frio (chegou agora), morno (consome a série), quente (sinais de lead no radar-de-comentario).
- **A oferta real** (quando a venda for permitida): o que é, onde compra, prova disponível — sem oferta real, não há CTA de venda honesto.

## A escada (4 degraus)

1. **RELAÇÃO** — seguir, salvar, comentar, responder enquete. Para frio e para qualquer canal em estágio fechado. É o CTA padrão, não o prêmio de consolação.
2. **PROVA** — ver o próximo da série, baixar amostra grátis (quando existir e for permitida), assistir à demo completa. Para morno.
3. **CONVITE** — entrar na lista, pedir aviso de lançamento, responder "quero saber". Para morno→quente; prepara a venda sem vender.
4. **VENDA** — comprar, assinar, agendar. SÓ com: gate do canal aberto + oferta real + seguidor quente. Faltando qualquer um dos três, desce-se um degrau.

## Saídas

- **Escada do ciclo:** post a post — degrau, CTA exato (a frase), justificativa pelo estágio (canal × seguidor).
- **Bloqueios declarados:** onde um CTA de venda foi pedido ou seria o óbvio, e a regra que o segura, com o CTA substituto usado.
- **Regra de repetição:** nenhum CTA idêntico em posts seguidos; "link na bio" genérico é proibido como CTA — o destino se nomeia ("o aviso do Livro 1", não "link na bio").

## Procedimento

1. **Fixe o estágio do canal** com a regra escrita (qual gate, qual decisão do Felipe). Sem regra clara, pergunte — não presuma permissão de venda. Se o PLANO do canal fixa os prompts finais permitidos (ex.: plano do OA: pré-Gate 2, posts terminam só em send prompt + follow prompt), a regra do plano é o TETO da escada — ela vale acima da regra geral desta skill, inclusive bloqueando degraus que a skill permitiria (convite/lista incluído).
2. **Classifique cada post da sequência** pelo estágio do seguidor que ele alcança (frio/morno/quente) e pelo papel na série.
3. **Atribua o degrau máximo permitido** a cada post: o MENOR entre (gate do canal) e (estágio do seguidor). A escada sobe ao longo da sequência; nunca começa no topo.
4. **Escreva o CTA exato de cada post** — frase pronta, específica, com destino nomeado. CTA vago ("confere lá") não conta como degrau.
5. **Varredura de bloqueio:** procure na sequência qualquer CTA de venda fora das condições (gate, oferta, calor do seguidor) e qualquer promessa que a marca não cumpre (guardião-de-voz) — corrija descendo o degrau e registre o bloqueio.
6. **Entregue a escada + bloqueios.** Publicação é da social-publishing, com aprovação do Felipe.

## Relação com as primas (fronteiras)

- **especialista-em-anuncios (MKT-032):** mídia paga — lá o CTA pode vender desde o primeiro contato porque o contexto é anúncio. Aqui é orgânico: a escada é o preço da atenção gratuita.
- **psicologia-do-consumidor / vendas-psicologia-do-cliente:** estudam por que a pessoa compra. O Conversor decide QUANDO e COM QUE FRASE o convite aparece na sequência — aplicação, não teoria.
- **create-ctas (library):** gera CTAs avulsos. O Conversor monta a ESCADA entre posts com portão de permissão — o CTA avulso é insumo, não o produto.
- **radar-de-comentario (MKT-039):** os sinais de lead quente dele alimentam o degrau do seguidor; lead em canal com gate fechado recebe relação, e o Conversor registra o bloqueio.

## Limites e riscos

- Escada desenhada sobre sequência que muda (calendário reduz, post cai) precisa ser refeita: degrau é relativo à posição na sequência, não ao post isolado.
- CTA de relação repetido sem variar vira ruído igual ao "link na bio": variar a ação pedida (salvar ≠ comentar ≠ seguir a série).
- A skill não mede conversão real — isso é da autópsia-de-post (MKT-040) e do analyze-marketing-data.

## Ferramentas e permissões

Trabalha sobre o plano da sequência e as regras do canal, em arquivo local. NADA é publicado ou enviado por esta skill. Mudar a regra de um gate é decisão do Felipe — a skill aplica a vigente e registra o conflito quando a regra e o pedido colidem.

## Critérios de aceite

- [ ] Estágio do canal fixado com a regra escrita que o define.
- [ ] Cada post da sequência com degrau, CTA exato e justificativa (canal × seguidor).
- [ ] Nenhum CTA de venda fora das 3 condições (gate aberto + oferta real + seguidor quente).
- [ ] Bloqueios declarados com o CTA substituto usado.
- [ ] Zero "link na bio" genérico; destinos nomeados; sem CTA idêntico em posts seguidos.

## Evidências e testes

- **Teste de homologação (2026-12-09):** escada de CTAs dos Posts 1–6 do Olympus Adventures: os 6 em RELAÇÃO (envio nomeado/seguir), CONVITE bloqueado pelo teto do Gate 2 (regra v1.1), nenhum CTA de compra ou disfarçado Entregável: `/home/hatch/workspace/hades-10-skills-social/testes/conversor-silencioso/ESCADA.md`; QC completo em `/home/hatch/workspace/hades-10-skills-social/testes/conversor-silencioso/REPORT.md`. Scan SkillSpector SAFE (score 0). **Veredito: PASSOU → TESTED.**


### Lições do teste real (v1.2, 2026-12-10)

- O teto do plano do canal (regra v1.1) venceu a escada geral: pela escada, o Post 3 já empurraria CONVITE (lista de lançamento); a regra do Gate 2 bloqueou e os 6 posts ficaram em RELAÇÃO — empurrar o convite violaria decisão registrada do Felipe. Entregável do teste: `ESCADA.md` (CTAs dos Posts 1–6 do Olympus Adventures).
- A escada certa aqui é monótona no estágio e variada na execução: 4 envios com destinatários diferentes (mystery / counter / story lover / builder) e 2 pedidos de seguir com motivos diferentes — nada de “link na bio” trocado de roupa.
- Bloqueio se registra, não se esquece: o CONVITE ficou registrado com a condição de desbloqueio (Gate 2), em vez de a escada pular o estágio.

## Changelog

- 2026-12-10 — v1.2: poda de descrição (≤500 caracteres), lições do teste real incorporadas, fronteiras delimitadas.

- 2026-12-09 — v1.1: auditoria de conteúdo contra o Protocolo Universal (SKILL MODE completo conferido: ID/versão, entradas, saídas, procedimento com critérios, fronteiras com as primas, limites, ferramentas/permissões, critérios de aceite) + scan SkillSpector SAFE (score 0, 0 issues, cobertura 100% — relatório em ~/workspace/tools/skillspector-reports/hades-social/conversor-silencioso.json). Ajuste aplicado nesta versão: ver o passo/regra nova no Procedimento (melhoria registrada no CONTINUAR do lote).
- 2026-12-09 — Homologação: status promovido a TESTED após o teste real acima (entregável + QC em REPORT.md). Conteúdo inalterado nesta promoção.
- 2026-12-09 — v1.0: criação a partir da proposta nº 10 do Hades (lista Social Media Manager).
