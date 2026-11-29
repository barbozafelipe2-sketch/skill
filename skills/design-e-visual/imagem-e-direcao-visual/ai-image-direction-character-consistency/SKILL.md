# SKILL-SL-005 — AI Image Direction & Character Consistency

- **ID:** SKILL-SL-005
- **Fonte:** Skills Library (Hermes) — manual local `AI Image Direction & Character Consistency`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a especificar, ancorar e auditar imagens geradas para que um elenco e um mundo permaneçam idênticos ao longo de dezenas de gerações, ferramentas e sessões — tratando imagens como cânone (folhas de modelo aprovadas governam sobre briefs escritos) e pagando o custo de especificação uma vez.

## Quando usar (gatilho)
- Ao iniciar produção em série: estabelecer folhas de modelo e lista de cânone por personagem.
- Ao gerar qualquer cena com personagens/locações recorrentes de Olympus Adventures ou Blue Blood.
- Quando uma geração sai com detalhe errado (ex.: forelock de Zeus dourado em vez de cabelo castanho; porto de Santarém 2193 lido como 1599), troca de atributos entre personagens ou desvio de estilo do conjunto.
- Ao trocar de ferramenta geradora no meio de uma série (exige cena de calibração).

## Quando NÃO usar

- Pedindo texto, número ou conteúdo educacional essencial dentro da imagem gerada — isso entra depois como layout editável; texto gerado sai garbled.
- Sobrepondo o brief escrito à folha de modelo aprovada quando divergem — a folha aprovada governa; o brief é que se corrige.
- Tentando reparar defeito difuso (era errada, atributos trocados entre personagens, desvio global de estilo) — defeito difuso exige regeneração; reparo/edição é só pra defeito localizado único.
- Inflando a lista de cânone com preferências decorativas — a lista só guarda detalhes mensuráveis pass/fail; gosto fica na orientação de estilo.

## Entradas
- Folha de modelo aprovada por personagem (vista frontal, fundo neutro, roupa completa, emblema) com todos os detalhes de cânone legíveis.
- Lista de cânone de facto extraída das folhas: detalhes mensuráveis pass/fail por personagem.
- Âncoras de locação aprovadas (ex.: arte da capa do livro para o porto).
- Sistema visual do projeto (paleta, peso de linha, textura) e especificação negativa acumulada de falhas anteriores.

## Saídas
- Folhas de modelo, listas de cânone e registro de âncoras do projeto.
- Imagens aprovadas arquivadas com nome padrão, versão do prompt e âncoras; rejeitos separados como alternates.
- Especificação negativa atualizada com os novos modos de falha.

## Procedimento
1. Estabeleça as folhas de modelo antes de qualquer cena: referência limpa por personagem, aprovada, com cada detalhe de cânone legível no tamanho de revisão. Se um detalhe não se lê na folha, regenere a folha.
2. Extraia a lista de cânone de facto de cada folha aprovada: tom de pele, cabelo (estilo/cor), peças e cores da roupa, emblema, calçado, acessório-assinatura — cada detalhe fraseado de forma mensurável, julgável pass/fail sem interpretação.
3. Escreva o brief da cena a partir da lista de cânone: componha ação/cenário/enquadramento e cole os detalhes de cânone verbatim para cada personagem em quadro, em blocos separados por personagem (identidade separada de situação). Nunca mescle o cânone de vários personagens num parágrafo só.
4. Anexe as âncoras: folha do personagem e, para locações recorrentes, a imagem de estabelecimento aprovada. Se a ferramenta oferece controles de força de referência/similaridade, use os valores que passaram na última cena aprovada do mesmo tipo e registre-os com o prompt vencedor.
5. Adicione a especificação negativa: bana os modos de falha conhecidos do projeto (props de era errada, texto legível, watermarks, semelhança com franquias, erros específicos de detalhe), com as falhas mais recentes primeiro.
6. Gere candidatos no plural. Faça cull rápido em thumbnail (composição e leitura de era) e gaste auditoria detalhada só nos sobreviventes.
7. Rode o QC em duas passagens: (a) linha a linha contra a lista de cânone — rejeite em qualquer falha de detalhe duro, por melhor que a imagem pareça; (b) passagem de conjunto — candidato ao lado das aprovações mais recentes, checando estilo, paleta e tratamento de renderização.
8. Arquive com disciplina: vencedor com nome sistemático (projeto, assunto, APPROVED, versão), prompt e conjunto de âncoras que o produziram; rejeitos/quase-aprovados como alternates, nunca misturados à pasta de aprovados.
9. Realimente as falhas no prompt: motivo de rejeição vira linha nova na especificação negativa ou na lista de cânone. Falha vista uma vez vai para as notas da cena; vista duas vezes, para a especificação negativa permanente.

## Ferramentas/permissões
Ferramentas de geração/edição de imagem citadas nas fontes do manual (Midjourney character/style reference, OpenAI image generation, Gemini image generation, Adobe Firefly, Runway) — nenhuma permissão específica; as folhas de modelo e a arte de capa aprovadas do projeto superam qualquer orientação de vendor para questões de cânone.

## Limites e riscos
- Gerar sem texto essencial dentro da imagem: palavras, números e conteúdo educacional entram depois como layout editável; texto gerado sai garbled.
- A folha aprovada governa sobre o brief escrito quando divergem.
- Consistência entre ferramentas diferentes é o caso mais difícil: âncoras restringem geradores diferentes de formas diferentes (hipótese do manual: âncoras seguram igualmente bem entre vendors — plausível, não medido).
- Defeitos localizados únicos são candidatos a reparo/edição; defeitos difusos (era errada, atributos trocados, desvio global de estilo) exigem regeneração.
- Lista de cânone deve ficar curta e só com detalhes pass/fail verdadeiros; preferências decorativas ficam na orientação de estilo.

## Critérios de aceite
- Folha de modelo aprovada existe para cada personagem da cena, com detalhes de cânone legíveis
- Lista de cânone colada verbatim no brief, por personagem, não parafraseada de memória
- Detalhes de cânone fraseados mensuravelmente (pass/fail)
- Blocos de identidade e de situação escritos separadamente no brief
- Imagens âncora anexadas (folha do personagem e referência de locação)
- Era e nível tecnológico declarados explicitamente no texto da cena
- Especificação negativa inclui todos os modos de falha já vistos, mais recentes primeiro
- Configurações de força de referência (quando oferecidas) iguais às da última cena aprovada do tipo
- Nenhum texto/número essencial pedido dentro da imagem gerada
- Candidatos gerados no plural, cull rápido, depois auditoria em profundidade
- QC linha a linha contra a lista de cânone, mais passagem de conjunto lado a lado
- Vencedor arquivado com nome padrão, versão do prompt e conjunto de âncoras
- Rejeitos fora do conjunto aprovado
- Novos modos de falha registrados de volta no template do prompt

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
