# SKILL-HERMES-AUTO-005 — Automação de Documentos (template + variável, sem campo inventado)

**Status:** DOCUMENTED (criada em 2026-12-08 — conhecimento documentado, não capacidade certificada)
**Versão:** 1.0

## Ideia central

Documento repetitivo (contrato, proposta, relatório, recibo) nasce de template aprovado + dados reais, nunca de redação livre a cada vez. A regra que sustenta tudo: **gerado ≠ aprovado** — a automação monta, um humano confere e aprova antes de valer — e **dado que falta bloqueia a geração**: campo inventado em documento é o erro que esta skill existe pra tornar impossível.

## Constituição das automações (vale pra toda a família AUTO)

1. **Portão humano** — nenhum documento gerado é enviado, assinado ou cobrado sem revisão e aprovação de quem responde por ele.
2. **Idempotência** — gerar 2× com os mesmos dados produz o mesmo documento, com o mesmo número/versão: numeração controlada, nunca duplicada.
3. **Log auditável** — cada documento gerado registra template e versão usados, fonte de cada dado e quem aprovou.
4. **Kill switch** — template com defeito é suspenso em 1 ação e documentos dele param de sair até a correção ser aprovada.

## Quando usar

- Documento que se repete com dados variáveis: propostas comerciais, contratos de serviço, recibos, relatórios periódicos, termos, orçamentos.
- Pra transformar um documento "que alguém redige do zero toda vez" em template governado.
- Pra auditar documento gerado com dado errado, cláusula velha ou numeração furada.

## Entradas

- O documento-modelo aprovado (a versão que o negócio considera correta hoje) e quem aprova mudanças nele.
- A fonte de cada variável (sistema, planilha, cadastro, KB do negócio) — variável sem fonte declarada não entra no template.
- Regras do documento: numeração, validade, idioma(s), formato final (PDF, Doc), onde arquiva.

## Método

1. **Dissecar o modelo.** Separar o que é fixo (cláusulas, estrutura) do que é variável (nomes, valores, datas, prazos). Cada variável ganha nome, tipo e fonte. Texto fixo com dado disfarçado ("o valor é sempre X" que um dia muda) é achado nº 1 da dissecação.
2. **Template versionado.** Template vive com versão (v1, v2…) e changelog: o que mudou, quem aprovou, quando. Documento gerado carimba a versão do template que o gerou — reconstruir "qual texto valia naquele dia" precisa ser possível sempre.
3. **Regra do dado faltante.** Variável obrigatória sem dado = geração BLOQUEADA com a lista exata do que falta e de onde deveria vir. Variável opcional sem dado = some do documento (ou sai com o marcador aprovado pra ausência) — nunca um chute, um "a combinar" não previsto ou o valor do documento anterior.
4. **Geração.** Montar o documento substituindo variáveis, formatar no padrão do negócio e conferir por amostragem automática: nenhum marcador `{{...}}` pode sobreviver no documento final — marcador vazado é falha crítica que impede a entrega.
5. **Portão de revisão.** O gerado vai pra aprovação com um resumo do que variou neste documento (valores, prazos, condições especiais) — revisor confere o variável e as exceções, não relê cláusula fixa aprovada toda vez. Documento jurídico ou de valor alto: revisão completa, sem exceção de amostragem.
6. **Numeração e arquivo.** Ao aprovar: número sequencial único, arquivo no lugar oficial do negócio (pasta/Drive do projeto), log com template@versão + fontes + aprovador. Cópia solta em chat não é o documento — o arquivado é.
7. **Manutenção de template.** Mudança de lei, preço-base ou política dispara revisão do template (não edição silenciosa): nova versão, aprovação, e documentos futuros nascem dela; documentos já emitidos NÃO são reescritos retroativamente.

## Saídas

- Template versionado com mapa de variáveis e fontes, documentos gerados e aprovados com numeração, log de geração/aprovação.

## Encadeia (não duplica)

- `automacoes-sem-codigo` (AUTO-001) quando a geração entra num fluxo maior (gerou → avisa → registra).
- `atendimento-ao-cliente` (SKILL-HERMES-NEG-001) consome os documentos aprovados como parte da KB/respostas — documento não aprovado não vira resposta de atendimento.
- `arquivos-zip` (SKILL-HERMES-ARQ-001) empacota conjuntos de documentos pra entrega.

## Regras

- Valor, prazo e nome próprios são copiados da fonte caractere a caractere — nunca de memória, nunca "aproximados".
- Template de contrato não é aconselhamento jurídico: a skill monta e governa o template que o negócio (e seu advogado, quando houver) aprovou; ela não redige cláusula nova por conta própria.
- Documento com dado pessoal segue o destino oficial do negócio — nada de gerar em pasta temporária e esquecer lá.

## Limites honestos

- A automação garante consistência com o template, não correção do template: se a cláusula aprovada estiver errada, todos os documentos nascem errados juntos — por isso o portão de versão é humano e registrado.
- Formatação complexa (tabelas aninhadas, layout jurídico rígido) pode exigir conferência visual do PDF final; o desenho declara quando a conferência é obrigatória.
- Esta skill cria o sistema de templates; gerar documento real de negócio segue a aprovação do Felipe e do dono do documento.

## Critérios de homologação (→ TESTED)

- Um template real montado de um documento real do Felipe + um documento gerado dele a partir de dados reais, com bloqueio demonstrado ao remover um dado obrigatório e aprovação registrada.

## Evidências

- (vazia — nasce DOCUMENTED em 2026-12-08)
