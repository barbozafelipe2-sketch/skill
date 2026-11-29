# SKILL-SL-007 — Model Evaluation & Routing

- **ID:** SKILL-SL-007
- **Fonte:** Skills Library (Hermes) — manual local `Model Evaluation & Routing`
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Capacita a decidir, a partir de evidência, qual modelo executa qual classe de tarefa numa operação multi-IA (Olympus) — com testes pareados nas tarefas reais do Felipe, rubric congelada, scorecards datados e tabela de roteamento com primário, fallback e não-atribuições explícitas.

## Quando usar (gatilho)
- Ao montar ou auditar a matriz de roteamento (cobertura, independência, qualidade da evidência).
- Ao surgir uma classe de tarefa recorrente nova sem roteamento definido.
- Em gatilhos de re-teste: nova versão major, falha em produção, mudança de preço ou nova classe de tarefa.
- Quando uma recomendação de modelo se apoia em hype de lançamento/benchmarks públicos em vez de testes próprios.

## Quando NÃO usar

- Para rotear por hype de lançamento ou benchmark público — a evidência é teste pareado próprio, nas tarefas reais do Felipe.
- Para registrar par da mesma família como auditoria independente — família não é independência.
- Para forçar o "menos pior" numa classe sem candidato aprovado — registra-se não-atribuída, com motivo.
- Tomando preço como fato permanente — preços são observações datadas; o custo honesto é por tarefa bem-sucedida.

## Entradas
- Taxonomia das classes de tarefa recorrentes reais da operação.
- Tarefas douradas (golden tasks): tarefas reais já concluídas, com resultado correto conhecido, armazenadas como pacotes congelados.
- Candidatos (modelo + versão exata) e rubric de pontuação por classe, com barra de aprovação e defeitos de reprovação automática.

## Saídas
- Scorecards por candidato/classe (versão, data, custo observado, modos de falha, veredito).
- Tabela de roteamento atualizada com status confirmed/provisional por linha e log de gatilhos de re-teste.

## Procedimento
1. Construa a taxonomia de tarefas: liste as classes recorrentes reais (refactor de código, review de segurança/SQL, edição longa, direção de imagem/vídeo, pesquisa com fontes, reconciliação de dados, relatórios de rotina). Mescle classes que diferem só em tópico; separe as que diferem em custo de falha.
2. Congele um golden set: para cada classe, poucas tarefas reais concluídas com resultado correto conhecido (ou lista explícita de resultados aceitáveis), guardadas como artefatos congelados — entradas, contexto, restrições — não como links de chat que derivam.
3. Escreva a rubric antes de rodar qualquer coisa: critérios por classe (correção, seguimento de restrições, qualidade de fontes, conformidade de formato, incidentes de alucinação), o que conta como falha, a barra que atribui a classe, a que torna o candidato só fallback, e os defeitos únicos que reprovam a execução independentemente do total (ex.: citação inventada).
4. Rode testes pareados às cegas: cada candidato recebe o mesmo pacote, exatamente como em produção, sem coaching extra ao favorito; retire identificadores antes de pontuar, quando prático, e pontue mecanicamente contra a rubric. Se um candidato pede esclarecimento, registre como ele lida com a ambiguidade em vez de respondê-la só para um.
5. Registre o resultado completo: score de qualidade, tempo de conclusão, modos de falha observados (descritos em palavras, nos termos do que o candidato produziu) e custo observado da execução — datado e com a versão do modelo.
6. Escreva a tabela de roteamento: por classe, primário, fallback e a evidência (data do teste) atrás da escolha; inclua não-atribuições explícitas (qual modelo não deve ser auditor único de qual trabalho, e por quê). Classe sem candidato aprovado é resultado válido: registre como não-atribuída-com-motivo, não force o menos-pior.
7. Audite a própria matriz: agentes capazes ausentes, pares de auditoria da mesma família apresentados como independentes e atribuições apoiadas em reputação em vez de testes. Audite em agenda, não só após incidente.
8. Re-rode nos gatilhos: nova versão major, falha em produção, mudança de preço ou nova classe reabrem só a linha afetada. Em falha de produção, adicione a tarefa que falhou (ou sua gêmea sanitizada) ao golden set antes de re-testar.

## Ferramentas/permissões
nenhuma ferramenta específica — conhecimento procedimental (fontes do manual: documentação oficial de Anthropic/OpenAI/Google DeepMind/xAI/Meta, NIST AI RMF, METR/LMArena como referência metodológica apenas)

## Limites e riscos
- Família não é independência: dois modelos do mesmo vendor compartilham dados/hábitos/falhas — review da mesma família é segunda opinião, não auditoria independente.
- Preços são observações datadas, nunca fatos permanentes; custo honesto é por tarefa bem-sucedida (inclui reparo humano de falhas).
- O veredito humano permanece humano: avaliação informa a decisão de Felipe; um vencedor na rubric pode ser a atribuição errada por disponibilidade, limites de conta ou regra permanente — registre decisão e motivo.
- Classes abertas sem golden set possível (estratégia, naming, direção criativa) usam avaliação comparativa às cegas, rotulada como evidência mais fraca.
- Hipóteses do manual: golden sets pequenos preveem desempenho em produção bem o bastante para rotear, e cadência trimestral de re-teste é a certa — conjunto de dados do Olympus ainda jovem.

## Critérios de aceite
- Taxonomia lista as classes recorrentes reais da operação
- Classes separadas por custo de falha, não só por tópico
- Golden set usa tarefas concluídas com resultados corretos conhecidos, em pacotes congelados
- Rubric escrita e congelada antes das execuções, com barra de aprovação e defeitos de reprovação automática definidos
- Candidatos testados com entradas idênticas (desenho pareado)
- Pontuação contra a rubric, às cegas quando prático
- Modos de falha descritos em palavras, não só pontuados
- Resultados registrados com versão do modelo, data e custo observado
- Tabela de roteamento nomeia primário e fallback por classe
- Classes sem candidato aprovado registradas como não-atribuídas, com motivo
- Pares da mesma família nunca registrados como auditorias independentes
- Todo agente capaz aparece em algum lugar da matriz
- Falhas de produção adicionadas ao golden set antes do re-teste
- Gatilhos de re-teste definidos (versão, falha, preço, nova classe)

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
