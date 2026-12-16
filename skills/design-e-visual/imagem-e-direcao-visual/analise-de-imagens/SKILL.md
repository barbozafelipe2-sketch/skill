---
name: analise-de-imagens
description: "Analyze images (photos, screenshots, generated images, photographed documents) with structured method: objective inventory of visible elements, answer to the question, defects with location, separating observed from inferred or indeterminate. Use for 'what's in this photo', quality checks, verifying generated images against specs, or when image is evidence. Triggers: analyze image, describe photo, check this image, visual inspection, what's in the picture."
---

# SKILL-CAP-062 — Análise de Imagens (inspeção visual com procedimento)

- **Fonte:** Programa 100 Capacidades (lista do Felipe, 2026-12-14) — capacidade 62; a plataforma enxerga imagens, mas não havia SKILL com procedimento próprio de análise (as existentes são de direção/geração)
- **Modo:** SKILL MODE (procedimento executável)
- **Versão:** 1.0.1 · **Estado:** TESTED (homologada em 2026-12-15 pelo programa horário de testes — ver Evidências)
- **Classificação interna:** DOCUMENTED
- **Scan SkillSpector (2026-12-14, --no-llm, pós-criação):** SAFE — score 0, 0 issue(s). Relatório: `scans/cap62-analise-de-imagens.json`

## Objetivo
Descrever e avaliar imagens (fotos, prints, documentos fotografados, imagens geradas) com método: inventário objetivo do que está na imagem, leitura do que importa pra pergunta feita e veredito sobre defeitos/qualidade — separando o que se VÊ do que se INFERE. Análise de imagem sem método vira impressão com vocabulário.

## Ativação
Pedido de "o que tem nessa foto", "descreve essa imagem", "tem algum problema nesse print/design", "confere se a imagem gerada saiu certa", ou quando uma imagem é evidência de uma decisão.

## Entradas
- A imagem (arquivo ou upload) e a pergunta: descrição, busca de um elemento, avaliação de qualidade, conferência contra uma especificação.
- A especificação de referência, quando houver (o que a imagem DEVERIA conter).

## Saídas
- Análise estruturada: inventário (elementos, textos visíveis transcritos literalmente), resposta à pergunta, e defeitos/observações com localização na imagem (região, não coordenadas inventadas).
- Separação explícita: observado × inferido × não-visível/indeterminado.

## Ferramentas e permissões
- Visão do modelo sobre a imagem fornecida; ferramenta de localização visual (grounding) quando a pergunta exige posição/contagem precisa de elementos.
- Ampliação/recorte pra detalhe pequeno (texto miúdo, defeito local) — analisar detalhe em imagem reduzida é onde nasce a alucinação visual.
- Imagens do usuário tratadas como dados dele: descrever pra ele, nunca republicar.

## Procedimento
1. **Inventário antes de interpretar:** listar o que está objetivamente na imagem — cena, objetos, pessoas (sem identificar quem são), textos visíveis (transcrever EXATAMENTE; texto ilegível se declara ilegível, não se completa), cores/luz dominantes.
2. **Responder à pergunta com o inventário:** localizar a resposta nos elementos listados; se a pergunta é de contagem/posição, usar a ferramenta de grounding em vez de estimar de olho.
3. **Conferência contra especificação (quando houver):** item a item da spec — presente/ausente/diferente. Imagem gerada se audita contra o prompt/spec que a pediu, não contra o gosto.
4. **Defeitos com endereço:** cada problema apontado diz ONDE (canto superior, centro, segundo plano) e o que está errado (anatomia, texto garbled, objeto duplicado, sombra impossível). "A imagem está estranha" não é análise.
5. **Fechar com os limites:** o que a imagem não permite concluir (resolução, ângulo, o que está fora do quadro) declarado em 1–2 linhas.

## Critérios de aceitação
- Nenhum texto "lido" que não esteja legível na imagem; nenhuma identificação de pessoa real por rosto.
- Contagens e posições críticas via grounding, não estimativa.
- Observado, inferido e indeterminado separados na entrega.

## Checklist de verificação
- [ ] Inventário objetivo feito antes de qualquer interpretação
- [ ] Textos visíveis transcritos literalmente (ilegível declarado como tal)
- [ ] Observado / inferido / indeterminado separados
- [ ] Defeitos com localização na imagem
- [ ] Limites da imagem declarados

## Testes
- **Positivo:** print de app com um erro visível → a análise transcreve a mensagem de erro literal e localiza o componente.
- **Negativo:** imagem gerada com texto distorcido no fundo → a análise declara o texto ilegível/distorcido em vez de "ler" um texto plausível inventado.

## Limites e riscos
- Resolução e compressão limitam o detalhe legível: declarar quando a conclusão depende de detalhe no limite.
- Análise descreve a imagem, não o mundo: foto pode ser antiga, editada ou fora de contexto — metadados (capacidade 20) complementam quando a pergunta é de origem/data.
- Nada de reconhecimento facial pra identificar pessoas — descrever presença e características gerais é o limite.

## Tratamento de erros
- Imagem não abre/corrompida → reportar e pedir reenvio; nunca analisar "de memória" uma imagem não vista.
- Pergunta ambígua sobre imagem complexa → entregar o inventário e perguntar o foco, em vez de escolher um foco silencioso.

## Evidências de execução
- **TESTED em 2026-12-15** (programa horário de testes de skills): duas fixtures com verdade-terreno cobrindo os testes positivo e negativo da própria skill — print de app fictício com erro visível (transcrição literal exata de "ERRO 503 / Servico indisponivel / Tente novamente em alguns minutos.", sem corrigir acentos ausentes no pixel; contagens e posições via grounding: 2 botões no diálogo, 3 ícones na base, ícone de erro em (500,408)) e pôster com texto de fundo distorcido (faixa declarada ILEGÍVEL/DISTORCIDO, nenhuma palavra inventada); conferência item a item contra spec pré-escrita, observado × inferido × indeterminado separados; QC por script 17/17. Entregável: ~/workspace/skill-testing/analise-de-imagens-test/deliver/ANALYSIS.md; relatório: ~/workspace/skill-testing/analise-de-imagens-test/REPORT.md
