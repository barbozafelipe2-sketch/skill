# SKILL-HERMES-MKT-022 — Create an Email Sequence

- **ID:** SKILL-HERMES-MKT-022
- **Versão:** 1.0.1 (2026-12-03)
- **Status:** TESTED (2026-12-08 — executada numa tarefa real com evidência registrada; ver Evidências e testes)
- **Fonte:** prompt nº 22 de Chase Dimond, "30 Marketing ChatGPT Prompts" (Threads, 28/11/2026) — usado só como TEMA. Método construído por pesquisa própria (fontes citadas na seção Fontes).
- **Origem:** encomenda do Felipe (2026-11-29) via Radar Skill Factory: transformar os 30 prompts em skills com método pesquisado.

## Propósito

Construir uma sequência de e-mails completa — não uma coleção de e-mails soltos —
em que cada mensagem tem **uma função** dentro de um arco (valor → prova → oferta
→ urgência honesta), um gatilho e uma cadência definidos pelo momento do ciclo de
vida do destinatário, e uma base de entregabilidade verificada antes da escrita.
O prompt original pede "[número] e-mails para [oferta], com assuntos, ângulos,
valor e CTAs"; esta skill entrega isso **mais** o que decide se a sequência
funciona: tipo de fluxo, condição de saída, espaçamento e conformidade.

## Quando usar

- Criar welcome series, sequência de lançamento, onboarding ou nutrição.
- Criar fluxo de abandono (browse ou carrinho/checkout), pós-compra ou winback.
- Revisar uma sequência existente que manda e-mails sem função clara ou sem saída.
- Planejar a sequência antes de escrever qualquer e-mail individual (para um
  e-mail de vendas isolado, usar SKILL-HERMES-MKT-024; para assuntos isolados,
  SKILL-HERMES-MKT-023).

## Quando NÃO usar

- Campanha avulsa de data única (broadcast): é uma mensagem, não um fluxo.
- Cold e-mail para quem nunca deu permissão: regime distinto, de alto risco para
  o domínio — não usar esta skill para "sequência fria" em lista comprada.
- Operação ampla da lista (captura, higiene, sunset, aquecimento): é o escopo da
  skill vizinha `email-marketing`; aqui o foco é desenhar a sequência.
- Enviar de fato: esta skill produz o plano e os textos; o envio exige a
  plataforma, a lista e a aprovação do responsável.

## Entradas

- Oferta: o que é, preço/condição, para quem, prazo real (se houver).
- Tipo de sequência pretendido ou evento que a dispara (inscrição, visita a
  produto, checkout iniciado, compra, inatividade).
- Número de e-mails pedido (se vier fixo, respeitar; se não, propor pelo tipo).
- Público e estágio: assinante novo, comprador de primeira vez, recorrente, inativo.
- Prova disponível e verificável: depoimentos, números, casos — sem prova real,
  registrar "sem prova" e não inventar.
- Plataforma de envio e estado da autenticação do domínio (SPF/DKIM/DMARC).
- Restrições: idioma, tom, jurisdição dos destinatários (EUA, UE, Brasil).

## Saídas

- Mapa da sequência em tabela: nº, função, gatilho/atraso, assunto + preview text,
  ângulo, valor entregue, CTA único, condição de saída.
- Texto completo de cada e-mail (assunto, preview, corpo, CTA).
- Checklist de entregabilidade e conformidade preenchido (aprovado ou pendência).
- Plano de medição: métrica principal por fluxo e o que será testado primeiro.

## Procedimento

1. **Classifique o tipo de fluxo antes de escrever.** Use a taxonomia de fluxos
   da Klaviyo Academy [4]: welcome series (a pessoa entra na lista), browse
   abandonment (viu produto sem pôr no carrinho), abandoned cart (abandonou
   carrinho/checkout), thank you / pós-compra (fez a primeira compra — agradecer,
   pedir review, mostrar relacionados) e winback (comprou e não voltou).
   Critério: se você não consegue dizer o evento-gatilho em uma frase, o tipo
   ainda não está definido — pare e defina.
2. **Defina gatilho, filtro e saída.** Todo fluxo precisa de: evento que inicia,
   filtro de quem NÃO deve receber (ex.: quem já comprou sai do welcome e do
   abandono) e condição de saída. No winback, a Klaviyo descreve o gatilho como a
   métrica de pedido feito, com filtro garantindo que a pessoa não comprou desde
   que entrou no fluxo e atraso calibrado pelo ciclo de compra típico [4].
   Critério: sequência sem saída definida está reprovada.
3. **Verifique a base de entregabilidade ANTES do copy.** Confirme no domínio de
   envio: SPF e DKIM configurados (remetentes em volume precisam também de
   DMARC, com o domínio do From: alinhado), unsubscribe de um clique em
   mensagens de marketing e taxa de spam abaixo de 0,3% no Postmaster Tools —
   requisitos do Google para remetentes desde 2024 [1]. Sem isso, a sequência
   mais bem escrita cai no spam: registre a pendência e não "compense" no texto.
4. **Confirme a base legal da lista.** EUA (CAN-SPAM/FTC): cabeçalho e assunto
   não enganosos, endereço físico válido, opt-out claro honrado em até 10 dias
   úteis, e a responsabilidade não se transfere ao fornecedor [2]. UE (GDPR):
   consentimento livre, específico, informado e por ação afirmativa (caixa
   pré-marcada não vale); na dúvida sobre a jurisdição, peça validação jurídica
   — esta skill não substitui parecer legal. Critério: lista sem origem de
   permissão documentada = sequência não sai.
5. **Desenhe o arco narrativo.** Ordem padrão: (a) entrega/valor — cumprir a
   promessa da captura e dizer o que a pessoa vai receber; (b) contexto/história
   — por que esta marca/serviço existe; (c) prova — caso, depoimento ou dado
   verificável; (d) educação/objeções — como funciona, para quem não é, dúvidas
   frequentes; (e) oferta clara — a proposta completa, sem rodeio; (f) urgência
   honesta — só prazo ou limite que exista de verdade. Critério: cada e-mail
   avança UMA etapa do arco; e-mail que tenta fazer duas é reescrito.
6. **Atribua função única e CTA único por e-mail.** Uma tabela, uma linha por
   e-mail: função, ângulo, valor, CTA. Dois CTAs concorrentes no mesmo e-mail
   (comprar + baixar + seguir) = escolher um e mover os outros.
7. **Defina a cadência pelo tipo de fluxo** (ponto de partida; ajustar por teste):
   - Welcome: e-mail 1 imediato (a atenção é máxima na inscrição); seguintes
     espaçados de 1 a 4 dias, fechando o arco em cerca de 1–2 semanas.
   - Browse abandonment: toque leve, poucas horas depois da visita; é sinal mais
     fraco que carrinho — tom mais suave e menos e-mails.
   - Abandoned cart: primeiro lembrete em horas, não dias; seguintes em 1–2 dias;
     eventual incentivo só no último e-mail, nunca no primeiro.
   - Pós-compra: imediato (agradecimento/uso), depois dias (review, relacionado).
   - Winback: começa DEPOIS do ciclo normal de recompra do produto, com envios
     espaçados de semanas — winback cedo demais treina o cliente a esperar.
   Critério: cadência copiada de outro tipo de fluxo (ex.: ritmo de welcome em
   winback) está errada por definição.
8. **Escreva os e-mails na ordem do arco.** Para cada um: assunto + preview text
   como par (aplicar SKILL-HERMES-MKT-023), abertura que conecta com o e-mail
   anterior, valor antes do pedido, CTA em botão e em texto. Comprimento
   proporcional à função: lembrete de carrinho é curto; e-mail de história pode
   ser mais longo. Critério: trocar a ordem de dois e-mails não pode ser
   indiferente — se for, o arco não existe.
9. **Aplique a regra da urgência honesta.** Prazo só com data real; escassez só
   com limite real; "última chance" só se for a última. Urgência falsa viola a
   regra de assunto não enganoso [2], destrói confiança e gera reclamações de
   spam — e reclamação é sinal de filtro, não detalhe [3].
10. **Revise a sequência inteira como um leitor.** Leia do 1 ao último sem parar:
    repetições de argumento, promessas contraditórias, oferta que muda de preço,
    e-mail que pressupõe clique que nem todos deram. Corrija antes de entregar.
11. **Defina medição e primeiro teste.** Métrica principal por tipo: welcome =
    conversão em primeira compra; abandono = receita recuperada por destinatário;
    pós-compra = segunda compra/review; winback = reativados. Escolha UMA
    variável para o primeiro teste A/B (assunto do e-mail 1 ou atraso do
    e-mail 2, por exemplo) — nunca a sequência inteira de uma vez.
12. **Entregue com o mapa + textos + checklist.** Marque explicitamente o que é
    fato verificado (prova, prazo, preço) e o que é hipótese a testar (cadência,
    ângulo). Não apresente hipótese como benchmark.

## Método e frameworks

### Fluxos de lifecycle (Klaviyo Academy) [4]

Um fluxo é uma sequência automatizada disparada por uma ação do cliente; uma
campanha é um envio único agendado para um grupo. Os cinco fluxos-chave e o
momento de cada um: welcome (entrou na lista — apresentar a marca e entregar o
incentivo prometido), browse abandonment (viu e não pôs no carrinho — lembrete
gentil), abandoned cart (abandonou — lembrar o item e facilitar a volta), thank
you/pós-compra (comprou — agradecer, pedir review, promover relacionados) e
winback (comprou e não voltou — reengajar, customizável pelo histórico). A
função de cada e-mail dentro do fluxo deriva desse momento: quem acabou de
entrar precisa de contexto; quem abandonou o checkout precisa de fricção zero,
não de história da marca.

### Arco valor → prova → oferta → urgência honesta

Sequência é persuasão distribuída no tempo. Abrir com a oferta queima a atenção
de quem ainda não tem motivo para confiar; nunca chegar à oferta desperdiça a
atenção conquistada. O arco resolve: primeiro cumpre-se a promessa que trouxe a
pessoa, depois constrói-se prova, só então a oferta aparece completa — e a
urgência, quando existe de verdade, fecha. Em fluxos de abandono o arco é
comprimido (a intenção já existe): lembrete → prova/objeção → incentivo final.

### Entregabilidade: reputação, autenticação e engajamento [1][3]

A Litmus documenta que filtros modernos olham reputação de IP/domínio,
autenticação e engajamento do assinante — não listas de "palavras proibidas"
[3]. O Google exige autenticação (SPF ou DKIM para todos; SPF + DKIM + DMARC
para remetentes de mais de 5.000 mensagens/dia ao Gmail), unsubscribe de um
clique em marketing e taxa de spam abaixo de 0,3% [1]. Consequência prática:
higiene de lista, permissão real e conteúdo desejado entregam mais que qualquer
truque de copy.

## Fontes

1. Google — Email sender guidelines (Gmail Help): requisitos de SPF/DKIM/DMARC,
   alinhamento, one-click unsubscribe e taxa de spam < 0,3%.
   https://support.google.com/a/answer/81126?sjid=17814008647326475775-NA&visit_id=638469155139619100-652497463&rd=1
2. FTC — CAN-SPAM Act: A Compliance Guide for Business: cabeçalho/assunto não
   enganosos, endereço físico, opt-out em até 10 dias úteis, multa por e-mail.
   https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business
3. Litmus — Why spam trigger words are a thing of the past: filtros avaliam
   reputação, autenticação e engajamento; palavra isolada não decide a caixa.
   https://www.litmus.com/blog/why-spam-trigger-words-are-a-thing-of-the-past
4. Klaviyo Academy — Enhance your marketing strategy with flows: definição de
   fluxo vs. campanha e os 5 fluxos (welcome, browse, cart, thank you, winback).
   https://academy.klaviyo.com/en-us/courses/getting-started-with-flows/lessons/enhance-your-marketing-strategy-with-flows

## Exemplo trabalhado

Olympus Adventures (workbook infantil em inglês) — welcome series de 4 e-mails
para pais que baixaram a amostra grátis:
1. Imediato — função: entregar a amostra prometida + dizer o que vem a seguir.
   Assunto: "Your free sample pages are here". CTA único: baixar a amostra.
2. Dia 2 — função: valor/história. Como usar as páginas com a criança (5 min).
   CTA: imprimir a página de colorir.
3. Dia 5 — função: prova. O que pais relatam após a primeira semana (só relatos
   reais coletados; sem relato, trocar por demonstração de página preenchida).
   CTA: ver o Livro 01 por dentro.
4. Dia 8 — função: oferta. Livro 01 completo, preço e garantia reais. CTA:
   comprar. Sem desconto inventado nem prazo falso.
Saída: quem comprar em qualquer ponto sai do fluxo e entra no pós-compra.

## Ferramentas e permissões

A skill produz o plano e os textos da sequência; não acessa nem opera plataforma de e-mail. Verificar SPF/DKIM/DMARC e Postmaster Tools exige acesso de leitura ao DNS/plataforma do domínio — só com autorização do responsável. O envio real, a importação da lista e qualquer automação na plataforma são ações separadas, fora desta skill, e exigem aprovação explícita.

## Limites e riscos

- Esta skill não é parecer jurídico: CAN-SPAM, GDPR e leis locais mudam e têm
  exceções; lançamentos relevantes pedem revisão de um profissional.
- Cadências aqui são pontos de partida documentados como prática, não
  benchmarks garantidos; o ciclo do produto manda (winback é o caso extremo).
- Sequência não corrige oferta fraca nem lista sem permissão — só amplifica o
  que já existe, inclusive o problema.
- Métricas de abertura estão contaminadas por proteção de privacidade dos
  clientes de e-mail (aberturas automáticas); prefira clique e conversão.

## Critérios de aceite

- [ ] Tipo de fluxo, gatilho, filtro e condição de saída declarados.
- [ ] Checklist SPF/DKIM/DMARC + unsubscribe + origem da permissão preenchido.
- [ ] Mapa com função, ângulo, valor e CTA único para cada e-mail.
- [ ] Arco valor → prova → oferta respeitado (ou compressão justificada).
- [ ] Toda urgência/escassez corresponde a um fato real verificável.
- [ ] Nenhuma prova, número ou depoimento inventado.
- [ ] Métrica principal e primeira variável de teste definidas.

## Evidências e testes

TESTED em 2026-12-08 pelo programa horário — welcome series completa de 4 e-mails (amostra grátis do Livro 01, Olympus Adventures) pelo procedimento da skill: fluxo classificado antes do copy, gatilho/filtro/saída declarados, checklist de entregabilidade preenchido com pendências reais (SPF/DKIM/DMARC/endereço sem acesso ao DNS — sequência marcada 'não sai' até resolver), arco entrega→valor→prova→oferta, função e CTA únicos por e-mail, cadência welcome (imediato/Dia 2/5/8), urgência zero por não haver prazo real, SEM PROVA SOCIAL declarada (e-mail 3 usa demonstração em vez de depoimento), preço A CONFIRMAR sem invenção, métrica principal + 1ª variável de teste; QC por script 29/29 contra os 7 critérios de aceite — ~/workspace/skill-testing/create-email-sequence-test/REPORT.md + SEQUENCE.md

**Changelog:** 2026-12-03 — auditoria estrutural (lote 4): adicionada a seção Ferramentas e permissões (única lacuna contra o SKILL MODE); demais seções conferidas e íntegras. Versão 1.0.0 → 1.0.1.
