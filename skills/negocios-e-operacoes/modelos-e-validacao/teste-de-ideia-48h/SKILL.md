# SKILL-HERMES-IDEA-001 — Teste de Ideia em 48 Horas

- **ID:** SKILL-HERMES-IDEA-001
- **Versão:** 1.0 (2026-12-04)
- **Status:** DOCUMENTED (criada a pedido do Felipe em 2026-12-04; nasce documentada — vira TESTED após o primeiro teste real de 48h executado de ponta a ponta com veredito baseado no limiar pré-definido e aprovação do Felipe)
- **Fonte:** procedimento novo do Olympus, montado sobre o pacote **Simula** (simulador enxuto de ideias em `~/workspace/your_files/simula-ideia-netlify/`, construído e testado localmente em 2026-11-11) e sobre o plano Miami do Felipe (Personal Agent Arbitrage, framework de Greg Isenberg adotado em 2026-11-14, com os nichos ranqueados e nenhuma mineração/outreach executado até aqui).

## Propósito
Tirar uma ideia de negócio do campo da opinião em **48 horas**: definir a oferta, o cliente exato e o **limiar de sucesso antes** de testar; passar pela simulação barata (Simula) como primeiro filtro; montar a sonda real mais simples possível (uma página/post/formulário + lista de outreach preparada); coletar as respostas contra o limiar pré-definido; e fechar com veredito baseado nos dados — **AVANÇA**, **AJUSTA E REPETE** ou **MATA**. Ideia morta fica registrada com o motivo, pra nunca ser re-proposta como se fosse nova.

## Quando usar (gatilho)
- Felipe traz uma ideia de negócio, nicho ou oferta e quer saber se vale — antes de construir qualquer coisa.
- Um nicho do plano Miami entra em pauta pra ser o primeiro (candidato atual: **STR/Airbnb turnover cleaning em Miami** — vender a garantia do check-in, não a faxina; US$125–175/unidade, cobrada só na 2ª reserva, conforme o ângulo Blue Ocean de 2026-11-19).
- Uma frente existente cogita uma oferta nova (produto, serviço, assinatura) com custo real de construção.

## Quando NÃO usar
- Pra construir o produto: esta skill **valida**; construir é a etapa seguinte de um AVANÇA, com escopo próprio.
- Pra ideia sem cliente identificável ou sem forma de sondar resposta real em 48h: declarar a inviabilidade do teste em vez de forçar uma versão aguada dele.
- Pra gastar em anúncio ou enviar outreach: os dois exigem aprovação expressa do Felipe (ver Travas) — sem ela, o teste para na sonda montada e na lista preparada.
- Pra re-testar ideia já morta e registrada, sem fato novo: o registro da morte é a resposta (ver Etapa 6).

## Ferramentas e permissões
- **Pacote Simula** (`~/workspace/your_files/simula-ideia-netlify/`): simulação de personas/reação à ideia via Netlify AI Gateway — filtro barato de objeções, linguagem do cliente e gatilhos de preço. Resultado de simulação é **hipótese**, nunca evidência de mercado.
- **Sonda real:** uma página/post/formulário simples (montada com as ferramentas já disponíveis) + lista de outreach preparada (quem, onde, com que mensagem) — a lista se prepara sozinha; o **envio** só com aprovação do Felipe.
- **Registro do teste:** arquivo do teste com a definição (Etapa 1), os dados coletados e o veredito (Etapa 5).
- **Permissões:** simular, montar sonda e preparar lista são internos. Gastar (anúncio, ferramenta paga) e contatar pessoas (outreach) exigem aprovação expressa do Felipe, caso a caso.

## Entradas
- **A ideia:** oferta em uma frase (o quê, pra quem, por quanto — mesmo que provisório).
- **O cliente exato:** quem compra, identificado de forma encontrável (ex.: "anfitriões de Airbnb com 2+ imóveis em Miami Beach"), não "todo mundo".
- **O contexto do Felipe:** por que esta ideia, por que agora, e o que um AVANÇA autorizaria construir.

## Saídas
- **Cartão do teste** (antes de rodar): oferta, cliente exato, métrica de sucesso e **limiar numérico** (ex.: "≥5 respostas positivas de 30 contatos" ou "≥10 cadastros no formulário em 48h"), registrado e datado — é contra ele que o veredito sai.
- **Resultado da simulação** (Simula): objeções principais, linguagem real do cliente simulado, gatilhos de preço — rotulado como hipótese.
- **Dados da sonda real:** respostas coletadas (números crus + as respostas literais mais relevantes), comparadas ao limiar.
- **Veredito:** `AVANÇA` / `AJUSTA E REPETE` (com o ajuste exato) / `MATA` (com o motivo) — sempre com os dados ao lado.
- **Registro permanente** do teste e do veredito (memória do dia + arquivo do teste); ideia morta entra na lista de mortas com o motivo.

## Procedimento
### Etapa 1 — Definir antes de testar (hora 0–4)
1. Escrever a oferta em uma frase e o cliente exato, de forma encontrável.
2. Escolher **uma** métrica de sucesso e fixar o **limiar numérico** dela, com o prazo de 48h.
3. Registrar o cartão do teste (oferta, cliente, métrica, limiar, data/hora de início) **antes** de qualquer simulação ou sonda. Limiar definido depois não existe.

### Etapa 2 — Simulação barata (Simula)
1. Rodar a ideia no Simula (personas do cliente exato) e coletar: objeções dominantes, linguagem que o cliente usa, reação ao preço proposto.
2. Usar a simulação pra **afiar a sonda** (texto da página, preço de teste, ângulo) — nunca como veredito: simulador não compra nada.

### Etapa 3 — Montar a sonda real mais simples
1. Construir o mínimo que gera resposta real: uma página/post/formulário com a oferta e um único chamado (cadastrar, responder, pedir orçamento).
2. Preparar a lista de outreach: alvos concretos do cliente exato + a mensagem, prontos pra envio.
3. **Parar e pedir a aprovação do Felipe** pra: (a) publicar a sonda, se ela for pública; (b) enviar o outreach; (c) qualquer gasto. Sem aprovação, o teste entrega o cartão + simulação + sonda montada e aguarda.

### Etapa 4 — Coletar contra o relógio (até a hora 48)
1. Coletar as respostas no prazo: cadastros, respostas, pedidos — números crus, sem curadoria otimista.
2. Registrar também o denominador (quantos viram/receberam) — taxa sem denominador não é dado.
3. Não mover o limiar, não estender o prazo "só mais um dia", não trocar a métrica no meio: qualquer mudança dessas encerra este teste e abre outro, registrado como outro.

### Etapa 5 — Veredito pelos dados
1. Comparar o número coletado com o limiar do cartão: atingiu = **AVANÇA**; chegou perto com um gargalo identificável e corrigível = **AJUSTA E REPETE** (com o ajuste exato escrito); ficou longe ou o denominador desmente o interesse = **MATA**.
2. Apresentar ao Felipe: os dados crus, a comparação com o limiar e o veredito — a palavra final sobre agir no veredito é dele.

### Etapa 6 — Registrar pra não repetir
1. Gravar o registro completo do teste (cartão, simulação, dados, veredito) e a entrada na memória do dia.
2. Ideia morta: registrar o motivo em uma frase pesquisável — ela não volta a ser proposta sem um fato novo declarado.

## Travas (invioláveis)
- **Limiar antes, nunca depois:** métrica e número são fixados na Etapa 1 e não se movem na Etapa 4/5 por nenhum motivo — mover o limiar é fraudar o teste.
- **Sem gasto sem aprovação:** anúncio, ferramenta paga ou qualquer custo do teste exige o ok expresso do Felipe antes.
- **Sem outreach sem aprovação:** a lista e a mensagem se preparam; o envio, só com o ok expresso dele. Nenhuma mensagem sai em nome do Felipe por esta skill sem isso.
- **Simulação não é mercado:** resultado do Simula orienta a sonda; veredito só sai de resposta real comparada ao limiar.
- **Morta é morta:** ideia com veredito MATA registrado não é re-proposta nem re-testada sem fato novo declarado — e o fato novo entra no cartão do novo teste.

## Checklist do teste
- [ ] Oferta em uma frase e cliente exato, encontrável
- [ ] Métrica única e limiar numérico registrados e datados ANTES de simular/sondar
- [ ] Simulação rodada e rotulada como hipótese (objeções, linguagem, preço)
- [ ] Sonda mínima montada (página/post/formulário com um único chamado)
- [ ] Lista de outreach preparada; envios e gastos só com aprovações registradas
- [ ] Dados coletados com denominador, dentro das 48h, sem mover limiar/prazo/métrica
- [ ] Veredito emitido contra o limiar, com os dados crus ao lado
- [ ] Registro permanente gravado (e, se MATA, o motivo pesquisável)

## Critérios de aceite
- Todo teste termina com veredito rastreável ao cartão: limiar pré-registrado × número real coletado.
- Zero gastos e zero outreach sem aprovação registrada do Felipe.
- Zero ideias mortas re-propostas sem fato novo declarado.

## Limites
- **48h mede interesse inicial, não negócio:** AVANÇA significa "vale construir a próxima etapa", não "vai dar certo" — retenção, margem e operação se provam depois, em testes próprios.
- **Amostra pequena mente nos dois sentidos:** 30 contatos podem matar uma ideia boa de nicho estreito ou inflar uma ruim com amigos gentis — o veredito carrega o tamanho e a origem da amostra, sempre.
- **A sonda depende de canais que o Felipe ainda não tem:** sem audiência própria, o denominador vem de outreach aprovado — teste sem aprovação de outreach é teste de simulação + sonda montada, e o veredito fica limitado a isso, declarado.
- **O Simula usa o AI Gateway do Netlify:** sem deploy ativo/créditos na conta, a Etapa 2 não roda — registrar a indisponibilidade e seguir com a sonda, sem fingir simulação.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** o primeiro teste real completar o ciclo — cartão com limiar pré-registrado, simulação (ou indisponibilidade registrada), sonda montada, dados coletados contra o limiar (ou a parada declarada na falta de aprovação de outreach/gasto) e veredito emitido e registrado — com o veredito do Felipe sobre o processo. Candidato natural: o nicho de STR/Airbnb turnover cleaning de Miami.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Pacote Simula** (`~/workspace/your_files/simula-ideia-netlify/`): simulador enxuto estilo MiroFish construído pelo Hermes e testado localmente com gateway mockado em 2026-11-11 (4 funções aprovadas, incluindo a degradação graciosa sem gateway ativo) — a ferramenta da Etapa 2. A lição do MiroFish original vale aqui: simulação testa objeções e linguagem, não prevê mercado (sem backtest publicado).
2. **Plano Miami / Personal Agent Arbitrage (memória do Olympus, 2026-11-14 e 2026-11-19):** framework de Greg Isenberg adotado pelo Felipe, com as correções dele (sem foco em coisas de brasileiros; night nurse não é o nicho presumido) e o ranking de nichos — STR/Airbnb turnover cleaning nº 1, com o ângulo Blue Ocean de vender a garantia do check-in (US$125–175/unidade, cobrada só na 2ª reserva) — e a decisão pendente que esta skill destrava: confirmar o nicho inicial com dados.

## Changelog
- **v1.0 (2026-12-04):** criação da skill — uma das cinco aprovadas pelo Felipe em 2026-12-04 ("As 5"). Nasce DOCUMENTED.
