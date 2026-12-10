# SKILL-HERMES-BIZ-003 — Automatizador Seguro

- **ID:** SKILL-HERMES-BIZ-003
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (criada por ordem do Felipe em 2026-12-09, a partir da proposta nº 3 do lote business tool do Hades; nasce documentada — vira TESTED após a primeira auditoria real de automações com QC aprovado, conforme homologacao-real)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "automatiza só o que é repetitivo e seguro; trava automação que mexe em dinheiro, cliente e reputação sem aprovação; automação que economiza tempo sem criar incêndio".

## Propósito
Automação sem portão economiza minutos e cria incêndios. Esta skill é o **portão de segurança de automações** do Felipe: antes de qualquer automação nascer, mudar de escopo ou continuar rodando, ela a classifica numa de três classes — **SEGURA** (repetitiva, reversível, sem efeito externo), **EXIGE PORTÃO** (toca dinheiro, cliente, publicação ou dado sensível: só roda com aprovação humana no ponto definido) ou **PROIBIDA** (irreversível, financeira ou reputacional sem supervisão possível) — e audita periodicamente as que já rodam, porque automação esquecida é risco esquecido.

## Quando usar (gatilho)
- Antes de criar ou agendar qualquer automação nova (cron, hook, workflow, sequência).
- Antes de ampliar o escopo de uma automação existente (nova conta, novo destino, novo tipo de ação).
- Na auditoria periódica do parque de automações (junto à revisão de crons/hooks ativos).
- Quando uma automação falha, age fora do esperado ou é descoberta rodando sem dono.

## Quando NÃO usar
- Pra executar a automação: construção e operação são das skills da série `automacao-*` e das frentes donas. Esta skill classifica, trava e audita.
- Pra automação já coberta por portão equivalente e auditada neste ciclo: a skill registra "sem mudança" e não re-litiga.
- Pra julgar o conteúdo do que a automação produz (qualidade de relatório, de post): isso é da frente dona; o portão julga **risco da ação**, não mérito do conteúdo.

## Relação com as primas (sem duplicar)
- **Série automacao-\* (AUTO-001..010):** cada uma EXECUTA um tipo de automação (agenda, conteúdo, e-mail, follow-up, relatórios…). Esta skill fica **antes e acima** delas: nenhuma automação da série nasce ou muda sem passar pela classificação daqui; a série não se auto-aprova.
- **VIGIA (padrão de jobs longos, 2026-12-03):** exige watchdog + CONTINUAR.md + portão humano antes de gastar/publicar em jobs longos. O VIGIA é o padrão de execução; esta skill é a classificação de risco que decide **onde** o portão do VIGIA precisa estar e o que nunca pode ser automatizado nem com watchdog.
- **automacao-de-monitoramento (AUTO-004):** cria vigias que alertam. Alertar é ação SEGURA por definição aqui; o que o vigia pode **fazer** além de alertar é o que passa por este portão.
- **guardiao-de-escopo (GES-001):** congela crescimento de escopo de projetos. Escopo de automação que cresce (novo destino, nova ação) é um caso do GES-001 — e a reclassificação aqui é obrigatória antes de o crescimento valer.

## Ferramentas e permissões
- **Ferramentas:** inventário real das automações (crons, hooks, workflows e agendamentos ativos), as instruções salvas de cada uma, logs de execução quando existirem.
- **Permissões:** leitura do inventário e dos logs; escrita da classificação e do relatório de auditoria. **Nenhuma** permissão de criar, pausar ou apagar automação por conta própria — pausa/remoção é decisão do Felipe, executada pela frente dona.

## Entradas
- **A automação (nova ou existente):** o que ela faz, com que frequência, sobre quais dados/contas, com que efeito externo, e o que acontece quando ela erra.
- **O dono:** quem responde por ela (frente/agente) — automação sem dono declarado já nasce rebaixada uma classe.
- **O histórico** (existentes): quando rodou, o que produziu, falhas conhecidas.

## Saídas
- **Classificação por automação:** `SEGURA` / `EXIGE PORTÃO` (com o ponto exato do portão: antes de quê, aprovado por quem) / `PROIBIDA` (com o motivo), cada uma com a justificativa pela régua (abaixo).
- **Inventário auditado:** tabela automação × classe × dono × última execução conhecida × risco principal.
- **Pendências pro Felipe:** automações a pausar, portões a instalar, donos a nomear — como decisões separadas dos fatos.

## A régua de classificação
Uma automação é avaliada por 4 perguntas; a **pior** resposta manda na classe:

1. **Efeito externo:** ela só lê/organiza internamente? → segura. Ela escreve em sistema externo, envia, publica, agenda com terceiros? → no mínimo EXIGE PORTÃO, salvo se o envio for exatamente o objeto aprovado da automação (ex.: relatório interno ao próprio Felipe, no canal e formato já aprovados).
2. **Dinheiro:** ela lê valores? → segura. Ela cobra, paga, compra, renova ou cancela algo pago? → PROIBIDA sem aprovação humana por execução; com aprovação por execução vira EXIGE PORTÃO (a aprovação é o ato, a automação só prepara).
3. **Reversibilidade:** erro dela se desfaz em 1 passo sem rastro externo? → segura. Erro deixa rastro (mensagem enviada, arquivo sobrescrito, estado mudado em conta de cliente)? → EXIGE PORTÃO no ponto anterior ao efeito.
4. **Dado sensível/reputação:** ela toca dado pessoal de terceiros, credencial ou a imagem pública do Felipe? → EXIGE PORTÃO no mínimo; publicação pública autônoma em nome do Felipe é PROIBIDA (publicar é sempre ato aprovado por ele, item a item ou por lote explícito).

Regras de rebaixamento: sem dono declarado → sobe uma classe de risco. Sem log/estado relível → sobe uma classe. Falha silenciosa possível (ninguém fica sabendo se ela parar ou errar) → exige vigia ou portão de revisão periódica, registrado na classificação.

## Procedimento
### Etapa 1 — Inventariar o que roda
1. Listar as automações ativas das fontes reais (crons, hooks, workflows) com instruções salvas relidas — nunca de memória.
2. Automação descoberta sem registro prévio entra no inventário marcada como "descoberta nesta auditoria".

### Etapa 2 — Classificar pela régua
1. Aplicar as 4 perguntas a cada automação e registrar a pior resposta e a classe resultante.
2. Aplicar os rebaixamentos (dono, log, falha silenciosa) e registrar quando mudarem a classe.

### Etapa 3 — Definir os portões
1. Pra cada EXIGE PORTÃO: nomear o ponto exato ("antes de enviar", "antes de publicar o lote", "na virada do ciclo") e quem aprova (o Felipe, salvo delegação registrada dele).
2. Pra cada PROIBIDA: escrever o motivo e a forma segura de obter o mesmo resultado (preparação automática + ato humano).

### Etapa 4 — Reportar e deixar pendência nomeada
1. Entregar o inventário auditado com as classes e os riscos principais em linguagem de dono.
2. Toda automação fora de classe (rodando como SEGURA o que é EXIGE PORTÃO) vira pendência nomeada pro Felipe — nunca corrigida por conta própria.

## Travas (invioláveis)
- **O portão não se auto-aprova:** nenhuma automação nova ou ampliada nasce classificada pela mesma frente que a construiu sem o registro desta classificação.
- **Dinheiro e publicação nunca são autônomos:** cobrar, pagar, comprar, renovar ou publicar em nome do Felipe exige o ato de aprovação dele — automação prepara, humano decide.
- **Classificação não executa correção:** achar uma automação perigosa rodando gera pendência e alerta; pausar/apagar é decisão do Felipe.
- **Inventário só do real:** automação que não está nas fontes (cron/hook/workflow) não entra como "ativa"; automação ativa que não aparece em nenhuma fonte é achado de auditoria, reportado como tal.

## Checklist da auditoria
- [ ] Inventário relido das fontes reais (não de memória), com data
- [ ] Cada automação com dono declarado (ou rebaixamento aplicado)
- [ ] 4 perguntas da régua respondidas por automação, pior resposta registrada
- [ ] Classe atribuída com justificativa de uma linha
- [ ] Portões nomeados com ponto exato e aprovador (nas EXIGE PORTÃO)
- [ ] PROIBIDAS com motivo e alternativa segura
- [ ] Pendências pro Felipe separadas dos fatos

## Critérios de aceite
- Toda automação ativa conhecida está no inventário com classe e justificativa.
- Nenhuma automação que toca dinheiro/publicação/cliente está classificada SEGURA sem a exceção escrita da régua (objeto aprovado, canal e formato aprovados).
- As pendências são decisões nomeadas, não conselhos vagos.

## Limites
- **A régua julga a ação, não a intenção:** automação bem-intencionada com efeito irreversível continua EXIGE PORTÃO/PROIBIDA.
- **Inventário depende das fontes:** automação rodando fora dos sistemas visíveis (outra plataforma, outro agente) só aparece se for reportada — a auditoria declara seu perímetro.
- **Classe envelhece:** automação SEGURA que muda de escopo, conta ou destino precisa de reclassificação; a auditoria periódica é o mecanismo, não garantia contínua.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** o parque real de automações do Felipe for inventariado e classificado com o checklist completo, portões nomeados e pendências separadas — com o relatório de QC registrado.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Inventário vivo de automações** (crons e hooks do ambiente, workflows ativos) — relido a cada auditoria; cada classificação cita a automação e sua instrução salva.
2. **Padrão VIGIA (2026-12-03)** e **Protocolo Hermes** — a disciplina de portão humano antes de gastar/publicar que esta régua operacionaliza.

## Changelog
- **v1.0 (2026-12-09):** criação da skill — lote business tool das propostas do Hades, ordem do Felipe ("mesmo pipeline"). Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo contra o Protocolo Universal (skill mode completo: ID/versão, entradas, saídas, ferramentas, permissões, limites, critérios, testes, evidências — todos presentes) e contra as fronteiras com as primas declaradas; SkillSpector estático (--no-llm): **SAFE, score 0, 0 issues** (relatório em ~/workspace/tools/skillspector-reports/hades-10-business/automatizador-seguro.json). Nenhuma correção estrutural necessária; versão promovida pelo ciclo de auditoria.
- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.

## Evidências de homologação
- **TESTED em 2026-12-09** (teste real do pipeline do lote business): auditoria das 10 automações reais em operação (crons relidos + hooks vazios) com a régua de 4 perguntas (AUDITORIA-AUTOMACOES.md) — 6 seguras, 3 exige portão, 0 proibidas rodando; portões nomeados. Relatório: ~/workspace/hades-10-skills-business/testes/automatizador-seguro/REPORT.md.

### Lições do teste real (v1.2, 2026-12-10)
- Entregável do teste: AUDITORIA-AUTOMACOES.md — inventário relido das fontes reais (cron.list: 10 automações do Felipe + 3 de sistema fora do perímetro; hooks.list vazio), nada de memória.
- Resultado da régua: 6 SEGURAS (2 pela exceção escrita — objeto aprovado: relatório 23h e auditoria cruzada), 3 EXIGE PORTÃO, 0 PROIBIDAS rodando; portões nomeados com ponto exato (exclusão de skill, push que sobrescreva divergência, gate de scan).
- Evidência viva do portão: durante a própria missão, um push ao GitHub passou por cartão de aprovação e expirou sem resposta — o portão de escrita externa funcionou e o push virou pendência registrada, não foi refeito por conta própria.
- Limite: a auditoria classifica e deixa 3 decisões nomeadas pro Felipe; não criou, pausou nem alterou nenhuma automação.
