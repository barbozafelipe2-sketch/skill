# SKILL-HERMES-MKT-010 — Clarify Brand Positioning

- **ID:** SKILL-HERMES-MKT-010
- **Versão:** 1.0.1 (2026-11-29; auditoria 2026-12-03)
- **Status:** TESTED (2026-12-08 — ver seção Evidências e testes)
- **Fonte:** prompt nº 10 de Chase Dimond, "30 Marketing ChatGPT Prompts" (Threads, 28/11/2026) — usado só como TEMA. Método construído por pesquisa própria (fontes citadas na seção Fontes).
- **Origem:** encomenda do Felipe (2026-11-29) via Radar Skill Factory: transformar os 30 prompts em skills com método pesquisado.
- **Prompt-tema original:** "Clarify My Positioning — Define who [brand] serves, what problem it solves, and why customers should choose it."

## Propósito

Transformar uma marca vaga ("somos bons para todo mundo") numa decisão de
posicionamento verificável: quem ela serve primeiro, contra o que ela compete
de verdade, que valor único ela entrega com prova, e em que categoria esse
valor fica óbvio. O produto final não é um slogan: é uma ficha de 5 componentes
na ordem de April Dunford + uma declaração interna no molde de Geoffrey Moore,
pronta para guiar site, pitch, anúncios e atendimento.

## Quando usar

- Marca/produto novo sem posicionamento escrito, ou com posicionamento que
  cada pessoa da equipe explica de um jeito.
- Conversão baixa com tráfego razoável: sintoma clássico de contexto errado
  (o cliente compara você com a alternativa errada).
- Entrada num mercado novo, mudança de preço, ou lançamento de oferta nova.
- Antes de produzir copy em escala (site, anúncios, conteúdo): posicionamento
  vem antes da mensagem.

## Quando NÃO usar

- Para criar nome, logo, identidade visual ou slogan isolado — isso é
  downstream; sem os 5 componentes resolvidos, é decoração.
- Quando não há nenhum cliente real nem oferta vendável ainda: aí o trabalho
  é descoberta/validação de problema, não posicionamento. Registre hipóteses
  e rotule-as como hipóteses.
- Para "reposicionar" só trocando palavras, sem mudar foco, segmento ou
  categoria: Dunford é explícita — posicionamento não é messaging, tagline,
  história de marca nem "why" [1].
- Como substituto de pesquisa com clientes: sem evidência de cliente, a saída
  desta skill é um rascunho interno, não uma decisão.

## Entradas

Obrigatórias (se faltar, pergunte ou declare a lacuna — não invente):

- Marca/produto e oferta concreta (o que se vende, por quanto, como entrega).
- Lista inicial de clientes reais (ideal: os mais satisfeitos) ou, na falta,
  as últimas conversas de venda/atendimento.
- Alternativas que o cliente cita espontaneamente (concorrentes, planilha,
  "faço eu mesmo", "não faço nada").

Opcionais, mas fortalecem muito:

- Depoimentos, avaliações, números de resultado, casos com nome e data.
- Motivos de perda de venda ("por que não comprou?").
- Restrições reais: geografia, capacidade, preço mínimo, público que NÃO serve.

## Saídas

1. **Ficha Dunford** — tabela com os 5 componentes, cada um com evidência.
2. **Declaração Moore** — 1 parágrafo interno no molde clássico.
3. **Lista de exclusões** — quem não é o foco agora e qual categoria foi rejeitada (e por quê). Posicionamento sem exclusão não é posicionamento.
4. **Mapa atributo → valor → prova** — cada atributo único ligado a um resultado para o cliente e a uma prova citável (ou marcado SEM PROVA).
5. **Testes pendentes** — 2–3 verificações com clientes reais antes de tratar a decisão como fechada.

## Procedimento

1. **Reúna evidência antes de opinar (30–60 min).**
   - Liste 5–10 clientes/negociações reais. Para cada um, anote: o que ele
     usava antes, por que trocou, que resultado percebeu.
   - Critério de qualidade: pelo menos 3 registros vêm de fala do cliente
     (entrevista, avaliação, mensagem), não da cabeça da equipe. Se forem 0,
     pare e rotule tudo como HIPÓTESE.

2. **Componente 1 — Alternativas competitivas.**
   - Pergunta-guia de Dunford: "o que o cliente faria se você não existisse?"
     [1]. Inclua status quo: planilha, processo manual, contratar alguém,
     adiar/não fazer nada.
   - Critério: só entra alternativa que cliente real citou ou usou. Concorrente
     que nunca aparece em negociação é "fantasma" — corte.

3. **Componente 2 — Atributos únicos.**
   - Para cada alternativa do passo 2, liste o que você tem e ela não tem:
     capacidade, processo, velocidade, modelo de entrega, garantia, dados,
     especialização, geografia.
   - Critério: atributo genérico ("qualidade", "atendimento", "cuidado")
     não passa — concorrente também alega. Exija formulação verificável:
     número, mecanismo, prazo, condição.

4. **Componente 3 — Valor (e prova).**
   - Para cada atributo, pergunte "e daí?" até chegar a resultado do cliente:
     tempo, dinheiro, risco, receita, tranquilidade mensurável.
   - Agrupe em 2–4 temas de valor (não 20 benefícios soltos).
   - Critério: cada tema precisa de prova — número, caso, depoimento,
     garantia contratual. Tema sem prova entra marcado SEM PROVA e não pode
     ser a promessa principal.

5. **Componente 4 — Clientes-alvo que mais se importam.**
   - Descreva quem sofre mais com o problema e ganha mais com o valor dos
     passos 3–4, por características observáveis (situação, gatilho, tamanho,
     contexto), não só demografia vaga ("mulheres 25–40").
   - Teste de foco: você consegue nomear 3 pessoas/empresas reais que são
     esse cliente? Se não, o segmento está largo demais — estreite.
   - Escreva também quem fica FORA do foco inicial.

6. **Componente 5 — Categoria de mercado.**
   - Escolha a moldura que torna o valor óbvio para o segmento do passo 5.
     Dunford: a categoria dispara suposições sobre concorrentes, recursos
     esperados e preço [1] — escolha a moldura em que suas suposições jogam
     a seu favor e são verdadeiras.
   - Compare pelo menos 2 categorias candidatas e registre por que a perdedora
     foi rejeitada. Categoria inventada que ninguém reconhece exige custo de
     educação: só aceite se houver fôlego para pagá-lo.

7. **(Opcional) Tendência relevante.**
   - Só depois dos 5 componentes: uma tendência real pode dar urgência.
     Tendência não substitui categoria nem valor.

8. **Escreva a declaração no molde de Moore.**
   - "Para [cliente-alvo] que [necessidade/problema], [produto] é um(a)
     [categoria] que [benefício-chave]. Diferente de [alternativa principal],
     [produto] [diferença principal]." [2]
   - Critério: 1 benefício e 1 diferença — não três. Leia em voz alta para
     alguém de fora: se a pessoa não repete a ideia com as próprias palavras,
     reescreva mais simples.

9. **Teste de troca e de foco (obrigatório).**
   - Troca: substitua sua marca pela alternativa principal na declaração.
     Se continuar verdadeira, ela não posiciona — volte ao passo 3.
   - Foco: a declaração exclui alguém? Se serve para qualquer cliente e
     qualquer concorrente, é descrição, não posicionamento.

10. **Feche com decisão, dono e revisão.**
    - Registre: decisão, data, evidências usadas, itens SEM PROVA, testes
      pendentes e data de revisão (sugerido: após 10–20 conversas de venda
      ou 90 dias, o que vier primeiro).

## Método e frameworks

### Dunford: posicionamento é contexto, não slogan

April Dunford define: posicionamento define como seu produto é líder em
entregar algo que um conjunto bem definido de clientes valoriza muito [1].
A analogia dela é a cena de abertura de um filme: ela orienta o espectador —
onde estamos, quem são essas pessoas, o que esperar. Do mesmo jeito, dizer
"CRM" já dispara suposições sobre concorrente (o líder da categoria),
comprador, recursos e preço. Posicionamento bom dispara suposições
verdadeiras e favoráveis; posicionamento ruim obriga venda e marketing a
desfazer o estrago [1].

### Os 5 componentes, na ordem obrigatória

A ordem não é estética — é dependência lógica [1]:

| # | Componente | Pergunta que responde |
|---|------------|-----------------------|
| 1 | Alternativas competitivas | O que o cliente faria sem você? |
| 2 | Atributos únicos | O que você tem que elas não têm? |
| 3 | Valor (e prova) | Que resultado isso gera, com que evidência? |
| 4 | Clientes que mais se importam | Quem valoriza esse resultado a ponto de agir? |
| 5 | Categoria de mercado | Em que moldura esse valor fica óbvio para eles? |

Valor depende de atributos; atributos só são "únicos" contra alternativas
específicas; o segmento é definido por quem se importa com o valor; a
categoria é escolhida por último, para fazer o valor óbvio àquele segmento.
Começar pela categoria ou pelo slogan inverte a lógica e produz o erro que
Dunford critica no exercício de "preencher lacunas": ele pressupõe que você
já sabe as respostas [1].

### Moore: a declaração como teste de disciplina

O molde de Geoffrey Moore, de *Crossing the Chasm* (1991), comprime seis
decisões num parágrafo: cliente-alvo, necessidade, categoria, benefício,
alternativa e diferenciação [2]. Seu valor é forçar decisão: é muito difícil
esconder vagueza num parágrafo único. Uso correto nesta skill: a declaração
de Moore é a SAÍDA (passo 8), nunca o ponto de partida — primeiro resolvem-se
os componentes com evidência, depois comprime-se.

### Posicionamento é decisão de foco

Toda escolha acima é uma renúncia registrada: um segmento primeiro (outros
depois ou nunca), uma categoria (não duas), um benefício principal (não uma
lista). Se a equipe não consegue dizer o que ficou de fora, ainda não houve
posicionamento — houve descrição.

## Fontes

1. April Dunford — "A Quickstart Guide to Positioning" (site oficial da
   autora; síntese de *Obviously Awesome*): definição, posicionamento como
   contexto, crítica à declaração pronta e os 5 componentes em ordem.
   https://www.aprildunford.com/post/a-quickstart-guide-to-positioning?ref=productmarketingalliance.com
2. PMM Knowledge Base — "Geoffrey Moore's Positioning Statement Framework":
   origem em *Crossing the Chasm* (1991), molde literal, aplicação passo a
   passo e armadilhas (alvo amplo, linguagem de feature, diferenciação fraca).
   https://www.pmmkb.com/framework/geoffrey-moores-positioning-statement-framework

## Exemplo trabalhado

Negócio: limpeza de turnover de STR (Airbnb) em Miami — serviço local do Felipe.

- **Alternativas:** a faxineira avulsa encontrada por indicação; a plataforma
  genérica de limpeza; o próprio anfitrião/co-host fazendo entre hóspedes;
  não limpar profissionalmente e arriscar a avaliação.
- **Atributos únicos (candidatos, a provar):** checklist fotográfico enviado
  antes do check-in; janela garantida entre check-out e check-in; reposição
  de itens (amenities) incluída.
- **Valor:** o anfitrião nunca recebe reclamação de limpeza nem perde estrela
  por turnover — prova necessária: % de turnovers sem reclamação e fotos com
  horário. Sem esse registro, marcar SEM PROVA.
- **Quem mais se importa:** anfitriões com 2+ imóveis e ocupação alta, que
  não moram perto do imóvel — para eles, uma avaliação ruim custa receita
  de semanas; anfitrião ocasional de 1 imóvel se importa menos.
- **Categoria:** não "empresa de limpeza" (moldura de preço/hora), e sim
  "serviço de turnover para STR com garantia de check-in" (moldura de
  resultado e risco zero para a próxima reserva).
- **Declaração Moore:** "Para anfitriões de Airbnb em Miami com 2 ou mais
  imóveis que não podem acompanhar cada troca de hóspede, [serviço] é um
  serviço de turnover que entrega o imóvel pronto e fotografado antes de
  cada check-in. Diferente de faxineiras avulsas, [serviço] garante a
  janela entre hóspedes com checklist fotográfico — se atrasar, a próxima
  limpeza é por nossa conta." (Garantia só entra se for operacionalmente
  verdadeira.)

## Limites e riscos

- Sem voz do cliente, a ficha vira opinião interna com formato bonito.
- Categoria nova/criada pode ser correta e mesmo assim cara: exige educação
  de mercado contínua.
- Posicionamento não conserta oferta fraca: se o passo 3 não encontra valor
  com prova, o problema é o produto/serviço, não a frase.
- Risco de estreitar demais: segmento inicial é praia de entrada, não prisão — revise com dados de venda.
- Não prometa garantia, prazo ou número que a operação não sustenta.

## Critérios de aceite

- [ ] Ficha com os 5 componentes preenchidos NA ORDEM, cada um com fonte
      de evidência ou selo HIPÓTESE/SEM PROVA.
- [ ] Alternativas incluem pelo menos uma não-concorrente (status quo,
      manual, não fazer nada).
- [ ] Valor expresso em resultado do cliente, agrupado em 2–4 temas.
- [ ] Segmento nomeável: 3 exemplos reais citados.
- [ ] Declaração Moore com 1 benefício e 1 diferença; passa no teste de troca.
- [ ] Lista de exclusões escrita (quem não é foco, categoria rejeitada).
- [ ] Testes pendentes e data de revisão registrados.

## Evidências e testes

TESTED em 2026-12-08 pelo programa horário — ficha Dunford completa pro negócio real do Felipe (turnover STR Miami, pré-lançamento) reusando evidência documentada das rodadas avatar/concorrentes (S1–S6 + corpus de 3 concorrentes): 5 componentes na ordem com selos DADO/HIPÓTESE/SEM PROVA, alternativas incl. status quo, 3 temas de valor, segmento com 3 exemplos reais de fontes públicas, categoria 'turnover com garantia de check-in' escolhida × 'empresa de limpeza' rejeitada, Moore com teste de troca reprovando a alternativa, mapa atributo→valor→prova, exclusões, 3 testes pendentes e revisão 2027-03-08 — QC script 11/11 — ~/workspace/skill-testing/clarify-brand-positioning-test/REPORT.md + POSITIONING.md

---

## Auditoria Olympus — estrutura SKILL MODE (Auto-auditoria 2026-12-03)

- **ID:** SKILL-HERMES-MKT-010 · **Versão:** 1.0.1 · **Status:** DOCUMENTED (não promovida a TESTED nesta auditoria).
- **Ferramentas/permissões:** nenhuma ferramenta própria; usa somente evidência de cliente e material que o usuário fornecer, em leitura. Não publica posicionamento, não altera páginas/ofertas e não transforma a ficha interna em decisão — componente sem evidência sai selado HIPÓTESE/SEM PROVA.

### Changelog
- 2026-12-03 — Auto-auditoria lote 3: adicionada a única lacuna SKILL MODE (Ferramentas/permissões); demais seções conferidas e íntegras. Versão 1.0.0 → 1.0.1.
