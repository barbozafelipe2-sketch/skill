# SKILL-HERMES-MKT-024 — Improve Sales Email

- **ID:** SKILL-HERMES-MKT-024
- **Versão:** 1.0.1 (2026-12-03)
- **Status:** TESTED (2026-12-08 — execução real com evidência registrada; ver Evidências e testes)
- **Fonte:** prompt nº 24 de Chase Dimond, "30 Marketing ChatGPT Prompts" (Threads, 28/11/2026) — usado só como TEMA. Método construído por pesquisa própria (fontes citadas na seção Fontes).
- **Origem:** encomenda do Felipe (2026-11-29) via Radar Skill Factory: transformar os 30 prompts em skills com método pesquisado.

## Propósito

Escrever (ou reescrever) UM e-mail de vendas completo usando o esqueleto do
prompt — problema → insight → solução → prova → objeção → CTA — aprofundado
com o framework PAS (Problem–Agitate–Solve) e com as regras que o prompt não
menciona: um e-mail = uma ideia = um CTA, tier de personalização declarado e,
acima de tudo, a separação entre e-mail quente (lista própria, com permissão)
e e-mail frio (sem relação prévia), que têm regras, infraestrutura e risco
completamente diferentes.

## Quando usar

- Escrever o e-mail de oferta de uma sequência (o e-mail "de venda" do arco da
  SKILL-HERMES-MKT-022).
- Reescrever e-mail de vendas existente que não converte, diagnosticando qual
  bloco do esqueleto está faltando ou fraco.
- Adaptar uma oferta para um segmento específico da lista própria.

## Quando NÃO usar

- Cold e-mail em escala a partir de lista comprada ou raspada: fora do escopo
  seguro desta skill (ver Limites) — e nunca a partir do domínio/ESP principal.
- E-mail transacional, suporte ou cobrança: outro gênero, outra estrutura.
- Sequência inteira: isso é a SKILL-HERMES-MKT-022; aqui é um e-mail só.
- Promessa que o produto não cumpre: nenhum framework conserta oferta falsa, e
  afirmação enganosa em e-mail comercial tem consequência legal [2][3].

## Entradas

- Oferta: o que é, para quem, preço/condição, prazo real (se houver).
- Regime: quente (lista própria com permissão) ou frio (sem relação) — se frio,
  aplicar a seção própria do Método e os limites dela.
- Problema do destinatário, nas palavras dele (chamada, review, suporte) —
  se não houver fonte real, marcar como hipótese.
- Prova disponível e verificável: caso, número, depoimento, garantia real.
- Objeções conhecidas desse público (preço, tempo, "já tentei", confiança).
- Tier de personalização possível com os dados que existem de verdade.
- CTA desejado e a página/ação para onde ele leva.

## Saídas

- E-mail completo: assunto + preview text (via SKILL-HERMES-MKT-023), corpo
  estruturado nos 6 blocos, CTA único, assinatura e rodapé conforme o regime.
- Mapa dos blocos: qual trecho cumpre problema, insight, solução, prova,
  objeção e CTA — para revisão rápida.
- Diagnóstico, quando for reescrita: o que faltava no original, bloco a bloco.
- Declaração do regime e do tier de personalização usados.

## Procedimento

1. **Declare o regime antes de escrever: quente ou frio.** Quente = a pessoa
   deu permissão e reconhece o remetente; vale a infraestrutura normal da
   lista. Frio = sem relação nem permissão; é prospecção, não marketing:
   exige base legal própria, volume baixo, domínio separado do principal e
   expectativa de resposta — nunca de clique em massa. Critério: se o regime
   não está declarado na entrega, a skill não foi aplicada. Misturar os dois
   (cold a partir do ESP/domínio da lista) é o erro que queima a reputação
   de tudo.
2. **Fixe a ideia única e o CTA único.** Uma frase: "este e-mail existe para
   [pessoa] fazer [ação] porque [motivo]". Todo parágrafo que não serve a
   essa frase sai. Critério: dois CTAs (comprar + agendar + baixar) = reescrever.
3. **Escreva o problema nas palavras do destinatário.** Específico e
   reconhecível ("seus relatórios ninguém lê"), nunca genérico ("o mercado é
   difícil") — a literatura do PAS insiste que o problema deve ser descrito
   como o leitor o descreveria, a partir de fontes reais dele [1].
4. **Agite com no máximo duas consequências honestas.** Mostre o custo real de
   não resolver: tempo, dinheiro, oportunidade, frustração [1]. Critério:
   consequência que você não consegue sustentar com um fato é cortada; medo
   inventado é manipulação e corrói a prova que vem depois.
5. **Insira o insight — o bloco que o PAS não tem.** Entre o problema e a
   solução, uma frase que muda o enquadramento: a causa real, o dado que o
   leitor não tinha, o "não é X, é Y". É o que separa e-mail de vendas de
   panfleto: sem insight, a solução parece intercambiável com a do concorrente.
6. **Apresente a solução ligada ao problema nomeado.** Mecanismo em 1–3 frases
   (como resolve ESTE problema), não lista de features. Cada feature citada
   precisa responder a uma dor dos blocos 3–4.
7. **Prove com o que existe — e só com o que existe.** Depoimento nomeado, caso
   com contexto, número com origem, garantia real, demonstração. A literatura
   do PAS coloca evidência exatamente aqui: é ela que torna a solução crível
   em vez de apenas conveniente [1]. Critério: prova sem fonte é removida e
   registrada como lacuna, nunca "embelezada".
8. **Trate UMA objeção — a maior deste público.** Nomeie-a sem deboche e
   responda com fato ou mecanismo (garantia, formato, prazo, para quem não é).
   Tratar três objeções transforma o e-mail em FAQ e denuncia insegurança.
9. **Feche com um CTA de fricção proporcional.** Quente: ação direta (comprar,
   ver por dentro, responder). Frio: pedido pequeno e respondível (uma
   pergunta, "vale 15 min?"), nunca checkout. Um CTA, repetido no máximo duas
   vezes (meio/fim) com o mesmo destino.
10. **Aplique o tier de personalização declarado.** Tier 0: nenhum dado (só
    segmento). Tier 1: nome + segmento. Tier 2: comportamento real (comprou X,
    viu Y). Tier 3 (frio): fato específico e verificável daquela pessoa/empresa
    na abertura. Critério: personalização falsa ou com dado errado é pior que
    Tier 0 — e campo vazio exige valor padrão.
11. **Corte para legibilidade mobile.** Parágrafos de 1–3 linhas, frases curtas,
    leitura em "F" (o essencial no topo), alvo prático de ~50–125 palavras no
    frio e ~100–250 no quente (régua de trabalho, não lei). Critério: ler em
    voz alta na tela do celular sem perder o fio; se perder, cortar.
12. **Passe o checklist legal e de entregabilidade.** Assunto que reflete o
    conteúdo e cabeçalho honesto [2]; endereço físico e opt-out funcional no
    marketing [2]; autenticação do domínio (SPF/DKIM/DMARC) e unsubscribe de
    um clique para remetentes em volume [3]; no regime frio, some a isso a
    base legal da jurisdição (na UE, consentimento/interesse legítimo é
    terreno regulado — validar antes, não depois).
13. **Entregue e-mail + mapa de blocos + declarações.** Marque hipótese (problema
    presumido, objeção presumida) separada de fato (prova, preço, prazo).

## Método e frameworks

### O esqueleto de 6 blocos (do prompt, aprofundado)

Problema → Insight → Solução → Prova → Objeção → CTA. A ordem é a lógica da
decisão: a pessoa só avalia uma solução depois de reconhecer o problema e de
entender algo novo sobre ele (insight); só acredita depois da prova; só age
depois que a objeção que a travaria foi respondida; e age por um único caminho
(CTA). Remover o insight produz commodity; remover a objeção produz clique sem
compra; remover a prova produz promessa.

### PAS por dentro dos blocos 3–6

O PAS (Problem–Agitate–Solve), fórmula clássica de resposta direta associada
a Dan Kennedy em *The Ultimate Sales Letter*, é o motor dos blocos iniciais
[1]: nomear um problema específico que o público reconhece, agitar mostrando
o que ele custa, e apresentar a solução com um próximo passo claro. Três
disciplinas do PAS que esta skill adota como regra: (a) um problema só — o
framework desmorona tentando resolver cinco [1]; (b) agitação honesta, com
uma ou duas consequências reais — exagero vira melodrama e destrói a
credibilidade do resto [1]; (c) a solução fecha com evidência e um CTA claro
[1]. O PAS funciona melhor quando o público já reconhece o problema; para
público que ainda não o reconhece, ou compra aspiracional, uma estrutura por
benefício/história tende a servir melhor [1] — registre a escolha.

### Quente vs. frio: nunca tratar igual

| Dimensão | Quente (lista própria) | Frio (cold) |
|---|---|---|
| Relação | Permissão dada, remetente reconhecido | Nenhuma relação prévia |
| Objetivo | Clique/compra | Uma resposta |
| Infraestrutura | ESP e domínio principal da lista | Nunca o domínio/ESP principal; domínio separado |
| Volume | O da lista | Baixo e gradual; reputação frágil |
| CTA | Ação direta | Pedido pequeno e respondível |
| Risco principal | Fadiga e descadastro | Reclamação de spam, blocklist, dano ao domínio |
| Base legal | Consentimento/opt-out conforme a jurisdição | Regimes mais estritos; na UE, validar antes |

A razão estrutural: filtros e provedores julgam reputação, autenticação e
engajamento [4]; uma operação fria mal feita gera exatamente os sinais
negativos (reclamação, apagar sem ler) que rebaixam o domínio — e, se o
domínio é o mesmo da lista quente, o dano é compartilhado.

### Tamanho e legibilidade

E-mail de vendas é lido em segundos, majoritariamente no celular. A régua
prática desta skill: se um parágrafo não avança um bloco, sai; se uma frase
passa de ~20 palavras, considere partir; negrito só para guiar a leitura em
"F", nunca para gritar. Comprimento "ideal" não existe fora do contexto —
existe comprimento proporcional à decisão pedida: resposta a cold pede
poucas linhas; compra considerada em lista quente comporta mais prova.

## Fontes

1. Target Internet — PAS formula: problem, agitate, solution (Daniel Rowles):
   definição, passo a passo, agitação honesta, papel da evidência, quando o
   PAS não serve; associação a Dan Kennedy, *The Ultimate Sales Letter*.
   https://targetinternet.com/resources/copywriting-how-to-use-the-pas-formula
2. FTC — CAN-SPAM Act: A Compliance Guide for Business: cabeçalho e assunto
   não enganosos, endereço físico válido, opt-out honrado em até 10 dias úteis.
   https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business
3. Google — Email sender guidelines (Gmail Help): autenticação SPF/DKIM/DMARC,
   alinhamento do From:, one-click unsubscribe e taxa de spam < 0,3%.
   https://support.google.com/a/answer/81126?sjid=17814008647326475775-NA&visit_id=638469155139619100-652497463&rd=1
4. Litmus — Why spam trigger words are a thing of the past: filtros avaliam
   reputação de IP/domínio, autenticação e engajamento do assinante.
   https://www.litmus.com/blog/why-spam-trigger-words-are-a-thing-of-the-past

## Exemplo trabalhado

Serviço local em Miami — limpeza de turnover de STR, e-mail quente para lista
de anfitriões que baixaram um checklist de check-in (Tier 2: sabe-se que são
anfitriões ativos):
- Assunto: "O check-in que quase foi cancelado" (preview: "Não foi a limpeza.
  Foi o que ninguém conferiu.")
- Problema: "O hóspede chega, o apartamento parece limpo — e falta toalha,
  café e a foto do dano que ninguém registrou."
- Insight: "Turnover não é faxina: é uma inspeção com limpeza dentro. Quem
  vende 'faxina' entrega brilho; quem vende turnover entrega check-in sem
  surpresa."
- Solução: "Nossa equipe segue um checklist por cômodo com fotos ao final de
  cada turnover, enviadas antes do próximo check-in."
- Prova: (só com caso real coletado e autorizado; sem ele, usar o próprio
  checklist como demonstração.)
- Objeção (tempo/resposta): "E se o hóspede antecipa a chegada? Janela de
  resposta combinada por escrito antes da primeira reserva."
- CTA único: "Responder este e-mail com o endereço do seu imóvel para receber
  o checklist completo." Preço e condições só os reais do serviço.

## Ferramentas e permissões
- Nenhuma ferramenta externa obrigatória: escreve a partir da oferta, da prova e das objeções fornecidas ou autorizadas. Esta skill NÃO envia e-mail nem acessa ESP/lista — a entrega é o texto + o mapa de blocos; qualquer envio é ação separada, com aprovação e na conta indicada.
- Dados de destinatários (tier de personalização) só os fornecidos/autorizados; nada de enriquecer com dado raspado.

## Limites e riscos

- Agitação é a etapa mais fácil de abusar: inventar problema ou inflar
  consequência é manipulação, viola a exigência de não enganar [2] e destrói
  a confiança que a prova tenta construir [1].
- Cold e-mail tem risco jurídico e de reputação desproporcional ao retorno
  para a maioria dos negócios do Felipe; esta skill documenta a separação de
  regimes, não autoriza operação fria — qualquer operação fria exige decisão
  explícita, base legal validada e infraestrutura separada.
- Prova é o gargalo real: sem prova verificável, o e-mail sai mais fraco —
  e é assim que deve sair; fabricar prova é a falha mais grave desta skill.
- Métrica de abertura é imperfeita (proteção de privacidade dos clientes de
  e-mail); julgue por resposta, clique e conversão.

## Critérios de aceite

- [ ] Regime (quente/frio) e tier de personalização declarados.
- [ ] Ideia única e CTA único identificáveis em uma frase.
- [ ] Os 6 blocos presentes e localizáveis no mapa entregue.
- [ ] Agitação limitada a consequências honestas e sustentáveis.
- [ ] Prova com fonte real ou lacuna registrada — nada inventado.
- [ ] Uma objeção tratada com fato ou mecanismo, não com adjetivo.
- [ ] Checklist legal/entregabilidade do regime correspondente preenchido.
- [ ] Texto legível em mobile, sem parágrafo decorativo.

## Evidências e testes

TESTED em 2026-12-08 pelo programa horário — reescrita real com antes/depois do e-mail de venda do turnover STR Miami (lista quente, Tier 2): regime declarado antes de escrever, problema com citação literal de VoC documentado (dor nº 3, confiança ALTA), agitação limitada a 2 consequências com fonte, insight presente, prova como LACUNA registrada (pré-lançamento — demonstração pelo checklist, nenhum depoimento inventado), objeção única com mecanismo, CTA único (o original tinha 3 + urgência fabricada, removidos com diagnóstico), corpo de 238 palavras medidas na faixa quente, checklist legal com 2 pendências reais marcadas (endereço físico; SPF/DKIM/DMARC) e nenhum envio executado; QC por script 21/21, critérios de aceite 8/8. Entregável: ~/workspace/skill-testing/improve-sales-email-test/EMAIL.md; relatório: ~/workspace/skill-testing/improve-sales-email-test/REPORT.md

---

**Changelog — auditoria 2026-12-03 (v1.0.1):** adicionada a seção Ferramentas/permissões (a skill entrega o texto, não envia); método preservado sem alteração.
