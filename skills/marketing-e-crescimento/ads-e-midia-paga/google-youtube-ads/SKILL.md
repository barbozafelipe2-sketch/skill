# SKILL-SL-055 — Google & YouTube Ads

- **ID:** SKILL-SL-055
- **Fonte:** Skills Library (Hermes) — manual local `Google & YouTube Ads`
- **Versão:** 1.0.2
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a capturar demanda com intenção no Google e no YouTube: tracking de conversão verificado antes do gasto, campanhas de Search estruturadas por temperatura de intenção (marca, genérica-quente, fria) com higiene contínua de termos e negativas, promoção de vídeo no YouTube julgada por qualidade de view e assinantes, link do canal ao Google Ads para remarketing first-party e reconciliação semanal contra pedidos reais.

## Quando usar (gatilho)
- Gate 2 passou e uma campanha com objetivo de compra será lançada em Search.
- Há demanda de busca por termos de compradores/leitorias a estruturar por intenção.
- Um episódio âncora com retenção orgânica será promovido no YouTube para crescer a base de assinantes.
- O canal será linkado ao Google Ads para construir audiências de remarketing desde o início.

## Quando NÃO usar
- Para campanha com objetivo de compra antes do Gate 2 — o item proíbe gasto de compra sem prova física aprovada, checkout testado e landing page no ar (ver Limites e riscos).
- Para julgar promoção de vídeo no YouTube por vendas last-click: ela é julgada por qualidade de view e assinantes (ver Limites e riscos).
- Com broad match sem manutenção contínua de negativas — com orçamento pequeno, a postura do item é começar estreito e expandir só onde um humano leu as queries reais.

## Entradas
- Gate 2 confirmado para campanhas de compra: prova física aprovada, checkout testado ponta a ponta, landing page no ar com a oferta real.
- Google tag instalada e ação de conversão Purchase criada.
- Pesquisa de demanda a partir de evidência (termos que compradores realmente usam, agrupados por intenção).
- Lista inicial de palavras negativas e separação estrita entre catálogos (infantil vs. adulto nunca se misturam).

## Saídas
- Campanhas de Search separadas por classe de intenção, cada uma com orçamento de teste e stop rule próprios.
- Log de manutenção de busca (query vista, ação, campanha, resultado na próxima revisão).
- Campanha de vídeo com scorecard próprio: engaged views, tempo médio de exibição, assinantes por 1.000 views.
- Audiências de remarketing first-party acumulando a partir dos espectadores/assinantes do canal.

## Procedimento
1. Confirm Gate 2 for any campaign with a purchase goal: physical proof approved, checkout tested end to end, landing page live with the real offer.
2. Install the Google tag on the site and checkout; create the Purchase conversion action; fire a real test order and confirm the conversion records once, with value.
3. Research search demand from evidence: the terms buyers actually use, grouped by intent (buy, compare, free — free intent is excluded for paid campaigns).
4. Build the first Search campaign: exact and phrase match core terms, one ad group per theme, responsive search ads written from the landing page's own claims, and the Gate 2-approved page as the only destination.
5. Add the starter negative list before launch: free, torrent, jobs, wholesale, and every term belonging to the wrong project.
6. Review the search terms report on a fixed cadence; promote converting queries to exact match, negate everything off-offer, and log both actions.
7. Build YouTube promotion as its own campaign type: promote the anchor episode or the strongest Short-to-episode bridge, targeted by genre channels, topics, and keywords — judged on view quality and subscriber actions, not on last-click sales.
8. Connect the YouTube channel to the Google Ads account to build remarketing audiences from viewers and subscribers for later book launches.
9. Set test budgets and stop rules in advance for both campaign types; a search ad group that spends its test budget with no conversion is restructured or paused, not fed more money.
10. Reconcile platform conversions against real checkout orders weekly; scale only what reconciles.
11. Audit the landing experience on the same cadence as the search terms. Load the destination page on a mid-range phone over a mobile connection; check that the ad's headline promise appears in the first screen, the price and format are stated, and the buy path is the tested checkout. Page changes are campaign events and get logged as such.
12. Separate brand, generic, and competitor intent into different campaigns. Brand terms defend the shelf you already own; generic terms are the growth bet; competitor terms are the most expensive and the most legally sensitive (only within the platform's trademark rules).

## Ferramentas/permissões
Ferramentas citadas no item: Google Ads, Google tag e GA4 (importação quando usada), link documentado canal YouTube ↔ Google Ads, e documentação oficial Google Ads Help, YouTube Help/Creators e Google Skillshop. Nenhum número de custo/performance é afirmado no item. O criativo de vídeo das campanhas (gancho ≤2 s, uma mensagem, um CTA, claims aprovados pelo Felipe) é produzido pela skill `anuncios-em-video` (SKILL-HERMES-VID-003); esta skill compra e gere a mídia, não produz o criativo.

## Limites e riscos
- Sem campanha de compra antes do Gate 2.
- Promoção de vídeo compra um ativo de audiência, não uma venda: é julgada por views qualificadas e assinantes, nunca por last-click sales, e suas métricas moles não tomam a disciplina de orçamento das campanhas de Search (nem vice-versa).
- Broad match sem manutenção de negativas vaza orçamento; a postura para orçamento pequeno é começar estreito e expandir só onde um humano leu as queries reais.
- Geografia e idioma são controles separados e deliberados por campanha; a landing page precisa casar com a combinação alvo.
- Hipóteses: promoção de episódios âncora reduzir custo de aquisição de assinantes vs. orgânico, e existir demanda de busca lucrativa para o workbook — ambas não provadas até campanhas próprias reconciliarem contra pedidos reais.

## Critérios de aceite
- Gate 2 confirmed before any purchase-goal campaign spends
- Google tag installed and Purchase conversion verified with a test order
- Keywords grouped by buyer intent, one theme per ad group
- Starter negative keyword list loaded before launch
- Wrong-project terms excluded (children's vs adult catalogues never mix)
- Search terms report reviewed and acted on, on a fixed cadence
- YouTube promotion judged on view quality and subscribers, not last-click sales
- Channel linked to Google Ads for first-party remarketing audiences
- Platform conversions reconciled with actual orders before scaling
- Landing page audited on mobile on the same cadence as search terms; page changes logged as campaign events
- Brand, generic, and competitor intent separated into distinct campaigns
- Budget reaches warmest intent first; colder intent capped at test scale until proven
- Video promotion reported on audience-asset metrics only (engaged views, subscribers, return viewers)

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- As hipóteses registradas em Limites e riscos (promoção de episódios âncora reduzir custo de aquisição de assinantes; existir demanda de busca lucrativa para o workbook) seguem não provadas até campanhas próprias reconciliarem contra pedidos reais.

**Changelog — auditoria 2026-12-08 (v1.0.2):** adicionada a fronteira com a SKILL-HERMES-VID-003 (criativo × compra de mídia) em Ferramentas/permissões. Método preservado.
