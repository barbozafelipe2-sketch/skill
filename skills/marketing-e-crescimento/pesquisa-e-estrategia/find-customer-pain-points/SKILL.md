# SKILL-HERMES-MKT-001 — Find Customer Pain Points

- **ID:** SKILL-HERMES-MKT-001
- **Versão:** 1.0.1 (2026-11-29)
- **Status:** TESTED (2026-12-08 — executada em tarefa real com evidência registrada; ver Evidências e testes)
- **Fonte:** prompt nº 1 de Chase Dimond, "30 Marketing ChatGPT Prompts" (Threads, 28/11/2026) — usado só como TEMA. Método construído por pesquisa própria (fontes citadas na seção Fontes).
- **Origem:** encomenda do Felipe (2026-11-29) via Radar Skill Factory: transformar os 30 prompts em skills com método pesquisado.

## Propósito

Encontrar 10 dores específicas, verificáveis e citáveis de um público-alvo ao lidar com um problema — não uma lista genérica gerada por intuição. Cada dor sai com: situação concreta, job que a pessoa tenta concluir, citação literal ou comportamento observado, consequência, custo estimado e nível de confiança. A skill serve para decidir copy, oferta, produto e perguntas de entrevista com base em evidência, não em opinião sobre o cliente.

## Quando usar

- Antes de escrever copy, landing page, anúncio ou roteiro de vendas para um público novo.
- Antes de criar ou priorizar funcionalidade, serviço ou bônus.
- Quando o Felipe pede "dores", "pain points", "o que incomoda" ou "por que não compram".
- Quando há reviews, comentários, tickets ou entrevistas disponíveis para minerar.
- Para preparar um roteiro de entrevistas que não induza a resposta.

## Quando NÃO usar

- Quando a pergunta é sobre posicionamento contra concorrentes específicos — use a SKILL-HERMES-MKT-003.
- Quando a pergunta é sobre lacunas de mercado/oportunidade de negócio — use a SKILL-HERMES-MKT-002.
- Para inventar personas demográficas sem comportamento: idade/renda não explicam a compra (ver Método).
- Como substituto de teste de demanda: dor relatada sem comportamento, workaround ou custo não prova disposição a pagar.
- Em temas regulados (saúde, finanças, jurídico) sem validação de especialista — a skill levanta hipóteses, não parecer técnico.

## Entradas

- **Obrigatórias:** público-alvo delimitado (quem, em que contexto — não "todo mundo"); problema/área (ex.: "contratar limpeza entre hóspedes"); oferta atual ou pretendida, se houver.
- **Fortemente recomendadas:** 1 fonte primária pelo menos — reviews (Amazon, G2, Capterra, App Store, Google), threads (Reddit, fóruns, grupos), comentários (YouTube, redes sociais), tickets, transcrições ou anotações de conversa.
- **Opcionais:** concorrentes/alternativas atuais do cliente (inclui "fazer na mão" e "não fazer nada"); recorte geográfico e de idioma; prazo/orçamento do cliente para lidar com a dor.
- Se não houver fonte primária, declare isso na saída e rebaixe todas as dores para confiança BAIXA/HIPÓTESE.

## Saídas

1. Tabela com exatamente 10 dores, ordenadas por (frequência × intensidade × custo), cada uma com: título curto, job, situação-gatilho, evidência (citação literal + fonte), consequência, custo/impacto, workaround atual, nível na escada de especificidade, confiança (ALTA/MÉDIA/BAIXA).
2. Banco de citações literais (Voice of Customer) — frases copiadas, sem paráfrase, com fonte.
3. Lista de perguntas de entrevista estilo Mom Test para validar as 3 dores principais.
4. Seção "descartadas": dores genéricas encontradas e por que foram rejeitadas ou reescritas.

## Procedimento

1. **Delimitar o job antes da dor.** Escreva o job central no formato verbo + objeto + clarificador de contexto, sem citar solução/produto. Ex.: "minimizar o risco de receber mal o próximo hóspede após um checkout tardio". Critério: se a frase cita uma funcionalidade, reescreva.
2. **Mapear as alternativas reais.** Liste o que a pessoa contrata hoje para esse job: concorrente, planilha/processo manual, contratar alguém, adiar, não fazer nada. Critério: incluir pelo menos uma alternativa não-comercial; sem isso, a análise está enviesada.
3. **Coletar evidência em pelo menos 2 tipos de fonte.** Minere reviews extremos (1–2 e 5 estrelas dizem mais que 3 estrelas), threads de reclamação/recomendação e comentários. Meta mínima: 30 trechos literais ou 10 conversas/transcrições. Registre trecho, fonte, data e contexto de cada um — nunca parafraseie nesta etapa.
4. **Extrair com a lente JTBD.** Para cada trecho, anote: progresso buscado, circunstância, dimensão (funcional, social, emocional), forças em jogo — empurrão da situação atual, atração da novidade, ansiedade com a mudança, hábito do jeito antigo. Critério: trecho sem circunstância não vira dor, volta para a coleta.
5. **Formular outcomes, não features (ODI).** Converta cada necessidade em resultado desejado mensurável: direção (minimizar/aumentar) + métrica (tempo, probabilidade, número) + objeto + contexto. Ex.: "minimizar o tempo para confirmar que a unidade está pronta antes do check-in". Rejeite statements que nomeiam solução.
6. **Subir a escada de especificidade.** Para cada candidata, force 4 degraus: (1) genérica — "é estressante"; (2) situação — quando, onde, com quem acontece; (3) consequência — o que acontece se nada mudar; (4) custo — tempo, dinheiro, reputação ou emoção quantificados ou descritos pelo próprio cliente. Só entram no top 10 dores que chegam ao degrau 3; priorize as que chegam ao 4.
7. **Pontuar e cortar.** Frequência = nº de fontes independentes que citam o tema (não nº de repetições na mesma thread). Intensidade = carga emocional + custo. Ordene por frequência × intensidade. Se dois temas são a mesma dor com palavras diferentes, funda e some as evidências.
8. **Aplicar o filtro Mom Test à evidência.** Marque como dado ruim e exclua da pontuação: elogios vagos, promessas futuras ("eu compraria"), opiniões sobre uma ideia apresentada e pedidos de feature sem motivação escavada. Mantenha apenas: comportamento passado específico, workaround pago/improvisado, compromisso assumido (tempo, reputação ou dinheiro).
9. **Escrever as 10 dores no formato da Saída 1.** Cada dor precisa de pelo menos 1 citação literal ou comportamento documentado. Sem evidência, rotule HIPÓTESE e coloque no fim da lista — nunca misture hipótese com fato sem rótulo.
10. **Fechar com validação.** Gere 5–8 perguntas de passado específico para as 3 maiores dores ("Me conta a última vez que…", "O que você já tentou?", "Quanto isso custou?") e indique o próximo passo: entrevista, teste de oferta ou descarte.

## Método e frameworks

### Jobs-to-Be-Done (Christensen / Moesta)

A tese central, conforme o Christensen Institute e a Harvard Business School Online: pessoas não compram produtos, elas os "contratam" para fazer progresso numa circunstância específica; quando o produto falha, elas o "demitem" [1][2]. No artigo da HBR de 2016, Christensen e coautores argumentam que perfis demográficos e correlações não explicam a causa da compra — o que explica é o progresso buscado naquela circunstância [3]. Por isso esta skill começa pelo job e pela circunstância, não pela persona.

Um job tem três dimensões — funcional, social e emocional [1][2]. A dor só funcional costuma ser a menos decisiva: no caso clássico dos condomínios relatado na HBR, o bloqueio não era a planta do imóvel, e sim a ansiedade de se desfazer da mesa de jantar que representava a família; entender o job emocional/social destravou a venda [3]. Registre as três dimensões para cada dor relevante.

As forças do progresso explicam por que uma dor forte nem sempre gera troca: empurrão da situação + atração da solução nova precisam vencer hábito + ansiedade [1]. Dor sem análise de forças gera lista bonita e previsão errada.

### Outcome-Driven Innovation (Ulwick / Strategyn)

Para a Strategyn, uma necessidade bem definida não é um pedido de feature: é um *desired outcome* — a métrica que o cliente usa para julgar se o job foi bem feito [4]. Os statements seguem estrutura estável, são independentes de solução e um único job costuma gerar dezenas deles; em entrevista estruturada de 1 hora, capturam-se tipicamente 20–30 outcomes de um cliente [4]. Na ODI completa, outcomes são depois pontuados por importância × insatisfação (opportunity score); nesta skill, usamos a versão qualitativa — frequência × intensidade — e declaramos que não houve survey quantitativo quando não houver.

### The Mom Test (Rob Fitzpatrick)

O site oficial apresenta o livro como um manual prático para obter aprendizado e vendas de conversas com clientes "mesmo quando todos estão mentindo para você" — isto é, mesmo quando o interlocutor quer agradar [5]. As três regras, conforme o resumo detalhado consultado: (1) fale da vida da pessoa, não da sua ideia; (2) pergunte sobre específicos do passado, não genéricos nem futuro hipotético; (3) fale menos e ouça mais [6]. Dados ruins têm três formas: elogios, "fluff" (genéricos e promessas) e ideias/features sugeridas pelo cliente — nos três casos, volte para fatos: última vez, o que fez, o que tentou, quanto custou [6]. Sinal forte não é entusiasmo: é compromisso — a pessoa cede tempo, reputação (apresenta outra pessoa/decisor) ou dinheiro [6].

### Mineração de Voice of Customer

A linguagem literal do cliente é matéria-prima, não ilustração. A prática documentada de VoC usa fontes com vieses diferentes: Reddit e fóruns mostram linguagem sem filtro e reclamações entre pares; G2/Capterra mostram avaliação de quem pagou (extremos 1 e 5 estrelas concentram dor e outcome desejado); Amazon mostra linguagem emocional pós-experiência, inclusive em livros/produtos adjacentes ao problema; comentários de YouTube mostram reações não solicitadas [7]. Regras desta skill: mínimo de 2 tipos de fonte, citação copiada sem edição, fonte e data registradas, e desconfiança de fonte única — cada fonte super-representa um perfil (quem reclama, quem é técnico, quem já comprou).

### Escada de especificidade da dor

Ferramenta operacional desta skill (síntese dos frameworks acima, não citação de autor): genérica → situação → consequência → custo. Ela impede o erro mais comum do prompt original — aceitar "falta de tempo" como dor. "Falta de tempo" só vira achado quando se sabe em que situação, com que consequência e a que custo ela aparece, nas palavras de quem sofre.

## Template da tabela de dores (preencher sem abreviar a evidência)

| Campo | O que escrever | Erro que invalida o campo |
|---|---|---|
| Dor (título) | Frase na linguagem do cliente, curta | Título em jargão de marketing ("baixa retenção") |
| Job | Verbo + objeto + contexto, sem solução | Citar o produto como parte do job |
| Situação-gatilho | Quando/onde/com quem a dor aparece | "No dia a dia", sem episódio |
| Evidência | Citação literal + fonte + data | Paráfrase apresentada como citação |
| Workaround atual | O que a pessoa faz hoje, inclusive improviso pago | "Nenhum" sem ter perguntado o que ela já tentou |
| Consequência | O que acontece se nada mudar | Consequência presumida pelo analista |
| Custo | Tempo/dinheiro/reputação, quantificado ou descrito pelo cliente | Número inventado para "dar peso" |
| Dimensões JTBD | Funcional / social / emocional — marcar as presentes | Só a funcional, por preguiça de leitura |
| Forças | Empurrão e atração vs. hábito e ansiedade | Ignorar por que a pessoa ainda não trocou |
| Confiança | ALTA (≥3 fontes independentes + comportamento) / MÉDIA (2 fontes) / BAIXA ou HIPÓTESE (1 fonte ou opinião) | Confiança alta com fonte única |

## Pontuação (versão qualitativa, declarar que não houve survey)

- Frequência 1–3: 1 = uma fonte; 2 = duas fontes independentes; 3 = três ou mais, de tipos diferentes.
- Intensidade 1–3: 1 = incômodo; 2 = atrapalha resultado ou gera retrabalho; 3 = gera perda, troca de fornecedor ou emoção forte documentada.
- Custo 1–3: 1 = minutos/reversível; 2 = dinheiro ou horas recorrentes; 3 = cliente, reputação, contrato ou saúde em risco.
- Prioridade = Frequência × Intensidade × Custo. Empate se desempata pela força do workaround: quem já paga improviso sinaliza dor real.
- Dor com Frequência 1 só entra no top 10 se Intensidade e Custo forem 3 — e entra rotulada.

## Roteiro-base de perguntas (adaptar ao caso, sempre no passado)

1. "Me conta a última vez que [problema] aconteceu. O que estava acontecendo naquele dia?"
2. "O que você fez na hora? E depois?"
3. "O que mais você já tentou para resolver isso? Quanto custou, em tempo ou dinheiro?"
4. "Como você resolve hoje, quando acontece de novo?"
5. "O que acontece se isso continuar assim por mais três meses?"
6. "Quem mais sofre com isso junto com você? Quem decide gastar para resolver?"
7. "Por que você ainda não trocou de [alternativa atual]?"
8. Encerramento obrigatório: "Quem mais eu deveria ouvir sobre isso?" e um pedido de compromisso proporcional (nova conversa, apresentação, acesso a um registro/review).

Perguntas proibidas nesta skill: "Você compraria…?", "Quanto você pagaria…?", "Você acha essa ideia boa?", "Você usaria um app que…?" — todas pedem opinião sobre o futuro e produzem dado ruim no sentido do Mom Test [6].

## Erros comuns e correção

- **Lista de dores sem fonte:** volta ao passo 3 do Procedimento; não "complete" com plausibilidade.
- **Dor = feature faltante:** reescreva como outcome (o que o cliente quer minimizar/aumentar), conforme a Strategyn [4].
- **Confundir quem reclama alto com quem paga:** cruze intensidade com workaround pago e compromisso.
- **Segmento largo demais:** se as citações vêm de públicos diferentes, divida a entrega por segmento em vez de misturar sinais.
- **Citação fora de contexto:** guarde sempre o trecho com a situação; frase solta vira slogan, não evidência.

## Fontes

1. Harvard Business School Online — The Jobs to Be Done Framework & Real-World Examples — https://online.hbs.edu/blog/post/jobs-to-be-done-examples?tempview=logoconvert
2. Christensen Institute — What is Jobs to Be Done Theory? — https://www.christenseninstitute.org/video/what-is-jobs-to-be-done-theory/
3. Harvard Business Review (Christensen, Hall, Dillon & Duncan, set. 2016) — Know Your Customers' "Jobs to Be Done" — https://hbr.org/2016/09/know-your-customers-jobs-to-be-done?utm_campaign=Newsletter&utm_source=hs_email&utm_medium=email&_hsenc=p2ANqtz-_efSrJzhMDKUiqyQDK2A577GYSwRq4z3iNKwHrg046WIhwSWr4LN4KPHPcvl9NgqoXU8yn
4. Strategyn (Tony Ulwick) — Understanding Customer Needs: The JTBD Approach / Outcome-Driven Innovation — https://strategyn.com/outcome-driven-innovation/understanding-customer-needs/
5. Rob Fitzpatrick — The Mom Test (site oficial do livro) — https://www.momtestbook.com/?ref=blog.kern.al
6. BusinessFloss — The Mom Test Summary by Rob Fitzpatrick — https://www.businessfloss.com/books/the-mom-test
7. Brevvi — Voice of Customer Examples: 7 Sources for Finding Customer Language — https://brevvi.ai/blog/where-to-find-customer-language

## Exemplo trabalhado

**Pedido:** dores de anfitriões de STR (aluguel de curta temporada) em Miami ao lidar com limpeza de turnover entre hóspedes.

- Job central: "garantir que a unidade esteja pronta, conferida e fotografada antes do próximo check-in, sem o anfitrião precisar ir ao imóvel".
- Alternativas reais: faxineira avulsa por WhatsApp, empresa de limpeza, o próprio anfitrião limpar, plataforma de turnover, não conferir nada e confiar.
- Dor no degrau 4 (exemplo de formato, a validar com reviews/entrevistas reais antes de usar como fato): "A faxineira avisa que terminou, mas ninguém confere" — situação: checkout às 11h e check-in às 15h no mesmo dia; consequência: hóspede encontra roupa de cama/louça do anterior; custo: review negativa, reembolso parcial e perda de ranking. Workaround atual: pedir fotos por WhatsApp e conferir manualmente, foto a foto.
- Pergunta Mom Test para validar: "Me conta a última vez que um hóspede reclamou da limpeza. O que aconteceu, o que você fez e quanto isso custou?"

Nota: o exemplo mostra o formato e a profundidade exigidos; as citações reais devem vir da coleta do caso concreto.

## Ferramentas e permissões

Nenhuma ferramenta externa obrigatória: a mineração usa fontes públicas legíveis pelo navegador (reviews, Reddit, fóruns, comentários) e material que o Felipe fornecer. Acesso a CRM, e-mail, tickets de suporte ou entrevistas com clientes só com autorização explícita do dono dos dados, e citações de terceiros entram na entrega anonimizadas quando identificarem uma pessoa (privacidade/LGPD). A skill não contata clientes nem publica nada por conta própria.

## Limites e riscos

- Reviews e fóruns são amostras enviesadas (extremos, quem tem tempo de escrever, quem já comprou). Não trate frequência online como frequência no mercado.
- Citação literal não é prova estatística: ela prova que aquela dor existe naquela linguagem, não sua prevalência.
- Sem survey, não use o opportunity score quantitativo da ODI como se fosse medido — use a pontuação qualitativa e rotule.
- Entrevistas mal conduzidas produzem elogios e promessas: se o roteiro apresentar a ideia antes de perguntar, invalide a evidência coletada.
- Respeite termos das plataformas e privacidade: trabalhe com conteúdo público/agregado, não exponha dados pessoais identificáveis nas entregas.
- Dor intensa de um nicho pequeno pode não sustentar negócio: cruze com a SKILL-HERMES-MKT-002 antes de recomendar investimento.

## Critérios de aceite

- [ ] Job central escrito sem citar solução, com circunstância explícita.
- [ ] Pelo menos 2 tipos de fonte primária usados (ou limitação declarada e confiança rebaixada).
- [ ] Exatamente 10 dores, cada uma com evidência rastreável (citação/fonte) ou rótulo HIPÓTESE.
- [ ] Nenhuma dor parada no degrau genérico da escada; maioria com consequência e custo.
- [ ] Outcomes formulados como métrica desejada, não como feature.
- [ ] Elogios/promessas futuras excluídos da pontuação (filtro Mom Test documentado).
- [ ] Perguntas de validação em formato de passado específico entregues.

## Evidências e testes

TESTED em 2026-12-08 pelo programa horário — caso real do Felipe (anfitriões remotos de STR, turnover de limpeza, Miami): coleta em 4 tipos de fonte primária (survey Hospitable 2026 n=554, fóruns Airbnb Community/BiggerPockets, casos StaySTRA, relato de hóspede/operadores), exatamente 10 dores com citações literais, escada ≥ degrau 3 em todas, pontuação F×I×C, filtro Mom Test documentado, 8 perguntas de validação em passado específico; QC por script 15/15 e critérios de aceite 7/7. Entregável: ~/workspace/skill-testing/find-customer-pain-points-test/PAINS.md; relatório: ~/workspace/skill-testing/find-customer-pain-points-test/REPORT.md

**Changelog:** 2026-12-03 — auditoria estrutural (lote 6): adicionada a seção Ferramentas e permissões (única lacuna contra o SKILL MODE); demais seções conferidas e íntegras. Versão 1.0.0 → 1.0.1.
