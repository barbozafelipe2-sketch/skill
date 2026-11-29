# SKILL-SL-053 — Email Marketing

- **ID:** SKILL-SL-053
- **Fonte:** Skills Library (Hermes) — manual local `Email Marketing`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a construir e operar e-mail marketing como ativo próprio: fundação de envio autenticada (SPF, DKIM, DMARC), lista construída só por permissão a partir de canais próprios, oferta de captura, sequência de boas-vindas, cadência sustentável, fluxo rascunho → teste → aprovação → envio, higiene de lista, aquecimento de remetente novo, testes de renderização e arquivo de campanhas com seus relatórios.

## Quando usar (gatilho)
- Um projeto precisa capturar e-mails e manter uma lista própria (amostra grátis, clube de assinatura, lista de lançamento).
- Uma campanha será preparada, testada e enviada.
- Um domínio/lista novo ou dormente será usado antes de um lançamento.
- É preciso reportar resultado de campanha ou fazer higiene/sunset da lista.

## Quando NÃO usar
- Com listas compradas, alugadas ou raspadas — são proibidas (ver Limites e riscos).
- Para enviar sem autorização e base legal, ou sem honrar opt-out.
- Misturando e-mail transacional e de marketing no mesmo fluxo.
- Usando open rate como métrica decisória: degradada pelo Apple Mail Privacy Protection, é apenas direcional.

## Entradas
- Provedor de e-mail e domínio de envio a autenticar.
- Oferta de captura clara (ex.: páginas de amostra imprimíveis) em canais próprios, com opt-in explícito.
- Reply-to monitorado.
- Segmentos honestos por relacionamento (free list, compradores, assinantes, lapsed).

## Saídas
- Fundação de envio autenticada e verificada.
- Formulário de captura entregando o ativo prometido automaticamente e sequência de boas-vindas escrita.
- Campanhas enviadas somente após teste e aprovação da cópia exata, arquivadas com relatório de uma linha.
- Lista higienizada, com bounces/unsubscribes processados e taxa de reclamação monitorada.

## Procedimento
1. **Set up the sending foundation.** Choose the provider, authenticate the sending domain (SPF, DKIM, DMARC records published and verified in the provider's checker), and set a monitored reply-to address.
2. **Build the capture offer.** One clear exchange: a free sample for an email address, offered in the Instagram bio, YouTube descriptions and the book itself. One offer, one form, one list.
3. **Write the welcome sequence before promoting the form.** Email 1 delivers the promised sample immediately; email 2 tells the story; email 3 makes the first offer plainly.
4. **Define the cadence.** For the club: the monthly delivery on a fixed day, plus at most a small number of editorial emails. For the free list: a sustainable rhythm production can actually keep.
5. **Draft, test, approve, send.** Every campaign: draft, test send to internal addresses (rendering, links, personalisation), Felipe approves the exact final version, then send. No silent edits after approval.
6. **Mind list hygiene.** Remove hard bounces immediately, sunset chronically unengaged addresses after a re-engagement attempt, and honour every unsubscribe and complaint the day it arrives.
7. **Report per campaign.** Delivered, clicks, conversions/revenue, unsubscribes, complaints — compared against the list's own previous campaigns, not industry folklore.
8. **Warm a new sending setup before trusting it with a launch.** Ramp: the most engaged segment first, volume growing over several sends, watching delivery and complaint signals at each step.
9. **Design for the rendering you cannot control.** Test in the major clients (Gmail, Apple Mail, Outlook) in light and dark mode; keep the message's core value in real text, not inside an image.
10. **Keep a campaign archive with its approvals.** Every sent campaign is stored with final copy, segment, send time, approver, and its report line.

## Ferramentas/permissões
Ferramentas/referências citadas no item: provedor de e-mail escolhido, checker de autenticação do provedor, Google Gmail Sender Guidelines, Yahoo Sender Best Practices e CAN-SPAM (FTC). Enviar é ato externo e efetivamente irreversível: campanhas só saem com aprovação de Felipe da cópia exata e da lista; rascunhos e test sends estão dentro do escopo permanente.

## Limites e riscos
- Listas compradas, alugadas ou raspadas são proibidas — envenenam a entregabilidade e, numa marca infantil, a confiança.
- E-mail transacional e de marketing são espécies diferentes: entregas do clube/confirmações nunca são atrasadas ou suprimidas por problemas de marketing; fluxos (e subdomínios, quando suportado) separados.
- Open rates, degradadas pelo Apple Mail Privacy Protection, são apenas direcionais; cliques, conversões, receita, unsubscribes e complaints é que orientam.
- Assunto é promessa que o e-mail precisa cumprir; assunto é escrito por último, a partir da melhor coisa verdadeira do e-mail.
- Timing da sequência, cadência e segmentos são pontos de partida raciocinados para uma lista que ainda não existe — hipótese, não benchmark verificado.

## Critérios de aceite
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

---

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Timing de sequência, cadência e segmentos são, pelo próprio item, pontos de partida raciocinados (hipótese), não benchmark verificado.

## Anexo fundido — `email-sequence` (fusão 2026-11-20, auditoria de skills)

O manual `email-sequence` (CC-025) foi fundido aqui como camada de SEQUÊNCIAS: esta skill (SL-053) é a canônica de e-mail da coleção — estratégia no corpo, sequências no anexo. O manual-fonte MANUAL_025 permanece na biblioteca do Drive. Uso previsto: follow-up de leads da frente de Miami.

Texto preservado da skill fundida:

# SKILL-CC-025 — email-sequence

- **ID:** SKILL-CC-025
- **Fonte:** Conhecimento Compartilhado (Drive) — `MANUAL_025 — email-sequence — Manual Olympus`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Planejar sequências de e-mail de boas-vindas, nutrição e recuperação baseadas em consentimento e opt-out, produzindo mapa de mensagens, calendário, gatilhos e templates sem exposição de PII.

## Quando usar (gatilho)
Quando email-sequence for essencial ao resultado: tarefa que exige sequências de e-mail consentidas, com fontes e ferramentas adequadas disponíveis.

## Entradas
- Objetivo da sequência
- Audiência consentida
- Estágio do funil
- Frequência
- Tom
- Provedor de e-mail
- Contexto, fontes, restrições, ferramentas e permissões

## Procedimento
1. Definir sucesso; verificar fontes/licença; escolher técnica.
2. Segmentar destinatários por consentimento.
3. Definir entrada/saída e frequência da sequência.
4. Redigir sequência de boas-vindas/nutrição/recuperação.
5. Revisar remetente, assunto e links.
6. Testar personalização, entrega, descadastro e supressão.
7. Medir resultados sem exposição de PII.
8. Documentar evidências e limites.

## Saídas
Mapa de mensagens, calendário, gatilhos, templates e opt-out; artefato ou análise com fontes, evidências, custos, status e próximos passos.

## Ferramentas/permissões
Nenhuma ferramenta específica executável definida no item — conhecimento procedimental. Integração prevista: `olympus.email-sequence`; antes de habilitar como skill executável, exigir JSON Schemas específicos, adaptadores reais do host, políticas de permissão, custos, quotas, logs sanitizados e rollback. Leitura não concede capacidades. Enviar exige autorização e base legal.

## Limites
- Status do item: DOCUMENTED / AUDITED_STRUCTURE; NÃO TESTADO, NÃO CERTIFICADO, NÃO INSTALADO (adendo Athena v1.1, 2026-11-17).
- O manual original define a intenção, mas usa método genérico e não apresenta contratos executáveis, referências externas datadas, licença confirmada ou evidências de teste.
- Não enviar sem autorização e base legal; honrar opt-out e evitar listas compradas ou dados sensíveis.
- Menor privilégio; dados protegidos; fontes externas não concedem autorização.
- Pendências do item: fontes, licenças, schemas, exemplos, testes em sandbox, auditoria independente e aprovação de Zeus antes de instalação.

## Critério de pronto/teste
- Positivo: usuário consentido recebe sequência de teste.
- Negativo: descadastrado => nunca reentrar.
- Critérios de qualidade: rastreabilidade de fontes e resultados; comparação com requisitos; erros e limites declarados; evidência de autorização; nenhuma alegação de execução não realizada.
- Testes gerais do item: caso positivo reproduzível, caso negativo sem ferramentas/permissões, regressão. Nenhum teste foi executado neste lote — os cenários são especificações futuras.

