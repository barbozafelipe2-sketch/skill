# SKILL-HERMES-MKT-004 — Build a Customer Avatar

- **ID:** SKILL-HERMES-MKT-004
- **Versão:** 1.0.1 (2026-11-29; auditoria 2026-12-03)
- **Status:** TESTED (2026-12-08 — execução real com evidência registrada; ver seção Evidências e testes)
- **Fonte:** prompt nº 4 de Chase Dimond, "30 Marketing ChatGPT Prompts" (Threads, 28/11/2026) — usado só como TEMA. Método construído por pesquisa própria (fontes citadas na seção Fontes).
- **Origem:** encomenda do Felipe (2026-11-29) via Radar Skill Factory: transformar os 30 prompts em skills com método pesquisado.

## Propósito

Construir um Customer Avatar de UMA página — perfil acionável de um segmento
específico de cliente ideal para um produto específico — a partir de dados
reais de clientes, usando o Customer Avatar Canvas da DigitalMarketer
(Ryan Deiss) como estrutura e o Jobs-to-Be-Done (JTBD) como camada de
motivação. O avatar serve para decidir mensagem, canal, oferta e produto;
não é um retrato demográfico decorativo.

Diferença para a skill vizinha `customer-research` (SKILL-CC-019): aquela
entrevista e sintetiza evidência bruta (dores e JTBD). Esta CONSUME essa
evidência e entrega o artefato final — o canvas preenchido, validado e
pronto para uso em copy, mídia e oferta — mais o avatar negativo.

## Quando usar

- Antes de escrever copy, anúncio, página de vendas ou sequência de e-mail
  para um produto, quando o "para quem" ainda está genérico ("donos de
  pequenas empresas", "mães", "quem quer emagrecer").
- Ao lançar produto novo ou entrar num segmento novo.
- Quando duas peças de marketing divergem sobre quem é o cliente.
- Para revisar um avatar antigo que nunca foi validado com dados.

## Quando NÃO usar

- Sem NENHUM acesso a dados de clientes reais (nem reviews, nem suporte,
  nem entrevistas, nem vendas passadas): o resultado seria ficção. Nesse
  caso, rode primeiro uma pesquisa (skill `customer-research`) ou entregue
  apenas um avatar-hipótese rotulado como tal, com plano de validação.
- Para segmentação estatística de base grande (isso é análise de dados,
  não avatar).
- Para criar "persona fofa" para apresentação interna sem uso em decisão
  de marketing — desperdício do método.
- Com dados pessoais identificáveis de clientes sem consentimento/anonimização.

## Entradas

- Produto/oferta (nome, o que faz, preço, formato de entrega).
- Segmento-alvo pretendido (1 por execução; 1–3 avatares por produto no total).
- Fontes de evidência disponíveis, em ordem de valor:
  1. Entrevistas ou calls com clientes reais (transcrições/notas).
  2. Reviews (próprios e de concorrentes), comentários, depoimentos.
  3. Tickets de suporte, e-mails de venda, motivos de cancelamento/reembolso.
  4. Dados de compra/CRM anonimizados (quem comprou, quando, o quê).
- Restrições: idioma do avatar, mercado/país, canal principal de uso.

## Saídas

1. **Canvas de 1 página** preenchido (5 blocos — ver Método).
2. **Camada JTBD**: job principal em 1 frase + jobs funcionais, emocionais
   e sociais + circunstância de compra.
3. **Avatar negativo**: quem NÃO é o cliente, com critérios de exclusão.
4. **Registro de evidência**: cada campo marcado como DADO (com fonte),
   INFERÊNCIA ou HIPÓTESE A VALIDAR.
5. **3 implicações práticas**: 1 ângulo de mensagem, 1 canal/fonte de
   informação prioritário, 1 ajuste de oferta ou copy decorrente do avatar.

## Procedimento

1. **Fixar produto + segmento único.** Um avatar = um produto × um segmento.
   Se o pedido trouxer 2+ segmentos distintos, separar em execuções distintas.
   *Critério:* se dois grupos têm objeções ou fontes de informação diferentes,
   são avatares diferentes.
2. **Escolher o cliente-modelo.** Identificar 1 cliente real que encarna o
   segmento (melhor cliente: compra, fica, indica). A DigitalMarketer orienta
   construir o avatar em torno de um cliente existente que seja o encaixe
   perfeito, não de uma média abstrata [2][3].
   *Critério:* sem cliente-modelo identificável, declarar isso e baixar o
   status de todos os campos demográficos para HIPÓTESE.
3. **Minerar evidência antes de escrever.** Extrair das fontes, com citação
   literal quando possível: frases de dor, objetivo declarado, objeção real,
   onde a pessoa busca informação, o que ela usava antes. Mínimo viável:
   5 fontes independentes (ex.: 3 reviews + 1 call + 1 ticket) ou declarar
   a escassez na saída.
   *Critério:* campo sem nenhuma evidência NÃO é preenchido com invenção —
   entra como HIPÓTESE A VALIDAR.
4. **Preencher o Canvas (5 blocos)** na ordem: (a) Demografia e interesses;
   (b) Goals & Values / Wants & Aspirations; (c) Challenges & Pain Points /
   Frustrations & Fears; (d) Sources of Information; (e) Objections & Role
   in the Purchase Process. Detalhar cada bloco conforme a seção Método.
   *Critério:* demografia é o bloco MENOS importante — se o tempo acabar,
   corta-se demografia, nunca dores/objeções/fontes.
5. **Preencher Before/After.** Para o cliente: Have (o que tem hoje vs.
   quer ter), Feel (como se sente vs. quer se sentir), Average Day, Status.
   É a ponte entre avatar e promessa do produto [3].
6. **Adicionar a camada JTBD.** Escrever o job: "Quando [circunstância],
   [avatar] quer [progresso], para [resultado]" — sem citar o produto.
   Listar a dimensão funcional, a emocional e a social. Se a frase do job
   só funcionar com o nome do produto dentro, ela está errada: reescrever
   a partir da circunstância [1].
7. **Construir o avatar negativo.** Listar quem parece cliente mas não é:
   quem não tem o problema, quem não paga, quem exige suporte desproporcional,
   quem compra pelo motivo errado e cancela. Cada item com o sinal observável
   (ex.: "pergunta só por desconto antes de perguntar o que faz").
8. **Dar nome e frase-síntese ao avatar.** Nome próprio + rótulo do segmento
   (padrão DigitalMarketer: "Agency Eric") e uma citação típica, literal de
   fonte real quando existir; se inventada como síntese, rotular como tal.
9. **Validar.** Conferir: (a) cada campo tem marca de evidência? (b) o avatar
   permitiria segmentar um anúncio e escrever um headline sem nova pesquisa?
   (c) outra pessoa da equipe reconheceria esse cliente? Se (b) falhar,
   o avatar está genérico — voltar ao passo 3.
10. **Entregar com implicações.** Canvas + JTBD + negativo + registro de
    evidência + 3 implicações práticas. Sem implicação, o avatar vira pôster.

## Método e frameworks

### 1. Customer Avatar Canvas (DigitalMarketer / Ryan Deiss)

A DigitalMarketer define o avatar como o perfil do cliente ideal e mantém o
Customer Avatar Canvas como recurso oficial de uma página [4]. A reprodução
integral do treinamento descreve 5 componentes [3]:

| Bloco | O que preencher | Pergunta-guia |
|---|---|---|
| Demografia/Interesses | idade, gênero, estado civil, filhos, localização, ocupação/cargo, renda, escolaridade, citação típica | "Quem é essa pessoa numa terça-feira comum?" |
| Goals & Values (Wants & Aspirations) | objetivos ligados ao produto, valores que não negocia, aspirações | "Que progresso ela quer fazer?" |
| Challenges & Pain Points (Frustrations & Fears) | desafios, dores diárias, frustrações, medos | "O que tira o sono dela?" |
| Sources of Information | livros, revistas, blogs/sites, conferências, gurus/autoridades, comunidades | "Onde ela aprende e em quem confia?" |
| Objections & Role | objeções à compra, papel no processo de decisão (decide, influencia, paga, usa) | "Por que ela diria não — e quem mais decide?" |

O worksheet original, reproduzido no SlideShare da DigitalMarketer, traz os
mesmos campos: demografia ao centro, Goals and Values, Challenges & Pain
Points, Sources of Information (Books, Magazines, Blogs/Websites,
Conferences, Gurus, Other) e Objections & Role in Purchase Process [2].

Regras do método original que esta skill adota:

- **1 página.** Se não cabe numa página, não está destilado [3].
- **Quantidade:** 1–3 avatares por negócio e 1–3 por produto [3].
- **Fontes de informação específicas:** usar o teste "mas ninguém mais
  leria/iria" — a fonte só entra se for distintiva daquele segmento, não
  genérica (ex.: todo mundo conhece Tony Robbins; só o segmento conhece
  a referência de nicho) [3].
- **Profecia autorrealizável:** o avatar descreve os clientes que se QUER
  atrair (os melhores), não a média dos que já vieram [3].
- Rascunho com suposições é permitido no método original, MAS marcado como
  suposição a verificar [3]. Esta skill endurece a regra: suposição sem
  rótulo é defeito de entrega.

### 2. JTBD como camada de motivação (Christensen et al., HBR 2016)

O artigo da Harvard Business Review argumenta que perfis demográficos e
correlações não explicam a compra: o que explica é o progresso que o cliente
tenta fazer numa circunstância específica — o "job to be done". Comprar é
"contratar" um produto para fazer esse job; se ele falha, o cliente o
"demite" [1]. Daí as consequências práticas para o avatar:

- **Circunstância > característica.** Dois clientes com a mesma demografia
  contratam o mesmo produto por jobs opostos. O avatar precisa registrar a
  circunstância de disparo, não só quem a pessoa é [1].
- **Job tem 3 dimensões:** funcional (tarefa), emocional (como quer se
  sentir) e social (como quer ser visto). Jobs "nunca são só sobre função"
  [1]. Avatar sem dimensão emocional/social está incompleto.
- **Concorrente real inclui o "não fazer nada".** No caso dos condomínios
  de Moesta citado no artigo, o concorrente era não se mudar — e a ansiedade
  sobre a mesa de jantar da família, não as características do imóvel,
  travava a decisão [1]. Registrar no avatar: "o que ela faz hoje em vez de
  comprar" é campo obrigatório desta skill.

### 3. Regra de ouro: avatar nasce de dado, não de imaginação

Hierarquia de evidência desta skill: fala literal de cliente > comportamento
registrado (compra, cancelamento, busca) > relato de quem atende o cliente
(vendas/suporte) > inferência do operador > imaginação (proibida sem rótulo).
O próprio treinamento da DigitalMarketer prevê survey e conversa com clientes
existentes para preencher o canvas [3] — a skill transforma isso em etapa
obrigatória (Procedimento, passo 3).

## Fontes

1. Christensen, Hall, Dillon & Duncan — "Know Your Customers' 'Jobs to Be
   Done'", Harvard Business Review, set/2016.
   https://hbr.org/2016/09/know-your-customers-jobs-to-be-done
2. DigitalMarketer — Customer Avatar Worksheet (ebook/template, reprodução
   no SlideShare com os campos do canvas e o exemplo "Agency Eric").
   https://www.slideshare.net/slideshow/customer-avatar-worksheet-ebook-template/59843690
3. Paminy — "Understand Your Ideal Customer Using Customer Avatar Worksheet"
   (reprodução integral do treinamento da DigitalMarketer: 5 componentes,
   Before/After, regra de 1–3 avatares, exercício "but no one else would").
   https://paminy.com/understand-ideal-customer-customer-avatar-worksheet/
4. DigitalMarketer — página oficial de recursos de "Digital Marketing For
   Dummies", com download do Customer Avatar Canvas.
   https://www.digitalmarketer.com/dummies/

## Exemplo trabalhado

**Produto:** limpeza de turnover de STR (Airbnb) em Miami — serviço local
do Felipe. **Segmento:** anfitrião com 2–5 imóveis que mora fora da cidade.

- *Cliente-modelo (hipótese a validar com os primeiros clientes reais):*
  anfitriã com 3 unidades em Brickell, mora em outro estado, gerencia pelo
  celular. Nome do avatar: "Remote Rachel".
- *Goals & Values:* nota de limpeza 4,9+ sem ela pisar no imóvel; valoriza
  previsibilidade mais que preço baixo.
- *Challenges & Pain Points:* faxineira avulsa que falta no dia do check-in;
  descobrir a sujeira pela review do hóspede; retrabalho fotográfico manual.
- *Sources:* grupos de anfitriões, fóruns de STR, YouTube de hosting,
  indicações de outros anfitriões da mesma região.
- *Objections & Role:* "consigo mais barato com diarista" (preço); "e se
  faltarem no sábado?" (confiança); ela decide e paga sozinha.
- *JTBD:* "Quando um hóspede sai e outro entra no mesmo dia e eu estou a
  2.000 km, quero o imóvel pronto e comprovado por foto, para manter minha
  nota sem depender de ninguém me ligar." Emocional: dormir tranquila no
  dia da virada. Social: ser vista como anfitriã profissional.
- *Em vez de comprar:* improvisa com diarista + vizinho com a chave.
- *Avatar negativo:* anfitrião de 1 imóvel que mora ao lado e limpa ele
  mesmo; caçador de menor preço por diária sem contrato recorrente.
- *Implicação:* mensagem vende garantia de check-in (não "faxina");
  canal prioritário = comunidades de anfitriões; oferta = relatório com
  fotos a cada turnover.

## Ferramentas/permissões

Nenhuma ferramenta externa obrigatória: consome as fontes de evidência fornecidas (entrevistas, reviews, tickets, CRM anonimizado) em modo de leitura e síntese. Não contata clientes, não coleta dados novos e não publica o avatar; dados pessoais identificáveis de clientes reais nunca entram no artefato (anonimização é pré-condição, ver Quando NÃO usar). A skill vizinha citada, `customer-research` (SKILL-CC-019), **não está instalada neste catálogo local** (verificado em 2026-12-03) — tratar a referência como ponteiro externo: sem ela, a pesquisa prévia é feita com as fontes disponíveis e a escassez é declarada.

## Limites e riscos

- Avatar baseado em poucas fontes vira caricatura com aparência de dado —
  o registro de evidência existe para expor isso, não para enfeitar.
- Demografia detalhada pode induzir estereótipo e segmentação discriminatória
  em anúncios; usar demografia para mensagem, não para excluir grupos
  protegidos.
- Avatar envelhece: mercado, preço e concorrência mudam. Revisar a cada
  ciclo de campanha ou quando as objeções reais mudarem.
- Privacidade: nunca colar nome, contato ou dado identificável de cliente
  real no canvas; cliente-modelo é referência interna anonimizada.
- JTBD mal aplicado vira frase bonita sem circunstância — o teste do
  passo 6 é o antídoto.

## Critérios de aceite

- [ ] Canvas em 1 página, 5 blocos preenchidos, 1 produto × 1 segmento.
- [ ] Cada campo marcado DADO/INFERÊNCIA/HIPÓTESE, com fonte quando DADO.
- [ ] Job escrito sem o nome do produto, com circunstância e as 3 dimensões.
- [ ] Campo "o que faz hoje em vez de comprar" preenchido.
- [ ] Avatar negativo com sinais observáveis de exclusão.
- [ ] 3 implicações práticas entregues junto do canvas.
- [ ] Nenhum dado pessoal identificável de cliente real no artefato.

## Evidências e testes

TESTED em 2026-12-08 pelo programa horário — avatar real construído para o
negócio do Felipe (turnover STR Miami × anfitrião remoto 2–5 imóveis):
canvas de 1 página com 5 blocos + Before/After, 7 fontes independentes
mineradas (StaySTRA, Airbnb Community Center, Elemental Nest, GetWiff,
Hospitable 2026 n=554, ResortCleaning, reviews Trustindex de concorrente
local), cada campo marcado DADO/INFERÊNCIA/HIPÓTESE, JTBD com circunstância
e 3 dimensões, avatar negativo com sinais observáveis, 3 implicações
práticas; ausência de cliente-modelo declarada com demografia rebaixada a
HIPÓTESE conforme o passo 2. QC por script 16/16. Entregável:
~/workspace/skill-testing/build-customer-avatar-test/AVATAR.md; relatório:
REPORT.md na mesma pasta.

---

### Changelog
- 2026-12-03 — Auto-auditoria lote 2: adicionada a seção Ferramentas/permissões (única lacuna SKILL MODE); referência à skill `customer-research` (SKILL-CC-019) sinalizada como não instalada neste catálogo local; demais seções conferidas e íntegras. Versão 1.0.0 → 1.0.1. Status segue DOCUMENTED.
