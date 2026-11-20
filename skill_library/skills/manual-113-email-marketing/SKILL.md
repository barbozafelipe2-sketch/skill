---
name: manual-113-email-marketing
description: "Manual interno Olympus: Email Marketing. Status DOCUMENTED; direitos comerciais não verificados."
---

> Fonte: https://drive.google.com/file/d/17KWVTI_IjEvQkNpkEA6T6oD3u0cNafnh/view. Uso interno; licença de revenda e testes operacionais pendentes. Não executar scripts automaticamente.

# Email Marketing

## Why it matters

Instagram and YouTube are rented — reach can be throttled overnight — but an email list is an owned asset that reaches families directly: for Olympus Adventures it is the delivery mechanism of the subscription club itself (monthly bonus pages arrive by email) and the sales channel for the print book. For Blue Blood, it is the list that a book launch will one day be announced to. Email also fails silently: a badly built list gets no warning — it gets filtered to spam and stops existing as a channel. Hermes drafts, sequences and reports email work for Felipe, so the non-negotiables — permission, authentication, deliverability, approval before sending — have to be procedural, not remembered.

## Core principles

- **Permission is the list.** Subscribers come from Felipe's own channels and offers (a free sample on Instagram, the channel page on YouTube) with an explicit opt-in. Purchased, rented or scraped lists are prohibited — they poison deliverability and, for a children's brand, trust.
- **Deliverability is technical before it is creative.** Since February 2024, Google and Yahoo enforce published bulk-sender requirements: SPF, DKIM and DMARC authentication, one-click unsubscribe in marketing mail, and spam-complaint rates kept below the ceiling Google publishes in its sender guidelines. No subject line rescues unauthenticated mail.
- **The list is built before it is needed.** The welcome sequence that runs all year is what makes launch email work.
- **Transactional and marketing mail are different species.** Order confirmations and club deliveries (the platform layer sends these automatically) must never be delayed or suppressed by marketing problems — keep the streams, and where the provider supports it the subdomains, separate.
- **Segment by relationship, not by data you don't have.** Buyers vs free-list, subscribers vs lapsed: three honest segments beat twenty imaginary personas.
- **Measure what email actually did.** Clicks and conversions are signals; open rates, degraded by Apple Mail Privacy Protection, are directional only. Revenue per campaign and unsubscribe/complaint rates steer.
- **Sending is an external, effectively irreversible act.** Campaigns go out only with Felipe's approval of the exact copy and list; drafts and test sends are inside standing scope.
- **Every email must survive being the first one a person sees.** Lists are not read in sequence by real humans — a subscriber joins mid-story, opens one email in five, and judges the project by whichever they open. Each campaign stands alone: it says what the project is, delivers its value in the email itself, and makes one ask. Sequence logic is for design; standalone clarity is for readers.
- **The subject line is a promise the email must keep.** A subject that over-promises buys one open and spends trust the list cannot spare — for a small owned list, trust is the entire asset. Write the subject after the email, describing its best true thing.
- **Reply-ability is a feature, not a risk.** A real monitored reply-to and an invitation to answer turn broadcasts into conversations; for a small list, replies are the highest-quality signal available — they carry objections, requests, and the exact words subscribers use, which become next month's copy.

## Step-by-step playbook

1. **Set up the sending foundation.** Choose the provider, authenticate the sending domain (SPF, DKIM, DMARC records published and verified in the provider's checker), and set a monitored reply-to address.
2. **Build the capture offer.** One clear exchange: a free sample (e.g. printable OA sample pages) for an email address, offered in the Instagram bio, YouTube descriptions and the book itself. One offer, one form, one list.
3. **Write the welcome sequence before promoting the form.** Email 1 delivers the promised sample immediately; email 2 tells the story (what Olympus Adventures is, who the characters are); email 3 makes the first offer (print book or club) plainly.
4. **Define the cadence.** For the club: the monthly delivery on a fixed day, plus at most a small number of editorial emails. For the free list: a sustainable rhythm (e.g. twice monthly) that production can actually keep.
5. **Draft, test, approve, send.** Every campaign: draft, test send to internal addresses (rendering, links, personalisation), Felipe approves the exact final version, then send. No silent edits after approval.
6. **Mind list hygiene.** Remove hard bounces immediately (providers automate this), sunset chronically unengaged addresses after a re-engagement attempt, and honour every unsubscribe and complaint the day it arrives.
7. **Report per campaign.** Delivered, clicks, conversions/revenue, unsubscribes, complaints — compared against the list's own previous campaigns, not industry folklore.
8. **Warm a new sending setup before trusting it with a launch.** A fresh domain or a long-dormant list that suddenly mails everyone at full volume is exactly the pattern filters punish. Ramp: the most engaged segment first, volume growing over several sends, watching delivery and complaint signals at each step. The launch email is the worst possible first send — by launch day, the list should already know the sender's name and rhythm.
9. **Design for the rendering you cannot control.** Test in the major clients (Gmail, Apple Mail, Outlook) in light and dark mode; keep the message's core value in real text, not inside an image, because images are blocked by default in several clients. If the email is empty with images off, it is broken, whatever the design tool previewed.
10. **Keep a campaign archive with its approvals.** Every sent campaign is stored with final copy, segment, send time, approver, and its report line. When a subscriber asks "what did you send me?", or a result needs explaining months later, the archive answers — memory and provider dashboards with expiring data do not.

## Checklist

- Sending domain authenticated: SPF, DKIM, DMARC published and verified
- List built only from owned channels with explicit opt-in; no purchased data
- Capture offer live and delivering the promised asset automatically
- Welcome sequence written (deliver → story → offer) before promotion starts
- Transactional and marketing streams separated
- Campaign workflow enforced: draft → test send → Felipe approval → send
- Hard bounces and unsubscribes processed; complaint rate monitored against the published ceiling
- Per-campaign report recorded (clicks, conversions, unsubscribes, complaints)
- Each campaign readable standalone (project named, value in the email, one ask)
- Subject line written last, promising only what the email delivers
- Reply-to monitored; replies logged and mined for subscriber language
- New/dormant sending ramped (engaged segment first) before any launch send
- Rendering tested in major clients, dark mode included; core value in real text, not images
- Sent campaigns archived with final copy, segment, approval, and report line

## Worked example

Olympus Adventures email is designed in Felipe's three layers. Capture: the Instagram page and YouTube channel offer free printable sample pages; the form feeds a single list owned by the project, segmented only by behaviour (free list, print buyers, club subscribers). The platform layer owns everything deterministic: the sample is delivered instantly on signup, club charges trigger the monthly bonus-page delivery email on the 1st, and failed-payment notices run automatically. The agent layer does judgment work: Hermes drafts the welcome sequence and the monthly parent email (how to use this month's pages), prepares each campaign with test sends, and reports results. Felipe's layer is the send button: no campaign leaves without his approval of the final copy. Blue Blood reuses the skeleton later: capture via a free archive-style story, a welcome sequence introducing 2193 and the anomaly files, and a warm, permission-based list long before Herança da Terra has a launch date.

**Variation — the launch-day send, done right and wrong.** Wrong first: a list built quietly for months, mailed nothing, then receives a launch announcement as its first real campaign — half the addresses have forgotten opting in, complaints spike, the sender's reputation dips exactly when the second and third launch emails need to land. The playbook's version: the list has received the regular rhythm all along (story emails, anomaly files, the welcome sequence long finished), so launch week is just the cadence with bigger news — email one announces with the founding terms, email two carries proof and answers objections, email three closes the founding window honestly. Deliverability holds because nothing about the sending pattern changed except the content's stakes; conversion holds because the audience was warmed by months of kept promises rather than one loud ask.

## Templates & cheat sheet

**Welcome sequence (3 emails)**
- E1 (immediate): deliver the promised asset; one line on what to expect and how often
- E2 (day 2–3): the story — who, what world, why it exists; link to the best free content
- E3 (day 5–7): the first offer, stated plainly, with the honest reason to buy now vs later

**Pre-send check**
- Subject and preview text set
- From name recognisable (the project name)
- All links clicked in the test send
- Unsubscribe link and physical address present (CAN-SPAM requirement)
- Segment correct (buyers excluded from first-purchase offers, etc.)
- Approval recorded before scheduling

**Authentication record (fill once, verify quarterly)**
- SPF record published and verified in the provider checker
- DKIM signing on for the sending domain
- DMARC policy at least p=none, moving to quarantine/reject once stable

**Campaign report (one line each)**
- Sent / Delivered / Clicks / Conversions / Revenue / Unsubscribes / Complaints

**Editorial email (skeleton for the monthly parent email)**
- Subject: this month's concrete thing (a page, a character, a question answered)
- Opening: one line connecting to last month (continuity the child feels)
- Body: what arrived / what to do with it (the month's pages, one usage tip)
- One link: the delivery or the product page — never a link farm
- Closing: what comes next month, in one line (the cadence made visible)
- P.S.: one genuine question inviting a reply

**Sunset rule (template)**
- No click and no tracked engagement for ___ months → re-engagement email ("still want these?")
- No response → move to suppressed segment; never delete silently (keep the record)
- Any complaint or unsubscribe at any point → out immediately, no sunset flow applies

## Common mistakes

- Buying or borrowing a list "to get started" — the fastest way to be filtered everywhere, permanently.
- Mailing from an unauthenticated domain, or from a free webmail address, and blaming the copy for spam placement.
- Building the form before the welcome sequence, so the first subscribers meet silence.
- Mixing club delivery mail with promotional blasts, so a complaint problem interrupts paid deliveries.
- Steering by open rates that Apple Mail Privacy Protection has made unreliable.
- Letting the list go cold for months, then mailing a launch announcement to addresses that no longer remember opting in.
- Writing subject lines that promise what the email doesn't contain — one open bought with the list's trust. Fix: subject written last, from the email's best true claim
- Putting the message inside images that half the clients block by default. Fix: core value in real text; the email must make sense with images off
- Editing an approved campaign silently after sign-off. Fix: any change after approval returns the campaign to draft status and is re-approved — the approval covers exact copy, not a vibe

## Going deeper

**Deliverability is a reputation with three audiences.** The mailbox providers score the domain, the sending IP/provider, and the content's engagement history simultaneously. A small list's practical defence is boring consistency: authenticated domain, steady cadence, engaged segments first, complaints treated as emergencies. One purchased-list incident or one cold blast to a stale list can spend reputation that takes months of clean sending to rebuild — which is why the foundation steps precede any creative ambition in this playbook.

**The list as canon for the audience's language.** Subscriber replies and the questions parents ask are the most precise market research the project owns: they name the benefit in the buyer's words ("something screen-free for the car"), surface objections before they cost sales, and reveal which content is actually used. Route them into the copy process deliberately — a monthly read of the reply inbox is a step in the campaign SOP, not a courtesy.

**Edge case — children on the list.** A children's brand must expect some signups to be children despite parent-facing copy. The design response: offers and copy addressed to the adult, no data collected beyond the email itself, and capture placements on parent surfaces. This is both an ethical line for the project and a legal-risk reduction; where a signup is plainly a child's, the honest segments (buyers vs. free list) still describe relationships, never children's profiles.

**Plain text is a deliverability and trust instrument.** A proportion of every audience reads in text-only or images-off contexts by default, and mailbox filters read the HTML-to-text balance as a signal. The practical craft: write the email so the plain-text version is a complete, well-formatted letter — real line breaks, links spelled out where they matter, no meaning carried by a banner image — and let the HTML version be that letter, dressed. Campaigns built image-first and auto-converted to text ship a garbled shadow of themselves to exactly the readers most likely to be long-term subscribers. Testing the text rendering is one line in the campaign checklist, and it is the line that protects the oldest, most valuable segment of the list.

## Sources

- Google Gmail Sender Guidelines and the Google/Yahoo bulk sender requirements (official Google documentation — authentication, one-click unsubscribe and the published spam-rate ceiling; verify current text in the docs).
- Yahoo Sender Best Practices (official Yahoo/AOL sender hub documentation).
- *CAN-SPAM Act: A Compliance Guide for Business* — US Federal Trade Commission, official guidance (identification, unsubscribe and address requirements).
- *Permission Marketing* — Seth Godin (permission as the asset underlying list value).
- Apple Mail Privacy Protection (announced by Apple with iOS 15) — the documented reason open rates are unreliable as a primary metric.

## Tested vs hypothesis

- **Tested / established:** the Google/Yahoo sender requirements, CAN-SPAM obligations and the Apple MPP effect on open rates are documented by their publishers as cited above; permission-only list building is both an ethical rule of Felipe's and a deliverability necessity. The three-layer division (platform sends, agents draft, Felipe approves sends) is Felipe's established operating design, already applied to his other external communications.
- **Hypothesis:** the specific welcome-sequence timing, campaign cadence and segment definitions above are reasoned starting points for a list that does not yet exist; conversion performance of the sample-pages offer on Felipe's channels is unproven until the capture page runs and the first campaigns report real numbers. No industry benchmark rates are quoted, because none has been verified for this audience.


---

## Adendo de auditoria e padronização — Athena — 2026-11-17

**Manual:** MANUAL_113  
**Status:** DOCUMENTADO / AUDITADO — NÃO TESTADO / NÃO CERTIFICADO.  
**Origem:** parecer de auditoria registrado em comentário do arquivo original no Google Drive.  
**Escopo:** adendo documental, sem substituir o manual, executar ferramentas, instalar skill ou afirmar validação em produção.

### Ajustes específicos recomendados

Registrar opt-in verificável, origem/finalidade da lista, SPF/DKIM/DMARC, unsubscribe, supressão, políticas anti-spam e limites; separar rascunho de envio autorizado.

### Teste de aceite a executar

Contato com opt-out não recebe campanha; domínio não autenticado bloqueia disparo massivo.

**Critério de evidência:** registrar entradas, saídas, resultado observado, logs, data, responsável e artefato verificável; ausência de evidência implica **NOT VERIFIED**, não aprovação.

### Pendências para certificação operacional

- Especificar schemas de entrada e saída, validação, erros, limites, permissões e critérios de aceite.
- Revalidar fontes oficiais com datas e distinguir regras atuais de hipóteses e decisões anteriores.
- Verificar consentimento, privacidade, licenças, políticas aplicáveis e segregação de públicos.
- Executar testes em sandbox, documentar evidências e obter revisão independente.
- Exigir autorização explícita antes de publicação, contratação, despesas ou ações irreversíveis.
- Preservar histórico, original e aprovação do proprietário; resultados históricos citados no manual exigem evidência própria antes de serem tratados como certificados.
