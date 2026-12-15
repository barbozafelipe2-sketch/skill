# SKILL-HERMES-DEV-008 — Otimizador de Query

- **ID:** SKILL-HERMES-DEV-008
- **Fonte:** Proposta do Hades (2026-12-09), construída por Hermes no pipeline "Mesmo pipeline" do Felipe
- **Versão:** 1.3
- **Status:** TESTED (homologada em 2026-12-09 — teste real com entregável; ver Evidências)

## Propósito
Apontar a query que vai ficar lenta com 10× mais dados — antes de a tabela travar. Para cada query relevante: como ela escala, onde quebra (full scan, N+1, ordenação sem índice, junção sem filtro) e qual índice/limite/paginação resolve, fundamentado no plano de execução quando houver banco disponível.

## Quando usar
- Revisão de queries novas ou de trechos com acesso a banco em crescimento (listagens, buscas, relatórios, feeds).
- Sintoma de lentidão crescente proporcional ao volume.
- Antes de lançar feature sobre tabela que vai crescer (usuários, mensagens, pedidos, eventos).

## Quando NÃO usar
- Para escolher tecnologia ou modelar o sistema do zero: isso é decisão de arquitetura (`source-driven-development` para fundamentar em fontes primárias). O Otimizador trabalha sobre queries que já existem ou estão sendo escritas.
- Otimização prematura de query em tabela comprovadamente pequena e estável: registrar "sem risco em 10×" com a premissa, e sair.

## Fronteira com as primas
- `source-driven-development` fundamenta decisões em documentação primária da tecnologia; o Otimizador pode consultá-la para a sintaxe/recomendação oficial do banco em questão, mas o objeto aqui é a query concreta e sua projeção.
- `arquiteto-de-divida`: query que escala mal e fica, vira item de dívida com juro — o Otimizador entrega a análise que precifica esse item.

## Entradas
- As queries (SQL ou ORM) e o schema das tabelas envolvidas (colunas, índices atuais, volume atual e taxa de crescimento, quando conhecidos).
- Banco disponível para EXPLAIN/EXPLAIN ANALYZE, quando houver; quando não houver, a análise é estrutural e declarada como tal.

## Procedimento
1. **Inventariar as queries** do escopo com a tabela e o volume atual de cada uma.
2. **Projetar 10×**: para cada query, estimar linhas examinadas × linhas retornadas no volume projetado; marcar onde a razão explode (scan completo em tabela crescente, sort sem índice, offset profundo, N+1 por item de lista).
3. **Fundamentar**: com banco local, rodar EXPLAIN (ANALYZE só em ambiente seguro/de teste) e registrar o plano real. Sem banco, fundamentar na estrutura (índices existentes × colunas de filtro/ordenação) e declarar o limite.
4. **Prescrever por query**: índice (colunas e ordem), limite/paginação por cursor, reescrita (evitar N+1 com join/eager), ou "sem ação" com premissa. Cada prescrição com o efeito esperado no plano.
5. **Ordenar por risco de escala**: primeiro o que trava em 10×, depois o que só degrada.

## Saídas
- Tabela: query × volume atual/projetado × diagnóstico de escala × evidência (plano ou estrutura) × prescrição × efeito esperado.
- Lista de índices sugeridos consolidada (sem duplicar índice existente).

## Ferramentas/permissões
Leitura de código e schema; EXPLAIN em banco de leitura/teste quando disponível. Nunca rodar EXPLAIN ANALYZE nem criar índice em produção sem autorização explícita.

## Limites e riscos
- Sem banco, a projeção é estrutural: honesta, mas não é medição — declarar em cada linha.
- Volume/taxa de crescimento desconhecidos viram premissas declaradas, não números inventados.
- Índice não é gratuito: cada sugestão deve notar o custo (escrita/espaço) quando relevante.

## Critérios de aceite
- Positivo: toda query do escopo tem diagnóstico de escala com evidência ou limite declarado; prescrições são executáveis (DDL ou reescrita concreta).
- Negativo: conselho genérico ("adicione índices") sem query, plano ou estrutura = análise reprovada.

## Critérios de homologação (→ TESTED)
- Analisar queries reais de um projeto com projeção 10× e prescrições fundamentadas.
- Pelo menos uma prescrição validada por EXPLAIN antes/depois, ou limite de ambiente declarado e análise estrutural completa.

## Evidências
- **2026-12-09 — Teste de homologação (pipeline Hades coder, Fase 4):** 3 queries reais do Zeus Proxy analisadas contra os índices reais das migrations: Q3 tasks sem LIMIT (maior risco), Q2 dedupe por expressão sem índice possível (prescrito índice de expressão), Q1 memories com sort sem índice composto (prescrito). Limite declarado: sem Postgres local, projeção estrutural, não EXPLAIN. Relatório: `~/workspace/hades-10-skills-coder/testes/otimizador-de-query/REPORT.md`.

### Lições do teste real (v1.2, 2026-12-10)

- Limite de ambiente declarado, não escondido: banco Postgres remoto (Neon) sem instância local — `psql` ausente na VM e `sqlite3` não fala o dialeto; todas as fundamentações foram ESTRUTURAIS (query × índices das migrations), marcadas como projeção, não medida.
- Ordenação por risco de escala das 3 queries do Zeus Proxy: Q3 primeiro (lista de tarefas por projeto SEM LIMIT e ordenação em 3 chaves sem índice — índice sozinho não resolve sem paginação), Q2 (dedupe sobre expressão de `content`, degrada por escrita em silêncio), Q1 por último (degrada, mas o LIMIT 200 limita o dano).
- Prescrições executáveis com DDL concreto e custo do índice notado, incluindo a ressalva de que `project_id IS NULL` não casa com índice comum de igualdade. Entregável: análise Q1–Q3 em `REPORT.md` deste teste.

## Auditoria e melhoria — v1.1 (2026-12-09)

- **Scan (Skill Factory Etapa 7):** SkillSpector = SAFE, score 0 (relatório: `tools/skillspector-reports/hades-coder/otimizador-de-query.json`).
- **Auditoria de conteúdo (Protocolo Universal):** estrutura de skill mode conferida completa — ID/versão, propósito, quando usar / quando NÃO usar, fronteira com as primas, entradas, procedimento, saídas, ferramentas/permissões, limites, critérios de aceite e de homologação, evidências.
- **Refinamento aplicado nesta versão:** Toda prescrição de índice passa a exigir a verificação de índice existente equivalente (mesmo prefixo de colunas) — índice duplicado é custo sem benefício.

## Auditoria e melhoria — v1.2 (2026-12-10)

- **Changelog:** v1.2 — skill.yaml instalado criado, lições do teste real incorporadas, fronteiras delimitadas.

## Consulta SQL exploratória (da pergunta ao dado, com segurança)

Usar quando a pergunta é "quanto/como/quem/o quê" sobre dados estruturados e o banco é a fonte da verdade. Otimizar query é o passo 4 — os passos 1–3 vêm antes.

**Procedimento:**
1. **Descobrir o esquema antes de escrever qualquer SELECT:** listar tabelas e colunas (information_schema, `\d`, PRAGMA conforme o banco), identificar chaves e as 2–3 tabelas que provavelmente respondem à pergunta. Query escrita sem ler o esquema é chute com sintaxe.
2. **Amostra antes da agregação:** `SELECT * ... LIMIT 10` nas tabelas candidatas pra ver formato real (datas como texto? valores nulos? status com códigos?). Agregar sobre formato presumido produz número errado com cara de certo.
3. **Escrever a query em camadas:** filtro → junção → agregação, testando cada camada com LIMIT e conferindo a contagem de linhas a cada passo (junção que multiplica linhas sem querer é o erro clássico — conferir COUNT antes e depois do JOIN).
4. **Somente leitura por padrão:** SELECT e nada mais. Qualquer escrita (UPDATE/DELETE/DDL) sai desta skill e entra no fluxo de aprovação com backup e contagem prévia de afetados.
5. **Interpretar com o esquema na mão:** declarar na entrega quais tabelas/campos sustentam o número, o período e os filtros aplicados — e o que a query NÃO cobre (ex.: registros arquivados fora da tabela principal).

**Guardas:**
- Banco de produção: rodar primeiro com LIMIT e, se houver, em réplica/ambiente de leitura.
- Dado pessoal no resultado: mostrar o mínimo necessário pra responder; exportar base inteira "pra analisar" é proibido sem a palavra do dono.
- Resultado vazio é resultado: reportar "0 linhas com estes filtros" e os filtros — nunca afrouxar o filtro em silêncio até aparecer número.

**Critério de aceitação:** toda entrega de consulta declara esquema consultado, query final, contagem de linhas e limites de cobertura; nenhuma escrita executada por este fluxo.

> **Emenda aplicada em 2026-12-14 — Programa 100 Capacidades, capacidade 17:** seção incorporada de `capacidades-100/melhorias/EMENDA-otimizador-de-query--cap17-consulta-sql.md`, mescla aprovada pelo Felipe.
