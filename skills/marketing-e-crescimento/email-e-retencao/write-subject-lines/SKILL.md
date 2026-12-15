# SKILL-HERMES-MKT-023 — Write Better Subject Lines

- **ID:** SKILL-HERMES-MKT-023
- **Versão:** 1.0.1 (2026-11-29; auditoria 2026-12-03)
- **Status:** TESTED (2026-12-09 — homologada no programa horário de testes do Felipe; evidência na seção Evidências e testes)
- **Fonte:** prompt nº 23 de Chase Dimond, "30 Marketing ChatGPT Prompts" (Threads, 28/11/2026) — usado só como TEMA. Método construído por pesquisa própria (fontes citadas na seção Fontes).
- **Origem:** encomenda do Felipe (2026-11-29) via Radar Skill Factory: transformar os 30 prompts em skills com método pesquisado.

## Propósito

Produzir linhas de assunto que mereçam a abertura **sem mentir sobre o conteúdo**
— organizadas por família (não 20 variações da mesma ideia), pareadas com preview
text, escritas para sobreviver ao truncamento mobile e prontas para teste A/B
com disciplina. O prompt original pede "20 assuntos naturais e curiosos para
este e-mail"; esta skill entrega os 20, mas classificados, cortados para mobile
e com um plano de teste — porque assunto sem teste é opinião.

## Quando usar

- Escrever assuntos para campanha, fluxo ou e-mail de vendas novo.
- Reescrever assunto de e-mail com abertura fraca (diagnosticando a causa antes).
- Montar o par assunto + preview text de qualquer envio.
- Preparar um teste A/B de assunto com hipótese e critério de vitória.

## Quando NÃO usar

- Assunto enganoso para "salvar" um e-mail fraco: assunto não corrige conteúdo,
  e assunto que não reflete a mensagem viola o CAN-SPAM [2].
- E-mail transacional (recibo, confirmação): clareza total, zero curiosidade.
- Escolher "o melhor" assunto por gosto quando há lista e volume para testar.
- Cold e-mail com truque de intimidade falsa ("Re:", "rápida pergunta" sem
  pergunta real): padrão enganoso, risco de reclamação e de filtro.

## Entradas

- O e-mail completo (ou, no mínimo, a promessa central e o CTA dele).
- Remetente (from name) que aparecerá ao lado do assunto.
- Público e relação: assinante novo, cliente, inativo; frio está fora do padrão.
- Objetivo do e-mail: clique, compra, resposta, leitura.
- Restrições: idioma, tom da marca, fatos proibidos de exagerar (prazo, estoque).
- Histórico, se houver: assuntos já usados para esse público e resultados.

## Saídas

- 20 assuntos distribuídos pelas 5 famílias (4 por família), cada um com:
  contagem de caracteres, preview text pareado e a promessa que o e-mail cumpre.
- Marcação dos 3 finalistas recomendados para teste, com a hipótese de cada um.
- Plano de teste A/B: variável única, divisão, janela, métrica e critério de vitória.
- Lista de rejeitados com o motivo (enganoso, longo demais, genérico etc.).

## Procedimento

1. **Extraia a promessa do e-mail em uma frase.** "Quem abrir vai ___." Se o
   e-mail não tem uma promessa única, devolva para reescrita (um e-mail = uma
   ideia) antes de gerar assuntos. Critério: assunto nasce do conteúdo, nunca
   o contrário.
2. **Gere por famílias, não em lista corrida** (ver Método): 4 de curiosidade
   aberta, 4 de especificidade/número, 4 de pergunta, 4 pessoais, 4 de
   benefício direto. Critério: se dois assuntos da lista são intercambiáveis
   trocando uma palavra, um deles sai.
3. **Escreva o preview text junto, como segunda frase.** O preview estende o
   assunto — acrescenta o específico que o assunto omitiu ou o segundo benefício
   — e nunca repete o assunto nem desperdiça o espaço com "ver no navegador"
   [1]. Critério: ler assunto + preview em voz alta precisa soar como um pitch
   de duas frases, não como eco.
4. **Corte para mobile primeiro.** A maior parte das aberturas é mobile (o guia
   da TextKit registra mais de 60%) e os clientes truncam: no mobile, algo como
   30–40 caracteres visíveis (Gmail ~40, Outlook ~35, Apple Mail ~35, Yahoo ~30,
   valores ilustrativos que variam por aparelho) [1]. Regras: palavra decisiva
   nos primeiros 25–30 caracteres; alvo prático ≤ 50 caracteres; assunto longo
   só se a parte visível, sozinha, já fizer sentido. Critério: simule o corte
   em 35 caracteres — se o sentido morre, reescreva.
5. **Confira o trio da caixa de entrada.** O que a pessoa vê é from name +
   assunto + preview. From name reconhecível vale mais que esperteza no assunto;
   não esconda a marca para parecer e-mail pessoal quando é marketing.
6. **Passe o filtro de honestidade.** O assunto deve refletir o conteúdo
   (exigência do CAN-SPAM [2] e das diretrizes do Google, que pedem assunto,
   cabeçalhos e nome de exibição precisos e não enganosos [3]). Proibidos:
   "Re:"/"Fwd:" sem resposta real, prêmio que não existe, prazo que não existe,
   pergunta cuja resposta o e-mail não dá. Critério: se o leitor aberto se sente
   enganado, o assunto está reprovado — mesmo que abra mais.
7. **Aplique o mito das spam words corretamente.** Não existe lista mágica de
   palavras proibidas: a Litmus documenta que filtros modernos avaliam
   reputação do remetente, autenticação e engajamento, e que palavra isolada
   não manda e-mail legítimo para o spam [4]. O que continua sendo risco real
   é o PADRÃO: CAIXA ALTA, excesso de "!!!"/"$$$", promessa extrema e enganosa
   [1][4]. Critério: não censure "grátis" se a oferta é grátis de verdade;
   censure exagero, grito e mentira.
8. **Personalize com dado real ou não personalize.** Nome, compra anterior ou
   comportamento real podem entrar; campo vazio precisa de valor padrão
   (nunca enviar "Olá, !"). Personalização que expõe vigilância ("vimos você às
   2h47") é rejeitada — deve parecer ajuda, não monitoramento [1].
9. **Selecione 3 finalistas de famílias diferentes.** Misturar famílias no teste
   compara mecanismos (curiosidade vs. especificidade), não sinônimos — é o
   contraste estrutural que produz aprendizado com menos volume.
10. **Monte o teste A/B com disciplina** (detalhes no Método): uma variável,
    divisão aleatória simultânea, janela e métrica fixadas ANTES do envio,
    vencedor só com volume e significância — nunca pelo placar das primeiras
    horas [1].
11. **Registre o resultado com contexto.** Assunto vencedor, métrica, volume,
    janela e público vão para um log simples. Sem registro, a equipe repete o
    mesmo teste (e o mesmo erro) a cada campanha.
12. **Entregue os 20 + finalistas + plano de teste + rejeitados.** Marque o que
    é fato (contagens, cortes) e o que é hipótese (qual família vai vencer).

## Método e frameworks

### As 5 famílias de assunto

1. **Curiosidade aberta** — nomeia uma lacuna que o e-mail fecha: "O erro que
   quase ninguém percebe no treino". Regra: a lacuna precisa ser real e fechada
   logo no início do e-mail; curiosidade sem entrega é clickbait.
2. **Especificidade/número** — número, nome ou detalhe concreto: "3 páginas
   novas para imprimir hoje". Especificidade sinaliza conteúdo real e sobrevive
   bem ao truncamento quando vem na frente.
3. **Pergunta** — pergunta que o leitor responde mentalmente: "Seu filho já
   contou até 20 em inglês?" Regra: o e-mail responde ou desenvolve a pergunta.
4. **Pessoal** — dado real do destinatário ou voz de pessoa, em caixa de
   frase (sentence case lê mais pessoal que Title Case): "Maria, sua amostra
   chega hoje". Regra: só com dado confiável e valor padrão definido.
5. **Direto/benefício** — a oferta sem enfeite: "Livro 01 completo: veja por
   dentro". É a família de controle: frequentemente é a que o teste precisa
   vencer antes de qualquer esperteza ser adotada.

### Assunto + preview text = uma unidade

Na caixa de entrada mobile, o preview é a segunda linha visível e funciona
como continuação do assunto [1]. Trate os dois como um texto só de ~2 frases:
o assunto cria o motivo, o preview reduz o risco ("leva 5 minutos", "sem
cadastro", "página de exemplo dentro"). Preview vazio é decisão — ruim: o
cliente puxa o início do corpo, geralmente "ver no navegador" ou saudação.

### Truncamento: projetar para o corte

Como o corte varia por cliente, aparelho e tamanho do from name [1], a técnica
não é "caber em X caracteres", e sim **front-loading**: a palavra que carrega o
sentido vai para o começo, e tudo depois do caractere ~35 é bônus. Teste de
mesa obrigatório: mostrar só os primeiros 35 caracteres e perguntar "ainda
quero abrir?".

### Filtros: o que realmente decide

Reputação de IP/domínio, autenticação (SPF/DKIM/DMARC) e engajamento dos
assinantes (abrir, responder, encaminhar vs. marcar spam e apagar sem ler)
são os fatores que a Litmus documenta como centrais [4]; o Google exige
autenticação e taxa de spam abaixo de 0,3% dos remetentes [3]. Palavras
isoladas só pesam quando a reputação já é ruim [4]. Implicação para o assunto:
o maior risco de filtro de um assunto não é uma palavra — é gerar reclamação
por enganar.

### Disciplina de teste A/B [1]

- **Uma variável por teste**: comprimento vs. comprimento, pergunta vs.
  afirmação, com vs. sem personalização. Duas mudanças = resultado inatribuível.
- **Volume antes de conclusão**: detectar 20% vs. 22% de abertura exige cerca
  de 6.510 envios por variação (significância de 5%, poder de 80%); com 1.000
  por grupo, a margem de erro (~3,6 pontos) engole diferenças pequenas [1].
  Lista pequena testa diferenças grandes ou acumula envios de fluxo.
- **Janela fixa e sem espiar**: defina a janela antes; 2–4 horas pode perder
  aberturas tardias; não declare vencedor pelo início [1].
- **Além da abertura**: aberturas são medida imperfeita (bloqueio de imagem e
  proteção de privacidade da Apple criam "aberturas" sem leitura); acompanhe
  clique, conversão, descadastro e reclamação [1]. Assunto que abre muito e
  clica pouco está atraindo a pessoa errada.

## Fontes

1. TextKit (Sarv) — Email Subject Line Best Practices & Tips: truncamento por
   cliente, front-loading mobile, personalização, urgência real e protocolo de
   teste A/B com cálculo de amostra.
   https://sarvkit.com/TextKit/guides/email-subject-line-guide/
2. FTC — CAN-SPAM Act: A Compliance Guide for Business: assunto não pode ser
   enganoso e deve refletir o conteúdo da mensagem.
   https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business
3. Google — Email sender guidelines (Gmail Help): assunto, cabeçalhos e nome de
   exibição precisos e não enganosos; autenticação e taxa de spam < 0,3%.
   https://support.google.com/a/answer/81126?sjid=17814008647326475775-NA&visit_id=638469155139619100-652497463&rd=1
4. Litmus — Why spam trigger words are a thing of the past: filtros avaliam
   reputação, autenticação e engajamento; palavras isoladas são mito.
   https://www.litmus.com/blog/why-spam-trigger-words-are-a-thing-of-the-past

## Exemplo trabalhado

Hercules Hub (app de fitness) — e-mail anunciando um plano de treino de 4
semanas para assinantes. Promessa: "começar hoje um plano pronto, sem montar
treino". Amostra por família (assunto · preview):
- Curiosidade: "O dia do plano que quase todo mundo pula" · "É justamente o
  que faz as outras sessões renderem."
- Especificidade: "4 semanas, 3 treinos por semana: seu plano" · "Montado com
  o que você já registrou no app."
- Pergunta: "Seu treino cabe em 40 minutos?" · "Este plano foi desenhado para
  caber — veja a semana 1."
- Pessoal: "Alex, sua semana 1 está pronta" · "Começa pelo treino que você
  mais repete."
- Direto: "Novo plano de 4 semanas no Hercules Hub" · "Toque para ver os
  treinos e começar hoje."
Teste: especificidade vs. direto, métrica = clique (não só abertura).

## Limites e riscos

- Nenhuma família garante abertura: assunto interage com remetente, horário,
  relação e histórico. Por isso a saída desta skill inclui teste, não veredito.
- Números de truncamento variam por cliente e aparelho [1]; são régua de
  projeto, não especificação fixa.
- Personalização com dado errado (nome trocado, compra que não houve) destrói
  mais confiança que qualquer ganho de abertura.
- Em listas pequenas, a maioria dos testes será inconclusiva: acumule dados em
  fluxos contínuos em vez de declarar vencedores por ruído.

## Ferramentas e permissões

Nenhuma ferramenta externa obrigatória: a skill trabalha sobre o e-mail, o
remetente e o histórico que o usuário fornecer. Consultar as fontes públicas
citadas (FTC, Google, Litmus) é só leitura. Enviar a campanha, disparar o
teste A/B numa plataforma de e-mail ou alterar qualquer configuração de
envio é ato externo fora desta skill — exige o pedido/aprovação do Felipe
na ferramenta própria; esta skill entrega os assuntos, os finalistas e o
plano de teste, não envia nada.

## Critérios de aceite

- [ ] 20 assuntos, 4 por família, sem duplicatas disfarçadas.
- [ ] Cada assunto com contagem, preview text pareado e promessa conferida.
- [ ] Palavra decisiva nos primeiros 25–30 caracteres dos finalistas.
- [ ] Nenhum assunto enganoso, com urgência falsa ou "Re:" falso.
- [ ] Nenhuma censura por "palavra proibida" sem padrão de exagero/engano.
- [ ] Plano A/B com variável única, volume, janela e métrica além de abertura.
- [ ] Rejeitados listados com motivo.

## Evidências e testes

TESTED em 2026-12-09 pelo programa horário — lote completo para um e-mail
real deste programa (e-mail 1 da welcome series da amostra grátis do Livro 01
"Zeus and the First Spark", Olympus Adventures): promessa em 1 frase prévia,
20 assuntos 4×5 famílias com contagem/corte 35/preview pareado conferidos por
script, personalização só comportamental (captura sem nome confiável —
passo 8), 3 finalistas de famílias diferentes com hipótese e palavra decisiva
nos primeiros 30 caracteres, plano A/B com variável única, janela fixa de 24h,
métrica primária de clique e conta de amostra da skill refeita (n=6.507 ≈
6.510 declarados), 7 rejeitados com motivo; QC script 31/31. Nenhum envio
feito — métrica real de abertura/clique segue pendente do disparo, que é ato
externo. Relatório: ~/workspace/skill-testing/write-subject-lines-test/REPORT.md
+ SUBJECTS.md. Sem espelho em skill-repo (verificado).

## Changelog da auditoria (2026-12-03)
- 2026-12-03 — Auto-auditoria lote 12 (1.0.0 → 1.0.1): ficha já era completa (ID, fontes FTC/Google/Litmus/TextKit, Quando usar/NÃO usar, Entradas, Saídas, Procedimento com critérios por passo, Limites, Critérios, Evidências); adicionada a única seção do SKILL MODE que faltava (Ferramentas e permissões). Nenhuma promoção a TESTED.
