# SKILL-HERMES-BIZ-011 — Monetização de Produto Digital (checkout, assinatura, páginas legais, observabilidade)

- **ID:** SKILL-HERMES-BIZ-011
- **Versão:** 1.0 (2026-12-12)
- **Status:** DOCUMENTED (criada na Missão Faz Tudo — Frente E, 2026-12-12; ainda não testada em tarefa real — não é TESTED)
- **Fonte primária:** Documentação oficial da Stripe (docs.stripe.com): Checkout e assinaturas (Subscriptions with Checkout Sessions), tabela de preços incorporável (pricing table), produtos e preços (Products and Prices) e modelos de precificação recorrente; práticas oficiais das lojas de aplicativos (App Store / Google Play) quanto a bens digitais e assinaturas, conferidas como referência — a regra vigente é sempre a da loja e da data.

## Objetivo
Transformar um produto digital que funciona (contexto inicial: Hercules Hub) num produto comercial: checkout que cobra de verdade, modelo de assinatura coerente, páginas legais mínimas publicadas e observabilidade básica que mostra o funil vendendo (ou vazando). A skill prepara e verifica; publicar páginas, ativar cobrança ao vivo e mudar preço são atos do Felipe ou com aprovação dele.

## Quando usar
- Produto digital pronto ou quase pronto que precisa cobrar: definir checkout, planos e trial.
- Antes do lançamento comercial: checklist de páginas legais e de eventos do funil.
- Ao diagnosticar "tem usuário mas não tem receita": ler o funil instrumentado etapa por etapa.

## Quando NÃO usar
- Pra contabilidade, impostos ou constituição de empresa → frente financeira/jurídica própria; esta skill só aponta onde o tema aparece (ex.: coleta de imposto no checkout é configuração a validar com contador).
- Pra prometer conformidade legal: as páginas legais mínimas aqui são estrutura e checklist, não parecer jurídico — texto final de produto real deve passar por revisão profissional.
- Pra mexer em preço/cobrança de produto já no ar sem aprovação do Felipe.

## Entradas
- O produto, o público e a plataforma de venda (web própria, App Store, Google Play ou híbrido) — a plataforma decide a regra de cobrança.
- Modelo pretendido: assinatura (mensal/anual), pagamento único, freemium, trial — ou a pergunta aberta "qual modelo".
- Estado atual: o que já existe de checkout, páginas e métricas (declarar `não existe` onde não existir).

## Procedimento
### Etapa 1 — Decidir a plataforma e a regra de cobrança
1. Venda pela web própria: checkout hospedado (Stripe Checkout) com `mode: subscription` pra recorrência, produtos e preços criados no catálogo (Products and Prices) — preço é objeto separado do produto e não se edita depois de criado; cria-se um novo.
2. Venda dentro de app iOS/Android: bens e serviços digitais consumidos no app seguem, em regra, o sistema de compra da loja (App Store / Google Play) com as taxas e regras da loja; serviço consumido fora do app pode ter regra diferente. Conferir a regra vigente da loja, na fonte oficial, na data da decisão — e registrar qual regra se aplicou e por quê.
3. Nunca misturar os dois trilhos pro mesmo item sem verificar a regra da loja: é a causa clássica de rejeição em revisão de app.

### Etapa 2 — Desenhar o modelo de assinatura
1. Escolher UM modelo primário por produto: flat-rate, por assento/usuário, por uso (metered), em camadas (tiered graduated/volume) — os modelos que a Stripe documenta; modelo exótico sem necessidade declarada é achado de auditoria.
2. Definir: preço e moeda(s), ciclo (mensal/anual com desconto anual explícito), trial (duração e se exige cartão), o que acontece no fim do trial, dunning básico (retentativas automáticas de cobrança falha — ex.: Smart Retries da Stripe — e e-mail de aviso antes de cancelar por falta de pagamento).
3. Página de preços: tabela comparável dos planos (a Stripe oferece pricing table incorporável gerada no Dashboard, sem código) com o plano recomendado marcado e o preço final sem surpresa.

### Etapa 3 — Checkout que fecha
1. Fluxo mínimo: página de preços → Checkout hospedado → página de sucesso que confirma o plano e o próximo passo → portal do cliente (gerenciar/cancelar assinatura) acessível de dentro do produto.
2. Testar em modo de teste/sandbox com os cartões de teste da plataforma até o fim: compra, trial, upgrade/downgrade, cancelamento, falha de pagamento. Cobrança ao vivo só depois desse teste registrado.
3. Recibo e e-mails transacionais ligados (compra, renovação, falha) — cliente sem recibo vira chamado de suporte.

### Etapa 4 — Páginas legais mínimas (estrutura, não parecer)
Publicar e linkar no rodapé e no checkout:
1. **Termos de uso/serviço:** o que o produto é, conta e uso aceitável, plano, preço, renovação automática e como cancelar, limitação de responsabilidade nos termos que o profissional validar.
2. **Política de privacidade:** quais dados são coletados, pra quê, com quem são compartilhados (processador de pagamento, analytics), direitos do usuário e contato.
3. **Política de reembolso/cancelamento:** prazo e condição de reembolso, efeito do cancelamento (acesso até o fim do ciclo ou imediato) — escrita pra ser cumprida, não pra parecer generosa.
4. Página de contato/suporte real e identificável. Loja de app exige links funcionais pras políticas — link quebrado reprova revisão.

### Etapa 5 — Observabilidade básica
1. Eventos mínimos do funil, nomeados e registrados com data: `visitou_precos`, `iniciou_checkout`, `compra_concluida`, `trial_iniciado`, `trial_convertido`, `assinatura_cancelada`, `pagamento_falhou`. Evento sem nome estável não vira série histórica.
2. Funil semanal: visitas → checkout iniciado → compra → ativação; conversão por etapa e a maior queda apontada com número.
3. Alertas: pagamento falhando acima do normal, checkout com erro, queda abrupta de conversão. Alerta sem dono e sem limiar é decoração.
4. Receita: MRR/ARR (assinaturas), churn mensal e ticket médio — calculados da fonte de cobrança (painel da Stripe), não de planilha paralela.

### Etapa 6 — Portão de lançamento comercial
Só declarar "comercial" com: checkout testado ponta a ponta em sandbox, páginas legais publicadas e linkadas, portal do cliente acessível, eventos do funil disparando e conferidos, e aprovação do Felipe pro go-live.

## Saídas
- Decisão de plataforma/trilho de cobrança registrada com a regra oficial conferida e datada.
- Desenho do modelo de assinatura (modelo, preços, trial, dunning) e página de preços.
- Checklist de lançamento: checkout, páginas legais, portal, eventos e alertas — cada item verificado ou marcado pendente.
- Leitura semanal do funil com a maior queda e a ação sugerida.

## Critérios de aceite / QC
- [ ] Trilho de cobrança compatível com a plataforma (web × loja) verificado na fonte oficial vigente
- [ ] Compra completa executada em modo de teste, incluindo falha de pagamento e cancelamento
- [ ] Termos, privacidade e reembolso publicados, linkados no rodapé e no checkout, com revisão profissional recomendada registrada
- [ ] Eventos do funil disparando de verdade (conferidos, não só definidos)
- [ ] Nenhum preço, cobrança ao vivo ou publicação feita sem aprovação do Felipe

## Limites
- Regras de loja e de pagamento mudam: a skill manda reconferir a fonte oficial a cada decisão, nunca operar de memória.
- Páginas legais mínimas são ponto de partida estrutural — não substituem advogado/contador, especialmente com venda em mais de um país/estado.
- Observabilidade básica é funil e receita; não é BI completo nem atribuição de marketing avançada.

## Fontes
1. Stripe Docs — Subscriptions with Checkout Sessions: https://docs.stripe.com/payments/subscriptions
2. Stripe Docs — Embeddable pricing table for subscriptions: https://docs.stripe.com/payments/checkout/pricing-table?locale=en-GB
3. Stripe Docs — Manage products and prices: https://docs.stripe.com/products-prices/manage-prices
4. Stripe Docs — Recurring pricing models (usage-based, per-seat, flat-rate, tiered): https://docs.stripe.com/billing/subscriptions/usage-based-legacy/pricing-models?locale=en-GB
5. Stripe — Subscriptions pricing (Billing, Smart Retries incluídos): https://stripe.com/billing/subscriptions/pricing
6. Regras oficiais das lojas (App Store Review Guidelines e políticas do Google Play sobre pagamentos e assinaturas) — conferir a versão vigente na data de cada decisão de plataforma.

## Changelog
- **v1.0 (2026-12-12):** criação — Missão Faz Tudo, Frente E. Nasce DOCUMENTED.
