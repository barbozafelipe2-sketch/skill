# SKILL-HERMES-MKT-030 — Turn Reports Into Decisions

- **ID:** SKILL-HERMES-MKT-030
- **Versão:** 1.0.1 (2026-11-29; auditoria 2026-12-03)
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada; vira TESTED só após execução numa tarefa real com evidência registrada)
- **Fonte:** prompt nº 30 de Chase Dimond, "30 Marketing ChatGPT Prompts" (Threads, 28/11/2026) — usado só como TEMA. Método construído por pesquisa própria (fontes citadas na seção Fontes).
- **Origem:** encomenda do Felipe (2026-11-29) via Radar Skill Factory: transformar os 30 prompts em skills com método pesquisado.

## Propósito

Converter um relatório de marketing — que por natureza só diz **o que aconteceu** — num instrumento de gestão com exatamente **5 decisões, 5 ações e 5 perguntas** para a próxima revisão. A skill força a travessia que a maioria dos relatórios não faz: relatório (o que aconteceu) → análise (por que aconteceu) → decisão (o que muda). Decisão sem evidência citada, ação sem dono e prazo, e pergunta que não é hipótese testável são reprovadas e reescritas.

## Quando usar

- Na reunião/revisão periódica (semanal, quinzenal ou mensal) de marketing de um negócio ou cliente.
- Ao receber um relatório de agência, plataforma ou ferramenta e precisar responder "e agora, o que fazemos?".
- Como etapa final do ciclo: depois de analisar os dados com a SKILL-HERMES-MKT-028 e/ou lendo o painel montado com a SKILL-HERMES-MKT-029.

## Quando NÃO usar

- Quando o "relatório" é só uma tabela crua sem período/contexto: primeiro rodar a análise da SKILL-HERMES-MKT-028 (qualidade do dado, segmentação, armadilhas). Decidir sobre dado não auditado é proibido nesta skill.
- Para decisões irreversíveis ou de alto valor (contratos anuais, demissões, troca de posicionamento) — essas exigem análise própria; esta skill pode preparar o resumo, não substituí-la.
- Para gerar 5/5/5 artificiais: se o relatório só sustenta 2 decisões reais, entregar 2 decisões + registrar por que as outras 3 viraram perguntas. O formato serve à decisão, não o contrário (ver Etapa 7).

## Entradas

1. **O relatório** (obrigatório): métricas, período, comparativo e, idealmente, os achados já validados (saída da SKILL-HERMES-MKT-028 ou painel da SKILL-HERMES-MKT-029).
2. **Decisões em aberto** (desejável): o que ficou pendente da revisão anterior e o status das ações prometidas.
3. **Restrições vigentes** (desejável): orçamento disponível, capacidade da equipe, prazos externos (sazonalidade, contratos).
4. **Quem decide** (obrigatório, perguntar se faltar): nome de quem tem autoridade para aprovar cada tipo de decisão (verba, oferta, canal, produto). Decisão sem decisor nomeado vira sugestão — rotular como tal.

## Saídas

Um documento de revisão (máx. 2 páginas) com:

1. **Cabeçalho:** período, data da revisão, decisor(es), link/referência do relatório-fonte.
2. **Status das ações anteriores:** feitas / em curso / abandonadas (com motivo) — antes de qualquer decisão nova.
3. **5 decisões:** cada uma com evidência citada, alternativa rejeitada, impacto esperado, critério de reversão e decisor.
4. **5 ações:** cada uma derivada de uma decisão, com dono, prazo, entregável verificável e métrica de acompanhamento.
5. **5 perguntas para a próxima revisão:** cada uma formulada como hipótese testável, com o dado/experimento que a responde e a data em que será respondida.
6. **Registro de dissensos e riscos:** o que foi decidido contra alguma evidência ou com confiança baixa, assumido explicitamente.

## Procedimento

### Etapa 1 — Separar o relatório em três pilhas
Classificar cada afirmação relevante do relatório em:
1. **Fato:** o que aconteceu, com número, período e fonte ("conversões do canal X caíram 22% em novembro vs. outubro").
2. **Interpretação:** por que se acredita que aconteceu ("a queda coincide com a troca da landing page no dia 8").
3. **Opinião/sugestão solta:** qualquer "devíamos…" sem fato nem interpretação amarrados.
Só fatos entram como evidência de decisão. Interpretações entram rotuladas como hipótese (com nível de confiança). Sugestões soltas voltam para a pilha de perguntas ou são descartadas.
**Critério de qualidade:** se uma "evidência" não tem número + período + fonte, ela ainda não é um fato — rebaixar.

### Etapa 2 — Cobrar a revisão anterior antes de decidir qualquer coisa nova
1. Listar as 5 ações da revisão passada e marcar: entregue / parcial / não entregue / abandonada (e por quê).
2. Para cada decisão passada com critério de reversão registrado: o critério foi atingido? Se sim, a decisão entra automaticamente na pauta de reversão desta revisão.
3. **Critério de qualidade:** nenhuma decisão nova é registrada antes deste status. Revisão que só olha para frente ensina a equipe que compromisso não é cobrado.

### Etapa 3 — Gerar decisões candidatas a partir dos desvios
Fontes legítimas de decisão, nesta ordem de prioridade:
1. **Desvio vs. meta** no painel (métrica fora da faixa): decidir corrigir, aceitar ou mudar a meta — "não fazer nada" também é decisão, se for explícita e fundamentada.
2. **Critério de reversão atingido** (Etapa 2).
3. **Achado segmentado forte** da análise (efeito concentrado num canal/público/oferta).
4. **Pergunta da revisão anterior que foi respondida** pelos dados novos.
Para cada candidata, escrever a decisão como mudança observável: "a partir de [data], fazemos X em vez de Y" — decisão que não muda comportamento, verba, oferta ou prioridade não é decisão.

### Etapa 4 — Amarrar cada decisão à evidência e ao critério de reversão
Ficha obrigatória por decisão:
1. **Decisão:** uma frase, no formato da Etapa 3.
2. **Evidência:** fato(s) da Etapa 1 que a sustentam, com número/período/fonte citados. Se a evidência for só correlação observacional, escrever isso na ficha (ver limites na SKILL-HERMES-MKT-028: correlação gera hipótese; decisão grande sobre correlação exige teste desenhado na própria ficha).
3. **Alternativa considerada e rejeitada:** e o motivo da rejeição. Decisão sem alternativa registrada provavelmente não foi pensada — foi impulso.
4. **Impacto esperado:** métrica que deve se mover, direção e ordem de grandeza, em que prazo.
5. **Critério de reversão:** "mudamos de ideia se ___" — uma condição observável e datada (ex.: "se a taxa de fechamento do canal novo não passar de X% em 30 dias, voltamos a verba ao canal antigo"). Este é o item que mais falta em decisões reais e o que mais vale na revisão seguinte.
6. **Decisor:** quem aprovou, com data.
7. Aplicar o teste de Kaushik como portão final: a cadeia fato → "so what?" ×3 precisa terminar nesta decisão como ação; se a cadeia não fecha, a candidata volta para perguntas [1].
**Critério de qualidade:** decisão sem evidência citada OU sem critério de reversão = reprovada, reescrever ou rebaixar para pergunta.

### Etapa 5 — Derivar as 5 ações das decisões (não do relatório)
1. Cada ação nasce de uma decisão numerada ("ação 3 ↔ decisão 2"), nunca direto de um gráfico.
2. Ficha da ação: verbo + entregável verificável ("publicar nova landing com oferta B e UTM padronizada", não "melhorar a landing") · dono nomeado · prazo (data) · recurso necessário (verba/horas) · como se verifica a conclusão (link, número, print, registro).
3. No máximo UMA ação crítica por dono por ciclo — sobrecarga disfarçada de plano é plano furado.
4. Se uma decisão não gera ação nenhuma, ela era declaração de intenção: reescrever ou remover.
**Critério de qualidade:** um terceiro consegue, no prazo, dizer "feito/não feito" de cada ação sem perguntar a ninguém.

### Etapa 6 — Formular as 5 perguntas como hipóteses testáveis
Pergunta boa nesta skill NÃO é dúvida solta ("como melhorar o engajamento?"). É uma hipótese com teste e data:
1. **Formato obrigatório:** "Acreditamos que [hipótese]. Vamos testar com [dado/experimento/consulta]. Saberemos em [data da próxima revisão] se [critério de leitura]."
2. Fontes de perguntas: interpretações não confirmadas da Etapa 1 · o que os dados **não provam** (saída da SKILL-HERMES-MKT-028) · setas da árvore de KPIs que não responderam como esperado (SKILL-HERMES-MKT-029) · segmentos nunca medidos.
3. Cada pergunta tem um responsável por trazer a resposta — pergunta sem dono é enfeite.
4. Ordenar por valor da resposta: primeiro as que, respondidas, mudam verba ou oferta; curiosidades vão por último ou caem.
**Critério de qualidade:** se a pergunta não pode ser respondida com um dado nomeado até a próxima revisão, reformular até poder — ou descartar.

### Etapa 7 — Fechar o 5/5/5 com honestidade numérica
1. Alvo é 5 decisões, 5 ações, 5 perguntas — mas conteúdo manda no formato: sustentando menos, entregar menos e escrever explicitamente "só 3 decisões sustentadas; as outras 2 candidatas viraram as perguntas 1 e 2".
2. Nunca inflar: decisão duplicada com palavras diferentes, ação que é só "continuar acompanhando" ou pergunta retórica reprovam no aceite.
3. Registrar dissensos: quem discordou de qual decisão e com que argumento — para a revisão futura saber o que foi assumido sob incerteza.

### Etapa 8 — Publicar e agendar a cobrança
1. Enviar o documento a todos os donos de ação no mesmo dia da revisão.
2. Agendar a próxima revisão já com data, trazendo este documento como pauta inicial (a Etapa 2 da próxima execução lê este registro).
3. Arquivar junto ao relatório-fonte: decisão sem rastro até o dado que a gerou perde valor em 30 dias.

## Método e frameworks

### Relatório ≠ análise ≠ decisão (a distinção central)
A tradição de Kaushik em analytics acionável é a espinha dorsal desta skill: relatórios que só despejam números ("data puke", na expressão dele) transferem a interpretação para quem lê e não produzem ação; o trabalho do analista é entregar insight, recomendação e impacto, não a tabela [1]. Operacionalmente: **relatório** responde "o que aconteceu?" (fatos com número/período/fonte); **análise** responde "por quê?" (interpretações, sempre rotuladas como hipótese até prova melhor); **decisão** responde "o que muda?" (comportamento, verba, oferta ou prioridade, com dono e critério de reversão). Misturar as três camadas é o defeito que a Etapa 1 existe para corrigir.

### O teste "so what?" como portão de decisão
Kaushik propõe perguntar "so what?" três vezes a cada métrica: se ao terceiro nível não surge uma recomendação de ação, a métrica não merecia estar no relatório [1]. Esta skill inverte o uso do teste: ele vira portão de entrada das decisões — só vira decisão o achado cuja cadeia de "so what?" fecha numa ação concreta (Etapa 4, passo 7). Nos exemplos de Kaushik, a taxa de conversão segmentada das principais palavras-chave fecha a cadeia já na primeira pergunta (realocar verba às palavras com melhor desempenho), enquanto métricas como "% de visitantes recorrentes" não fecham — e por isso geram, no máximo, perguntas, nunca decisões [1].

### Critério de reversão: decidir já sabendo o que mudaria a decisão
Toda decisão de marketing é uma aposta sob incerteza. Registrar na hora da decisão **que observação futura a reverteria** cumpre três funções: (1) impede apego — a reversão deixa de ser derrota e vira plano; (2) define o que medir no ciclo seguinte (o critério vira item de pauta automático, Etapa 2); (3) separa decisão de convicção — quem não consegue escrever o critério provavelmente está decidindo por preferência, não por evidência. O critério precisa ser observável ("taxa < X% até [data]"), não um sentimento ("se não estiver funcionando").

### Pergunta boa = hipótese testável
Uma pergunta só merece entrar nas 5 se puder ser **respondida por um dado nomeado, numa data nomeada, com um critério de leitura nomeado** (Etapa 6). Isso a transforma de dúvida em experimento mínimo. A ligação com a North Star e os inputs (Amplitude) aparece aqui: as melhores perguntas de revisão costumam ser sobre as setas da árvore de KPIs — "o input subiu e a North Star não respondeu: a hipótese causal estava errada ou a execução falhou?" [2]. Perguntas assim protegem o negócio de continuar investindo numa teoria de crescimento falsa.

### Por que 5/5/5 (e quando quebrar)
O número é uma disciplina de foco, herdada do prompt-tema e compatível com o princípio das "poucas métricas críticas" de Kaushik [1] e com os 3–5 inputs da Amplitude [2]: listas longas diluem dono e prazo até virarem decoração. A Etapa 7 existe porque a disciplina tem limite: forçar 5 decisões num mês sem desvios relevantes fabrica trabalho. O formato é andaime; a evidência é o prédio.

## Ferramentas e permissões

- Nenhuma ferramenta externa é obrigatória: a skill opera sobre o relatório e os documentos que o usuário/agência fornecer (texto, planilha ou painel já montado pelas skills MKT-028/029).
- Não inventar métricas nem buscar números em fontes não citadas no relatório: dado que falta vira pergunta da próxima revisão, não estimativa.
- Publicar o documento de revisão, enviá-lo a terceiros ou agendar a cobrança (Etapa 8) só com aprovação de quem decide (Entrada 4).

## Fontes

Nota de pesquisa (2026-11-29): as fontes abaixo foram localizadas via busca e **abertas** nesta sessão; o texto da skill apoia-se no conteúdo efetivamente lido delas.

1. Avinash Kaushik, "Kill Useless Web Metrics: Apply The 'Three Layers Of So What' Test", Occam's Razor (kaushik.net) — https://www.kaushik.net/avinash/kill-useless-web-metrics-apply-so-what-test/
2. Amplitude, "Every Product Needs a North Star Metric: Here's How to Find Yours" (amplitude.com) — https://amplitude.com/blog/product-north-star-metric?ref=https://product-frameworks.com

## Exemplo trabalhado

**Caso: Olympus Adventures — workbook infantil em inglês (pré-lançamento, fase de testes de conteúdo orgânico).**
Relatório do mês (resumo): Reels de demonstração de páginas tiveram 3× mais salvamentos que os Reels de capa; comentários de adultos perguntando preço/onde comprar apareceram nos posts de demonstração; nenhum link de compra ativo ainda (decisão prévia: nada de CTA antes do Gate 2 — prova impressa + checkout testado).

- **Status anterior:** ação "produzir 4 Reels de demonstração" = entregue; ação "definir fornecedor POD" = parcial (2 orçamentos, falta o terceiro).
- **Decisões (extrato, 2 das 5):**
  1. *Priorizar demonstrações de página sobre capas na pauta do próximo mês (proporção 3:1).* Evidência: salvamentos 3× maiores nos Reels de demonstração no período (relatório citado). Alternativa rejeitada: dobrar frequência total de posts (sem capacidade de produção; diluiria qualidade). Impacto esperado: manter/crescer salvamentos por post. **Reversão:** se nos próximos 6 posts a média de salvamentos das demonstrações cair abaixo da média atual das capas, voltar a 1:1 e investigar formato.
  2. *Manter zero CTA de compra até o Gate 2, mas adicionar resposta padrão nos comentários com lista de espera.* Evidência: perguntas de preço recorrentes nos comentários (demanda existe), combinadas com a regra já decidida de não vender antes da prova física. **Reversão:** Gate 2 concluído (prova aprovada + checkout testado) encerra esta decisão automaticamente.
- **Ações (extrato):** (1) montar pauta 3:1 do mês — dono: produção de conteúdo; prazo: dia 5; verificação: calendário publicado. (2) escrever e fixar a resposta padrão de lista de espera — dono: atendimento; prazo: 48h; verificação: print do comentário fixado.
- **Perguntas (extrato):** "Acreditamos que salvamento alto em demonstração indica intenção de compra do adulto, não só entretenimento. Vamos testar cruzando salvamentos com inscrições na lista de espera por post. Saberemos na próxima revisão se posts no quartil superior de salvamentos geram ≥2× inscrições que os demais."

## Limites e riscos

- A skill não conserta relatório ruim: sem a camada de análise (SKILL-HERMES-MKT-028), ela produz decisões bem formatadas sobre fatos mal verificados — o formato pode até aumentar a falsa confiança. Por isso a Etapa 1 rebaixa "fato" sem número/período/fonte.
- Critério de reversão pode virar teatro se ninguém o cobrar: a Etapa 2 (cobrar a revisão anterior primeiro) é obrigatória, não opcional.
- Em negócios de uma pessoa só (caso comum do Felipe), decisor, dono e executor são a mesma pessoa — a skill continua útil como registro contra a própria memória, mas o "dissenso" da Etapa 7 pode ser substituído por "maior risco assumido".
- Decisões com prazo de maturação maior que o ciclo de revisão (marca, SEO) precisam de critério de reversão com data compatível, senão serão revertidas por impaciência, não por evidência.

## Critérios de aceite

- [ ] Status das ações da revisão anterior registrado antes das decisões novas.
- [ ] Exatamente 5/5/5 — ou menos, com a justificativa explícita da Etapa 7; zero itens de enchimento.
- [ ] Toda decisão tem: frase de mudança, evidência citada (número/período/fonte), alternativa rejeitada, impacto esperado, critério de reversão observável e datado, decisor.
- [ ] Toda ação deriva de uma decisão numerada e tem dono, prazo em data, entregável verificável e forma de verificação.
- [ ] Toda pergunta segue o formato hipótese + teste + data + critério de leitura, com responsável pela resposta.
- [ ] Nenhuma decisão sustentada apenas por correlação é apresentada como causal sem o rótulo e o teste correspondente.
- [ ] Próxima revisão agendada com data antes do encerramento desta.

## Evidências e testes

Nenhuma execução real ainda. Esta skill nasceu DOCUMENTED em 2026-11-29, construída por pesquisa nas fontes citadas. Só vira TESTED após conduzir uma revisão real completa (ex.: revisão mensal de um negócio do Felipe), com o documento 5/5/5 arquivado e cobrado na revisão seguinte — é a cobrança, não a primeira reunião, que comprova o método.

## Changelog da auditoria (2026-12-03)
- 2026-12-03 — Auto-auditoria lote 10: adicionada a seção Ferramentas e permissões (única lacuna do SKILL MODE; propósito, Quando usar/NÃO usar, Entradas, Saídas, Limites e Critérios já estavam completos). Versão 1.0.0 → 1.0.1. Nenhuma promoção a TESTED (auditar o texto não é usar a skill).
