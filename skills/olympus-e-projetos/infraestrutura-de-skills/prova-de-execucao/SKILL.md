# SKILL-HERMES-VER-001 — Prova de Execução

- **ID:** SKILL-HERMES-VER-001
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (2026-12-09 — pipeline completo ordenado pelo Felipe: criar → melhorar → catalogar → testar; teste real executado com QC contra os critérios desta skill: auditoria real de 3 afirmações do Hermes (vinheta verde, triage TESTED, catálogo 507) — 3× VERIFICADO com prova primária (arquivos+SHA-256, state.json/vereditos, catalogo.json@e17cf383); entregável e QC em ~/workspace/hades-10-skills/testes/prova-de-execucao/REPORT.md)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "não deixa o agente dizer que fez algo sem prova" — escolhida pelo Felipe como a primeira das 10 e depois incluída na ordem de criar as 10. Formaliza a disciplina que o Protocolo Hermes já exige (distinguir solicitado / preparado / executado / verificado / pendente), agora como portão executável sobre qualquer afirmação de execução.

## Propósito
Nenhuma afirmação de execução sai sem prova anexada. Antes de um agente do Olympus afirmar que fez, enviou, salvou, publicou, corrigiu, testou ou entregou algo, esta skill exige a **prova primária** da afirmação — link, hash, log, arquivo com caminho e data, ou print datado — e classifica a afirmação num dos estados honestos: `SOLICITADO`, `PREPARADO`, `EXECUTADO`, `VERIFICADO` ou `PENDENTE`. Afirmação sem prova é rebaixada automaticamente pro estado que a evidência sustenta, e a correção é declarada, nunca silenciosa.

## Quando usar (gatilho)
- Antes de reportar qualquer conclusão de tarefa ao Felipe (relatório, resumo do dia, handoff, HISTORY_LOG).
- Ao auditar afirmações de outro agente (ou as próprias, em sessão posterior): "isso foi mesmo feito?".
- Quando uma afirmação anterior se mostra errada ou não verificável — a skill governa a correção.
- Na homologação de skills e em auditorias cruzadas, como critério do que conta como evidência.

## Quando NÃO usar
- Pra afirmações de intenção, opinião ou recomendação — elas não são execuções; rotule como tal e siga (a skill não burocratiza conversa).
- Pra bloquear trabalho: a skill regula o **relato**, não a execução. Quem executa é a frente dona da tarefa.
- Como substituto da verificação técnica da frente (teste, CI, QC): a prova é o artefato dessa verificação, não a verificação em si.

## Relação com as primas (sem duplicar)
- **homologacao-real (HOM-001):** homologa **skills** (DOCUMENTED → TESTED) usando tarefa real. Esta skill é mais ampla e mais rasa: governa **qualquer afirmação de execução** de qualquer agente, em qualquer tarefa — inclusive as afirmações feitas dentro de uma homologação. HOM-001 decide status de skill; VER-001 decide o que pode ser afirmado.
- **zeus-proxy-evidencias-de-execucao:** é o recorte dessa disciplina dentro do repo/produto Zeus Proxy (pipeline de evidências do Trace Lab). VER-001 é a regra geral do Olympus; onde o Zeus tiver pipeline próprio, ele é a prova — esta skill só exige que ela exista e seja citada.
- **Protocolo Hermes:** o protocolo enuncia a disciplina; esta skill é o procedimento que a executa (checklist, estados, formato de correção).

- **portao-de-claims-dos-canais (PUB-001):** Use prova-de-execucao quando a afirmação é de execução de um agente (fez/enviou/salvou/testou); use o portão de claims quando a afirmação é pública, de canal/marketing, voltada ao público.

## Ferramentas e permissões
- **Ferramentas:** o artefato afirmado (arquivo, commit, doc, e-mail, log), ferramentas de leitura/verificação (hash SHA-256, listagem, leitura de retorno de ferramenta, `git log`, status de conector).
- **Permissões:** leitura e verificação apenas. Esta skill não executa, não corrige o trabalho alheio e não apaga registros — ela classifica afirmações e exige a prova ou o rebaixamento.

## Entradas
- **A afirmação:** frase exata que afirma uma execução, com autor e data ("enviei", "salvei", "publiquei", "testei", "corrigi"…).
- **O objeto afirmado:** o que teria sido feito (arquivo, mensagem, deploy, pagamento, edição).
- **A prova disponível:** link, hash, log, print datado ou caminho de arquivo — ou a ausência dela.

## Saídas
- **Veredito por afirmação:** `VERIFICADO` (prova primária confere), `EXECUTADO NÃO VERIFICADO` (há rastro indireto, prova primária falta), `REBAIXADO` (sem prova: a afirmação volta ao estado sustentado, com o texto corrigido), `FALSO` (a prova contradiz a afirmação).
- **Tabela de auditoria:** afirmação × prova × veredito, guardada em registro relível (relatório, CONTINUAR.md ou o próprio documento auditado).

## Procedimento
### Etapa 1 — Extrair as afirmações
1. Ler o texto a auditar (relatório, mensagem, log) e listar toda frase que afirma execução concluída. Opinião, plano e promessa ficam fora — mas promessa escrita como fato entra.
2. Pra cada afirmação, registrar: autor, data, objeto e o verbo de execução usado.

### Etapa 2 — Exigir a prova primária
1. Pra cada afirmação, buscar a prova na fonte primária: o arquivo existe no caminho citado? O hash confere? O commit está no repo? O e-mail está na caixa de enviados? O log mostra a execução?
2. Prova aceita: link que abre pro objeto, hash que confere, trecho de log com data, print com data visível, retorno de ferramenta arquivado.
3. Prova NÃO aceita: a própria frase repetida, resumo de terceiro, "estava na sessão", memória do agente sem registro relível.

### Etapa 3 — Classificar e corrigir
1. Atribuir o veredito de cada afirmação conforme as Saídas.
2. Afirmação rebaixada ou falsa: escrever a correção no mesmo canal onde a afirmação circulou (ou no registro que a consolida), declarando o que mudou e por quê — correção silenciosa é proibida.
3. Se a prova não puder ser obtida por limitação real (acesso, permissão), o veredito é `EXECUTADO NÃO VERIFICADO` com a limitação nomeada — nunca `VERIFICADO` por cortesia.

## Travas (invioláveis)
- **Sem prova, sem afirmação:** verbo de execução concluída sem prova primária anexada ou citada não sai em relatório ao Felipe.
- **Correção sempre declarada:** rebaixar uma afirmação exige dizer que ela foi rebaixada; editar o passado em silêncio é falsificação.
- **Prova primária ou nada:** citação de citação não é prova; quem afirma aponta a fonte que pode ser reaberta.
- **Estado honesto mínimo:** na dúvida entre dois estados, vale o mais fraco que a evidência sustenta.

## Checklist da prova
- [ ] Afirmações de execução listadas uma a uma
- [ ] Cada afirmação com autor, data e objeto identificados
- [ ] Prova primária buscada na fonte (não em resumo)
- [ ] Veredito atribuído por afirmação
- [ ] Rebaixamentos/falsidades corrigidos com declaração explícita
- [ ] Tabela de auditoria guardada em registro relível

## Critérios de aceite
- Toda afirmação auditada termina com veredito e, quando `VERIFICADO`, com a prova citada de forma reabrível (caminho, link ou hash).
- Zero afirmações promovidas por cortesia: limitação de acesso vira `NÃO VERIFICADO` nomeado, nunca `VERIFICADO`.
- Toda correção aparece declarada no registro — nenhuma some em silêncio.

## Limites
- **A skill audita afirmações, não intenções:** ela não distingue erro honesto de invenção — e não precisa: o conserto é o mesmo (prova ou rebaixamento).
- **Prova também envelhece:** um link que abria ontem pode quebrar; veredito carrega a data da verificação.
- **Custo de auditoria total:** auditar 100% de tudo é inviável; a skill se aplica a relatórios ao Felipe, handoffs, homologações e auditorias — não a cada frase de conversa.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** uma auditoria real de afirmações reais rodar sob este procedimento — pelo menos 3 afirmações de relatórios recentes do Olympus verificadas uma a uma contra a fonte primária, com veredito por afirmação e correções declaradas onde couber — e o Felipe der o veredito sobre o processo.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Proposta do Hades (2026-12-09):** texto da skill nº 1 da lista das 10, transcrito na conversa do Felipe.
2. **Protocolo Hermes (2026-11-10):** distinguir solicitado / preparado / executado / verificado / pendente; nunca afirmar leitura, salvamento, envio, teste ou publicação sem evidência.
3. **Precedente interno (2026-12-09):** a correção do relatório de sync da library — um "verificado" que não se sustentava (o workflow downstream tinha falhado 9s antes) foi corrigido proativamente com a prova (e-mail do GitHub + log da run). É o comportamento que esta skill torna obrigatório.

## Changelog
- **v1.0 (2026-12-09):** criação da skill por ordem do Felipe ("Cria as 10"). Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo da Fase 2 do pipeline (Protocolo Universal — skill mode completo conferido item a item: ID/versão, entradas, saídas, ferramentas, permissões, limites, critérios, testes, relação com as primas — tudo presente) + SkillSpector SAFE (score 0, 0 issues; relatório em ~/workspace/tools/skillspector-reports/hades-10/prova-de-execucao.json). Correção aplicada: adicionada a seção "Evidências de homologação" (padrão das skills de referência HOM-001/DEC-001), que faltava na v1.0.

- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.

## Evidências de homologação
- 2026-12-09: TESTED — auditoria real de 3 afirmações do Hermes (vinheta verde, triage TESTED, catálogo 507) — 3× VERIFICADO com prova primária (arquivos+SHA-256, state.json/vereditos, catalogo.json@e17cf383). Entregável e QC: ~/workspace/hades-10-skills/testes/prova-de-execucao/REPORT.md. Scan SkillSpector SAFE (score 0) arquivado em ~/workspace/skill-intake/vereditos.json.

### Lições do teste real (v1.2, 2026-12-10)
- Teste real (entregável: `~/workspace/hades-10-skills/testes/prova-de-execucao/REPORT.md`): 3 afirmações reais do Hermes auditadas na fonte primária — 3× VERIFICADO, sem promoção por cortesia (arquivos+SHA-256 da vinheta verde, state.json/vereditos da triage, catalogo.json@e17cf383).
- Limite descoberto: provar existência/data/hash do arquivo não revalida o conteúdo — a fidelidade visual da vinheta foi QC da sessão de origem, não refeita na auditoria; declarar essa limitação faz parte do veredito.
- Ajuste descoberto (caso-fronteira): "catálogo em 507" era VERIFICADO na data da afirmação e vencido depois (517) — afirmação com prova na origem pode envelhecer; o reuso sem data cai no portão da fonte-viva.
