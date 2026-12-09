# SKILL-HERMES-WEB-002 — Engenharia Reversa de Website (dissecação → spec executável)

**Status:** DOCUMENTED (criada em 2026-12-08 por ordem do Felipe; homologação = primeira dissecação real alimentando um build)
**Versão:** 1.0

## Ideia central

Pegar UM website de referência (escolhido pela `minerar-bancos-de-websites`, WEB-001) e dissecá-lo com régua: layout, tipografia, cor, espaçamento, componentes, movimento e estrutura de conteúdo medidos e registrados numa spec tão completa que a fase de build não precisa espiar a referência de novo — só volta a ela no QC. Engenharia reversa aqui extrai PRINCÍPIOS, ESTRUTURA e PARÂMETROS MEDIDOS; nunca copia texto, imagem, marca ou código-fonte da referência. A spec é a ponte: ela vira a referência única da SKILL-HERMES-UI-001 e alimenta os módulos dela sem duplicá-los.

## Quando usar

- Depois que a WEB-001 entregou a referência principal de um build e antes de qualquer wireframe.
- Quando o Felipe aponta um site e diz "quero nesse nível / nessa estrutura".
- Pra transformar admiração ("esse site é foda") em parâmetros construíveis ("hero em grid de 12 colunas, max-width 1440, H1 em escala 4.2× o corpo, reveal por seção a 600ms").

## Entradas

1. A referência escolhida (URL + entrada dela no banco da WEB-001: prêmio/nota, o que roubar, o que NÃO copiar).
2. O projeto destino: inventário de conteúdo REAL do Felipe (UI-001, Módulo 1) — a spec mede a referência, mas quem entra no build é o conteúdo dele.
3. As regras assentadas do Felipe que incidem (identidade, proibições) — parâmetro da referência que viola regra dele é marcado PROIBIDO na spec, não "adaptado" em silêncio.

## Saídas

1. **Spec de dissecação** — um arquivo por referência em `~/workspace/website-bank/dissecacoes/<slug>.md`, com todas as seções do checklist abaixo, cada item marcado MEDIDO ou INFERIDO.
2. **Handoff explícito pra UI-001**: a spec declara, módulo a módulo, o que entrega (ver Método, passo 5).

## O checklist de dissecação (medido, não impressionista)

Para cada item: o valor/parâmetro, como foi obtido e o selo **MEDIDO** (observado na página renderizada) ou **INFERIDO** (deduzido — lógica de servidor, curva de easing exata e intenções não se veem; inferência se rotula, nunca se disfarça de medida).

1. **Sistema de layout** — grid (nº de colunas, gutter), max-width do conteúdo, breakpoints observados (redimensione e registre onde quebra: ex. 1440/1024/768/390), simetria × assimetria (onde o herói se desloca).
2. **Tipografia** — famílias (as declaradas no CSS visível e as aparentes), escala (tamanhos por nível hierárquico e a razão entre eles, ex. corpo 16 → H3 24 → H2 40 → H1 64 ≈ escala 1.5), line-heights, pesos usados, caixa e tracking.
3. **Sistema de cor** — hex amostrados da página renderizada com PAPEL (fundo, superfície, texto primário/secundário, acento, estados), não uma lista solta de cores "bonitas". Amostrar de screenshot/CSS visível; cor de imagem/foto se registra como "cor de mídia", não entra na paleta do sistema.
4. **Ritmo de espaçamento** — a base (múltiplos de 4/8px?), paddings de seção, distância entre blocos, respiro do hero; o ritmo é um número, não um clima.
5. **Inventário de componentes** — hero, navegação, cards, formulários, rodapé e o que mais houver: anatomia de cada um (partes, ordem, proporções, estados visíveis: hover, foco, erro, vazio quando existirem).
6. **Movimento e interação** — descrito como COMPORTAMENTO: o que dispara (scroll, hover, clique, tempo), o que muda (posição, opacidade, escala), duração quando observável (reveal ≈300–800ms?) e o que é lei ficar PARADO. Física/easing exatos são INFERIDO por natureza.
7. **Estrutura de conteúdo** — ordem das seções, função de cada uma (promessa, prova, detalhe, CTA), comprimentos aproximados de copy por bloco (linhas/palavras), posição e repetição dos CTAs.
8. **Sinais de tecnologia** — framework/biblioteca sugeridos por meta tags, classes, assets e comportamento visíveis. Registrar como SINAL ("sinais compatíveis com…"), nunca como fato: o que roda no servidor não se observa da página.

## Método

1. **Abra a referência como instrumento, não como vitrine.** Percorra em 3 larguras (1440/768/390, as mesmas do QC da UI-001), do topo ao rodapé, com o checklist na mão. Screenshot de página inteira por largura é a matéria-prima.
2. **Meça seção por seção**, preenchendo os 8 itens do checklist. Item que não dá pra medir nem inferir com base: escreva "NÃO OBSERVADO" — buraco declarado vale mais que número inventado.
3. **Separe princípio de ativo em cada item.** Ao lado de cada parâmetro, a tradução dele pro projeto do Felipe (ex.: "escala tipográfica 1.5" → aplicar à fonte do projeto dele; "foto do fundador no hero" → NÃO copiar: ativo e marca da referência).
4. **Confira os termos da referência.** Se o site tiver termos/licença que restrinjam reutilização de design/código, registre na spec e reforce no handoff: a extração é de princípios e parâmetros — textos, imagens, logos e código verbatim estão fora em qualquer hipótese.
5. **Feche com o handoff pra UI-001** (a spec alimenta, não substitui):
   - → **Módulo 2 (wireframe cinza):** itens 1, 5 e 7 da spec = a estrutura que o wireframe reproduz com o conteúdo do Felipe.
   - → **Módulo 3 (direção de arte):** itens 2, 3, 4 e 6 = a ficha de direção (paleta com papéis, tipografia, ritmo, material/movimento) já extraída — a UI-001 não re-extrai; ela aplica as proibições do Felipe sobre esta ficha.
   - → **Módulo 4 (mockup):** a spec é o gabarito do frame-check; o gate de aprovação do Felipe continua obrigatório antes de código.
   - → **Módulo 6 (imagem → código):** os parâmetros medidos são os valores do build (grid, escala, hex, ritmo) — construir pelos números da spec, não "de olho" na referência aberta ao lado.
   - → **Módulo 8 (QC):** a comparação ≥90% é contra a ESTRUTURA e os PRINCÍPIOS da spec (proporções, hierarquia, sistema), com o conteúdo real do Felipe — nunca contra os ativos protegidos da referência. Similaridade de sistema = sucesso; similaridade de conteúdo = violação.
6. **Arquive e ligue ao banco.** Spec salva em `~/workspace/website-bank/dissecacoes/`; a entrada da referência no banco (WEB-001) muda o Status pra "dissecada" com o link da spec.

## Regras

- **Nunca copiar verbatim**: texto, imagem, logo, ilustração, ícone de marca ou trecho de código-fonte da referência não entram na spec como conteúdo reutilizável — entram, quando relevante, como descrição ("hero com foto editorial em tela cheia") e como item do "não copiar".
- **MEDIDO × INFERIDO × NÃO OBSERVADO** em tudo. Spec sem selo é spec inválida.
- **Uma referência por dissecação.** Misturar duas referências numa spec gera a média genérica que a UI-001 proíbe; a segunda referência, se houver, ganha a própria spec e a UI-001 escolhe a principal.
- **Regra do Felipe vence parâmetro.** Conflito entre o medido na referência e uma decisão assentada dele: o parâmetro entra na spec marcado PROIBIDO com a regra citada; o build usa a regra.
- A dissecação é leitura e medida da página pública renderizada — nada de burlar paywall, login ou proteção do site referência, e nada de baixar o código-fonte dele como "atalho" da spec.

## Limites honestos

- **O que a página renderizada mostra** é mensurável: geometria, cor, tipo, ritmo, comportamento visível. **O que ela não mostra** — lógica de servidor, CMS, easing/curvas exatas, intenções do autor, performance real sob carga — é INFERIDO ou NÃO OBSERVADO, e a spec diz isso.
- Dissecação boa não garante build bom: ela entrega os parâmetros; a qualidade final continua sendo cobrada no QC da UI-001 (Módulo 8), contra a spec.
- Referência viva muda: a spec carrega a data da dissecação; referência dissecada há meses pede re-checagem dos itens críticos antes de reusar.

## Critérios de homologação (→ TESTED)

- Dissecação real de uma referência escolhida pela WEB-001 para um build real do Felipe, com spec completa (8 itens, selos MEDIDO/INFERIDO/NÃO OBSERVADO) arquivada em `~/workspace/website-bank/dissecacoes/`.
- A spec alimentar um build via UI-001 (wireframe/direção derivados dela) e o QC do Módulo 8 comparar contra ela.
- Zero ativo da referência (texto/imagem/marca/código) presente na spec como reutilizável ou no build resultante.

## Evidências

- (vazia até a primeira dissecação real)
