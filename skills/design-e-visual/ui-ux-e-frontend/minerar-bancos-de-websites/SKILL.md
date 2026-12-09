# SKILL-HERMES-WEB-001 — Minerar Bancos de Websites (fontes de referência verificadas)

**Status:** DOCUMENTED (criada em 2026-12-08 por ordem do Felipe; homologação = primeira mineração real alimentando um build)
**Versão:** 1.0

## Ideia central

Antes de construir um site, minerar os bancos e galerias onde os melhores sites do mundo estão curados e pontuados — e escolher referências por ENCAIXE no projeto (setor, tipo de página, modelo de interação, densidade de conteúdo), não por beleza isolada. O produto desta skill não é "inspiração": é um banco local datado de referências com evidência de prêmio/nota, cada uma com o princípio a roubar e o que NÃO copiar. Ela alimenta a `engenharia-reversa-de-website` (WEB-002), que disseca a referência escolhida, e a SKILL-HERMES-UI-001, que constrói.

## Quando usar

- No início de qualquer build de website/landing do Felipe em que o nível visual é parte do pedido.
- Pra montar ou refrescar o banco local de referências (`~/workspace/website-bank/banco.md`).
- Quando um design "parece genérico" e falta repertório real, não opinião.

## As fontes (verificadas em 2026-12-08 — existência e oferta conferidas por pesquisa; notas e regras lidas das páginas/comparativos datados)

### Premiação com nota pública (a referência vem com escore — priorize estas)
| Fonte | O que oferece | Nota/prêmio |
|---|---|---|
| **Awwwards** (awwwards.com) | Galeria de vencedores filtrável por categoria, tecnologia, país e até paleta de cor; nominees em votação | Júri de 18+ avalia Design 40% · Usabilidade 30% · Criatividade 20% · Conteúdo 10%; ≥6.5 = Honorable Mention; maior nota do dia = Site of the Day (só vencedores de SOTD exibem a nota); SOTD ainda passa por júri dev (Developer Award >7) |
| **CSS Design Awards** (cssdesignawards.com) | Website of the Day/Month/Year + prêmios públicos de UI, UX e Inovação; página de cada site mostra a nota de CADA jurado | Painel pontua UI · UX · Inovação em 96h; média >8.00 = Website of the Day; >6.0 = Special Kudos; prêmios públicos exigem 20+ votos + média de júri >6.0 |
| **The FWA** (thefwa.com) | Curadoria histórica de trabalho interativo/experimental; cada submissão recebe crítica escrita (FWAi) | Sem nota gradual: júri de vencedores passados vota sim/não/abstenção; prêmio com ≥80% de "sim" (mín. 10 julgamentos). Tudo ou nada — selo forte, sem escore fino |
| **The Webby Awards** (thewebbyawards.com) | O prêmio institucional: categorias amplas (sites, apps, vídeo, social), vencedores e nominees por categoria/ano | Julgado pela IADAS; até 5 Nominees + 1 Winner por categoria + People's Voice (voto público) + Official Honorees. Sem nota numérica pública — o valor é o selo/categoria, não o escore (verificado via comparativo datado de 2026-12-04, não na página oficial) |

### Galerias de curadoria (sem nota de júri — a curadoria É o filtro)
| Fonte | O que oferece | Melhor pra |
|---|---|---|
| **Recent (ex-Godly)** (recent.design) | Feed curado diário de sites modernos, ousados e com motion forte; previews animados. ⚠️ A marca Godly foi aposentada — o endereço antigo (godly.website) não é mais confiável; use Recent | Radar de tendência e direção visual com movimento |
| **SiteInspire** (siteinspire.com) | Galeria enxuta e rápida, filtros por estilo, tipo, assunto e plataforma; coleções pessoais | Busca cirúrgica por tipo de site (portfólio, e-commerce, editorial) sem o espetáculo do Awwwards |
| **Land-book** (land-book.com) | Landing pages e sites completos, curadoria estrita (rejeita muito mais do que aceita); filtros por indústria, tipo, estilo e cor | Landing pages e seções de marketing (hero, pricing) de SaaS/startups. ⚠️ Plano free limita categorias, filtros e resultados; Pro pago |
| **Lapa Ninja** (lapa.ninja) | 7.000+ landing pages com screenshot de página INTEIRA, desde 2015; filtros por categoria, elemento e cor + UI kits | Estudar o fluxo vertical completo (hero→rodapé) de uma landing num olhar só |
| **One Page Love** (onepagelove.com) | Só sites de uma página, curadoria de Rob Hope desde 2008; breakdowns e templates | Estruturas de página única: narrativa por scroll, hierarquia sob restrição |
| **Best Website Gallery** (bestwebsite.gallery) | Galeria curada desde 2008, com tags e busca | Setores estabelecidos e referências "clássicas" fora da bolha experimental |
| **Httpster** (httpster.net) | Sites artesanais, tipografia forte, minimalismo com conteúdo | Direção editorial/tipográfica — atenção por restrição, não por espetáculo |

## Entradas

1. O projeto: setor, tipo de página (landing, institucional, portfólio, e-commerce, produto), modelo de interação desejado (scroll narrativo, 3D/WebGL, editorial denso, app-like) e densidade de conteúdo real (do inventário da UI-001, Módulo 1).
2. Restrições do Felipe já assentadas que filtram a referência (identidade, proibições, regras de projeto).

## Saídas

1. **Shortlist datada**: mínimo de 3 candidatas por build, cada uma com 1 linha de porquê (o encaixe, não o elogio).
2. **Banco local atualizado**: `~/workspace/website-bank/banco.md`, uma entrada por referência com os campos do Método (passo 4).
3. A candidata recomendada como referência principal (a UI-001 trabalha com UMA principal) + a justificativa de encaixe.

## Método

1. **Defina o encaixe antes de abrir qualquer galeria.** Escreva os 4 eixos: setor · tipo de página · modelo de interação · densidade. Candidata fora de ≥3 eixos é descartada por mais bonita que seja — beleza sem encaixe vira a "média genérica" que a UI-001 proíbe.
2. **Minere nas fontes certas pro eixo.** Nota e selo: Awwwards e CSSDA (escore comparável), FWA (selo experimental), Webby (selo institucional/categoria). Volume e fluxo: Lapa Ninja e Land-book (landing), One Page Love (página única). Calma e precisão: SiteInspire, Httpster, Best Website Gallery. Tendência/motion: Recent.
3. **Registre a evidência na página da galeria, nunca de memória.** Nota do júri/subnotas, prêmio e data dele, categoria — copiados da página da candidata na galeria, com a data da consulta. Nota "que eu lembro" não existe; se a página não exibe (ex.: Awwwards só mostra nota de SOTD), registre "nota não pública — selo: SOTD/HM".
4. **Escreva a entrada no banco** (`~/workspace/website-bank/banco.md`) com os campos fixos:
   - **URL** do site referência · **Galeria + prêmio/nota** (com a evidência do passo 3) · **Data da checagem**
   - **Setor** · **Tipo de página** · **Modelo de interação** · **Densidade**
   - **O que roubar** (o PRINCÍPIO: estrutura, ritmo, sistema — nunca o ativo)
   - **O que NÃO copiar** (marca, texto, imagem, solução protegida ou que viola regra do Felipe)
   - **Status**: candidata / escolhida / dissecada (WEB-002) / usada em build (qual)
5. **Recomende UMA principal** e entregue as outras como elenco (a UI-001, Módulo 3, escolhe uma linguagem só; 5 referências misturadas produzem a média).
6. **Refresque com data.** Referência velha no banco ganha nova checagem antes de reusar (o site pode ter mudado ou saído do ar); entrada sem data de checagem é entrada vencida.

## Regras

- **Referência é fonte de princípio, nunca de ativo.** Proibido levantar copy, imagens, logos, ilustrações ou código proprietário da referência. Rouba-se estrutura, sistema e comportamento — jamais o conteúdo.
- **Evidência datada ou não entra.** Prêmio/nota sem fonte na página da galeria e sem data de consulta não vai pro banco.
- **Paywall/bloqueio se declara.** Galeria que limita filtro/resultado no free (Land-book) ou exige conta: registre o limite na entrada; não finja que viu o que não abriu.
- **Regra do Felipe vence a referência.** Candidata que viola decisão assentada dele (identidade, proibições de projeto) é descartada no filtro, por maior que seja a nota.
- Nada de submeter site do Felipe a prêmio nem criar conta nas galerias sem ordem dele — esta skill só minera e registra.

## Limites honestos

- Nota de júri mede o gosto daquele júri naquele ano, não adequação ao projeto do Felipe — por isso o filtro é o encaixe, e a nota entra como evidência, não como veredito.
- Galerias mudam de marca, dono e acesso (Godly → Recent é o exemplo vivo): a tabela de fontes desta skill vence e pede re-verificação a cada uso, não confiança permanente.
- A mineração entrega candidatas; quem disseca é a WEB-002 e quem constrói é a UI-001. Esta skill não promete que a referência escolhida seja replicável no prazo/orçamento do projeto — isso é julgamento da etapa seguinte.

## Critérios de homologação (→ TESTED)

- Mineração real para um build real do Felipe: shortlist de ≥3 candidatas com evidência de prêmio/nota lida na página da galeria e registrada com data.
- Banco `~/workspace/website-bank/banco.md` populado com as entradas completas (todos os campos).
- A recomendada virar referência principal de uma dissecação (WEB-002) ou de um build (UI-001), com o desfecho registrado no campo Status.

## Evidências

- (vazia até a primeira mineração real)
