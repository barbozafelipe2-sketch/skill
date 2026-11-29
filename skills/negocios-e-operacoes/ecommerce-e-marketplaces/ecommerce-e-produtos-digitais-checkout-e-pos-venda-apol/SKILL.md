# SKILL-CC-REF-11 — E-commerce e produtos digitais: checkout e pós-venda (Apolo)

- **ID:** SKILL-CC-REF-11
- **Fonte:** Conhecimento Compartilhado (Drive) — `REF_APOLO_11_ECOMMERCE_E_PRODUTOS_DIGITAIS — Checkout e pós-venda (Apolo).md`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a montar e revisar um checkout e um pós-venda de produtos digitais: checkout simples com preço total visível antes do pagamento, entrega automática com confirmação clara, política de reembolso publicada e cumprida, pagamento por provedor oficial sem nunca armazenar dados de cartão, e teste de compra completa em modo de teste.

## Quando usar (gatilho)
- Ao lançar ou revisar uma loja ou a venda de um produto digital.
- Ao configurar pagamento, entrega automática e e-mail de confirmação.
- Ao definir política de reembolso/cancelamento e canal de suporte.

## Quando NÃO usar

- Como checklist jurídico fechado — o item é RASCUNHO do Apolo, não testado; a aplicação do direito de arrependimento (CDC, art. 49) ao caso concreto está marcada [verificar aplicação] no próprio item.
- Armazenando dados de cartão — pagamento só por provedor oficial (Stripe, Mercado Pago, Shopify Payments).
- Vendendo antes do teste de compra completa em modo de teste do provedor.

## Entradas
- Provedor de pagamento oficial escolhido (Stripe, Mercado Pago ou Shopify Payments).
- Preço final calculado com frete e impostos.
- Política de reembolso escrita para publicação.
- Canal de atendimento com prazo de resposta definido.

## Saídas
- Fluxo de venda testado de ponta a ponta em modo de teste, com preço total visível, confirmação e acesso entregues, política publicada e suporte com prazo definido.

## Procedimento
1. Simplificar o checkout: poucos campos e preço total (com frete e impostos) visível antes do checkout/pagamento.
2. Usar provedor de pagamento oficial (Stripe, Mercado Pago, Shopify Payments); nunca armazenar dados de cartão.
3. Configurar a entrega automática do produto digital com confirmação clara: e-mail de confirmação com acesso ao produto.
4. Publicar a política de reembolso e de cancelamento, linkada no rodapé, e cumpri-la.
5. Definir o canal de atendimento e o prazo de resposta.
6. Fazer um teste de compra completa em modo de teste do provedor antes de vender.
7. No Brasil, observar o Código de Defesa do Consumidor para compras online, incluindo o direito de arrependimento em 7 dias (art. 49 da Lei 8.078/1990) — verificando a aplicação ao caso.

## Ferramentas/permissões
- Provedor de pagamento oficial (Stripe, Mercado Pago ou Shopify Payments) e sua documentação; Código de Defesa do Consumidor (Lei 8.078/1990), art. 49 — fontes citadas no item, a verificar.

## Limites e riscos
- O item é um RASCUNHO baseado em conhecimento de treino do Apolo (Claude), 14/11/2026, não testado.
- A aplicação do direito de arrependimento de 7 dias ao caso concreto está marcada no item como [verificar aplicação].
- A hipótese "checkout com preço total visível reduz abandono" deve ser medida com funil.
- Pendência do item: checklist jurídico-operacional revisado por profissional antes de vender em escala.

## Critérios de aceite
- Checklist do item completo: preço final visível antes do checkout, e-mail de confirmação com acesso ao produto, política de reembolso publicada e linkada no rodapé, canal de atendimento com prazo definido.
- Teste de compra completa executado com sucesso no modo de teste do provedor.

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
