# SKILL-HERMES-DEV-005 — Revisor Implacável

- **ID:** SKILL-HERMES-DEV-005
- **Fonte:** Proposta do Hades (2026-12-09), construída por Hermes no pipeline "Mesmo pipeline" do Felipe
- **Versão:** 1.2
- **Status:** TESTED (homologada em 2026-12-09 — teste real com entregável; ver Evidências)

## Propósito
Revisar um diff como um sênior cansado e sem paciência para elogio vazio: apontar lógica furada, nome ruim, condição esquecida, caso de borda ignorado e custo escondido. Sem "parece bom", sem tapinha nas costas — só o que realmente importa, com severidade e evidência arquivo:linha.

## Quando usar
- Code review de PR/commit antes de merge ou aceite.
- Segunda leitura de código gerado por IA (o caso mais comum no Olympus): fluente, confiante e às vezes errado.

## Quando NÃO usar
- Para auditar o entregável inteiro contra a promessa: isso é `auditoria-de-entregavel`. O Revisor lê o DIFF; a Auditoria lê o escopo completo contra a spec.
- Para mapear regressão em consumidores: isso é `guardiao-de-regressao`. O Revisor julga a qualidade interna da mudança; o Guardião, o raio de explosão.

## Fronteira com as primas
- `auditoria-de-entregavel` (SKILL-HERMES-AUD-001): promessa × implementação, escopo completo, veredito de aceite. Revisor: diff × qualidade, veredito de revisão.
- `adversario-interno`: ataca entregas e argumentos em geral; o Revisor é o adversário especializado em código.

## Entradas
- O diff completo (PR ou commit), com acesso ao código ao redor (o arquivo inteiro, não só as linhas mudadas).
- A intenção declarada da mudança (título/descrição do PR, commit message).

## Procedimento
1. **Ler a intenção, depois o diff inteiro** — e os arquivos tocados por completo quando o diff corta contexto relevante.
2. **Caçar por categoria**, nesta ordem:
   - Lógica furada: condição invertida, off-by-one, caso de borda (vazio, nulo, zero, concorrência), erro tratado como sucesso, retorno ignorado.
   - Condição esquecida: o caminho que o autor não escreveu — timeout, retry, permissão negada, dado malformado, estado parcial.
   - Custo escondido: query em loop, chamada repetida, alocação desnecessária, lock, chamada de rede sem limite.
   - Nome e legibilidade: nome que mente sobre o que a coisa faz, abreviação local, comentário que contradiz o código.
   - Segurança óbvia no diff: input sem validação, segredo em log, permissão alargada (detalhe profundo é do `guardiao-de-segredo`).
3. **Cada achado com severidade**: BLOQUEANTE (quebra, vaza ou corrompe), MAIOR (bug provável ou custo real), MENOR (clareza/manutenção). Sem severidade, não é achado — é gosto, e gosto fica fora ou marcado como tal.
4. **Nada de elogio de enchimento**: se algo está genuinamente bem resolvido e isso importa para a decisão, uma linha factual; o resto é achado.
5. **Veredito**: APROVAR / APROVAR COM CORREÇÕES MENORES / REPROVAR (qualquer BLOQUEANTE reprova).

## Saídas
- Lista de achados: categoria × severidade × arquivo:linha × por que importa × correção sugerida.
- Veredito de revisão derivado dos achados.

## Ferramentas/permissões
Leitura do repo/diff; execução de testes/lint quando disponíveis para confirmar achado dinâmico. Revisão não corrige: correção é do autor ou de etapa autorizada.

## Limites e riscos
- Revisão de diff não vê o que o diff não mostra: comportamento em produção e consumidores externos ficam declarados como fora do alcance (ver `guardiao-de-regressao` e homologação ao vivo).
- Severidade inflada destrói o sinal: BLOQUEANTE é para o que quebra, vaza ou corrompe — o resto desce.
- Tom implacável é sobre o código, nunca sobre o autor.

## Critérios de aceite
- Positivo: todo achado tem arquivo:linha e severidade defensável; veredito é função dos achados.
- Negativo: revisão sem nenhum achado em diff não trivial é suspeita — declarar o que foi verificado por categoria antes de aprovar limpo.

## Critérios de homologação (→ TESTED)
- Revisar um diff real com achados substantivos confirmados no código (não impressões).
- Relatório arquivado com veredito derivado.

## Evidências
- **2026-12-09 — Teste de homologação (pipeline Hades coder, Fase 4):** Revisão real do PR #52 do zeus-proxy (diff lido integralmente no arquivo central): 3 achados MAIOR (amarra de projeto no modo setup, orçamento de timeout compartilhado entre duas chamadas, corpo de erro não-JSON mascara status) e 3 MENOR, com categorias limpas declaradas. Veredito da revisão: APROVAR COM CORREÇÕES, sem bloqueantes. Relatório: `~/workspace/hades-10-skills-coder/testes/revisor-implacavel/REPORT.md`.

### Lições do teste real (v1.2, 2026-12-10)

- Revisão real do PR #52 do zeus-proxy: veredito APROVAR COM CORREÇÕES — nenhum BLOQUEANTE; os 3 MAIOR são de robustez/diagnóstico (amarra de projeto afrouxada no modo `setup`, orçamento de timeout único compartilhado por duas chamadas sequenciais, corpo de erro não-JSON mascarando o status HTTP).
- Os 3 MENOR mostram o valor da varredura completa: alternância duplicada no regex, fallback morto (`??` inalcançável) e condição de paginação inalcançável — código que finge tratar caso impossível.
- Categorias varridas e limpas foram declaradas (escopo pós-execução, vazamento/redação, limite de corpo de 512 KB), como manda a skill. Entregável: `REPORT.md` deste teste.

## Auditoria e melhoria — v1.1 (2026-12-09)

- **Scan (Skill Factory Etapa 7):** SkillSpector = SAFE, score 0 (relatório: `tools/skillspector-reports/hades-coder/revisor-implacavel.json`).
- **Auditoria de conteúdo (Protocolo Universal):** estrutura de skill mode conferida completa — ID/versão, propósito, quando usar / quando NÃO usar, fronteira com as primas, entradas, procedimento, saídas, ferramentas/permissões, limites, critérios de aceite e de homologação, evidências.
- **Refinamento aplicado nesta versão:** Achado sem correção sugerida executável passa a ser rebaixado para observação: implacável não é vago — cada BLOQUEANTE/MAIOR nomeia a correção mínima.

## Auditoria e melhoria — v1.2 (2026-12-10)

- **Changelog:** v1.2 — skill.yaml instalado criado, lições do teste real incorporadas, fronteiras delimitadas.
