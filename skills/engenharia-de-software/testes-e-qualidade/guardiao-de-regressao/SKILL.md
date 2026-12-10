# SKILL-HERMES-DEV-003 — Guardião de Regressão

- **ID:** SKILL-HERMES-DEV-003
- **Fonte:** Proposta do Hades (2026-12-09), construída por Hermes no pipeline "Mesmo pipeline" do Felipe
- **Versão:** 1.2
- **Status:** TESTED (homologada em 2026-12-09 — teste real com entregável; ver Evidências)

## Propósito
Antes de aprovar qualquer mudança, mostrar o que ela pode quebrar EM OUTRO LUGAR: mapa de impacto da mudança sobre o resto do sistema e a lista de testes que precisam EXISTIR (não só os que já existem) para a mudança ser segura. É o portão que impede o PR que "funciona" e volta 3 vezes quebrando outra coisa.

## Quando usar
- Revisão/aprovação de PR, commit ou patch — principalmente em código compartilhado (funções utilitárias, schema, config, autenticação, filas).
- Antes de merge em branch protegida ou deploy.
- Mudança "pequena" em arquivo central: é onde a regressão mora.

## Quando NÃO usar
- Para julgar se o PR entrega o que prometeu: isso é `auditoria-de-entregavel` (promessa × código) e `revisor-implacavel` (qualidade do diff). O Guardião responde outra pergunta: "o que mais pode quebrar?".
- Mudança puramente documental/visual sem consumidores de código: registrar impacto nulo com a justificativa, sem cerimônia.

## Fronteira com as primas
- `test-value` julga se um teste VALE ser escrito/mantido; o Guardião lista QUAIS testes precisam existir para esta mudança — os julgamentos se compõem, não se substituem.
- `setup-pre-commit` instala a infraestrutura de hooks; o Guardião define o conteúdo da verificação de impacto que pode rodar nela.
- `diagnosing-bugs` age depois que quebrou; o Guardião age antes.
- Use `guardiao-de-regressao` quando a pergunta é o que uma mudança NOVA pode quebrar (regressão); use `revisor-implacavel` quando é revisão de qualidade do código/PR em si.

## Entradas
- O diff completo da mudança (PR, commit ou patch).
- O grafo de dependências disponível: imports, chamadores, consumidores de API/schema/fila, testes existentes que cobrem a área.

## Procedimento
1. **Inventariar a superfície tocada**: símbolos, rotas, tabelas, eventos, configs alterados — com arquivo:linha.
2. **Mapear consumidores**: quem chama, importa, lê ou depende de cada item tocado (grep de referências em todo o repo; consumidores externos declarados quando não são visíveis no repo).
3. **Classificar o impacto por consumidor**: QUEBRA (assinatura/contrato mudou), RISCO (comportamento pode mudar), INTOCADO (prova: sem caminho de dependência).
4. **Listar testes existentes que cobrem o impacto** — e rodá-los quando o ambiente permite, registrando a saída real.
5. **Listar testes que precisam existir**: para cada RISCO sem cobertura, o teste mínimo que o cobriria (entrada, dimensão, asserção) — como especificação, mesmo que escrevê-los seja etapa separada.
6. **Veredito de regressão**: SEGURO (impacto mapeado e coberto) / SEGURO COM TESTES NOVOS (lista obrigatória antes do merge) / BLOQUEADO (impacto não mapeável neste ambiente — declarar o que falta).

## Saídas
- Mapa de impacto (item tocado × consumidor × classificação × evidência).
- Lista de testes existentes executados + resultado real.
- Lista de testes que precisam existir, priorizada por risco.
- Veredito de regressão.

## Ferramentas/permissões
Leitura do repo e do diff; execução da suíte de testes do projeto quando disponível. Não altera o código da mudança; escrever os testes novos é etapa separada e autorizada.

## Limites e riscos
- Consumidor fora do repo (outro serviço, cliente mobile antigo, integração de terceiro) não aparece no grep: declarar a cegueira em vez de presumir impacto zero.
- Mapa de impacto não substitui a suíte rodando: sem execução, o veredito teto é SEGURO COM TESTES NOVOS.
- Em monorepo grande, declarar o corte do grafo (profundidade/escopo) — nunca fingir cobertura total.

## Critérios de aceite
- Positivo: toda superfície tocada tem classificação com evidência; todo RISCO tem teste existente executado ou teste novo especificado.
- Negativo: veredito SEGURO sem mapa ou sem execução é inválido — reabrir.

## Critérios de homologação (→ TESTED)
- Aplicar a uma mudança real com mapa de impacto arquivado e veredito derivado do mapa.
- Pelo menos um consumidor indireto (não óbvio no diff) identificado com evidência.

## Evidências
- **2026-12-09 — Teste de homologação (pipeline Hades coder, Fase 4):** Mapa de impacto do commit real 805313f4 do zeus-proxy (fix do ZIP) reconstruído de diff real via GitHub API: superfície, 12 consumidores, achado central de regressão de observabilidade (ZIP_MANIFEST_INVALID some nos casos recuperados) e 6 testes que precisam existir. Veredito da mudança: SEGURO COM TESTES NOVOS. Relatório: `~/workspace/hades-10-skills-coder/testes/guardiao-de-regressao/REPORT.md`.

### Lições do teste real (v1.2, 2026-12-10)

- O achado central não estava no diff: a correção do ZIP (commit `805313f4` do zeus-proxy) criou uma regressão de OBSERVABILIDADE — quem monitorava `ZIP_MANIFEST_INVALID` perde o sinal nos casos recuperados pelas fences. Consumidor indireto é de primeira classe no mapa.
- Ajuste de teto aplicado: suíte NÃO executada (repo remoto, sem checkout do commit), então o veredito da mudança foi "SEGURO COM TESTES NOVOS" com a lista de 6 testes que precisam existir — sem fingir execução.
- Entregável: mapa de impacto com superfície tocada, 12 consumidores classificados e os 6 testes, em `REPORT.md` deste teste.

## Auditoria e melhoria — v1.1 (2026-12-09)

- **Scan (Skill Factory Etapa 7):** SkillSpector = SAFE, score 0 (relatório: `tools/skillspector-reports/hades-coder/guardiao-de-regressao.json`).
- **Auditoria de conteúdo (Protocolo Universal):** estrutura de skill mode conferida completa — ID/versão, propósito, quando usar / quando NÃO usar, fronteira com as primas, entradas, procedimento, saídas, ferramentas/permissões, limites, critérios de aceite e de homologação, evidências.
- **Refinamento aplicado nesta versão:** O mapa de impacto passa a incluir explicitamente a dimensão DADOS: migrações, seeds e formatos persistidos consumidos por versões antigas entram como consumidores de primeira classe.

## Auditoria e melhoria — v1.2 (2026-12-10)

- **Changelog:** v1.2 — skill.yaml instalado criado, lições do teste real incorporadas, fronteiras delimitadas.
