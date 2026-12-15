# SKILL-HERMES-VIGIA-001 — VIGIA (jobs longos com vigia, CONTINUAR.md, portão e fila)

- **ID:** SKILL-HERMES-VIGIA-001
- **Versão:** 1.0.2 (2026-12-03)
- **Status:** TESTED (2026-12-08 — programa miniatura completo executado sob esta skill do início ao fim: fila zerada, retomada sem perda após crash simulado, portão respeitado em teste negativo, relatório final entregue e rotina encerrada; evidência em ~/workspace/skill-testing/vigia-test/REPORT.md — ressalva registrada lá: a palavra final do Felipe sobre a entrega segue o protocolo do programa de testes)
- **Fonte:** método **VIGIA** de **Nei Maldaner (@inema.tds)**, vídeo "VIGIA: seu agente não precisa esperar render" (2026-11-25), capturado na varredura INEMA de 2026-12-03 e adotado pelo Felipe como regra do Olympus no mesmo dia (AGENTS.md). Métricas demonstradas pelo autor: 179 jobs com espera mediana de 92 min (9–25/nov), 193 fluxos iniciados, 151 encerrados no portão.

## Propósito
Rodar trabalhos longos de agente (renders, varreduras, produções em série, migrações, qualquer coisa que hoje seguraria uma sessão aberta esperando) **sem segurar a sessão**: o estado vive em arquivos, um vigia barato supervisiona, e a instância de trabalho é descartável — se morrer, outra retoma do ponto exato, nunca do zero.

As três peças do método:
1. **VIGIA** — um loop curto (~5 min, ou uma rotina agendada equivalente) que lê a fila, confere o que terminou, atualiza o arquivo de estado e dispara a próxima unidade de trabalho quando a anterior fecha.
2. **CONTINUAR.md** — o arquivo de estado do programa: o que foi feito, o que falta, o próximo passo exato, as travas vigentes. É a memória do job — a sessão não é.
3. **FILA** — um registro por tarefa/unidade, com status (`pendente` / `rodando` / `aguardando aprovação` / `concluído` / `falhou` / `precisa de decisão`). O vigia só anda pela fila.
E o **PORTÃO** — checkpoint humano obrigatório antes de qualquer passo que gaste dinheiro, publique algo ou seja irreversível: o job para, registra o checkpoint na fila e no CONTINUAR.md, e espera o "ok" do responsável. Sem ok, não anda — nem com pressa, nem com "continua" genérico de outra origem.

## Quando usar (gatilho)
- Trabalho com unidades repetidas ou duração maior que uma sessão confortável (produção em série, auditorias em lote, renders, varreduras, backfills).
- Trabalho que precisa sobreviver a restart, compactação de contexto ou troca de instância sem perder o fio.
- Trabalho com passos que gastam/publicam e exigem aprovação humana no meio do caminho.

## Quando NÃO usar
- Tarefa curta de sessão única (o custo de montar fila + estado não se paga).
- Como desculpa pra deixar processo rodando sem dono: todo programa VIGIA tem responsável, condição de parada e destino dos relatórios declarados no CONTINUAR.md.
- Pra automatizar aprovação: o portão é humano por definição — vigia que aprova sozinho destruiu o método.

## Ferramentas e permissões
- **Ferramentas:** arquivos locais (fila em JSON ou markdown, CONTINUAR.md, relatórios por lote), rotina agendada (cron) ou loop equivalente pro vigia, um agente executor por unidade/lote.
- **Permissões:** o vigia só escreve nos arquivos do próprio programa e dispara o próximo lote dentro do escopo autorizado na criação. Gastar, publicar, enviar ou apagar fora do programa exige o portão — sempre.
- **Teto de custo (regra irmã, anti-swarm do Felipe):** um executor por vez por programa; nada de enxame de agentes supervisionando agente. Programa sem teto estimado declarado no CONTINUAR.md não começa.

## Entradas
- **Programa:** nome, objetivo, dono (quem aprova no portão), destino dos relatórios.
- **Unidades de trabalho:** a lista inicial da fila (ou a regra que gera as unidades).
- **Travas do programa:** o que nunca fazer, o que exige portão, teto de custo/tempo.

## Saídas
- A fila atualizada a cada unidade (status + lote/rodada).
- O CONTINUAR.md sempre atual — quem lê só ele sabe exatamente onde o programa está.
- Relatório por lote/rodada e relatório final ao zerar a fila (com a rotina do vigia encerrada pelo próprio programa).

## Procedimento
### Montagem (uma vez, antes da primeira unidade)
1. Criar a pasta do programa com três arquivos: `fila.json` (ou `fila.md`), `CONTINUAR.md` e `procedimento.md` (o padrão de execução das unidades, quando houver um).
2. Escrever no CONTINUAR.md: ordem original (quem pediu, quando, com as palavras dele), escopo, travas, teto, dono do portão, condição de parada e o campo "Próximo passo" preenchido.
3. Criar a rotina do vigia (cron/loop) apontando pros três arquivos, com instrução de retomar unidades `rodando` interrompidas antes de pegar novas.

### Ciclo do vigia (cada rodada)
1. Ler CONTINUAR.md + fila. Unidade marcada `rodando` de rodada morta = retomar primeiro.
2. Pegar a próxima unidade/lote `pendente`, marcar `rodando`.
3. Executar (ou disparar o executor) dentro do procedimento e das travas.
4. Ao concluir: marcar `concluído`, escrever o relatório da rodada, atualizar o CONTINUAR.md (feito/falta/próximo passo) e reportar ao dono no canal combinado — curto, com o que mudou.
5. Se a próxima unidade tocar um portão (gasto/publicação/irreversível): marcar `aguardando aprovação`, registrar o checkpoint e PARAR até o ok humano.

### Encerramento
1. Fila zerada → relatório final do programa (total, concluídas, falhas, decisões pendentes).
2. O próprio programa remove a rotina do vigia — vigia sem fila é custo sem função.
3. CONTINUAR.md final registra o encerramento e onde estão os relatórios.

## Modelo do CONTINUAR.md
```
# CONTINUAR.md — <nome do programa>
- **Ordem:** quem pediu, data, palavras-chave do pedido.
- **Escopo:** o que o programa cobre (e o que está fora).
- **Dono do portão:** quem aprova gasto/publicação.
- **Teto:** custo/tempo estimado e regra de parada.
- **Estado:** onde está agora (lote/unidade atual, contagem).
- **Próximo passo:** a ação exata da próxima rodada.
- **Travas:** o que nunca fazer; o que exige portão.
```

## Replanejamento dinâmico (quando o plano encontra o mundo)

Um plano é uma hipótese. Quando a execução devolve um fato que o plano não previa, o vigia NÃO insiste no plano original nem recomeça do zero: ele **replaneja a partir do estado verificado**.

**Gatilhos de replanejamento (qualquer um dispara):**
1. Etapa falhou 2× pela mesma causa, ou 1× por causa que invalida as etapas seguintes.
2. Premissa do plano se mostrou falsa (arquivo, conta, preço, permissão ou fato externo diferente do assumido).
3. Custo/tempo real ultrapassou 2× o estimado da etapa.
4. O dono mudou a ordem, o escopo ou o prazo.

**Procedimento:**
1. **Congelar:** parar a etapa atual; registrar no CONTINUAR.md o fato novo, com evidência (não com impressão).
2. **Preservar:** listar o que já está feito e VERIFICADO — isso não entra no replanejamento; é o novo ponto de partida.
3. **Re-decompor só o restante:** gerar o plano novo apenas pras etapas não concluídas, mantendo numeração e dependências explícitas.
4. **Diff de plano:** escrever no CONTINUAR.md, em 3 linhas no máximo: o que mudou, por quê (qual gatilho), o que continua igual.
5. **Portão:** se o replanejamento muda custo, prazo ou escopo além do autorizado originalmente, parar e pedir a palavra do dono ANTES de executar o plano novo. Mudança interna de ordem/método, sem custo novo, segue sem portão.
6. **Retomar** pelo novo plano, do estado salvo — nunca da memória da conversa.

**Critérios de aceitação do replanejamento:**
- Nenhuma etapa já verificada é refeita sem motivo registrado.
- O CONTINUAR.md permite a um terceiro reconstruir: plano original → fato novo → plano novo.
- Replanejar 2× pela mesma causa = escalar pro dono com diagnóstico, não tentar a terceira variação sozinho.

> **Emenda aplicada em 2026-12-14 — Programa 100 Capacidades, capacidade 2:** seção incorporada de `capacidades-100/melhorias/EMENDA-vigia--cap02-planejamento-dinamico.md`, mescla aprovada pelo Felipe.

## Checklist de verificação (por rodada)
- [ ] Fila e CONTINUAR.md atualizados ANTES de reportar (o relatório nunca está à frente do estado).
- [ ] Nenhuma unidade `rodando` órfã de rodada anterior sem retomada ou sem marcação de falha.
- [ ] Nenhum passo de portão executado sem o ok registrado.
- [ ] Relatório da rodada escrito e entregue no canal combinado.
- [ ] Teto conferido: gasto/tempo acumulado dentro do declarado; estourou, para e reporta.

## Critérios de aceite do programa
- Um agente novo (ou o mesmo após restart) lê só o CONTINUAR.md + a fila e continua o programa sem perguntar nada a ninguém.
- Zero trabalho perdido em falha/restart simulado ou real: tudo que foi concluído está na fila e no relatório.
- O dono consegue dizer, a qualquer momento, onde o programa está, quanto já custou e qual é o próximo portão.

## Limites honestos
- **VIGIA organiza espera; não acelera o trabalho em si.** O ganho é não queimar sessão/cota segurando processo e não perder estado — a unidade continua levando o tempo dela.
- **O portão depende de humano disponível.** Fila parada em `aguardando aprovação` não é defeito do método; é o método funcionando. Não criar atalho.
- **Estado em arquivo exige disciplina de escrita:** rodada que executa e não registra é pior que sessão aberta, porque o próximo acredita no arquivo. O checklist existe por isso.
- **Não é sistema distribuído:** dois vigias na mesma fila sem coordenação corrompem o estado. Um programa, um vigia.

## Teste de homologação (como esta skill vira TESTED)
- **Evidência já existente (2026-12-03, anterior à formalização):** o padrão foi aplicado pelo Hermes em dois programas reais no dia da adoção — a auto-auditoria de skills em lotes de 10 (fila + CONTINUAR.md + rotina horária) e a produção das 20 traduções do Capítulo 1 de Herança da Terra (CONTINUAR.md com progresso por idioma).
- **Passa quando:** um programa completo rodar sob esta skill do início ao fim (fila zerada, relatório final entregue, rotina encerrada pelo próprio programa) e o Felipe der o veredito.
- Enquanto isso, o status permanece **DOCUMENTED** — com a evidência acima registrada, sem inflar o selo.

## Fontes
1. **Nei Maldaner (@inema.tds) — vídeo "VIGIA: seu agente não precisa esperar render" (2026-11-25).** Fonte primária do método: as três peças (Vigia, Portão, Fila) e as métricas demonstradas (179 jobs, espera mediana de 92 min, 193 fluxos iniciados, 151 encerrados no portão). Registro da varredura: `~/workspace/varredura-inema/relatorio-completo.md` (item 1) e `~/workspace/aplicacoes-inema-7-itens.md` (item VIGIA, com o checklist de adoção).
2. **AGENTS.md do Olympus (2026-12-03)** — adoção do padrão pelo Felipe como regra permanente: jobs longos rodam com watchdog + CONTINUAR.md + portão + fila, retomando do estado, nunca do zero; e a regra irmã do teto anti-swarm (1 coordenador + poucos especialistas; estourou o teto, para e reporta).

## Changelog da auditoria (2026-12-03)
- 2026-12-03 — Auto-auditoria lote 13 (1.0 → 1.0.1): ficha conferida item a item contra o SKILL MODE e já estava completa (ID, propósito, quando usar/NÃO usar, ferramentas e permissões com teto anti-swarm, entradas, saídas, procedimento de montagem/ciclo/encerramento, modelo de CONTINUAR.md, checklist por rodada, critérios de aceite, limites honestos, teste de homologação e fontes com métricas do autor). Nenhuma seção faltante, nenhuma inconsistência interna achada, nenhum aperto estrutural necessário além deste registro. Status segue DOCUMENTED: a evidência de homologação cresceu (a auto-auditoria de skills, um dos dois programas citados no teste, chegou ao lote final sob este método), mas a promoção a TESTED continua dependendo do relatório final do programa + veredito do Felipe — auditar o texto não promove a skill.

## Evidência de homologação (2026-12-08)
- Programa miniatura completo em ~/workspace/skill-testing/vigia-test/program/ (fila.json + CONTINUAR.md pelo modelo da skill + procedimento.md): 3 unidades concluídas, TOTAL 210 conferido contra soma independente; crash simulado no meio de U2 (executor morto, unidade `rodando`) retomado por processo novo lendo só fila + CONTINUAR, sem refazer U1 (sha256 idêntico); relatório final escrito e rotina encerrada pelo próprio programa.
- Portão em programa separado (gate-test/): unidade gate:true sem ok → `aguardando aprovação`, zero execuções em 2 invocações, output vazio.
- QC 8/8 contra o checklist por rodada e os 3 critérios de aceite da skill. Relatório: ~/workspace/skill-testing/vigia-test/REPORT.md.
