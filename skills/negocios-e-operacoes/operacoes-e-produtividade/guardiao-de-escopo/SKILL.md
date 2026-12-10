# SKILL-HERMES-GES-001 — Guardião de Escopo

- **ID:** SKILL-HERMES-GES-001
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (2026-12-09 — pipeline completo ordenado pelo Felipe: criar → melhorar → catalogar → testar; teste real executado com QC contra os critérios desta skill: aplicação retrospectiva real ao Zeus Proxy Fase C — tabela baseline × 6 extras com custo e destino, incl. o flip corretamente enfileirado e 1 CONTRADITO congelado; entregável e QC em ~/workspace/hades-10-skills/testes/guardiao-de-escopo/REPORT.md)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "é o que separa projeto que termina de projeto que nunca termina".

## Propósito
Projeto que cresce no meio sem ninguém declarar é projeto que não termina. Esta skill vigia a execução contra a **linha de base** (o contrato fechado no início): quando um pedido, ideia ou "já aproveita e…" empurra o trabalho além do escopo original, o Guardião **detecta, congela o extra e apresenta a tabela** — escopo original × extra detectado × custo do extra (tempo, dinheiro, risco) — pra decisão expressa: absorver (vira escopo novo, com contrato atualizado), enfileirar (vira próximo lote) ou descartar. Extra executado em silêncio é a falha que esta skill existe pra impedir.

## Quando usar (gatilho)
- Em qualquer execução com linha de base registrada (contrato anti-vagueza, spec, mockup aprovado, plano de fases) que receba acréscimos no meio do caminho.
- Quando o próprio agente percebe que está fazendo algo que não estava no plano ("aproveitando, também vou…").
- Em revisões de frente (checkpoint, CONTINUAR.md): conferir executado × baseline antes de declarar progresso.
- Quando um pedido novo chega colado numa frente existente ("e no Zeus também…").

## Quando NÃO usar
- Trabalho sem linha de base: sem contrato/spec/plano registrado, não há desvio mensurável — primeiro fecha-se o contrato (COM-001), depois o Guardião vigia.
- Correção de defeito do próprio escopo: consertar o que a baseline prometeu e saiu errado é retrabalho da baseline, não extra — não congela, executa e registra (e a causa pode virar autopsia-de-erro).
- Micro-ajuste sem custo (renomear, reordenar passo interno) que não muda entrega, prazo nem risco.

## Relação com as primas (sem duplicar)
- **contrato-anti-vagueza (COM-001):** fecha a linha de base **antes** da execução. O Guardião compara **durante**; sem a baseline da COM-001 (ou de spec/mockup aprovado), ele não opera.
- **ancora (SKILL-HERMES-ANCORA-001):** mantém o **estado vivo** de cada frente (onde está, o que mudou). O Guardião usa esse estado como sensor, mas seu ato é outro: **congelar o extra e forçar a decisão** — a Âncora registra; o Guardião trava.
- **custo-invisivel (FIN-002):** precifica o extra detectado (a coluna "custo" da tabela sai do método dela) e o custo de absorvê-lo agora × depois.
- **dossie-de-decisao (DEC-001):** extra grande o bastante pra ser decisão do Felipe (dinheiro/prazo relevantes) é encaminhado pra fila dela com a tabela do Guardião como insumo.

- **Delimitação explícita:** Use contrato-anti-vagueza quando o problema é pedido vago na entrada, antes de executar; use guardiao-de-escopo quando o escopo cresce no meio da execução, contra a baseline já fechada.

## Ferramentas e permissões
- **Ferramentas:** a linha de base (contrato, spec, mockup, plano de fases), o estado da frente (CONTINUAR.md/Âncora), o registro do trabalho executado, e custo-invisivel pro preço do extra.
- **Permissões:** detectar, congelar o extra (não executar o trecho extra até a decisão) e registrar a tabela. O Guardião **não** cancela baseline, não decide absorver e não executa o extra — decisão é do Felipe ou do dono da frente com autoridade registrada.

## Entradas
- **A linha de base:** escopo original relível (o que está dentro, o que está fora, critério de pronto).
- **O trabalho em curso:** o que já foi executado e o que está sendo pedido/feito agora.
- **O extra candidato:** o acréscimo detectado, descrito concretamente.

## Saídas
- **Tabela de congelamento:** linha de base × extra × custo do extra (tempo/dinheiro/risco, via FIN-002) × recomendação (absorver / enfileirar / descartar, rotulada).
- **Decisão registrada:** o destino do extra e, se absorvido, a **linha de base atualizada** (versão nova do contrato, com data e quem decidiu) — baseline nunca muda em silêncio.
- **Registro de desvios:** extras detectados e seus destinos, no CONTINUAR.md da frente.

## Procedimento
### Etapa 1 — Fixar a linha de base
1. Localizar a baseline relível da frente (contrato COM-001, spec, mockup aprovado, plano). Sem baseline, parar: acionar COM-001 ou registrar a baseline a partir do plano aprovado antes de prosseguir.
2. Extrair dela a lista dentro/fora e o critério de pronto.

### Etapa 2 — Detectar o extra
1. A cada novo pedido ou impulso de execução, comparar com a lista dentro/fora: está dentro? É defeito da baseline (retrabalho) ou item novo?
2. Item novo material (muda entrega, prazo, custo ou risco) = extra. Item novo imaterial = registrar e seguir.

### Etapa 3 — Congelar e tabelar
1. Congelar: o trecho extra **não** é executado até a decisão (o restante da baseline continua normalmente — congelar o extra não é parar o projeto).
2. Montar a tabela: baseline × extra × custo (FIN-002) × o que acontece se absorver agora (efeito no prazo/custo da baseline).
3. Apresentar a quem decide com a recomendação rotulada.

### Etapa 4 — Registrar o destino
1. Absorver → atualizar a baseline (nova versão datada), executar como escopo.
2. Enfileirar → registrar como próximo lote/fase no CONTINUAR.md, fora da execução atual.
3. Descartar → registrar o descarte (pra não ser re-pedido como se fosse novo a cada semana).

## Travas (invioláveis)
- **Extra em silêncio é proibido:** executar acréscimo material sem tabela e decisão — mesmo "rapidinho" — é a falha central desta skill.
- **Baseline não muda sem versão:** absorção sem atualizar e datar a baseline destrói a referência de todos os desvios futuros.
- **Congelar o extra ≠ parar o projeto:** usar o Guardião pra travar a baseline inteira é abuso da skill.
- **Defeito não é extra:** empurrar conserto da própria baseline pra fila de "extras" pra inflar progresso é falsificação de escopo.

## Checklist do guardião
- [ ] Linha de base relível localizada (ou criada antes de vigiar)
- [ ] Lista dentro/fora e critério de pronto extraídos
- [ ] Extra detectado classificado (material × imaterial; extra × defeito)
- [ ] Extra material congelado e tabelado com custo
- [ ] Decisão registrada; baseline atualizada e datada se absorvido

## Critérios de aceite
- Toda execução com baseline tem desvios materiais detectados, tabelados e decididos — zero extras materiais executados sem registro.
- Toda absorção produz baseline nova versionada; todo descarte fica registrado.
- O progresso reportado de uma frente confere com a baseline vigente (não com a soma silenciosa dos extras).

## Limites
- **O Guardião enxerga o que é comparável:** baseline mal escrita (vaga) gera disputa sobre o que é extra — a correção é na COM-001/baseline, não em afrouxar o Guardião.
- **Custo do extra é estimativa:** sai do método da FIN-002, com a faixa e as premissas dela.
- **Frente sem dono claro congela demais:** se ninguém tem autoridade registrada pra decidir o extra, tudo sobe pro Felipe — a skill registra essa fila em vez de fingir fluidez.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** uma aplicação real rodar sobre uma frente real com baseline — extras reais (ou a ausência deles, demonstrada item a item) tabelados contra a baseline, com destinos registrados — e o Felipe der o veredito sobre a tabela.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Proposta do Hades (2026-12-09):** texto da skill nº 7 da lista das 10.
2. **Precedente interno (2026-12-08):** o Zeus Proxy Phase C cresceu por estágios a partir dos mockups (baseline) com pedidos novos no meio ("Live como ícone no topo", "sem header ZEUS Proxy") — absorções feitas em conversa que esta skill passaria a tabelar e versionar.
3. **VIGIA (2026-12-03):** o CONTINUAR.md da frente é onde o registro de desvios mora e de onde a retomada acontece.

## Changelog
- **v1.0 (2026-12-09):** criação da skill por ordem do Felipe ("Cria as 10"). Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo da Fase 2 do pipeline (Protocolo Universal — skill mode completo conferido item a item: ID/versão, entradas, saídas, ferramentas, permissões, limites, critérios, testes, relação com as primas — tudo presente) + SkillSpector SAFE (score 0, 0 issues; relatório em ~/workspace/tools/skillspector-reports/hades-10/guardiao-de-escopo.json). Correção aplicada: adicionada a seção "Evidências de homologação" (padrão das skills de referência HOM-001/DEC-001), que faltava na v1.0.

- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.

## Evidências de homologação
- 2026-12-09: TESTED — aplicação retrospectiva real ao Zeus Proxy Fase C — tabela baseline × 6 extras com custo e destino, incl. o flip corretamente enfileirado e 1 CONTRADITO congelado. Entregável e QC: ~/workspace/hades-10-skills/testes/guardiao-de-escopo/REPORT.md. Scan SkillSpector SAFE (score 0) arquivado em ~/workspace/skill-intake/vereditos.json.

### Lições do teste real (v1.2, 2026-12-10)
- Teste real (entregável: `~/workspace/hades-10-skills/testes/guardiao-de-escopo/REPORT.md`): aplicação retrospectiva ao Zeus Proxy Fase C — a baseline foi respeitada no essencial, mas os extras E1–E5 foram todos absorvidos sem versionamento de baseline.
- Custo descoberto da absorção silenciosa: reconstruir o que era escopo × acréscimo custou uma auditoria de 46 afirmações sobre código que já não era o da entrega — o registro na hora é mais barato que a reconstrução depois.
- O que funcionou: o flip da raiz (E6, fora da baseline) foi corretamente enfileirado como spec própria com portões — o comportamento prescrito; micro-extras imateriais (E4, rótulo/posição) registram-se como desvio menor, sem congelar; E2 segue congelado aguardando decisão do Felipe.
