# SKILL-CC-REF-03 — Economia atual: contexto e dados (Apolo)

- **ID:** SKILL-CC-REF-03
- **Fonte:** Conhecimento Compartilhado (Drive) — `REF_APOLO_03_ECONOMIA_ATUAL — Contexto e dados (Apolo).md`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Capacita a buscar e ler dados econômicos atuais com fonte e data obrigatórias, usando as fontes oficiais corretas para Brasil e EUA, e a basear decisões de preço e de caixa na tendência de 3 a 6 meses — não no dado do dia.

## Quando usar (gatilho)
- Ao precisar de inflação, juros básicos ou câmbio para uma decisão de preço, caixa ou planejamento.
- Ao montar ou atualizar um painel de indicadores econômicos.
- Ao avaliar um número econômico citado por terceiros (bancos, consultorias, imprensa).

## Entradas
- A decisão que o dado vai sustentar (preço, caixa, planejamento).
- Acesso às fontes oficiais: Banco Central do Brasil (SGS/Focus), IBGE (IPCA), BLS e Federal Reserve (FRED).

## Procedimento
1. Tratar como regra: número econômico só entra com fonte e data; sem isso, é opinião. Este bloco não guarda números, porque dado econômico envelhece rápido — registra onde buscar e como ler.
2. Acompanhar os três indicadores-base: inflação, juros básicos e câmbio; os demais dependem do negócio.
3. Buscar nas fontes oficiais: para o Brasil, Banco Central (séries SGS e Boletim Focus) e IBGE (IPCA); para os EUA, BLS e Federal Reserve (FRED).
4. Anotar a data de cada dado usado.
5. Separar índice oficial de projeção de mercado; relatórios de bancos e consultorias são INDÚSTRIA e devem ser tratados como projeção.
6. Ao usar câmbio, declarar qual cotação (compra, venda ou fechamento).
7. Ler a tendência de 3 a 6 meses para decisões de preço e de caixa, evitando decidir pelo dado do dia.
8. Revisar o bloco/painel a cada trimestre.

## Saídas
- Dados econômicos citados com fonte, data e tipo de cotação explícitos, e leitura de tendência de 3 a 6 meses para a decisão em questão.

## Ferramentas/permissões
- Banco Central do Brasil (SGS e Boletim Focus), IBGE (IPCA), FRED (Federal Reserve Bank of St. Louis) e BLS — fontes oficiais citadas no item (links ainda a verificar no item).

## Limites
- O item é um RASCUNHO de estrutura (Apolo, 14/11/2026): não contém números econômicos nem séries prontas.
- A hipótese "a leitura de tendência de 3 meses evita decisões de preço por ruído" não foi testada.
- Pendências do item ainda abertas: criar o painel mensal com 5 séries oficiais (IPCA, Selic, câmbio, desemprego, PIB) com a data de cada leitura, e definir quem atualiza e onde fica o painel.

## Critério de pronto/teste
- Todo número usado tem fonte oficial e data anotadas.
- Índices oficiais e projeções de mercado estão separados e rotulados.
- Cotações de câmbio indicam compra, venda ou fechamento.
- A decisão se apoia na tendência de 3 a 6 meses, não num dado isolado do dia.
