# SKILL-HERMES-BIZ-001 — Tradutor de Dado Bruto

- **ID:** SKILL-HERMES-BIZ-001
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (criada por ordem do Felipe em 2026-12-09, a partir da proposta nº 1 do lote business tool do Hades; nasce documentada — vira TESTED após a primeira tradução real com QC aprovado, conforme homologacao-real)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "pega planilha confusa e devolve em português claro o que está subindo, caindo e por quê; dono entende o negócio sem precisar de analista".

## Propósito
Nenhuma decisão do Felipe espera um analista: esta skill pega uma tabela, planilha, relatório ou extrato bruto de qualquer frente (vendas, custos, claims, uso, caixa) e devolve a **leitura de dono** em português claro — o que está subindo, o que está caindo, o que está parado, a causa sustentada pelos dados (ou a declaração de que a causa não está nos dados) e o que isso significa pra decisão. Sem gráfico bonito que ninguém entende, sem número que não esteja na fonte.

## Quando usar (gatilho)
- Felipe recebe ou pede leitura de uma planilha/relatório/extrato e quer "o que isso quer dizer".
- Auditoria, fechamento ou revisão periódica gera uma tabela (claims, custos, métricas) que precisa virar leitura antes de virar decisão.
- Outra skill produz dado bruto (auditoria de claims, P&L, métricas de canal) e a próxima etapa é o Felipe decidir.

## Quando NÃO usar
- Pra coletar o dado: coleta é da frente dona da fonte (conector, planilha, relatório). Esta skill traduz o que já existe.
- Pra decidir: a tradução termina em "o que isso significa"; a decisão é do Felipe (com `dossie-de-decisao` quando tiver prazo e dinheiro em risco).
- Com dado que a skill não consegue abrir ou cuja fonte é desconhecida — sem fonte identificável, não há tradução, há declaração de impossibilidade.

## Relação com as primas (sem duplicar)
- **analyze-marketing-data (MKT-028):** analisa dados **de marketing** (campanhas, canais, funil de mídia). Esta skill é agnóstica de domínio: qualquer tabela de qualquer frente de negócio. Dado de marketing com pergunta de marketing vai pra MKT-028; tabela crua pedindo "o que está acontecendo" vem pra cá.
- **mesa-de-pesquisa-cientifica (PESQ-001):** produz consenso científico a partir de literatura. Nada a ver com tabela operacional: PESQ-001 responde "o que a ciência diz"; BIZ-001 responde "o que os SEUS números dizem".
- **build-kpi-dashboard:** monta o painel permanente de indicadores. Esta skill é a leitura pontual e narrativa de uma tabela específica; se a mesma tradução se repetir toda semana, ela vira candidata a KPI do dashboard — a skill recomenda, não constrói o painel.
- **financeiro-da-operacao (NEG-004):** produz os números da operação (livro, P&L, reserva). Quando o Felipe quer a leitura narrada desses números, é esta skill que traduz — sem recalcular nem alterar o livro.
- **reports-to-decisions:** transforma relatório **de marketing** em 5 decisões, 5 ações e 5 perguntas numa revisão periódica. Use reports-to-decisions quando o relatório é de marketing e o destino é a revisão periódica de decisões; use esta skill quando é uma tabela/relatório bruto qualquer pedindo a leitura de dono pontual ('o que está acontecendo aqui?').

## Ferramentas e permissões
- **Ferramentas:** leitura da fonte (arquivo, planilha, documento, retorno de conector), cálculo conferível (somas, variações, proporções — sempre refeitos, nunca copiados de memória).
- **Permissões:** leitura e escrita do entregável da tradução. Nenhuma permissão sobre a fonte: a skill não corrige, não completa e não apaga dado bruto — divergência na fonte é reportada, não editada.

## Entradas
- **A fonte bruta:** caminho/conteúdo da tabela, planilha, relatório ou extrato, com a data/recorte que ela cobre.
- **A pergunta do dono** (se houver): o que ele quer saber ("onde está vazando?", "posso subir o preço?"). Sem pergunta, a tradução é a leitura completa padrão.
- **O contexto mínimo:** de que frente é o dado e o que cada coluna significa, quando a fonte não diz.

## Saídas
- **A leitura de dono** (texto curto, nesta ordem):
  1. **Subindo:** o que cresceu, quanto (número da fonte + variação calculada e conferida), desde quando.
  2. **Caindo:** idem, o que encolheu.
  3. **Parado/relevante:** o que não mudou e importa, ou a concentração que domina a tabela (ex.: 3 itens = 80% do total).
  4. **Por quê:** causa **somente** se a fonte a sustenta (correlação explícita nos dados ou causa registrada na própria fonte); senão, "a causa não está nesta tabela" + o que faltaria pra saber.
  5. **O que isso significa:** 1–3 frases de implicação prática pro negócio, rotuladas como leitura (não como fato novo).
  6. **Buracos:** o que a tabela não tem, está velho ou é ambíguo — sempre declarado, nunca preenchido por chute.

## Procedimento
### Etapa 1 — Abrir e mapear a fonte
1. Ler a fonte inteira (ou declarar o recorte lido) e mapear: linhas, colunas, unidade, período, total de registros.
2. Coluna cujo significado não está na fonte nem no contexto: marcar como ambígua e excluir das conclusões — ou perguntar antes de concluir.

### Etapa 2 — Calcular e conferir
1. Recalcular totais, variações e proporções a partir das linhas — nunca confiar no total impresso sem conferir ao menos por amostragem completa quando a tabela é pequena.
2. Total impresso ≠ total recalculado: a divergência entra na seção Buracos com os dois números.

### Etapa 3 — Escrever a leitura
1. Preencher as 6 seções das Saídas, nesta ordem, com frases curtas e números sempre acompanhados da base ("de 31 claims, 10 sólidos").
2. Nenhum número entra sem estar na fonte ou ser cálculo refeito e mostrado.
3. Causa: aplicar a trava — sem sustentação na fonte, escrever "causa não está nesta tabela".

### Etapa 4 — Entregar com a fonte citada
1. Fechar a leitura citando a fonte (caminho + data/recorte) pra qualquer número poder ser reaberto e conferido.
2. Se a leitura alimenta uma decisão com prazo/dinheiro, apontar `dossie-de-decisao` como próximo passo — sem embutir a decisão.

## Travas (invioláveis)
- **Número só da fonte ou de cálculo mostrado:** inventar, estimar sem rótulo ou "arredondar pra cima" invalida a tradução.
- **Causa sem sustentação não sai como causa:** correlação fraca ou intuição vira "hipótese" rotulada ou fica fora.
- **Buraco declarado, nunca preenchido:** dado velho, faltante ou ambíguo aparece na seção Buracos — esconder buraco é a falha central desta skill.
- **A fonte não é editada:** divergência se reporta; quem corrige a fonte é a frente dona dela.

## Checklist da tradução
- [ ] Fonte lida e mapeada (registros, período, unidade) com recorte declarado
- [ ] Totais/variações recalculados e conferidos; divergências reportadas
- [ ] Subindo / caindo / parado com números e base explícita
- [ ] "Por quê" sustentado na fonte ou declarado ausente
- [ ] "O que isso significa" rotulado como leitura, separado dos fatos
- [ ] Seção Buracos presente (mesmo que diga "nenhum buraco material")
- [ ] Fonte citada (caminho + data/recorte) no fechamento

## Critérios de aceite
- Toda leitura passa no checklist inteiro; zero números sem lastro na fonte ou em cálculo mostrado.
- Um leitor que nunca viu a tabela entende em 2 minutos o que subiu, caiu e por quê (ou por que não dá pra saber).
- A fonte original permanece intacta.

## Limites
- **Tradução não cria dado:** se a tabela não mede o que o dono quer saber, a skill diz isso — não improvisa proxy sem declarar.
- **Causa real pode exigir fora da tabela:** investigação de causa (entrevista, experimento, série maior) é trabalho de outra frente; esta skill aponta a lacuna.
- **Tabela gigante:** acima do que cabe numa leitura conferida, a skill trabalha por recorte declarado (período, top-N com critério) e diz o que ficou fora.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** uma tabela real de uma frente do Felipe for traduzida com o checklist completo, números conferidos contra a fonte e a leitura entregue — com o relatório de QC registrado.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **A tabela-fonte de cada uso** — única origem dos números; cada leitura a cita com caminho e recorte.
2. **Dossiê Turnover — AUDITORIA.md** (`~/workspace/skill-testing/turnover-audit/`) — tabela real de 31 claims classificados, usada como caso de referência da criação e do primeiro teste.

## Changelog
- **v1.0 (2026-12-09):** criação da skill — lote business tool das propostas do Hades, ordem do Felipe ("mesmo pipeline"). Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo contra o Protocolo Universal (skill mode completo: ID/versão, entradas, saídas, ferramentas, permissões, limites, critérios, testes, evidências — todos presentes) e contra as fronteiras com as primas declaradas; SkillSpector estático (--no-llm): **SAFE, score 0, 0 issues** (relatório em ~/workspace/tools/skillspector-reports/hades-10-business/tradutor-de-dado-bruto.json). Nenhuma correção estrutural necessária; versão promovida pelo ciclo de auditoria.
- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.

## Evidências de homologação
- **TESTED em 2026-12-09** (teste real do pipeline do lote business): tradução da tabela de 31 claims da AUDITORIA do Dossiê Turnover em leitura de dono (LEITURA.md) — QC aprovado, percentuais recalculados e conferidos, buracos declarados (incl. o veredito duplo da A4). Relatório: ~/workspace/hades-10-skills-business/testes/tradutor-de-dado-bruto/REPORT.md.

### Lições do teste real (v1.2, 2026-12-10)
- Entregável do teste: LEITURA.md — tradução da tabela de 31 claims da AUDITORIA do Dossiê Turnover nas 6 seções fixas, com QC completo aprovado.
- O que travou/ajuste: percentuais foram recalculados (32,3 / 12,9 / 19,4 / 35,5; soma 100,1 por arredondamento de 1 casa) em vez de copiados — a conferência por recálculo é o que sustenta a leitura.
- Limite descoberto: o veredito duplo da claim A4 entrou como buraco declarado, com seu efeito no placar — caso-limite em que a fonte se contradiz e a skill reporta, não resolve.
- A causa usada ("corpus de escritório, zero operação real") era declaração da própria auditoria, não inferência — a trava de causa sustentada funcionou como desenhada.
