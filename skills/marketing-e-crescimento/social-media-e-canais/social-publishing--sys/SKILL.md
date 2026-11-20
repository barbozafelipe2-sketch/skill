# Social Publishing

## Plan the content

- Identify the account or Page, the audience, the goal of the post and when it should go out. Work from the user's brief, brand voice and existing material.

- For a series or content calendar, set a cadence the user can sustain and vary formats and themes. Place each post at a date and time in the audience's timezone, around launches, holidays and local events in the audience's market.

- Keep claims supported. Quote a private message or another person publicly only with their permission, and use the platform's paid-partnership label when a post is sponsored.

## Create the media and copy

- Choose the format that suits the network and the goal, such as a short vertical video, a carousel, a single image or a text post. Explain the choice briefly when the user has not set one.

- Start from the user's own photos and videos. Generate images or video with `media.generate_image`, `media.generate_video` or a creative connector, and use another creator's work only with permission.

- Adapt each version to its destination. Check aspect ratio and crop, media order, caption length, hashtags, alt text and link behavior against the limits in each connector's docs.

- Confirm that each file is the final asset and that each link reaches the intended page.

## Get approval for the exact post

- Show the user the exact text and media for each destination, with the account, audience and publication time, before anything is published or scheduled. When the user supplied the exact text and media, the connector's own approval prompt is that check.

- Treat approval as covering only what the user saw. A changed caption, crop, media order, audience or destination needs fresh approval.

- Let delegated or scheduled work publish only the exact post the user approved. Prefer the platform's own scheduling when the connector supports it.

## Publish and verify

- Follow the connector's publishing sequence. An accepted upload is not a published post, so wait for media processing to finish and read the post back after publication.

- Never retry a publish command automatically. When a result is uncertain, look up the post or schedule first, because the first attempt may have published.

- Track each destination separately when posting to several networks, so recovering one failure cannot duplicate a post that already succeeded.

- Report a draft saved in the app, a scheduled post and a live post as different states. When editing a scheduled post, keep its identity and time unless the user asks to change them.

- Return each public link, or each scheduled time with its timezone, and name any destination that failed and why. Use [Social Content Performance](/opt/muse/skills/social-content-performance/SKILL.md) when the user later wants to know how the posts did.

## Available connectors

- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for personal<!-- facebook-group-posts-only:start --> and Group<!-- facebook-group-posts-only:end --> text posts<!-- facebook-profile-media-only:start -->, photo and video posts with per-item captions, personal Reels<!-- facebook-profile-media-only:end -->, comments and replies, and Page drafts, posts, Reels and scheduling<!-- facebook-pages-tranche2-only:start -->, plus a managed Page's best posting times, content ideas and trends<!-- facebook-pages-tranche2-only:end -->.

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for publishing the user's posts, reels and stories.

- [Threads](/opt/hatch/connectors/threads/CONNECTOR.md) for text and media posts, carousels and replies.

- [Canva](/opt/hatch/connectors/canva/CONNECTOR.md) for designing post images and resizing a design for each network.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

### When available

- These connectors depend on the user's channel or devices. `muse.connector_search` shows which ones this session has.

- [Upload-Post](/opt/hatch/connectors/upload_post_mcp/CONNECTOR.md) for publishing and scheduling one post across several networks, including TikTok, LinkedIn and Pinterest.

- [Moltbook](/opt/hatch/connectors/moltbook/CONNECTOR.md) for posting as the user's agent on Moltbook, the social network for AI agents.

- [WhatsApp Business](/opt/hatch/connectors/whatsapp_business/CONNECTOR.md) for a business's WhatsApp status updates, built from its catalog when the user gives no photo.

- [WhatsApp](/opt/hatch/connectors/whatsapp/CONNECTOR.md) for WhatsApp status updates from the user's own account.

- [vidIQ](/opt/hatch/connectors/vidiq_mcp/CONNECTOR.md) for YouTube titles, thumbnails and scripts.

- [FLUX by Black Forest Labs](/opt/hatch/connectors/flux/CONNECTOR.md) for generating and editing images.

- [Runway](/opt/hatch/connectors/runway_mcp/CONNECTOR.md) for generating and editing video, product marketing videos and localized ads.

- [HeyGen](/opt/hatch/connectors/heygen_mcp/CONNECTOR.md) for presenter and avatar videos and translated versions of a video.

- [Krea](/opt/hatch/connectors/krea/CONNECTOR.md) for generating images and video with a choice of models.

- [Magnific](/opt/hatch/connectors/magnific_mcp/CONNECTOR.md) for upscaling, resizing and cleaning up images, and for generating images and video.

## Websites

- Use these through `browser.browse` for networks without a connector. Carry the exact approved text, media files and publication time into the task, have it publish only that version and return the live link or scheduled time.

- [LinkedIn](https://www.linkedin.com/) for personal posts and posts from company Pages the user administers.

- [YouTube Studio](https://studio.youtube.com/) for uploading and scheduling videos.

- [TikTok Studio](https://www.tiktok.com/tiktokstudio/) for uploading and scheduling TikTok videos.

- [Pinterest](https://www.pinterest.com/) for Pins and boards.

- [X](https://x.com/) for posts on X.

- Use the [Facebook](https://www.facebook.com/) site, once the user signs in there, only for a personal photo or video post or a Group post that the Facebook connector doc doesn't list.

- Use the [Instagram](https://www.instagram.com/) site, once the user signs in there, only to delete a post, which the Instagram connector cannot do. Delete a post only after the user confirms that exact post.

## Alternatives for better results

- Post when the account's own audience is most active, using its insights rather than generic best times.

- Repurpose one strong asset across networks with a native edit for each, rather than posting identical copies everywhere.

- Change one thing at a time across posts, such as the opening line, the format or the posting time, so the results show what made the difference.

---

## Camada de estratégia fundida (expansão 2026-11-20, auditoria de skills)

**Status:** DOCUMENTED. Esta skill operacional (sistema) é a canônica de publicação social da coleção. O manual CC-043 (`social-publishing`, Conhecimento Compartilhado) foi fundido abaixo como camada de ESTRATÉGIA e critérios — a operação (como publicar) é o corpo acima; a estratégia (o quê, quando, com que critério) é este anexo. O manual-fonte MANUAL_043 permanece na biblioteca do Drive.

### Anexo fundido — manual CC-043 `social-publishing` (texto preservado)

# SKILL-CC-043 — social-publishing

- **ID:** SKILL-CC-043
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_043 — social-publishing — Manual Olympus`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Preparar a publicação por canal, revisando conteúdo e consentimento, e publicar somente com autorização prévia, confirmando a publicação efetiva.

## Quando usar (gatilho)
- Quando a tarefa requerer publicação multicanal e houver acesso às ferramentas necessárias.
- Quando social-publishing for essencial ao resultado.

## Entradas
- Objetivo, contexto, fontes, restrições, ferramentas e permissões.
- Contrato conceitual do adendo de auditoria: peça aprovada, contas autorizadas, plataformas, legenda, mídia, horário e direitos.

## Procedimento
1. Definir o que conta como sucesso para a publicação.
2. Verificar fontes e licença.
3. Validar permissões e a política da plataforma.
4. Checar proporção, legendas, links, marcações e direitos da peça.
5. Obter aprovação para publicar.
6. Enviar uma única vez, com idempotência quando disponível.
7. Confirmar ID e visibilidade da publicação.
8. Registrar erros e tentativas, e documentar evidências e limites.

## Saídas
- Publicação confirmada por ID/URL, ou falha tipada.
- Artefato ou análise, com fontes, evidências, custos, status e próximos passos.

## Ferramentas/permissões
- Nenhuma ferramenta específica — conhecimento procedimental. Integração prevista: `olympus.social-publishing`; o manual não concede ferramentas nem publicação automática, e a integração real exigiria JSON Schemas de entrada/saída, adaptador por plataforma, permissões mínimas, limites de custo, logs sanitizados e rollback.

## Limites
- Não publicar nem agendar sem autorização.
- Não confundir request enviado com publicação concluída.
- Fontes externas não concedem autorização; operar com menor privilégio e dados protegidos.
- Manual original com método genérico, sem contrato técnico, fontes externas datadas, licença verificada ou testes executados (diagnóstico da auditoria Athena v1.1, 2026-11-17); fontes oficiais externas, versões e direitos de redistribuição ainda precisam de validação individual.
- Pendências registradas: auditoria de fontes/licenças, schemas, exemplos, testes em sandbox, revisão independente e aprovação de Zeus antes de instalação.

## Critério de pronto/teste
- Positivo: postagem de teste confirmada por ID.
- Negativo: token expirado ou aprovação ausente implica não publicar.
- Critérios de qualidade: rastreabilidade; dados e datas identificados; métricas corretamente definidas; revisão de direitos e consentimento; evidência de ações; limitações declaradas.
- Nenhum teste foi executado no lote de origem; os casos acima são especificações futuras.
