# SKILL-HERMES-DEV-002 — Caçador de Bug Fantasma

- **ID:** SKILL-HERMES-DEV-002
- **Fonte:** Proposta do Hades (2026-12-09), construída por Hermes no pipeline "Mesmo pipeline" do Felipe
- **Versão:** 1.2
- **Status:** TESTED (homologada em 2026-12-09 — teste real com entregável; ver Evidências)

## Propósito
Caçar o bug que NÃO aparece no ambiente do desenvolvedor: o que só surge em produção, com outro usuário, outro fuso horário, outro locale, outro volume ou outra forma de dado. A skill proíbe declarar "não consegui reproduzir" antes de reproduzir (ou tentar reproduzir com evidência) o cenário raro — e proíbe declarar causa sem prova.

## Quando usar
- Bug relatado em produção que "não acontece aqui".
- Falha intermitente: CI que falha às vezes, erro que some e volta, comportamento que depende de horário, fuso, ordem de execução ou estado acumulado.
- Diferença entre ambientes (dev × staging × produção) sem explicação.

## Quando NÃO usar
- Bug comum e reproduzível no ambiente local: use `diagnosing-bugs` (SKILL-CC-006), o método geral.
- Para corrigir sem reproduzir: sem reprodução ou sem matriz de cenários esgotada, o diagnóstico é HYPOTHESIS e se declara como tal.

## Fronteira com as primas
- `diagnosing-bugs` = método geral de diagnóstico (reproduzir → isolar → corrigir → travar com teste). Esta skill é a especialização para o caso em que a reprodução local FALHA: ela constrói a matriz de dimensões de ambiente e caça a dimensão divergente. Quando o fantasma é reproduzido, o fluxo volta para `diagnosing-bugs`.
- `adversario-interno` ataca entregas; esta skill caça defeitos de comportamento, não de argumentação.
- Use `cacador-de-bug-fantasma` quando o bug é intermitente/dependente de ambiente e NÃO reproduz localmente; use `diagnosing-bugs` quando o defeito é reproduzível e pede causa raiz + correção + teste de regressão.

## Entradas
- Relato do sintoma com evidência bruta (print, log, horário, usuário afetado).
- Ambientes envolvidos (versões, fuso, locale, plano/ Papel do usuário, volume de dados).
- Histórico: quando começou, frequência, correlação com deploys/eventos.

## Procedimento
1. **Congelar o relato**: registrar sintoma, horário (com fuso), usuário/papel, dado envolvido e ambiente — antes de qualquer teoria.
2. **Matriz de dimensões**: listar as dimensões em que produção difere do ambiente local: fuso/locale, papel/permissão, volume e forma do dado, estado acumulado (cache, sessão, fila), ordem/concorrência, versão de dependências, rede/latência, relógio do sistema.
3. **Ordenar por probabilidade × custo**: testar primeiro a dimensão mais provável e mais barata de simular.
4. **Reproduzir o cenário raro**: simular a dimensão (relógio virtual, seed de dados de produção sanitizada, usuário com o mesmo papel, TZ forçado) até a falha aparecer — ou até esgotar a matriz com registro de cada tentativa.
5. **Só então diagnosticar**: com a reprodução na mão, passar para `diagnosing-bugs` (isolar, causa raiz, correção, teste de regressão que reproduz a dimensão culpada).
6. **Travar a dimensão**: o teste de regressão precisa rodar NA dimensão que escondia o bug (ex.: suíte com TZ=UTC e TZ=America/Sao_Paulo), não só no ambiente confortável.

## Saídas
- Matriz de dimensões com status por dimensão (reproduz / não reproduz / não testável + motivo).
- Cenário de reprodução mínimo, quando encontrado.
- Causa raiz com evidência, ou declaração explícita de HYPOTHESIS com o que falta para provar (acesso, log, anotação de CI etc.).

## Ferramentas/permissões
Ferramentas de dev/teste do projeto; acesso de leitura a logs e CI. Nunca alterar produção para "testar a hipótese". Dados de produção só sanitizados.

## Limites e riscos
- Sem acesso ao ambiente/logs onde a falha ocorre, o teto é HYPOTHESIS — declarar, não chutar.
- Intermitência real (corrida, rede) pode exigir instrumentação e espera; a skill registra a instrumentação proposta em vez de fingir conclusão.
- Não confundir "não reproduzi" com "não existe": ausência de reprodução após matriz parcial NÃO é veredito.

## Critérios de aceite
- Positivo: cenário raro reproduzido e dimensão culpada identificada com evidência; teste de regressão roda na dimensão culpada.
- Negativo: matriz esgotada sem reprodução → entrega é a matriz + HYPOTHESIS declarada + instrumentação proposta. Nunca "não consegui reproduzir" seco.

## Critérios de homologação (→ TESTED)
- Aplicar a um caso real de falha intermitente/ambiente com matriz preenchida e relatório arquivado.
- O relatório separa VERIFIED / HYPOTHESIS / BLOCKED por dimensão.

## Evidências
- **2026-12-09 — Teste de homologação (pipeline Hades coder, Fase 4):** Matriz de dimensões aplicada às 3 falhas reais de ~11s do job verify do repo skill (29/11, 04/12, 08/12): dimensões classificadas VERIFIED/HYPOTHESIS/BLOCKED, hipótese testável ordenada (conteúdo do lote de sync quebra passo inicial) e limite declarado — a causa exata mora nas anotações do run, que só abrem logadas como Felipe. Nenhuma causa afirmada sem prova. Relatório: `~/workspace/hades-10-skills-coder/testes/cacador-de-bug-fantasma/REPORT.md`.

### Lições do teste real (v1.2, 2026-12-10)

- A matriz de hipóteses das 3 falhas de CI de ~11s (29/11, 04/12, 08/12) separou VERIFIED/HYPOTHESIS/BLOCKED por dimensão: tempo de falha, tipo de push e ausência de segredo customizado foram VERIFIED a partir do `ci.yml` real; conteúdo do lote como causa ficou HYPOTHESIS ordenada e testável.
- Limite descoberto: a causa exata ficou BLOCKED — está nas 2 annotations do run, que só abrem logadas como Felipe; a skill declarou o bloqueio em vez de chutar a causa.
- Cuidado registrado no entregável (`REPORT.md` deste teste): o job irmão sync downstream, que falhou em ~8s em 09/12, é job DIFERENTE e não pode ser confundido com o `verify`.

## Auditoria e melhoria — v1.1 (2026-12-09)

- **Scan (Skill Factory Etapa 7):** SkillSpector = SAFE, score 0 (relatório: `tools/skillspector-reports/hades-coder/cacador-de-bug-fantasma.json`).
- **Auditoria de conteúdo (Protocolo Universal):** estrutura de skill mode conferida completa — ID/versão, propósito, quando usar / quando NÃO usar, fronteira com as primas, entradas, procedimento, saídas, ferramentas/permissões, limites, critérios de aceite e de homologação, evidências.
- **Refinamento aplicado nesta versão:** Toda afirmação do relatório (relato, tentativa, veredito por dimensão) passa a exigir carimbo de data/hora COM fuso — bug fantasma mora no relógio; registro sem fuso é evidência mutilada.

## Auditoria e melhoria — v1.2 (2026-12-10)

- **Changelog:** v1.2 — skill.yaml instalado criado, lições do teste real incorporadas, fronteiras delimitadas.
