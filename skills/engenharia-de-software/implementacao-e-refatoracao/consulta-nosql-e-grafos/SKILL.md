# SKILL-CAP-018 — Consultar Bancos NoSQL e de Grafos (documentos e relações)

- **Fonte:** Programa 100 Capacidades (lista do Felipe, 2026-12-14) — capacidade 18, sem cobertura prévia no catálogo (635) nem nas instaladas (349)
- **Modo:** SKILL MODE (procedimento executável)
- **Versão:** 1.0 · **Estado:** DOCUMENTED (nasce documentada; homologação só com uso real)
- **Classificação interna:** DOCUMENTED
- **Scan SkillSpector (2026-12-14, --no-llm, pós-criação):** SAFE — score 0, 0 issue(s). Relatório: `scans/cap18-consulta-nosql-e-grafos.json`

## Objetivo
Extrair dados de bancos orientados a documentos (MongoDB e similares) e de bancos de grafos (Neo4j/Cypher e similares), navegando relações complexas que SQL relacional responde mal — com o mesmo rigor de segurança da consulta SQL: descoberta de estrutura antes da consulta, somente leitura por padrão e interpretação declarada.

## Ativação
Pedido envolvendo "consultar o Mongo", "banco de documentos", "grafo de relações", "quem se conecta com quem", "caminho entre A e B", ou base NoSQL/grafo nomeada pelo usuário.

## Entradas
- Acesso de leitura ao banco (conexão/ferramenta disponível no ambiente) e a pergunta a responder.
- Contexto mínimo: o que as coleções/nós representam no negócio (ou a permissão pra descobrir por amostragem).

## Saídas
- Resultado da consulta com a query registrada (find/aggregate ou Cypher), contagem de documentos/nós e interpretação.
- Declaração de cobertura: coleções/labels consultados, filtros e o que ficou fora.

## Ferramentas e permissões
- Cliente do banco disponível no ambiente (mongosh, driver Python/JS, console do Neo4j) — nenhum acesso novo é criado por esta skill; sem credencial no arquivo nem no chat.
- Somente leitura por padrão: find/aggregate com estágios não-destrutivos e MATCH/RETURN. Escrita segue o fluxo de aprovação com contagem prévia.

## Procedimento
1. **Documentos — descobrir antes de consultar:** listar coleções; amostrar 3–5 documentos de cada coleção candidata (documento real, não esquema presumido: NoSQL admite variação entre documentos do mesmo conjunto). Registrar campos presentes, tipos e campos que faltam em parte dos documentos.
2. **Documentos — consultar em camadas:** filtro simples primeiro (match/find com LIMIT), conferindo contagem; agregação depois ($group/$lookup por último — $lookup é o JOIN do Mongo e multiplica custo e erro igual). Campo que falta em parte dos documentos entra no filtro explicitamente ($exists) ou a contagem sai mentindo.
3. **Grafos — mapear o território:** listar labels de nós e tipos de relação (CALL db.labels(), db.relationshipTypes() ou equivalente) e contar nós por label antes de qualquer travessia.
4. **Grafos — travessia com freio:** toda travessia declara profundidade máxima e limite de resultados. Travessia sem limite em grafo conectado explode — começar com profundidade 1–2 e ampliar com evidência de necessidade. Preferir caminhos tipados (relações nomeadas) a travessia genérica.
5. **Interpretar declarando a forma:** em documento, declarar a variação de esquema encontrada; em grafo, declarar se o resultado é "existe caminho" ou "todos os caminhos até profundidade N" — são afirmações diferentes.
6. **Registrar** a query final, o banco/coleções/labels, a contagem e os limites de cobertura junto da entrega.

## Critérios de aceitação
- Nenhuma consulta executada sem amostragem/descoberta prévia da estrutura.
- Toda travessia de grafo com profundidade e limite declarados.
- Entrega declara query, contagem e cobertura — resultado vazio reportado como resultado, com os filtros usados.

## Testes
- **Positivo:** numa base de exemplo, responder "quais documentos do tipo X criados no período" (documentos) e "existe caminho de até 3 saltos entre A e B" (grafo), conferindo a contagem manualmente numa amostra.
- **Negativo:** rodar a mesma pergunta ignorando documentos sem o campo-chave → a contagem diverge da amostragem e o teste deve apontar a divergência como falha do procedimento, não do banco.

## Limites e riscos
- NoSQL sem esquema declarado: dois documentos da mesma coleção podem ter formas diferentes — toda conclusão carrega a taxa de variação encontrada na amostragem.
- Grafos densos: caminhos curtos entre quase tudo são comuns; "existe caminho" pode não significar relação relevante — interpretar com o tipo e a força das relações, não só com a existência.
- Índices e performance são específicos de cada banco; esta skill é de consulta correta, não de tuning.

## Tratamento de erros
- Timeout/explosão de resultados → reduzir profundidade/limite e tipar a travessia antes de culpar o banco.
- Divergência entre amostragem e agregação → suspeitar de campo ausente/tipo misto; voltar ao passo 1.
- Acesso negado → parar e reportar; nunca tentar credencial alternativa por conta própria.

## Evidências de execução
Nenhuma ainda — item DOCUMENTED. A primeira execução real (com saída conferida) é o teste de homologação.
