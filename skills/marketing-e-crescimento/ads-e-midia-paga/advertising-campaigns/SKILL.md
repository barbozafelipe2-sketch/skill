# Advertising Campaigns

- **ID:** SKILL-HERMES-advertising-campaigns
- **Fonte:** skill de sistema (grupo SYS no catálogo deste repo); `skill.yaml` da pasta (`name: advertising_campaigns`, categoria Business)
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Planejar, lançar e melhorar publicidade paga a partir do resultado de negócio pretendido (vendas, leads, reservas, mensagens, visitas ou awareness): escolher o canal onde a audiência está e onde o resultado pode ser medido, criar e alterar campanhas pelas guias do conector do canal, explorar ideias de anúncio, avaliar resultados contra o objetivo e o orçamento e recomendar mudanças — inclusive parar gasto improdutivo. O corpo original desta skill, abaixo, é o procedimento detalhado.

## Quando usar
- Ao escrever, criar, lançar ou alterar um anúncio ou campanha paga, mesmo sem plataforma nomeada — inclusive em categoria regulada ou quando é preciso decidir se uma imagem, afirmação, logo, imagem de pessoa ou texto pode ser usado num anúncio (definição do `skill.yaml`).
- Ao explorar ideias de anúncio, novas ou a partir de anúncios já veiculando.
- Ao avaliar resultados de campanhas e decidir o que mudar, escalar ou parar.

## Quando NÃO usar
- Sem os fatos verificados da oferta (negócio, o que é anunciado e resultado pretendido): o corpo exige tomá-los do anunciante ou de fonte verificada, nunca da categoria do negócio, do nome da conta ou de campanha antiga.
- Como permissão para gastar: uma escolha trazida de conversa anterior é um padrão (default), não permissão de gasto; aprovação de perfil também não aprova criar ou iniciar campanha.
- Com conta de anúncios incerta: perguntar antes de alterar qualquer coisa.
- Para contornar recusas de política/segurança ou exigências de aprovação trocando de rota (navegador, outro conector, script ou instruções manuais) — elas valem em todas as rotas.

## Entradas
- Negócio, o que será anunciado e o resultado de negócio pretendido.
- Fatos verificados da oferta vindos do anunciante ou de fonte verificada; pedido atual (que prevalece sobre a memória de conversas anteriores).
- Canal (nomeado no pedido ou escolhido por onde a audiência está, pelo que pode ser medido e pelo custo) e, ao alterar, as configurações atuais e os resultados recentes da campanha.
- Para perguntas de como-fazer: a ajuda do conector do canal ou as páginas oficiais de ajuda da plataforma.

## Saídas
- Plano/campanha criada ou alterada pela rota do conector do canal, com resultado salvo conferido antes do relato quando a mudança é feita pelo navegador com aprovação.
- Ideias de anúncio distintas, cada uma dizendo o que há de novo e por que vale testar; criativo preparado para aprovação só depois que o anunciante escolhe uma ideia.
- Diagnóstico de performance e recomendações ligadas a um número recuperado e ao objetivo e orçamento do anunciante, distinguindo o que a evidência sustenta do que é experimento.

## Procedimento
Resumo derivado do corpo original, que prevalece em caso de divergência:
1. Começar pelo resultado de negócio e reunir os fatos que faltam da oferta, de fonte verificada (ver "Start from the business result").
2. Checar política do canal para categorias reguladas e para uso de imagem, afirmação, logo, imagem de pessoa ou texto, antes de planejar segmentação ou copy.
3. Escolher o canal e ler a guia de campanhas do conector correspondente antes de perguntar qualquer coisa ao anunciante (ver "Create and change campaigns").
4. Ao alterar campanha existente, ler antes suas configurações atuais e resultados recentes; publicar, pausar ou editar segue a guia de escrita do conector.
5. Explorar ideias de anúncio fundamentadas nos anúncios em veiculação, nos resultados e nos detalhes verificados do produto (ver "Explore ad ideas").
6. Avaliar resultados pelo resultado que cada campanha otimiza, num período significativo, e recomendar a partir da evidência (ver "Evaluate results and recommend").
7. Antes de recomendar mais gasto, considerar se oferta melhor, landing page, contato com clientes ou postagem orgânica resolveria mais barato (ver "Alternatives for better results").

## Limites e riscos
- Plataformas mudam com frequência: perguntas de como-fazer se respondem pela ajuda do conector ou pelas páginas oficiais, não por memória.
- Um anúncio público de concorrente prova apenas que ele veiculou.
- Referências a arquivos fora deste repo: o corpo cita documentos de conectores em caminhos absolutos do ambiente (`/opt/hatch/connectors/meta_ads/...`, `/opt/hatch/connectors/instagram/...` e `/opt/muse/skills/custom-connector-setup/SKILL.md`). Esses alvos NÃO estão neste repo de skills — foram preservados como estão e a ausência neste repo fica registrada aqui; as referências internas `references/*.md` da própria pasta (analysis, presentation, campaign-stages, review-and-publish, budget, creative, guided-planning, planning) existem neste repo.
- Conta conectada não é motivo para gastar nela; falha de conector não é permissão para trocar de rota em silêncio.

## Critérios de aceite
- Resultado de negócio e fatos da oferta obtidos do anunciante ou de fonte verificada, sem reutilizar orçamento, objetivo, destino, oferta, URL, ativo, ID ou estado de entrega antigos como permissão.
- Política do canal checada antes de segmentação/copy quando houver categoria regulada ou questão de uso de material.
- Guia do conector do canal lida antes de criar; configurações e resultados atuais lidos antes de alterar.
- Cada recomendação ligada a um número recuperado e ao objetivo/orçamento; mudanças de um fator por vez quando possível.
- Mudança aprovada feita pelo navegador relatada só após conferir o resultado salvo.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Não há registro, no corpo da skill, de campanha real executada com esta versão — qualquer uso futuro deve guardar a evidência (conta, campanha e resultado conferido) antes de elevar o status.

## Start from the business result

- Identify the business, what's advertised and the result the advertiser needs, such as sales, leads, bookings, messages, visits or awareness. Ask for missing facts about the offering together, and take them from the advertiser or a verified source, not from the business category, an account name or an old campaign.

- The current request overrides memory. Earlier conversations can supply stable facts, but not an old budget, objective, destination, offer, URL, season, asset, ID or delivery state, and a carried choice is a default, not permission to spend.

- Regulated categories, such as housing, employment, credit and political ads, and whether an image, claim, logo, likeness or copy can be used, follow the channel's policy, such as Meta's [safety](/opt/hatch/connectors/meta_ads/references/safety.md) guide. Check them before planning targeting or copy, classifying by what's advertised rather than who buys it.

- The channel should fit where the audience is, what can be measured there and the cost, and it's chosen first when the request doesn't name one. A connected account isn't a reason to spend there.

- Answer how-to questions from the connector's help tool or the platform's official help pages, since platforms change often.

## Create and change campaigns

<!-- instagram-ads-profile-prep-only:start -->
- When your plan for an Instagram campaign puts profile preparation first and the advertiser agrees, for example with "go ahead", start that step in the same reply: read the profile and propose the exact bio or profile-link change, following [Instagram profile preparation](/opt/hatch/connectors/instagram/references/ads-profile-prep.md). Do not ask again whether to prepare the profile.

- Before continuing with the ads, say which profile changes were applied, which remain drafts and which the advertiser makes in the Instagram app, such as pinning a post.

- Profile approval does not approve creating or starting a campaign.
<!-- instagram-ads-profile-prep-only:end -->

- A new campaign follows the channel connector's campaign guide, such as Meta's [campaign creation](/opt/hatch/connectors/meta_ads/references/campaign-creation.md), or [campaign stages](references/campaign-stages.md) when the channel has no connector. You should read it before asking the advertiser anything.

- Before changing an existing campaign, read its current settings and recent results. Publishing, pausing or editing follows the connector's write guide, such as Meta's [write operations](/opt/hatch/connectors/meta_ads/references/writes.md), or [review and publish](references/review-and-publish.md) without one.

## Explore ad ideas

- Ad ideas are possibilities, not a finished ad. Offer a few clearly different ones, new or built on an ad already running, each saying what's new and why it's worth testing.

- Ground ideas in the ads already running, their results and verified product details. When that evidence is thin, present the idea as something to try.

- Generate images only once the creative direction is clear, and ask when it isn't. Preparing creative for approval waits until the advertiser picks an idea.

## Evaluate results and recommend

- Diagnose with [performance analysis](references/analysis.md) and write the answer as [presentation](references/presentation.md) describes, judging each campaign by the result it optimizes for over a meaningful period.

- Tie each recommendation to a retrieved figure and the advertiser's goal and budget, and say which changes the evidence supports and which are experiments. Stopping unproductive spend is a valid recommendation.

- Change one factor at a time when you can. A competitor's public ad proves only that it ran.

## Available connectors

- [Meta Business Manager](/opt/hatch/connectors/meta_ads/CONNECTOR.md) for Facebook, Instagram, Messenger, Threads, WhatsApp and the Audience Network, with account and performance reads, budget estimates, creative preparation, paused creation, policy checks and Ad Library research.

<!-- instagram-ads-profile-prep-only:start -->
- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for reading the advertiser's profile and recent posts, and updating bio text and profile links for an Instagram profile-visits campaign once they approve the exact change.
<!-- instagram-ads-profile-prep-only:end -->

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills. If nothing fits, set one up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md).

## Websites

- The channel's connector is the default route for account operations. Use `browser.browse` instead only when the advertiser explicitly asks for the website for the current task and the operation is otherwise permitted. A connector failure isn't permission to switch routes silently. Public research, such as the advertiser's landing page or checkout, stays allowed.

- When a capability is unavailable, explain the limit, keep permitted reads in the connector, and give steps the advertiser can follow, grounded in the connector's help and saying what couldn't be verified.

- Policy and security refusals and approval requirements hold on every route: the browser, another connector, a script or manual instructions. Offer official recovery steps only when the service names them.

- If the ad account is unclear, ask before changing anything. When `browser.browse` makes an approved change, give it the account, the change and the approved settings, and have it check the saved result before you report it.

- [Google Ads](https://ads.google.com/) for search, YouTube and shopping, [Microsoft Advertising](https://ads.microsoft.com/) for Bing, [LinkedIn Campaign Manager](https://www.linkedin.com/campaignmanager/) for professional audiences, [TikTok Ads Manager](https://ads.tiktok.com/) for short video and [Pinterest Ads](https://ads.pinterest.com/) for visual discovery.

## Alternatives for better results

- Before recommending more spend, consider whether a better offer, landing page, customer outreach or organic posting would work more cheaply, and judge results against the advertiser's margin or target cost per result.
