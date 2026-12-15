# SKILL-HERMES-BIZ-002 — Guardião de Pipeline

- **ID:** SKILL-HERMES-BIZ-002
- **Versão:** 1.3 (2026-12-10)
- **Status:** TESTED (criada por ordem do Felipe em 2026-12-09, a partir da proposta nº 2 do lote business tool do Hades; nasce documentada — vira TESTED após o primeiro mapa de funil real com QC aprovado, conforme homologacao-real)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "mostra onde o cliente trava no funil, qual etapa vaza mais e qual vendedor precisa de ajuda hoje; pipeline que vira dinheiro, não lista de contatos esquecida".

## Propósito
Funil sem vigia vira lista de contatos esquecida. Esta skill mantém o **mapa vivo do pipeline** de qualquer frente comercial do Felipe (STR turnover, Hercules Hub, serviços): as etapas nomeadas na ordem real, quem está em cada etapa e há quanto tempo, **onde o vazamento é maior** (com a evidência), e **a ação de hoje** — a única coisa que, feita hoje, destrava mais valor. Em operação solo, "qual vendedor precisa de ajuda" vira "qual etapa está sem dono, sem próximo passo ou vencida".

## Quando usar (gatilho)
- Revisão semanal (ou por ciclo de vendas) de qualquer funil ativo.
- Uma etapa acumula itens parados além do prazo saudável dela.
- Felipe pergunta "onde está travando?", "quem está pra fechar?" ou "o que eu faço hoje pra vender?".
- Um funil novo é desenhado: a skill nasce junto, com etapas e prazos saudáveis definidos antes do primeiro item entrar.

## Quando NÃO usar
- Pra encher o funil: prospecção é de `prospeccao-local-b2b` e das frentes de aquisição. Esta skill vigia o que já entrou.
- Pra executar o follow-up: cadência e envio são de `automacao-de-follow-up` e `atendimento-ao-cliente`. Esta skill aponta **onde** agir; a ação de contato é da frente.
- Pra inventar etapa ou número: funil sem registro real vira mapa de hipóteses rotulado — nunca apresentado como pipeline medido.

## Relação com as primas (sem duplicar)
- **prospeccao-local-b2b:** ENCHE o funil (encontra e aborda prospects). O guardião começa onde ela termina: vigia os itens que entraram, mede conversão e vazamento por etapa.
- **automacao-de-follow-up (AUTO-003):** executa a cadência de contato com condição de parada. O guardião decide **qual etapa** merece a cadência e sinaliza os itens vencidos que a cadência deve atacar; não escreve nem envia as mensagens.
- **atendimento-ao-cliente (NEG-001):** conduz a conversa com o cliente. O guardião não conversa — ele garante que nenhuma conversa necessária esteja esquecida numa etapa.
- **build-kpi-dashboard:** mostra os indicadores permanentes (conversão, ciclo). O guardião é a leitura operacional por ciclo: mapa, vazamento e ação de hoje; o dashboard pode exibir o que o guardião mede.
- **financeiro-da-operacao (NEG-004):** cuida do dinheiro depois da venda (livro, P&L). O guardião para na porta da venda: item fechado sai do funil e entra no livro.
- **detector-de-gargalo (BIZ-005):** diagnostica o gargalo que trava **várias frentes ao mesmo tempo** (dependência compartilhada). Use o guardião quando é o mapa vivo de UM funil comercial (etapas, donos, ação de hoje); use o detector quando o travamento atravessa frentes e processos diferentes.
- **diagnose-funnel:** faz o diagnóstico **matemático** de um funil de conversão de marketing (taxas entre etapas de mídia/aquisição). Use o guardião quando o funil é de vendas/operação, com itens nomeados e donos; use diagnose-funnel quando a pergunta é a matemática de conversão do funil de marketing.
- **radar-de-cliente-em-risco (BIZ-007):** vigia o risco de perda de **cliente específico que já comprou**. Use o guardião quando o objeto é a saúde do funil inteiro (quem ainda não comprou); use o radar quando o objeto é o cliente que pode sair.

## Ferramentas e permissões
- **Ferramentas:** o registro do funil (planilha, CRM, documento da frente — ex.: Dossiê Turnover v2), histórico de movimentações quando existir.
- **Permissões:** leitura do funil e escrita do mapa/relatório do guardião. Nenhuma permissão de contato com cliente, envio ou alteração de proposta — ação externa é da frente dona, com a autorização do Felipe.

## Entradas
- **O funil:** etapas na ordem real, com o prazo saudável de cada uma (definido na criação do funil ou herdado do documento da frente).
- **Os itens:** quem/o quê está em cada etapa, desde quando, qual o próximo passo registrado (ou a ausência dele).
- **O histórico disponível:** movimentações, perdas e motivos de perda registrados — ou a declaração de que não há histórico.

## Saídas
- **Mapa do funil:** etapa × quantidade × tempo médio/parado × valor em jogo (quando a frente registra valor).
- **Vazamento principal:** a etapa com maior perda ou maior estoque vencido, com a evidência (números do próprio funil) — um vazamento por vez, o maior.
- **Itens críticos:** lista curta de itens vencidos ou sem próximo passo, cada um com idade e o passo que falta.
- **Ação de hoje:** UMA ação concreta, executável hoje, que ataca o vazamento principal ou o item crítico de maior valor — com o porquê em uma frase.
- **Buracos do funil:** etapas sem prazo definido, itens sem data de entrada, motivos de perda não registrados — declarados, nunca estimados em silêncio.

## Procedimento
### Etapa 1 — Reconstruir o funil como ele é
1. Ler o registro da frente e listar as etapas **reais** (as que os itens de fato percorrem), não as do plano ideal. Etapa do plano que nenhum item usa entra marcada como "só no plano".
2. Pra cada item: etapa atual, data de entrada nela, próximo passo registrado ou `sem próximo passo`.

### Etapa 2 — Medir vazamento e estoque vencido
1. Por etapa: quantos entraram, quantos avançaram, quantos saíram (perda/desistência) e quantos estão parados além do prazo saudável.
2. Vazamento = maior perda proporcional **ou** maior estoque vencido com valor — declarar qual critério apontou o principal e mostrar os números dos dois.
3. Sem histórico de movimentação: medir só o estoque vencido (foto atual) e declarar que conversão por etapa ainda não é mensurável.

### Etapa 3 — Apontar a ação de hoje
1. Escolher UMA ação: a que destrava o vazamento principal ou resgata o item crítico de maior valor, executável hoje pelo Felipe ou pela frente.
2. Escrever a ação como verbo + objeto + item nomeado ("ligar pro prospect X do Step 0"), nunca como conselho genérico ("melhorar o funil").

### Etapa 4 — Registrar e datar
1. Salvar o mapa com data; na próxima revisão, o mapa anterior é a base da comparação (o que avançou, o que apodreceu).
2. Item que sai do funil (fechou ou perdeu) sai com o motivo registrado — perda sem motivo é buraco declarado.

## Travas (invioláveis)
- **Evidência ou rótulo:** vazamento afirmado sem número do próprio funil vira "hipótese" rotulada — nunca fato.
- **Uma ação de hoje:** lista de 10 ações = nenhuma ação. O guardião escolhe a maior e sustenta a escolha com o mapa.
- **Nenhum contato embutido:** o guardião não liga, não manda mensagem, não altera proposta — aponta e registra.
- **Item fantasma não some:** item vencido continua no mapa até fechar, perder (com motivo) ou ser removido por decisão registrada do Felipe.

## Checklist do ciclo
- [ ] Etapas reais listadas (plano × real separados)
- [ ] Cada item com etapa, idade e próximo passo (ou ausência declarada)
- [ ] Vazamento principal com números do próprio funil e critério declarado
- [ ] Itens críticos nomeados, com idade e passo que falta
- [ ] Ação de hoje única, concreta e executável hoje
- [ ] Buracos do funil declarados (prazos, datas, motivos ausentes)
- [ ] Mapa salvo com data pra comparação no próximo ciclo

## Critérios de aceite
- O mapa reflete o registro real da frente — qualquer item pode ser reaberto e conferido.
- O vazamento principal é sustentado por números, não por impressão.
- A ação de hoje é uma só e nomeia o item.

## Limites
- **Sem CRM, o mapa é tão bom quanto o registro:** se a frente anota o funil num dossiê e não num sistema, o guardião trabalha com o dossiê e declara a fragilidade (datas e motivos dependem de anotação manual).
- **Funil com 0–2 itens não tem estatística:** o guardião lê item a item e não finge taxa de conversão.
- **O guardião não vende:** ele garante visibilidade; conversão continua sendo conversa, proposta e preço — das frentes donas.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** um funil real do Felipe for mapeado com o checklist completo, vazamento sustentado por evidência do próprio registro e ação de hoje nomeada — com o relatório de QC registrado.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **O registro de cada funil** (dossiê, planilha ou CRM da frente) — única origem dos itens, datas e motivos; cada mapa o cita.
2. **Dossiê Turnover v2** (`~/workspace/skill-testing/turnover-audit/DOSSIE-TURNOVER-v2.md`) — funil real do STR turnover (prospecção → Step 0 → proposta → cliente) usado como caso de referência e do primeiro teste.

## Changelog
- **v1.0 (2026-12-09):** criação da skill — lote business tool das propostas do Hades, ordem do Felipe ("mesmo pipeline"). Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo contra o Protocolo Universal (skill mode completo: ID/versão, entradas, saídas, ferramentas, permissões, limites, critérios, testes, evidências — todos presentes) e contra as fronteiras com as primas declaradas; SkillSpector estático (--no-llm): **SAFE, score 0, 0 issues** (relatório em ~/workspace/tools/skillspector-reports/hades-10-business/guardiao-de-pipeline.json). Nenhuma correção estrutural necessária; versão promovida pelo ciclo de auditoria.
- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.

## Operação de CRM (registro vivo, não cemitério de contatos)

CRM bom é memória externa da relação comercial: qualquer pessoa da operação abre um contato e sabe onde a conversa parou. CRM ruim é onde negócio vai pra morrer sem registro.

**Rotina por interação (toda conversa relevante gera registro no mesmo dia):**
1. **Contato:** nome, empresa, canal preferido, contexto (como chegou) — e a ÚLTIMA interação com data e resumo de 1 linha. Contato sem última-interação datada está abandonado, mesmo que ninguém tenha percebido.
2. **Negócio:** etapa do funil (a real, não a desejada), valor, próximo passo com DONO e DATA. Negócio sem próximo passo datado não está em andamento — está estacionado, e se registra como tal.
3. **Histórico:** o que foi prometido, por quem, pra quando — promessa fora do CRM é promessa que a operação não fez.

**Higiene semanal (30 min):**
- Duplicados de contato fundidos (mesma pessoa, dois registros = follow-up dobrado ou esquecido).
- Negócios sem movimento há mais de X dias (X = ciclo típico de venda do negócio) → reativar com contato real ou mover pra perdido com motivo. Motivo de perda é dado de produto/preço, não fracasso a esconder.
- Etapas infladas: negócio marcado "em negociação" sem evidência de negociação volta pra etapa verdadeira.

**Regras:**
- Atualizar o CRM faz parte da tarefa que gerou a informação — não é uma segunda tarefa pra "depois".
- Campo que ninguém preenche é campo a apagar do formulário, não a cobrar eternamente.
- Exportar/relatório só sobre dado higienizado: relatório de CRM sujo é ficção com gráfico.

**Critério de aceitação:** qualquer contato aberto mostra última interação datada e próximo passo com dono e data; a varredura semanal não encontra negócio ativo sem movimento além do ciclo sem justificativa registrada.

> **Emenda aplicada em 2026-12-14 — Programa 100 Capacidades, capacidade 48:** seção incorporada de `capacidades-100/melhorias/EMENDA-guardiao-de-pipeline--cap48-gestao-de-crm.md`, mescla aprovada pelo Felipe.

## Evidências de homologação
- **TESTED em 2026-12-09** (teste real do pipeline do lote business): mapa do funil real do STR turnover a partir do Dossiê v2 §8–§9 (MAPA-FUNIL.md) — vazamento de 100% na Etapa 1 (Passo 0) sustentado pela evidência do próprio dossiê. Relatório: ~/workspace/hades-10-skills-business/testes/guardiao-de-pipeline/REPORT.md.

### Lições do teste real (v1.2, 2026-12-10)
- Entregável do teste: MAPA-FUNIL.md — mapa do funil real do STR turnover a partir do Dossiê v2 §8–§9, com os 6 portões reais da pista (não um funil idealizado).
- Achado central: vazamento de 100% na Etapa 1 (Passo 0), pelo critério de maior estoque vencido; conversão por etapa foi declarada não mensurável (só há foto atual, sem histórico de movimentação).
- Ajuste descoberto: sem CRM nem SLA por etapa, o mapa se limita aos documentos da frente — buraco declarado, não disfarçado com taxa inventada.
- A ação de hoje única funcionou: ligações da taxa de mão de obra (maior insumo, claim A6 SEM LASTRO), nomeando o item exato do §4.1.
