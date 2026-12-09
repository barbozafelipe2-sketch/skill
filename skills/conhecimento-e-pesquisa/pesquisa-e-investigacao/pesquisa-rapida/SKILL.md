# SKILL-HERMES-PESQ-002 — Pesquisa Rápida (pergunta → resposta verificada em minutos)

- **ID:** SKILL-HERMES-PESQ-002
- **Versão:** 1.0 (2026-12-08)
- **Status:** DOCUMENTED (criação original do Hermes por ordem do Felipe em 2026-12-08 — par de pesquisa rápida + profunda; nasce documentada, vira TESTED após a homologação abaixo)

## Ideia central

Responder uma pergunta factual em minutos com lastro: a resposta vem da **fonte primária lida**, não do snippet da busca nem do resumo de outra IA. Velocidade sem fonte é chute rápido; esta skill é o contrário — o menor caminho até a fonte que decide a questão, e a honestidade de dizer NÃO CONFIRMADO quando ela não decide.

## Quando usar

- Pergunta factual pontual que alimenta uma decisão imediata ("qual o preço oficial?", "essa empresa existe?", "o prazo é esse mesmo?", "esse recurso foi descontinuado?").
- Checagem de um claim específico ouvido num vídeo, post ou conversa antes de repetir ou agir sobre ele.
- Sub-perguntas rápidas dentro de um trabalho maior (a `pesquisa-profunda` chama esta skill pras suas sub-perguntas factuais).

## Quando NÃO usar

- A pergunta exige mapa do campo, múltiplas fontes em conflito ou julgamento entre lados → `pesquisa-profunda` (PESQ-003).
- A pergunta é científica/acadêmica ("o que a literatura diz sobre X?") → `mesa-de-pesquisa-cientifica` (PESQ-001).
- Preço, horário ou disponibilidade "de memória": proibido — ou confere na fonte viva, ou declara que não conferiu.

## Entradas

- A pergunta como foi feita + a decisão que ela alimenta (se nenhuma, a pergunta sozinha basta).
- Restrições relevantes quando existirem (país, data, conta/plano do Felipe, versão do produto).

## Método

1. **Reformular como claim checável.** Transformar a pergunta numa afirmação que pode ser verdadeira ou falsa, com a decisão que ela alimenta nomeada. Pergunta vaga ("é bom?") volta como pergunta de esclarecimento ou vira claim testável ("custa menos que Y e tem o recurso Z, segundo a página oficial").
2. **Fonte primária primeiro.** Ir direto à página oficial, documento oficial, registro, base de dados ou publicação original. Agregador, blog que cita, vídeo que comenta e resumo de IA são **pistas de onde procurar**, nunca a evidência.
3. **Corroboração quando o fato é estrutural.** Se a decisão depende daquele fato (dinheiro, prazo, publicação, compra), buscar UMA fonte independente que confirme — de preferência de natureza diferente (ex.: página oficial + registro/regulação, ou doc + changelog).
4. **Responder no formato curto** (contrato de saída abaixo): veredito primeiro, depois os fatos que o sustentam.
5. **Rotular o que não fechou.** Fato não confirmado entra como **NÃO CONFIRMADO**, com o motivo (fonte inacessível, fontes divergem, só achei fonte secundária). Nunca preencher a lacuna com o provável.

## Saídas (contrato — curto, sem ensaio)

```
**Resposta:** <veredito direto, 1–2 linhas>
**Base:** <1–3 fatos que sustentam, cada um com fonte e data de acesso>
**Ressalva:** <NÃO CONFIRMADO / divergência / validade temporal — ou "nenhuma">
```

- Sem introdução, sem histórico do tema, sem "em resumo". Se o Felipe quiser profundidade, ele pede — ou a skill escala (regra abaixo).

## Regras

- **Snippet de busca não é evidência.** Resultado de busca serve pra achar a fonte; a afirmação só sai depois de ABRIR e LER a fonte.
- **Preço, horário, estoque e disponibilidade só da página viva da fonte** (ou de conector que leia o estado real) — nunca do índice de busca, que pode estar velho, nem de página de terceiro.
- **Data de acesso sempre.** Fato sem "conferido em <data>" não entra na Base.
- **Timebox com escalonamento honesto:** se a fonte primária não resolve rápido (página ambígua, fato disputado, precisa cruzar 3+ fontes), PARAR de cavar, dizer isso e escalar pra `pesquisa-profunda` (PESQ-003) — moer por 40 minutos numa "pesquisa rápida" é a skill falhando disfarçada de esforço.
- **Uma pergunta por rodada.** Pergunta composta se divide em claims separados, cada um com seu veredito — claim confirmado não carrega o vizinho não confirmado.
- Identificadores (nomes, números, URLs, valores) copiados caractere a caractere da fonte lida, nunca de memória.

## Limites honestos

- Fonte primária também erra e fica desatualizada (página oficial com preço velho, doc defasado): a skill entrega o que a fonte diz HOJE, com a data — não garante que o mundo concorde amanhã.
- Fatos atrás de login/conta do Felipe ou de paywall inacessível viram NÃO CONFIRMADO com o motivo, não viram estimativa.
- Corroboração independente nem sempre existe (fato que só a própria empresa publica): nesse caso a Base declara "fonte única: a própria fonte primária".

## Relação com as outras skills de pesquisa

- **Escala pra cima:** questão que estourou o timebox ou virou disputa de fontes → `pesquisa-profunda` (PESQ-003).
- **Ciência:** claim de literatura científica → `mesa-de-pesquisa-cientifica` (PESQ-001), que tem o funil próprio.
- **Material de criador/Radar:** antes de analisar conteúdo externo, a captura bruta é da `captura-do-radar` (CAP-001); esta skill responde as perguntas factuais que surgem da análise.

## Critérios de homologação (→ TESTED)

- 3 perguntas rápidas reais do Felipe respondidas com este procedimento, cada uma com fonte primária aberta e lida, no contrato de saída.
- Spot-check posterior: reler as 3 fontes e confirmar que os fatos entregues batem com o que elas dizem (e que as datas de acesso estão registradas).
- Pelo menos 1 caso em que a skill declarou NÃO CONFIRMADO ou escalou pra profunda em vez de chutar — disciplina provada, não só acerto.

## Evidências

- (vazia — skill criada em 2026-12-08, aguardando as primeiras perguntas reais de homologação)
