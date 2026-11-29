# SKILL-SL-025 — Social Analytics & Insights

- **ID:** SKILL-SL-025
- **Fonte:** Skills Library (Hermes) — manual local `Social Analytics & Insights`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Decide what to make next from a small set of decision-grade signals per platform — watch time and sends/shares on Instagram, watch time and click-through rate on YouTube, completion on short formats everywhere — reviewed on a fixed rhythm, instead of drowning in vanity numbers.

## Quando usar (gatilho)
- Weekly review (Insights per platform plus Account Status), monthly product-level roll-up, formal checkpoints (e.g., after post 6 of a launch month), and whenever a format is a candidate for repair, scaling, or retirement.

## Quando NÃO usar
- Não comparar um post com números de outro canal, nem fora da sua família de formato e da baseline do próprio canal.
- Não matar formato nem mudar cadência com baseline provisória (menos de dez posts) ou no canal novo em variação zero-baseline, antes de o bloco inicial se completar.
- Não tratar leitura inicial como lei, nem usar benchmark externo como limiar — para esses canais não existe benchmark externo confiável; todo limiar é baseline interna.
- Não usar analytics da plataforma como prova de que um post causou uma venda, nem reescrever a estratégia diante de uma mudança brusca em todos os posts sem antes checar a documentação da plataforma.

## Entradas
- Platform Insights/Analytics (Instagram Insights, YouTube Analytics, TikTok analytics) and Account Status; the calendar row for each post (link, format, hook type, and the hypothesis it tests, logged at publication); the channel's own baseline split by format family.

## Saídas
- Per-channel baselines by format family; a test log (Date | Post | Variable changed | Hypothesis | 72h result | Verdict: keep / kill / retest); a weekly review one-pager (Channel | Best post + signal | Worst post + signal | Account Status checked | One calendar change); a monthly product roll-up answering the money question per channel.

## Procedimento
1. Set the baseline: for each channel, record the last ten posts' watch time, sends/shares, and follows gained, split by format family. Parameter: with fewer than ten posts, use all of them and mark the baseline provisional — a provisional baseline can rank formats but cannot support kill decisions.
2. Instrument every new post at publication: link, format, hook type, and the hypothesis it tests, logged on the calendar row. Quality check: the hypothesis must be falsifiable in one line — "parents will send this demo to another parent" can be wrong; "this post will do well" cannot. If it cannot fail, rewrite it before the post ships.
3. Read in windows: first hours (hook performance), 48–72 hours (distribution and shares), 7 days (settled verdict). Don't judge a post on its first hour alone — except the hook, which the first window does judge. Decision point at each window: the first-hours read may only trigger a hook note, never a takedown or re-edit; the 72-hour read may reorder upcoming slots; only the 7-day verdict may retire a format or change cadence.
4. Run the weekly review: Insights per platform plus Account Status; name the top two and bottom two posts and the one signal that explains each. Explain with the signal ladder, in order: reach failure points to distribution or account health; reached but not watched points to the hook; watched but not sent points to usefulness to others.
5. Convert findings into calendar changes: more of the winning format, a repaired hook pattern, a retired segment — each as an explicit next slot, not a vibe. Write the change as a slot with a date ("more demos" becomes a named demo in a named week).
6. Monthly, roll up to the product: episode-to-Short referral on Blue Blood, demo-to-product-page movement on Olympus Adventures, profile-to-form movement on Hercules Hub. The roll-up asks one question per channel: did attention move one rung closer to money this month? A channel can win every engagement signal and still fail the roll-up — a finding that outranks the others.
7. Archive dead metrics: anything the team hasn't acted on in a month leaves the review template. Archiving is reversible and recorded: note which metric left, when, and what would bring it back.

## Ferramentas/permissões
- Instagram Insights, YouTube Analytics, TikTok analytics, Meta Business Account Status documentation. Signal ladder: Reach → Watch time → Sends/Shares → Follows → Clicks → Sales.

## Limites e riscos
- Compare like with like: a post is judged against its channel's own recent baseline and its format family, never against another channel's numbers. Health before growth: a restricted account makes every other metric a lie — check Account Status first on any sudden reach collapse.
- One variable per test (hook, cover, length, posting day): change one and keep the rest, or the result teaches nothing. The median post is the channel; the outlier is a question — plan around a format family's typical performance and investigate outliers separately.
- Small samples, humble conclusions: early reads are directional, never laws. No trustworthy external benchmark exists for a pre-launch children's workbook account or a pilot fiction channel — every threshold is an internal baseline built from the accounts' own first posts, not an industry number.
- A brand-new channel runs the zero-baseline variation: the first block of posts is published explicitly as baseline-building, with hypotheses written but verdicts suspended — no format killed, no cadence changed, until the block completes; reviews are limited to health checks and craft observations.
- Platform analytics show correlation inside the platform; they cannot prove a given post caused a given sale. Triangulate with product-side facts (checkout completion, buyer questions, which post new followers mention). A sudden step-change across every post at once is more likely a metric redefinition than a revelation — check the platform's documentation before rewriting strategy.

## Critérios de aceite
- Baselines recorded per channel and format family; every post logged with format, hook, and hypothesis; reads done at first-hours, 72-hour, and 7-day windows.
- Weekly Insights and Account Status review completed; top and bottom posts each explained by one named signal; findings converted into explicit calendar changes; monthly product-level roll-up done.
- Baselines under ten posts marked provisional; every hypothesis in one falsifiable line pre-publication; each window's read limited to permitted decisions; bottom posts diagnosed by signal-ladder rung; monthly roll-up answered the money question.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios de aceite acima são propostos pelo manual de origem, não executados nesta auditoria.
