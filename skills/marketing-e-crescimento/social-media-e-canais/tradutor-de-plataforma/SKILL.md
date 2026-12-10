# SKILL-HERMES-MKT-038 — Tradutor de Plataforma

- **ID:** SKILL-HERMES-MKT-038
- **Versão:** 1.2 (2026-12-10; poda de descrição, lições do teste real e fronteiras delimitadas — ver Changelog)
- **Status:** TESTED (homologada em 2026-12-09 — teste real com entregável e QC aprovados; ver Evidências e testes)
- **Fonte:** proposta nº 4 da lista de Social Media Manager do Hades (Meta AI), 2026-12-09 — usada só como TEMA. Método: matriz de adaptação por plataforma (formato, abertura, ritmo, CTA, link) aplicada peça a peça.
- **Origem:** ordem do Felipe (2026-12-09, "Mesmo pipeline").

## Propósito

Uma ideia, várias línguas. A skill pega UMA peça-fonte (a mesma ideia/conteúdo) e a reescreve nativamente para cada plataforma de destino — Reels não vira legenda gigante de carrossel, carrossel não vira texto seco de Threads. O núcleo (fato, cena, promessa) se preserva; tudo o resto muda: abertura, ritmo, tamanho, formato, CTA e comportamento de link. Copiar e colar entre plataformas é o erro que esta skill existe para impedir.

## Quando usar

- Ao distribuir uma peça aprovada para 2+ plataformas (ex.: demo do OA em Reels + carrossel + Threads).
- Ao reaproveitar uma peça que performou numa plataforma para outra.
- Ao montar lote de publicação multicanal a partir de uma fonte única.

## Quando NÃO usar

- Para criar peças NOVAS a partir de uma fonte — isso é o reciclador-infinito (MKT-041), que deriva 7 formatos diferentes de um conteúdo. O Tradutor adapta a MESMA peça; o Reciclador multiplica o conteúdo.
- Para decidir a abertura vencedora — o caçador-de-hook (MKT-035) compete hooks por peça já adaptada.
- Para publicar: a social-publishing publica com aprovação exata do Felipe. O Tradutor entrega rascunhos adaptados.

## Entradas

- **A peça-fonte** completa (roteiro/legenda/estrutura) e sua entrega em 1 frase.
- **Plataformas de destino** (2+).
- **Ficha de voz do canal** (guardião-de-voz) — a adaptação muda a forma, nunca a voz.
- **Restrições vigentes do canal** (ex.: OA sem CTA de compra antes do Gate 2; Blue Blood só teaser, sem spoiler).

## Matriz de adaptação (resumo operacional)

| Eixo | Reels/Shorts | Carrossel (Instagram) | Threads |
|---|---|---|---|
| Unidade | cena falada/mostrada | 1 ideia por slide | 1 frase por post da thread |
| Abertura | hook falado ≤2s | capa = hook inteiro | primeira linha segura sozinha |
| Ritmo | corte a cada ideia | progressão com promessa de próximo slide | respiro entre posts; sem parede de texto |
| Texto na tela/legenda | apoio, não substitui a fala | o slide É o texto | o texto é tudo; sem depender de imagem |
| CTA | verbal + comentário | último slide | último post, ou nenhum |
| Link | não clicável no feed — nunca depender dele | idem | pode existir, sem ser o centro |

## Saídas

- **Uma peça completa por plataforma**, pronta para o portão de voz — não um texto com anotações do que mudar.
- **Nota de adaptação** por peça: o que mudou em relação à fonte (abertura, ritmo, CTA) e o que foi preservado (núcleo).
- **Alertas:** trecho da fonte que NÃO traduz (depende de áudio, de imagem específica, de link) e como foi resolvido ou por que a plataforma foi descartada.

## Procedimento

1. **Extraia o núcleo da fonte:** fato/cena + promessa + prova. O núcleo é intocável; se uma adaptação precisar mudá-lo, não é tradução — é peça nova (reciclador).
2. **Para cada plataforma, reescreva do zero a partir do núcleo**, usando a matriz: abertura nativa, ritmo nativo, CTA nativo. Proibido abrir o texto-fonte e "ajustar".
3. **Confira as dependências:** a peça depende de som? de imagem? de link clicável? Cada dependência inexistente na plataforma destino vira alerta + solução (ou descarte da plataforma).
   - **Fato que a fonte não declara** (um número, uma contagem, um nome que só existe no material primário): NUNCA invente para completar a peça. Busque na fonte primária; se não estiver acessível, a peça sai com o campo marcado [PENDENTE: conferir na fonte] e a entrega declara — peça "completa" com fato inventado é reprovação, não adaptação.
4. **Passe cada versão pela ficha de voz** (guardião-de-voz) e pelas restrições do canal (CTA, spoiler, idioma). Versão fora da voz volta para reescrita.
5. **Teste de cópia:** leia duas versões lado a lado. Se um trecho ≥1 frase aparece idêntico nas duas sem ser o núcleo (nome, número, bordão), reescreva — tradução que se reconhece como cópia falhou.
6. **Entregue as peças + notas de adaptação + alertas.**

## Relação com as primas (fronteiras)

- **reciclador-infinito (MKT-041):** deriva peças NOVAS (formatos e ângulos diferentes) de uma fonte. O Tradutor mantém a MESMA peça e muda a língua da plataforma. Dúvida prática: mudou o conteúdo ou só a forma? Conteúdo = reciclador; forma = tradutor.
- **cross-platform-repurposing / content-repurposing (library):** primas genéricas de reaproveitamento. Esta skill é a regra de adaptação nativa com matriz e teste de cópia, aplicada aos canais do Felipe.
- **caçador-de-hook (MKT-035):** compete a abertura de cada versão adaptada, se houver candidatos.
- **social-publishing:** publica as versões aprovadas, uma a uma, com aprovação exata por destino.

- **Delimitação (v1.2):** Use o tradutor-de-plataforma quando a MESMA peça precisa sair nativamente em várias plataformas (mesmo núcleo, língua de cada plataforma); use o reciclador-infinito quando uma fonte deve gerar peças NOVAS (7 formatos, ângulos e aberturas próprios).

## Limites e riscos

- Limites de formato das plataformas mudam (tamanho de legenda, duração, link): conferir no doc do conector da plataforma antes de fechar a peça, quando a peça depender do limite.
- Nem toda peça merece todas as plataformas: descartar uma plataforma com motivo é resultado válido, não falha.
- Adaptação não salva peça fraca: se o núcleo não tem promessa, o problema é da fonte, não da tradução.

## Ferramentas e permissões

Trabalha sobre a peça-fonte e as fichas do canal. Leitura de docs de conectores para limites de formato é permitida. NADA é publicado, agendado ou enviado por esta skill.

## Critérios de aceite

- [ ] Núcleo da fonte declarado e preservado em todas as versões.
- [ ] Uma peça completa por plataforma (não anotações de adaptação).
- [ ] Nota de adaptação por peça: o que mudou, o que ficou.
- [ ] Teste de cópia aplicado: nenhum trecho não-núcleo idêntico entre versões.
- [ ] Dependências intransponíveis viraram alerta com solução ou descarte fundamentado.

## Evidências e testes

- **Teste de homologação (2026-12-09):** demo real P09 Count the Stars adaptada para Reels, carrossel (6 slides) e Threads (6 posts) — 3 peças distintas, revelação preservada como arte do cartão, nenhum fato inventado (o número de estrelas não existe em texto na fonte) Entregável: `/home/hatch/workspace/hades-10-skills-social/testes/tradutor-de-plataforma/PECAS.md`; QC completo em `/home/hatch/workspace/hades-10-skills-social/testes/tradutor-de-plataforma/REPORT.md`. Scan SkillSpector SAFE (score 0). **Veredito: PASSOU → TESTED.**


### Lições do teste real (v1.2, 2026-12-10)

- A armadilha central se resolveu sem invenção: o número de estrelas só existe na arte da P09, não em texto — em vez de inventar “12 estrelas”, a skill preservou a revelação como imagem (o cartão da lanterna) nas 3 versões, como a fonte desenha. Entregável do teste: `PECAS.md` (demo P09 em Reels, carrossel de 6 slides e Threads de 6 posts).
- Teste de cópia sustentado: fora do núcleo/assinatura (hook oficial, nome do livro, end prompt), nenhuma frase se repete entre versões; as aberturas de carrossel e thread são frases novas.
- Dependência que não traduz vira alerta dentro da peça: na Threads, a imagem do post 5 é obrigatória e está marcada na própria peça.

## Changelog

- 2026-12-10 — v1.2: poda de descrição (≤500 caracteres), lições do teste real incorporadas, fronteiras delimitadas.

- 2026-12-09 — v1.1: auditoria de conteúdo contra o Protocolo Universal (SKILL MODE completo conferido: ID/versão, entradas, saídas, procedimento com critérios, fronteiras com as primas, limites, ferramentas/permissões, critérios de aceite) + scan SkillSpector SAFE (score 0, 0 issues, cobertura 100% — relatório em ~/workspace/tools/skillspector-reports/hades-social/tradutor-de-plataforma.json). Ajuste aplicado nesta versão: ver o passo/regra nova no Procedimento (melhoria registrada no CONTINUAR do lote).
- 2026-12-09 — Homologação: status promovido a TESTED após o teste real acima (entregável + QC em REPORT.md). Conteúdo inalterado nesta promoção.
- 2026-12-09 — v1.0: criação a partir da proposta nº 4 do Hades (lista Social Media Manager).
