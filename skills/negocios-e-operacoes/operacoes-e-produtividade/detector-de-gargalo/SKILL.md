# SKILL-HERMES-BIZ-005 — Detector de Gargalo

- **ID:** SKILL-HERMES-BIZ-005
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (criada por ordem do Felipe em 2026-12-09, a partir da proposta nº 5 do lote business tool do Hades; nasce documentada — vira TESTED após o primeiro diagnóstico real com QC aprovado, conforme homologacao-real)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "acha o ponto exato onde o processo trava: uma pessoa, uma etapa, uma ferramenta; resolve o gargalo, não contrata mais gente pra contornar o problema".

## Propósito
Processo lento quase nunca é lento inteiro: ele trava num ponto. Esta skill encontra **o ponto exato** — uma pessoa, uma etapa, uma ferramenta, uma dependência externa — onde o trabalho das frentes do Felipe acumula, e prova o achado com evidência (o que está parado, desde quando, o que depende dele). A entrega não é uma lista de melhorias: é **um gargalo nomeado**, o custo dele (o que está bloqueado atrás dele) e as **opções de destrave com custo** — pra decisão do Felipe, não pra contorno automático.

## Quando usar (gatilho)
- Uma frente inteira parece parada e ninguém sabe dizer exatamente onde.
- O mesmo bloqueio aparece em mais de uma frente ao mesmo tempo (sinal de dependência compartilhada).
- Felipe pergunta "o que está travando X?" ou "por que nada anda?".
- Antes de contratar, assinar ferramenta ou adicionar gente a um processo lento — primeiro o gargalo, depois o remédio.

## Quando NÃO usar
- Pra executar o destrave: destrave é decisão e ato da frente dona (comprar crédito, aprovar, delegar). Esta skill diagnostica e nomeia opções.
- Pra gargalo de código (performance, dívida técnica): isso é do lote coder (`arquiteto-de-divida`, `otimizador-de-query`). Aqui o objeto é o **processo**.
- Como lista de reclamações: sintoma sem evidência de parada não vira gargalo — vira hipótese rotulada na fila de investigação.

## Relação com as primas (sem duplicar)
- **arquiteto-de-divida (DEV-005, lote coder):** mede a dívida **de código** e seu preço no tempo. Esta skill mede o travamento **do processo** (pessoas, etapas, ferramentas, dependências). Quando o gargalo do processo É uma dívida de código, o diagnóstico aponta e o arquiteto aprofunda.
- **guardiao-de-pipeline (BIZ-002):** vigia o funil **comercial** (onde o cliente trava). O detector é o método geral pra qualquer processo — produção, publicação, operação, aprovação — e o funil comercial é só um dos processos que ele pode examinar (aí, trabalha com o mapa do BIZ-002).
- **guardiao-de-escopo (GES-001):** congela escopo que cresce. Escopo inchado pode SER o gargalo; o detector prova o travamento, o guardião impede o próximo inchaço.
- **dossie-de-decisao (DEC-001):** gargalo cujo destrave tem prazo e custo vira item da fila do DEC-001, com este diagnóstico como miolo factual.
- **Delimitação explícita:** Use o detector quando o gargalo trava **várias frentes/processos ao mesmo tempo** (ou um processo qualquer, provado por estoque parado); use guardiao-de-pipeline quando é o mapa vivo de **um funil comercial** específico, com etapas, donos e a ação de hoje dele.

## Ferramentas e permissões
- **Ferramentas:** os registros reais do processo (CONTINUAR.md das frentes, relatórios, logs, filas, e-mails de alerta do provedor), linha do tempo reconstruída das fontes.
- **Permissões:** leitura das fontes e escrita do diagnóstico. Nenhuma permissão de destravar (comprar, aprovar, publicar, delegar) — destrave é ato separado com a autorização do Felipe.

## Entradas
- **O processo sob suspeita:** nome, frentes afetadas, o sintoma ("nada publica", "tudo espera").
- **Os registros:** onde o trabalho parado está documentado (filas, estados, alertas, datas).
- **O histórico conhecido:** desde quando o sintoma existe e o que já foi tentado.

## Saídas
- **O gargalo nomeado:** o ponto exato (pessoa/etapa/ferramenta/dependência), em uma frase.
- **A evidência:** o que está parado atrás dele — itens nomeados, com datas e a fonte de cada um; e desde quando o ponto trava.
- **O custo do gargalo:** o que ele bloqueia (frentes, entregas, prazos) — em itens concretos, e em dinheiro quando a fonte sustentar número.
- **Opções de destrave:** 2–4 opções reais, cada uma com custo (dinheiro/tempo/risco) e o que ela NÃO resolve.
- **Hipóteses descartadas:** os pontos investigados que NÃO são o gargalo, com o motivo — pra ninguém re-investigar o mesmo beco.

## Procedimento
### Etapa 1 — Mapear o fluxo e o estoque parado
1. Reconstruir o processo das fontes: etapas, quem/que executa cada uma, o que entra e sai.
2. Listar o estoque parado: tudo que deveria ter andado e não andou, com item, data de parada e fonte.

### Etapa 2 — Achar o ponto de acúmulo
1. Pra cada etapa/dependência: quantos itens esperam por ela × há quanto tempo. O gargalo é onde o estoque se concentra e envelhece.
2. Distinguir gargalo de sintoma: a etapa onde a fila aparece nem sempre é a causa (a fila pode ser de aprovações que esperam um insumo anterior) — seguir a dependência até o ponto que, destravado, anda a fila inteira.

### Etapa 3 — Provar
1. Montar a evidência: itens nomeados + datas + fonte; e o teste contrafactual em uma frase ("se X destrava, os itens A, B e C andam; os demais continuam parados por Y").
2. Evidência que não fecha: o achado sai como hipótese principal com o que falta pra provar — nunca como gargalo confirmado.

### Etapa 4 — Opções e entrega
1. Levantar as opções reais de destrave (incluindo "esperar até a data Z", quando ela existe de verdade) com custo e limite de cada uma.
2. Entregar o diagnóstico em uma página: gargalo, evidência, custo, opções, hipóteses descartadas.

## Travas (invioláveis)
- **Um gargalo por diagnóstico:** apontar cinco "gargalos" é não apontar nenhum; os demais pontos viram hipóteses descartadas ou fila de investigação.
- **Evidência nomeada ou hipótese:** item parado sem nome/data/fonte não sustenta gargalo confirmado.
- **Remédio não é diagnóstico:** contratar/assinar/comprar antes do ponto provado é proibido como recomendação desta skill — primeiro o ponto, depois a opção.
- **Diagnóstico não destrava:** nenhuma compra, aprovação ou publicação sai embutida no relatório.

## Checklist do diagnóstico
- [ ] Fluxo reconstruído das fontes (etapas e responsáveis)
- [ ] Estoque parado listado com item, data e fonte
- [ ] Ponto de acúmulo medido (quantidade × idade) por etapa/dependência
- [ ] Gargalo nomeado em uma frase, com o teste contrafactual
- [ ] Custo do gargalo em itens concretos (dinheiro só com fonte)
- [ ] 2–4 opções de destrave com custo e o que cada uma não resolve
- [ ] Hipóteses descartadas registradas com motivo

## Critérios de aceite
- O gargalo é um ponto só, nomeado, com evidência reabrível.
- Quem lê sabe exatamente o que anda se ele destravar — e o que continua parado.
- As opções permitem ao Felipe decidir sem nova investigação.

## Limites
- **Diagnóstico vale pela data das fontes:** processo que muda (crédito que volta, aprovação que chega) aposenta o diagnóstico — a skill data tudo e não reutiliza diagnóstico velho como atual.
- **Gargalo humano é nomeado com cuidado:** quando o ponto é uma pessoa (incluindo o próprio Felipe, ex.: aprovações dele), o relatório nomeia a **etapa de aprovação** e o estoque que a espera — fato operacional, não julgamento pessoal.
- **Processo sem registro não se diagnostica, se instrumenta:** se nada está documentado, a entrega é o plano mínimo de registro pra próxima leitura — declarado como tal.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** um travamento real de uma frente do Felipe for diagnosticado com o checklist completo, gargalo provado por itens nomeados e opções custeadas — com o relatório de QC registrado.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Registros de cada processo diagnosticado** — citados item a item no diagnóstico; nenhum item sem fonte.
2. **Memória do Olympus (~/MEMORY.md)** — o caso dos créditos Netlify pausando três frentes (Zeus, Mundo do Lorenzo, Olympus Residence), usado como caso de referência e do primeiro teste.

## Changelog
- **v1.0 (2026-12-09):** criação da skill — lote business tool das propostas do Hades, ordem do Felipe ("mesmo pipeline"). Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo contra o Protocolo Universal (skill mode completo: ID/versão, entradas, saídas, ferramentas, permissões, limites, critérios, testes, evidências — todos presentes) e contra as fronteiras com as primas declaradas; SkillSpector estático (--no-llm): **SAFE, score 0, 0 issues** (relatório em ~/workspace/tools/skillspector-reports/hades-10-business/detector-de-gargalo.json). Nenhuma correção estrutural necessária; versão promovida pelo ciclo de auditoria.
- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.

## Evidências de homologação
- **TESTED em 2026-12-09** (teste real do pipeline do lote business): diagnóstico do gargalo Netlify travando Zeus, Mundo do Lorenzo e Residence (DIAGNOSTICO-NETLIFY.md) — 1 dependência comum provada por 4 itens parados, contrafactual honesto, 4 opções de destrave com custo. Relatório: ~/workspace/hades-10-skills-business/testes/detector-de-gargalo/REPORT.md.

### Lições do teste real (v1.2, 2026-12-10)
- Entregável do teste: DIAGNOSTICO-NETLIFY.md — diagnóstico do travamento comum aos deploys do Zeus Proxy, Mundo do Lorenzo e Olympus Residence.
- Achado central: 1 dependência comum (créditos Netlify das equipes Gaia/Hércules Hub) provada por 4 itens parados nomeados, com sinal quantitativo do dia (Gaia 50%→75%, ~250 créditos restantes) e janela datada (virada 2026-12-21).
- Ajuste descoberto: o contrafactual honesto separou o que é crédito do que é decisão pendente (autorização do flip do Zeus, ordem do porte do xadrez) — destravar o crédito não anda tudo.
- Limite: 4 opções de destrave custeadas, incluindo "esperar até a virada", que existe de verdade; nenhum destrave foi executado pelo diagnóstico.
