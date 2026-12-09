# SKILL-HERMES-MKT-005 — Find Buying Objections

- **ID:** SKILL-HERMES-MKT-005
- **Versão:** 1.0.1 (2026-12-03)
- **Status:** TESTED (2026-12-08 — execução real com evidência registrada; ver seção Evidências e testes)
- **Fonte:** prompt nº 5 de Chase Dimond, "30 Marketing ChatGPT Prompts" (Threads, 28/11/2026) — usado só como TEMA. Método construído por pesquisa própria (fontes citadas na seção Fontes).
- **Origem:** encomenda do Felipe (2026-11-29) via Radar Skill Factory: transformar os 30 prompts em skills com método pesquisado.

## Propósito

Mapear as objeções que realmente travam a compra de um produto por uma
audiência — mineradas de evidência real (calls, reviews, suporte, "não
comprei porque"), classificadas por taxonomia, separando objeção declarada
de objeção real — e entregar, para cada uma, a resposta executável: prova,
reframe ou reversão de risco, e onde essa resposta deve aparecer (página,
FAQ, call, e-mail).

O prompt original pede "10 objeções e como lidar com cada". Esta skill
entrega as 10, mas ordenadas por frequência × poder de matar a venda, e
só aceita objeção com lastro: frase real de cliente ou hipótese rotulada.

## Quando usar

- Antes de escrever/revisar página de vendas, página de preço ou FAQ.
- Quando há tráfego/cliques mas conversão baixa sem causa técnica.
- Ao preparar script de call, sequência de e-mail de carrinho ou de
  follow-up de proposta não respondida.
- Antes de um lançamento, para montar a seção de garantia e prova.

## Quando NÃO usar

- Para "vencer" objeção com pressão, escassez falsa ou prova inventada —
  fora do método e da ética de Cialdini (uso ético é condição do framework).
- Quando o problema real é produto/preço estruturalmente errado: objeção
  mapeada que aponta defeito real vira item de produto, não de copy.
- Sem nenhuma fonte de voz do cliente disponível e sem permissão para
  rotular hipóteses — nesse caso, entregar só o plano de mineração.
- Para contornar objeção legítima de segurança, adequação ou capacidade
  de pagamento do cliente.

## Entradas

- Produto/oferta: o que é, preço e forma de cobrança, garantia atual.
- Audiência: segmento específico (idealmente a saída da SKILL-HERMES-MKT-004).
- Fontes de voz do cliente (ao menos 2 tipos, se existirem):
  calls/gravações de venda, e-mails e chats de suporte, reviews (próprias
  e de concorrentes), pesquisas de saída/abandono, motivos de cancelamento,
  respostas a "por que você não comprou?".
- Canal onde as respostas serão usadas (página, call, e-mail, anúncio).

## Saídas

1. **Mapa de objeções** (tabela): # · objeção na voz do cliente · tipo
   (taxonomia) · declarada ou real · evidência/fonte · frequência ·
   resposta · prova necessária · onde entra.
2. **Top 3–5 prioritárias** destacadas para tratamento em destaque
   (hero, seção de preço, abertura de call); restantes vão para FAQ.
3. **Plano de reversão de risco**: garantia/trial/piloto proposto, com o
   custo/risco da garantia explicitado para decisão do dono da oferta.
4. **Lacunas de prova**: provas que a resposta exige e que ainda não
   existem (depoimento específico, número, demonstração) — nunca inventadas.

## Procedimento

1. **Delimitar oferta + audiência + canal.** Objeção depende dos três:
   a mesma pessoa objeta diferente numa página e numa call.
2. **Minerar a voz do cliente.** Vasculhar as fontes nesta ordem: (a) frases
   de quem NÃO comprou (pesquisa de saída, call perdida, e-mail de recusa);
   (b) tickets e chats de suporte pré-venda; (c) reviews de concorrentes —
   o que o cliente precisou "se convencer" antes de comprar lá; (d) última
   pergunta que todo comprador faz antes de fechar, segundo quem vende [2].
   Registrar a frase LITERAL, não a paráfrase.
   *Critério:* objeção sem frase-fonte entra rotulada HIPÓTESE.
3. **Classificar cada objeção na taxonomia** (seção Método). Uma objeção
   pode ter tipo primário e secundário; registrar os dois.
4. **Separar declarada de real.** Para cada objeção declarada, perguntar:
   "se eu resolvesse isso agora, ela compraria?" Se a resposta provável é
   não, há uma objeção real por baixo (matriz na seção Método). Reclassificar
   e responder à REAL; a declarada recebe resposta curta de cortesia.
   *Critério:* "vou pensar" e "preciso falar com alguém" nunca são tomadas
   pelo valor de face sem uma sonda registrada.
5. **Pontuar e ordenar.** Frequência (quantas vezes aparece nas fontes) ×
   letalidade (mata a venda na hora ou só atrasa?). Ordenar; cortar a lista
   em 10 principais + excedentes em FAQ.
6. **Escrever a resposta de cada objeção** no padrão de 3 movimentos:
   Reconhecer (na linguagem do cliente, sem defensividade) → Reenquadrar
   (mudar a comparação: custo do problema/status quo, não só preço) →
   Provar (fato verificável, número, caso ou garantia — nunca adjetivo) [2].
   *Critério:* resposta sem prova disponível vai para "Lacunas de prova",
   não para a página com promessa vazia.
7. **Aplicar a reversão de risco nas objeções de risco.** Desenhar a
   garantia proporcional ao medo: trial sem cartão, garantia de devolução
   com prazo, piloto pago abatível, garantia de resultado com condição
   clara. Explicitar custo esperado (taxa de uso provável) para aprovação.
8. **Posicionar cada resposta.** Top 3–5 no corpo da oferta (hero/prova/
   preço/CTA conforme o tipo); demais no FAQ — FAQ de perguntas REAIS, não
   de perguntas que a empresa gostaria de receber [2].
9. **Auditar completude.** Passar o checklist universal (seção Método):
   alguma das 7 categorias ficou sem objeção E sem resposta? Se sim,
   ou minerar mais, ou registrar "sem evidência — monitorar".
10. **Entregar mapa + plano de garantia + lacunas**, com as frases-fonte
    preservadas para reuso em copy.

## Método e frameworks

### 1. Taxonomia de objeções (7 tipos)

Síntese das taxonomias das fontes [2][3], expandida com autoridade e inércia:

| Tipo | Medo central | Frases típicas | Resposta-tipo |
|---|---|---|---|
| Preço | "custa mais do que vale / do que tenho" | "tá caro", "não cabe agora" | reframe contra custo do status quo; parcelamento; ROI concreto |
| Confiança | "não sei se entregam / se é golpe" | "nunca ouvi falar de vocês" | prova social de pares semelhantes, autoridade, transparência |
| Tempo/Timing | "agora não é a hora" | "vou ver depois", "sem tempo de implantar" | custo de esperar; esforço de início mínimo; janela real |
| Encaixe (fit) | "não é pro meu caso" | "funciona pra empresa pequena?", "meu caso é diferente" | casos do mesmo perfil; critérios claros de para quem NÃO é |
| Risco | "e se der errado, eu perco" | "e se eu me arrepender?" | reversão de risco: garantia, trial, piloto |
| Status quo/Inércia | "do jeito que tá, funciona" | "já uso X", "sempre fiz assim" | custo oculto do atual; comparação de troca; migração assistida |
| Autoridade de decisão | "não decido sozinho" | "preciso falar com meu sócio/esposa/chefe" | material para o outro decisor; reunião a três; resumo de 1 página |

### 2. Objeção declarada vs. objeção real

A objeção declarada é a socialmente aceitável; a real é a que decide.
Padrões frequentes (hipóteses de sonda, não certezas):

- "Tá caro" (declarada: preço) → real comum: não viu valor (fit/valor) ou
  não confia que funcione para ela (confiança/risco).
- "Vou pensar" (declarada: timing) → real comum: uma dúvida específica
  que ela não quis expor; sonda: "o que exatamente você quer pensar —
  preço, se funciona, ou se é a hora?".
- "Preciso falar com X" (declarada: autoridade) → real comum: ELA não está
  convencida e terceirizou o não; sonda: "se fosse só você, você fecharia?".
- "Não tenho tempo" (declarada: tempo) → real comum: medo do esforço de
  implantação (fit/esforço) ou prioridade baixa porque a dor é fraca.

Regra: nunca discutir com a declarada antes de sondar a real — responder
preço com desconto quando o problema é confiança destrói margem e não vende.

### 3. Reversão de risco (risk reversal)

Garantia, trial ou piloto não são bônus: são a resposta direta à objeção
de risco — quanto mais forte a reversão, mais permissão o comprador tem
para tentar [2]. Escada de força: (1) trial gratuito sem cartão; (2)
garantia de devolução incondicional com prazo; (3) garantia condicional
de resultado ("se não atingir X fazendo Y, devolvemos"); (4) piloto/
primeira entrega com saída fácil. A garantia precisa ser crível: condição
escrita em linguagem simples, processo de acionamento visível. Garantia
que a operação não pode honrar é proibida por esta skill.

### 4. Cialdini aplicado às respostas (uso ético)

Dois princípios de Cialdini respondem diretamente a objeções [1]:

- **Prova social (Social Proof):** sob incerteza, as pessoas seguem o que
  pessoas SEMELHANTES a elas fizeram. Por isso depoimento genérico é fraco
  e caso do mesmo perfil ("anfitrião com 3 imóveis em Miami") é forte —
  é a resposta-padrão para confiança e fit [1].
- **Autoridade (Authority):** as pessoas seguem especialistas críveis e
  conhecedores; o sinal de autoridade deve vir ANTES do pedido e, de
  preferência, apresentado por terceiros (credenciais, certificações,
  imprensa, anos de experiência específicos) [1].

Os demais princípios (reciprocidade, consistência, escassez, liking,
unidade) podem apoiar a oferta, mas esta skill só os usa quando forem
verdadeiros: escassez falsa e prova fabricada são violações, não técnicas.
A própria fonte oficial ressalva o uso ético dos princípios [1].

### 5. Checklist universal de completude

Antes de fechar, confirmar resposta (na oferta ou no FAQ) para: preço ·
"funciona pro MEU caso?" · risco/"e se não der certo?" · esforço de
começo · tempo até o resultado · diferença para a alternativa atual ·
quem mais precisa aprovar. Adaptado das seis objeções universais de [2]
(preço, confiança, timing, especificidade/fit, esforço, risco).

## Fontes

1. Influence at Work (site oficial de Robert Cialdini) — "Dr. Robert
   Cialdini's Seven Principles of Persuasion": reciprocidade, escassez,
   autoridade, consistência, liking, prova social e unidade, com a
   ressalva de uso ético.
   https://www.influenceatwork.com/7-principles-of-persuasion/
2. Action Marketing Copy — "Objection Handling in Copy": as seis objeções
   universais, mineração em tickets/calls/reviews de concorrentes, estrutura
   nomear-e-responder, posicionamento na página e o princípio da reversão
   de risco.
   https://actionmarketingcopy.com/objection-handling
3. Objection Handler Copy (mega-skills, Mehul Jain, MIT) — taxonomia de
   objeções (price, ROI/value, trust, timing, effort, fit, alternatives,
   authority), padrão Acknowledge → Reframe → Proof e checklist universal.
   https://github.com/mehulrpjain/mega-skills/blob/HEAD/skills/marketing/copywriting/objection-handler-copy/SKILL.md

## Exemplo trabalhado

**Oferta:** Olympus Adventures — workbook infantil em inglês (Book 01,
"Zeus and the First Spark"), vendido por link próprio (POD) a pais.
**Audiência:** mãe/pai de criança de ~5 anos, comprando atividade sem tela.

Mineradas (exemplo ilustrativo do formato — em uso real, viriam de reviews
e suporte):

| # | Objeção (voz do cliente) | Tipo | Real? | Resposta |
|---|---|---|---|---|
| 1 | "Meu filho não fala inglês, vai travar" | Fit | real | páginas visuais com instrução mínima; caso de família brasileira usando; amostra grátis de páginas |
| 2 | "Workbook caro pra papel" | Preço | declarada → real: risco | reframe: 56 páginas de atividade vs. custo de apps/telas; garantia de devolução |
| 3 | "Ele começa e abandona na 2ª página" | Risco/Esforço | real | estrutura de progresso (a Grande Lanterna acende por etapas); prova: páginas de amostra testáveis antes |
| 4 | "Compro e nunca chega / qualidade de impressão?" | Confiança | real | explicação do POD com prazo e amostra de impressão; prova social de outros pais |
| 5 | "Preciso ver se meu parceiro concorda" | Autoridade | sonda pendente | página de resumo de 1 tela para compartilhar; FAQ "para quem é / para quem não é" |

*Reversão de risco proposta:* amostra gratuita de páginas antes da compra
+ garantia de devolução simples no prazo da plataforma.
*Lacuna de prova registrada:* depoimentos de pais reais — coletar dos
primeiros compradores antes de usar qualquer frase como prova social.

## Ferramentas e permissões

Nenhuma ferramenta externa é obrigatória: a skill trabalha sobre as fontes de voz do cliente fornecidas (calls, reviews, tickets e pesquisas coladas ou em arquivo). Acessar CRM, caixa de e-mail, plataforma de reviews ou gravações em conta do cliente é ação separada e só com autorização do dono dos dados, observada a privacidade de terceiros citados nas fontes (LGPD). Esta skill não publica copy nem altera a oferta — entrega o mapa, o plano de reversão de risco (que só entra no ar com aprovação do dono da oferta) e as lacunas de prova.

## Limites e riscos

- Objeção minerada de review de concorrente pode não se aplicar à sua
  oferta; validar contra as próprias fontes antes de priorizar.
- Desconto como resposta universal corrói margem e treina o cliente a
  objetar preço sempre; esta skill proíbe desconto como resposta-padrão.
- Sondar a objeção real em copy (sem conversa) é aproximação: usa-se a
  versão mais frequente nas fontes, não adivinhação individual.
- Garantia forte aumenta conversão E custo de reembolso; sem conta feita
  e aprovada pelo dono da oferta, a garantia não entra no ar.
- Prova social e autoridade só com material real e autorizado (LGPD/
  direito de imagem em depoimentos).

## Critérios de aceite

- [ ] 10 objeções no mapa, cada uma com tipo, frase-fonte ou rótulo HIPÓTESE.
- [ ] Toda objeção "vou pensar / falar com X / tá caro" passou pela sonda
  declarada vs. real, com o resultado registrado.
- [ ] Cada resposta segue Reconhecer → Reenquadrar → Provar; sem prova,
  está na lista de lacunas, não na copy.
- [ ] Top 3–5 posicionadas no corpo da oferta; restantes no FAQ de
  perguntas reais.
- [ ] Plano de reversão de risco com custo estimado e ponto de aprovação.
- [ ] Checklist universal de completude conferido e registrado.
- [ ] Nenhuma prova, número, depoimento ou escassez inventados.

## Evidências e testes

TESTED em 2026-12-08 pelo programa horário — mapa completo de 10 objeções da oferta real do Felipe (turnover STR Miami, pré-lançamento) minerado de 3 tipos de fontes documentadas (comunidades de hosts com caso literal, dados setoriais Hospitable/ResortCleaning, reviews de concorrentes): taxonomia de 7 tipos, sondas declarada×real registradas para 'vou pensar'/'falar com X'/'tá caro' (esta reclassificada para risco/confiança, sem desconto), respostas Reconhecer→Reenquadrar→Provar em 10/10, Top 5 posicionadas no corpo e restantes no FAQ, reversão de risco com custo (reserva US$8/turnover) e ponto de aprovação, 6 lacunas de prova sem invenção, checklist universal 7/7 com 'tempo até resultado' como sem-evidência-monitorar; QC script 14/14 — ~/workspace/skill-testing/find-buying-objections-test/REPORT.md + OBJECTIONS.md

**Changelog:** 2026-12-03 — auditoria estrutural (lote 5): adicionada a seção Ferramentas e permissões (única lacuna contra o SKILL MODE); demais seções conferidas e íntegras. Versão 1.0.0 → 1.0.1.
