# SKILL-HERMES-BIZ-008 — Construtor de Processo

- **ID:** SKILL-HERMES-BIZ-008
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (criada por ordem do Felipe em 2026-12-09, a partir da proposta nº 8 do lote business tool do Hades; nasce documentada — vira TESTED após o primeiro SOP real construído com QC aprovado, conforme homologacao-real)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "transforma 'jeito que só o dono sabe' em processo que qualquer um consegue seguir: passo a passo, responsável e critério de pronto; empresa que não para quando o dono sai de férias".

## Propósito
Conhecimento que só existe na cabeça do dono é um funcionário que nunca pode faltar. Esta skill extrai um processo real da cabeça/da prática do Felipe e o devolve como **SOP executável**: passos numerados na ordem real, **responsável** por passo, **entrada e saída** de cada passo, **critério de pronto** verificável e os **pontos de quebra conhecidos** — os lugares onde o processo hoje falha, depende de memória ou de uma pessoa só. O teste do SOP é cruel e simples: alguém (ou um agente) que nunca fez o processo consegue executá-lo só com o documento, sem perguntar nada que o documento devesse responder.

## Quando usar (gatilho)
- Um processo recorrente depende do Felipe ou de memória não registrada ("só eu sei fazer X").
- Um processo quebra repetidamente no mesmo ponto e ninguém documentou o ponto.
- Uma frente vai ser delegada, automatizada ou entregue a outro agente/pessoa.
- Felipe pede "documenta como faz X" ou "isso não pode depender de mim".

## Quando NÃO usar
- Pra automatizar: SOP é o passo **anterior** à automação (e o `automatizador-seguro` classifica se ela pode existir). SOP não agenda nem executa nada sozinho.
- Pra processo que nunca aconteceu: SOP descreve prática real (ou prática decidida e rotulada como "a implantar"); inventar o processo ideal e chamá-lo de SOP é falsificação — o ideal entra marcado como proposta.
- Pra substituir treinamento de julgamento: o SOP cobre o executável; onde o passo exige julgamento, ele nomeia a decisão e quem decide, em vez de fingir regra.

## Relação com as primas (sem duplicar)
- **automacao-de-documentos (AUTO-005):** gera documentos a partir de template + variáveis. Esta skill produz o **conteúdo-processso** (o SOP); se o SOP virar documento recorrente, o AUTO-005 pode templatar a forma — a autoria do processo é daqui.
- **ancora (ANCORA-001):** mantém o estado vivo de uma frente (onde estamos agora). O SOP é o **como se faz**, atemporal; a âncora é o **onde estamos**, datado. SOP não guarda estado; âncora não ensina o processo.
- **herdeiro-silencioso (CONT-001):** escreve a página de legado quando o projeto **morre ou troca de agente**. O SOP é do projeto **vivo e recorrente**; quando ele morre, o herdeiro aponta pros SOPs como artefatos — não os reescreve.
- **automatizador-seguro (BIZ-003):** decide o que pode ser automatizado com segurança. O SOP é o insumo obrigatório dessa decisão: sem SOP, não há o que classificar.
- **construtor × detector-de-gargalo (BIZ-005):** o detector acha onde o processo trava; o construtor registra o processo inteiro — e os pontos de quebra que o detector provou entram no SOP como seção obrigatória.
- **operations-sops:** biblioteca **genérica** de SOPs e boas práticas de operações. Use esta skill quando é construir o processo/SOP de uma frente do Felipe a partir do caso real e das evidências dele; use operations-sops como referência genérica de formato/prática, nunca como fonte do processo real.

## Ferramentas e permissões
- **Ferramentas:** os registros reais do processo (logs de execução, CONTINUAR.md, documentos da frente, histórico de sessões), a prática declarada do Felipe quando o registro é incompleto (rotulada como declarada, não observada).
- **Permissões:** leitura das fontes e escrita do SOP. Nenhuma permissão de mudar o processo em vigor: melhoria proposta entra marcada como proposta; o processo vigente muda por decisão do Felipe.

## Entradas
- **O processo:** nome, gatilho (o que dispara), frequência, quem executa hoje.
- **As evidências da prática:** registros de execuções reais (a fonte principal) — datas, artefatos, resultados.
- **As quebras conhecidas:** onde já falhou, com o registro da falha quando existir.

## Saídas
- **O SOP** (documento único, estrutura fixa):
  1. **Cabeçalho:** nome, objetivo em uma frase, gatilho, frequência, dono do processo, versão/data.
  2. **Entradas e pré-condições:** o que precisa existir antes do passo 1 (acessos, arquivos, estados) — com como verificar cada uma.
  3. **Passos numerados:** cada um com ação (verbo), responsável, entrada, saída/artefato produzido e critério de pronto verificável.
  4. **Pontos de decisão:** onde o fluxo ramifica — a pergunta, quem decide, e o caminho de cada resposta.
  5. **Pontos de quebra conhecidos:** onde quebra hoje, o sintoma, a causa quando provada e o contorno atual (rotulado como contorno, não como conserto).
  6. **Verificação final:** como saber que o processo inteiro terminou bem (o checklist de saída).
- **Lacunas declaradas:** passos que a evidência não cobre e que dependem de confirmação do Felipe — listados no fim, nunca preenchidos por invenção.

## Procedimento
### Etapa 1 — Reconstruir da evidência
1. Ler os registros reais de execuções do processo e extrair a sequência que de fato acontece (não a que deveria acontecer).
2. Onde o registro cala, marcar lacuna; prática declarada pelo Felipe entra com o rótulo "declarado por Felipe em <data>".

### Etapa 2 — Escrever os passos
1. Um passo = uma ação com um responsável e um artefato de saída. Passo com "e também" demais vira dois passos.
2. Critério de pronto de cada passo precisa ser verificável por quem não executou ("arquivo X existe em Y com Z"), nunca "feito corretamente".

### Etapa 3 — Mapear decisões e quebras
1. Ramificações viram pontos de decisão nomeados, com decisor — julgamento não se esconde dentro de passo.
2. Quebras: só entram com evidência (registro de falha) ou rótulo de "relatada, sem registro" — e o contorno atual é descrito como ele é, sem embelezar.

### Etapa 4 — Testar a frio e versionar
1. Releitura a frio: percorrer o SOP como executor novo e listar toda pergunta que ele não responde; pergunta respondível pela evidência volta pro texto; a que não é, vira lacuna declarada.
2. Versionar (v1.0, data, dono) e registrar onde o SOP vive — SOP sem endereço é SOP perdido.

## Travas (invioláveis)
- **Processo real, não ideal:** o SOP descreve o que acontece; melhoria entra marcada como proposta, fora do fluxo vigente.
- **Critério de pronto verificável ou o passo não está pronto:** "fazer bem feito" não é critério.
- **Quebra não se esconde:** ponto de quebra conhecido que fica fora do SOP invalida o documento inteiro.
- **Lacuna declarada, nunca inventada:** passo sem evidência nem declaração do Felipe sai como lacuna nomeada.

## Checklist do SOP
- [ ] Cabeçalho completo (objetivo, gatilho, frequência, dono, versão)
- [ ] Pré-condições com forma de verificação
- [ ] Cada passo com responsável, entrada, saída e critério de pronto verificável
- [ ] Pontos de decisão com pergunta e decisor nomeados
- [ ] Pontos de quebra com evidência (ou rótulo) e contorno atual
- [ ] Verificação final do processo inteiro
- [ ] Lacunas listadas; releitura a frio feita e perguntas incorporadas

## Critérios de aceite
- Um executor novo roda o processo só com o SOP, sem pergunta fora das lacunas declaradas.
- Todo artefato citado no SOP existe no endereço citado.
- As quebras conhecidas estão no documento — nenhuma virou segredo de novo.

## Limites
- **SOP envelhece:** processo que muda sem atualizar o SOP cria o pior dos mundos (documento mentiroso); a versão/data e o dono são o mecanismo de cobrança, não garantia.
- **Nem tudo é documentável:** tato e julgamento fino entram como ponto de decisão com decisor nomeado — o SOP não promete eliminar o especialista, promete eliminar a dependência desnecessária dele.
- **SOP não executa:** ele ensina e amarra; execução continua com a frente/agente dono do processo.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** um processo real e recorrente do Felipe for reconstruído das evidências, virar SOP com o checklist completo (incluindo os pontos de quebra reais) e passar na releitura a frio — com o relatório de QC registrado.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Registros de execução de cada processo** — citados passo a passo; SOP sem evidência por passo declara a lacuna.
2. **Log de sync diário da library** (`~/workspace/goals/olympus-shared-knowledge-base/hidden_files/sync-2026-12-09.md`) — processo real e recorrente usado como caso de referência e do primeiro teste.

## Changelog
- **v1.0 (2026-12-09):** criação da skill — lote business tool das propostas do Hades, ordem do Felipe ("mesmo pipeline"). Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo contra o Protocolo Universal (skill mode completo: ID/versão, entradas, saídas, ferramentas, permissões, limites, critérios, testes, evidências — todos presentes) e contra as fronteiras com as primas declaradas; SkillSpector estático (--no-llm): **SAFE, score 0, 0 issues** (relatório em ~/workspace/tools/skillspector-reports/hades-10-business/construtor-de-processo.json). Nenhuma correção estrutural necessária; versão promovida pelo ciclo de auditoria.
- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.

## Evidências de homologação
- **TESTED em 2026-12-09** (teste real do pipeline do lote business): SOP executável do sync diário da library reconstruído do ciclo real de 2026-12-09 (SOP-SYNC-LIBRARY.md) — 10 passos com critério de pronto e o ponto de quebra atual nomeado (sync downstream pro Zeus). Relatório: ~/workspace/hades-10-skills-business/testes/construtor-de-processo/REPORT.md.

### Lições do teste real (v1.2, 2026-12-10)
- Entregável do teste: SOP-SYNC-LIBRARY.md — SOP do sync diário da library reconstruído da evidência do ciclo real de 2026-12-09: 10 passos com responsável, entrada, saída e critério de pronto verificável (ex.: push só está pronto com o SHA do novo HEAD).
- Pontos de quebra reais nomeados com evidência datada: downstream pro Zeus quebrado (commit e17cf38, token ZEUS_PROXY_SYNC_TOKEN — causa provável rotulada como não provada), push interrompido por restart, limite de 486.627 B e paginação do Drive.
- Ajuste descoberto: a releitura a frio gerou as perguntas do executor novo (onde leio o GitHub? o que prova o push? o que faço com divergência?) e elas foram respondidas nos passos 4, 6 e 7 — não deixadas como conhecimento tácito.
- Limite: lacunas declaradas — endereço canônico do estado do monitor e o interior da Action do Zeus, não inspecionável sem o login do Felipe; a quebra do downstream ficou registrada como quebra, não "resolvida".
