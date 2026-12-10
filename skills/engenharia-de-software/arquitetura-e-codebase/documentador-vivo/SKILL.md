# SKILL-HERMES-DEV-009 — Documentador Vivo

- **ID:** SKILL-HERMES-DEV-009
- **Fonte:** Proposta do Hades (2026-12-09), construída por Hermes no pipeline "Mesmo pipeline" do Felipe
- **Versão:** 1.2
- **Status:** TESTED (homologada em 2026-12-09 — teste real com entregável; ver Evidências)

## Propósito
Manter a documentação dizendo o que o código faz HOJE: detectar drift entre doc e realidade (contagens, rotas, comandos, comportamentos), corrigir a doc contra a evidência do código e APAGAR o que ficou mentiroso — porque doc errada é pior que doc ausente: ela é consultada com confiança.

## Quando usar
- README, guias e referências de um projeto que mudou desde a última escrita.
- Antes de entregar um projeto a outro agente/pessoa (a doc é a interface da herança).
- Rotina de reconciliação periódica de um repo (contagens, listas, status).

## Quando NÃO usar
- Para organizar a BASE de conhecimento do usuário (apps de notas, Drive): isso é `knowledge-organization`. O Documentador Vivo cuida da documentação QUE VIVE COM O CÓDIGO (README, docs do repo, catálogos gerados do próprio sistema).
- Para escrever a primeira doc de um artefato legado: isso é `tradutor-de-legado` (a carta). O Documentador mantém docs existentes honestas; quando não há doc nenhuma, ele aponta para o Tradutor.

## Fronteira com as primas
- `knowledge-organization`: estrutura e encontra documentos do usuário. Documentador: veracidade doc × código dentro de um projeto.
- `tradutor-de-legado`: produz a explicação inicial do artefato. Documentador: detecta quando qualquer doc (inclusive a carta) deixou de ser verdade.
- Use `documentador-vivo` quando a documentação precisa acompanhar o código vivo (drift contínuo doc × realidade); use `tradutor-de-legado` quando é traduzir/explicar código legado para quem está herdando o artefato.
- Use `documentador-vivo` para documento vivo contínuo; use `documentation-and-adrs` para ADRs e decisões de arquitetura pontuais, registradas uma vez.

## Entradas
- A documentação do projeto (README, docs/, catálogos, comentários-cabeçalho) e o código/estado real correspondente.
- A fonte de verdade de cada afirmação (o código, o catálogo, o banco, a API) — afirmação sem fonte de verdade verificável é candidata a remoção, não a "correção criativa".

## Procedimento
1. **Extrair as afirmações verificáveis da doc**: números, listas, nomes, comandos, rotas, status, comportamentos — uma por linha.
2. **Verificar cada uma contra a fonte de verdade** (código, filesystem, catálogo, comando executado) e classificar: VERDADEIRA / DRIFT (era verdade, mudou) / MENTIRA (não se sustenta) / NÃO VERIFICÁVEL (sem fonte acessível — declarar).
3. **Corrigir o drift** com o valor evidenciado; **apagar ou reescrever a mentira**; marcar o não verificável com a data e o motivo, em vez de deixá-lo com cara de fato.
4. **Datar a reconciliação**: registrar na doc ou no relatório a data e o commit/estado contra o qual ela foi verificada — doc viva declara sua própria validade.
5. **Apontar o mecanismo de recorrência**: onde o drift nasceu (número manual que deveria ser gerado, lista duplicada) e a correção estrutural sugerida, quando houver.

## Saídas
- Relatório de drift: afirmação × classificação × evidência × ação tomada.
- A doc corrigida (diff ou seção reescrita) com a data da reconciliação.

## Ferramentas/permissões
Leitura de código/docs e execução de comandos de verificação. Editar a doc do projeto faz parte da skill; commitar/push segue a autorização do projeto (por padrão, não commita sem ordem).

## Limites e riscos
- Doc sobre sistema externo (painel de provedor, estado de conta) pode não ter fonte acessível: entra como NÃO VERIFICÁVEL datado, nunca como confirmado.
- Apagar é irreversível em espírito: trecho removido por mentira é registrado no relatório com o texto original, para auditoria.
- Não "melhorar o estilo" no mesmo passo: esta skill corrige veracidade; reescrita estética é outra tarefa.

## Critérios de aceite
- Positivo: toda afirmação verificável do escopo tem classificação com evidência; correções usam valores evidenciados.
- Negativo: "atualizar" a doc trocando um número não verificado por outro = reconciliação reprovada.

## Critérios de homologação (→ TESTED)
- Detectar um drift real e documentado (doc × fonte) e entregar a correção com evidência.
- Relatório arquivado com pelo menos um DRIFT ou MENTIRA confirmado por fonte executável.

## Evidências
- **2026-12-09 — Teste de homologação (pipeline Hades coder, Fase 4):** Drift real detectado e corrigido em seção entregável: README afirmava 517 skills × 567 no catalogo.json local e 537 no GitHub (HEAD 735e1c35); tabela de categorias recalculada (6 categorias em drift). Causa estrutural apontada: números manuais sobre artefato gerado. Relatório: `~/workspace/hades-10-skills-coder/testes/documentador-vivo/REPORT.md`.

### Lições do teste real (v1.2, 2026-12-10)

- Drift real e rápido: o README afirmava 517 skills enquanto o `catalogo.json` local marcava 567 e o GitHub 537 (HEAD `735e1c35`) — o número manual apodreceu NO MESMO DIA, com 6 categorias da tabela também em drift.
- Causa estrutural descoberta: números manuais sobre artefato gerado — quatro pipelines escrevem no catálogo e nenhum regenera o README; a correção estrutural sugerida é gerar total e tabela a partir do `catalogo.json` no script de sync.
- Contenção respeitada: o README (arquivo compartilhado) NÃO foi editado no teste; o entregável é a seção corrigida e datada, pronta para o próximo sync aplicar. Afirmação não verificável ("130 backups") ficou marcada e datada, não "confirmada". Entregável: `REPORT.md` deste teste.

## Auditoria e melhoria — v1.1 (2026-12-09)

- **Scan (Skill Factory Etapa 7):** SkillSpector = SAFE, score 0 (relatório: `tools/skillspector-reports/hades-coder/documentador-vivo.json`).
- **Auditoria de conteúdo (Protocolo Universal):** estrutura de skill mode conferida completa — ID/versão, propósito, quando usar / quando NÃO usar, fronteira com as primas, entradas, procedimento, saídas, ferramentas/permissões, limites, critérios de aceite e de homologação, evidências.
- **Refinamento aplicado nesta versão:** A reconciliação passa a priorizar afirmações NUMÉRICAS e de STATUS (contagens, versões, "completo/pendente") — são as que apodrecem primeiro e as mais consultadas com confiança.

## Auditoria e melhoria — v1.2 (2026-12-10)

- **Changelog:** v1.2 — skill.yaml instalado criado, lições do teste real incorporadas, fronteiras delimitadas.
