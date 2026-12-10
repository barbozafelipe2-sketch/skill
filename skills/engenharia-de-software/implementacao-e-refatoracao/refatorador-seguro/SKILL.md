# SKILL-HERMES-DEV-004 — Refatorador Seguro

- **ID:** SKILL-HERMES-DEV-004
- **Fonte:** Proposta do Hades (2026-12-09), construída por Hermes no pipeline "Mesmo pipeline" do Felipe
- **Versão:** 1.2
- **Status:** TESTED (homologada em 2026-12-09 — teste real com entregável; ver Evidências)

## Propósito
Refatorar sem mudar comportamento: melhorar a estrutura interna de um código provando, com teste executado antes e depois, que todas as saídas observáveis são idênticas. Se qualquer saída mudar, a refatoração TRAVA — ou a mudança de comportamento é separada, declarada e aprovada como feature/correção própria.

## Quando usar
- Limpeza de função/módulo que funciona mas está ilegível, duplicado ou acoplado.
- Preparar terreno para uma mudança futura (refatorar ANTES, em commit próprio).
- Extrair, renomear, decompor — sem tocar em regra de negócio.

## Quando NÃO usar
- Quando a intenção real é mudar comportamento: isso é feature/correção, com seu próprio processo (`diagnosing-bugs`, `spec-driven-development`).
- Código sem nenhuma forma de observar comportamento (sem teste, sem CLI, sem saída comparável): primeiro criar a rede de segurança (testes de caracterização), depois refatorar.

## Fronteira com as primas
- `untangle-codebase` desembaraça a ARQUITETURA (módulos, dependências, fronteiras); o Refatorador Seguro opera no nível da função/módulo com prova comportamental antes/depois. Desembaraço grande se decompõe em refatorações seguras encadeadas.
- `guardiao-de-regressao` avalia o impacto de uma mudança sobre o sistema; aqui ele pode ser chamado depois, sobre o diff da refatoração.

## Entradas
- O código-alvo e seu escopo exato (função/módulo/arquivo).
- Como o comportamento é observável: suíte existente, entradas/saídas da CLI, fixtures, golden files.

## Procedimento
1. **Rede de segurança primeiro**: rodar a suíte existente e registrar a saída. Sem suíte, escrever testes de caracterização que fotografam o comportamento ATUAL (inclusive o feio) antes de tocar no código.
2. **Fotografia do antes**: saídas dos testes + saídas de comandos representativos salvas como referência (golden).
3. **Passos pequenos**: uma transformação por vez (renomear, extrair, inline, decompor condicional), rodando a rede após cada passo.
4. **Comparar o depois**: mesma suíte, mesmos comandos, diff das saídas contra o golden. Diferença = TRAVA: investigar se é regressão (desfazer o passo) ou comportamento que se quer mudar (separar em mudança própria, fora desta refatoração).
5. **Entregar o par**: diff da refatoração + evidência antes/depois (saídas reais dos dois momentos).

## Saídas
- Código refatorado.
- Registro antes/depois: comandos executados, saídas comparadas, veredito IDÊNTICO ou TRAVADO com o motivo.
- Lista de comportamentos "feios" fotografados que NÃO foram corrigidos de propósito (candidatos a correção separada).

## Ferramentas/permissões
Ferramentas de teste do projeto; edição restrita ao escopo declarado. Nada de "aproveitar e corrigir" comportamento no mesmo passo.

## Limites e riscos
- Comportamento não determinístico (tempo, rede, aleatório) exige determinizar a observação (seed, relógio falso) ou declarar a dimensão não fotografável.
- Teste de caracterização fotografa o bug junto: se o comportamento atual está errado, a refatoração o preserva — e registra o fato. Corrigir é outra mudança.
- Refatoração em código sem dono/teste em produção exige autorização do responsável pelo projeto.

## Critérios de aceite
- Positivo: suíte e golden idênticos antes/depois, com saídas reais arquivadas.
- Negativo: qualquer saída diferente sem separação declarada = refatoração reprovada, mesmo que "a mudança seja uma melhoria".

## Critérios de homologação (→ TESTED)
- Refatorar código real com teste de caracterização/golden executado nos dois momentos e diff de saídas vazio.
- O relatório arquiva os comandos e as saídas reais, não um resumo.

## Evidências
- **2026-12-09 — Teste de homologação (pipeline Hades coder, Fase 4):** redact-pass.py refatorado (extração de group_by_file/process_file) SOMENTE na pasta do teste, com caracterização executada antes/depois: stdout, arquivos resultantes e exit codes IDÊNTICOS byte a byte no caso positivo (9 arquivos, 0 misses) e no negativo (MISS/SKIPPED, exit 1). Script original intocado. Relatório: `~/workspace/hades-10-skills-coder/testes/refatorador-seguro/REPORT.md`.

### Lições do teste real (v1.2, 2026-12-10)

- A prova funcionou nos dois sentidos sobre o `redact-pass.py` real: caso positivo e caso negativo (trecho duplicado → `MISS (2)`, arquivo pulado, exit 1) com stdout, arquivos e exit code IDÊNTICOS byte a byte antes × depois da extração para `group_by_file()` + `process_file()`.
- Contenção que funcionou: o script original NÃO foi tocado — a refatoração viveu só na pasta do teste, com a constante `EX` apontada para fixtures locais, para não reescrever manuais reais.
- Comportamento fotografado e preservado de propósito, não "corrigido": a atomicidade é por arquivo, não global, e a conferência pós-substituição pode pular arquivo em silêncio se um texto novo contiver um trecho antigo.

## Auditoria e melhoria — v1.1 (2026-12-09)

- **Scan (Skill Factory Etapa 7):** SkillSpector = SAFE, score 0 (relatório: `tools/skillspector-reports/hades-coder/refatorador-seguro.json`).
- **Auditoria de conteúdo (Protocolo Universal):** estrutura de skill mode conferida completa — ID/versão, propósito, quando usar / quando NÃO usar, fronteira com as primas, entradas, procedimento, saídas, ferramentas/permissões, limites, critérios de aceite e de homologação, evidências.
- **Refinamento aplicado nesta versão:** Acrescentado o passo 0: confirmar que o working tree está limpo ou registrar o estado sujo — refatoração sobre árvore suja contamina o par antes/depois.

## Auditoria e melhoria — v1.2 (2026-12-10)

- **Changelog:** v1.2 — skill.yaml instalado criado, lições do teste real incorporadas, fronteiras delimitadas.
