# SKILL-HERMES-SEG-003 — Adversário Interno

- **ID:** SKILL-HERMES-SEG-003
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (2026-12-09 — pipeline completo ordenado pelo Felipe: criar → melhorar → catalogar → testar; teste real executado com QC contra os critérios desta skill: passe adversarial real sobre o Dossiê Turnover v2 — 6 achados novos (1 ALTA, 3 MÉDIA, 2 BAIXA) com severidade e destino; veredito LIBERADA COM DECLARAÇÕES; entregável e QC em ~/workspace/hades-10-skills/testes/adversario-interno/REPORT.md)
- **Fonte:** proposta do Hades (Meta AI) ao Felipe em 2026-12-09 — "encontra brecha, vazamento e promessa impossível antes do usuário encontrar".

## Propósito
Antes de entregar trabalho relevante, o próprio agente troca de lado e **ataca a entrega** em três papéis: o **usuário malicioso** (o que dá pra abusar, vazar ou forçar?), o **auditor** (o que não tem prova, não fecha ou contradiz outra parte?) e o **concorrente/cético** (que promessa aqui é impossível, exagerada ou indefensável?). Os achados saem com severidade e destino: corrigir antes de entregar, declarar como limitação, ou aceitar com registro. Entrega que nunca foi atacada pelo próprio autor é entrega não revisada.

## Quando usar (gatilho)
- Antes de entregar dossiê, proposta comercial, relatório de auditoria, página pública, script de venda ou qualquer texto que faça promessas em nome do Felipe.
- Antes de publicar conteúdo, enviar proposta a terceiro ou expor sistema a usuários.
- Quando a entrega contém números, garantias, prazos ou afirmações sobre terceiros.

## Quando NÃO usar
- Entrega interna trivial e reversível (rascunho só pro Felipe opinar) — o ataque é dele aí, por papel.
- Como substituto de QC técnico: o adversário ataca **sentido, promessa e exposição**; medição e teste são do QC da frente.
- Pra atrasar entrega urgente de baixo risco: severidade zero em 10 minutos vale mais que ataque perfeito amanhã.

## Relação com as primas (sem duplicar)
- **auditoria-de-entregavel:** audita código/entregável completo contra a spec, com vereditos por afirmação. Esta skill é o **passe adversarial pré-entrega**, transversal (texto, proposta, página, plano), focado em como a entrega pode ser abusada ou desmentida — não em conformidade com spec.
- **pericia-de-seguranca-e-evidencia (SEC-001):** perícia reativa sobre links/arquivos/vazamentos suspeitos. Esta skill é **preventiva e sobre a própria entrega**, antes de ela sair.
- **portao-de-claims-dos-canais (PUB-001):** portão específico de claims de marketing dos canais. Achado adversarial sobre claim de canal é encaminhado pra lá; esta skill não aprova claim.
- **autopsia-de-erro (APR-001):** se o ataque encontra falha que já aconteceu, vira autópsia; o adversário trabalha sobre o que **ainda vai** sair.

## Ferramentas e permissões
- **Ferramentas:** a entrega em si, as fontes que ela cita (pra checar se sustentam o que ela promete), prova-de-execucao como padrão de evidência, e o registro de achados no relatório da frente.
- **Permissões:** atacar, registrar e devolver pra correção. O adversário não edita a entrega por conta própria nem aprova a versão corrigida — quem corrige é o autor, quem aprova é o Felipe onde a frente exigir.

## Entradas
- **A entrega** em sua versão candidata final (texto, arquivo, página, proposta).
- **O contexto de exposição:** quem vai ler/usar, onde circula, o que está em jogo se for abusada ou desmentida.
- **As promessas explícitas** que a entrega faz (números, garantias, prazos, capacidades).

## Saídas
- **Lista de achados:** um por ataque bem-sucedido, com papel de origem (malicioso/auditor/cético), descrição do ataque, o trecho vulnerável, **severidade** (CRÍTICA / ALTA / MÉDIA / BAIXA) e destino proposto (corrigir / declarar / aceitar com registro).
- **Veredito de liberação:** `LIBERADA` (sem CRÍTICA/ALTA aberta), `LIBERADA COM DECLARAÇÕES` (limitações escritas na entrega) ou `BLOQUEADA` (CRÍTICA aberta — não sai).

## Procedimento
### Etapa 1 — Mapear a superfície de ataque
1. Listar o que a entrega promete, expõe e pressupõe: dados, valores, garantias, links, instruções, afirmações sobre terceiros.
2. Identificar o leitor mais hostil plausível e o leitor mais descuidado plausível — os ataques vêm dos dois.

### Etapa 2 — Atacar nos três papéis
1. **Malicioso:** dá pra extrair dado que não devia sair? Forçar uso fora do desenho (abuso, repasse, engenharia reversa do preço/condição)? A entrega ensina algo explorável?
2. **Auditor:** cada número e afirmação tem prova reabrível (VER-001)? Há contradição interna ou com registros anteriores? Prazo/garantia prometidos são cumpríveis com os recursos reais?
3. **Cético/concorrente:** qual frase um concorrente desmente em público? Qual promessa depende de condição não declarada? O que está inflado por otimismo?
4. Registrar só ataques que **funcionam** — ataque que a entrega já resiste é descartado em silêncio (ou vira nota de robustez, quando valer).

### Etapa 3 — Severidade e destino
1. Classificar cada achado; CRÍTICA = dano real se explorado/desmentido (dinheiro, reputação, segurança, promessa impossível pública).
2. Destino por achado: corrigir (e re-atacar o trecho), declarar na entrega como limitação, ou aceitar com registro e motivo.
3. Fechar o veredito de liberação conforme as Saídas e anexar a lista ao registro da frente.

## Travas (invioláveis)
- **Achado sem ataque demonstrável não entra:** "pode parecer ruim" não é achado; o ataque mostra o caminho (quem, como, com que efeito).
- **CRÍTICA aberta bloqueia:** nenhuma entrega sai com achado CRÍTICO sem correção ou sem decisão expressa do Felipe registrada.
- **O adversário não vira censor de estilo:** discordância estética sem risco não é achado.
- **Ataque é interno:** a lista de ataques nunca acompanha a entrega pro destinatário externo — ela é munição de defesa, não anexo.

## Checklist do ataque
- [ ] Superfície mapeada (promessas, exposições, pressupostos)
- [ ] Três papéis executados (malicioso, auditor, cético)
- [ ] Cada achado com ataque demonstrável e trecho vulnerável
- [ ] Severidade e destino por achado
- [ ] Veredito de liberação fechado e registrado na frente

## Critérios de aceite
- Toda entrega acima do gatilho tem lista de achados (ou declaração de ataque sem achados, com a superfície registrada) antes de sair.
- Zero entregas liberadas com CRÍTICA aberta sem decisão expressa do Felipe.
- Achados corrigidos são re-atacados no trecho antes da liberação.

## Limites
- **O adversário é o próprio autor de chapéu trocado:** ponto cego compartilhado continua cego — por isso achado grave recorrente pede auditoria cruzada de outra IA, não só novo passe interno.
- **Ataque imagina abuso plausível, não paranoia total:** cenário sem ator nem caminho realista é descartado, pra lista continuar levada a sério.
- **Tempo do ataque é proporcional ao risco:** página pública com garantia comercial ≠ nota interna; a Etapa 1 dimensiona o esforço.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** um passe adversarial real rodar sobre um entregável real prestes a sair — superfície mapeada, três papéis executados, achados com severidade e destino, veredito de liberação registrado — com o veredito do Felipe sobre os achados.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Proposta do Hades (2026-12-09):** texto da skill nº 5 da lista das 10.
2. **Precedente interno (2026-12-08):** a auditoria do Dossiê Turnover (31 claims classificadas SÓLIDO/FRÁGIL/CONTRADITO/SEM LASTRO) foi um passe de auditor sobre a própria entrega antes de qualquer uso externo — o padrão que esta skill generaliza pros três papéis.
3. **Auditoria Cruzada do Olympus (2026-11-14):** o ataque externo entre IAs complementa este passe interno; um não substitui o outro.

## Changelog
- **v1.0 (2026-12-09):** criação da skill por ordem do Felipe ("Cria as 10"). Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo da Fase 2 do pipeline (Protocolo Universal — skill mode completo conferido item a item: ID/versão, entradas, saídas, ferramentas, permissões, limites, critérios, testes, relação com as primas — tudo presente) + SkillSpector SAFE (score 0, 0 issues; relatório em ~/workspace/tools/skillspector-reports/hades-10/adversario-interno.json). Correção aplicada: adicionada a seção "Evidências de homologação" (padrão das skills de referência HOM-001/DEC-001), que faltava na v1.0.

- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.

## Evidências de homologação
- 2026-12-09: TESTED — passe adversarial real sobre o Dossiê Turnover v2 — 6 achados novos (1 ALTA, 3 MÉDIA, 2 BAIXA) com severidade e destino; veredito LIBERADA COM DECLARAÇÕES. Entregável e QC: ~/workspace/hades-10-skills/testes/adversario-interno/REPORT.md. Scan SkillSpector SAFE (score 0) arquivado em ~/workspace/skill-intake/vereditos.json.

### Lições do teste real (v1.2, 2026-12-10)
- Teste real (entregável: `~/workspace/hades-10-skills/testes/adversario-interno/REPORT.md`, alvo Dossiê Turnover v2): 6 achados novos (1 ALTA, 3 MÉDIA, 2 BAIXA) que a auditoria de conformidade anterior não tinha — o passe adversarial ataca o que sobrou de pé, não repete a auditoria.
- Achado-tipo (A1, ALTA): a tagline prometia o resultado ("Your guest walks in. Guaranteed.") e os termos garantiam só o remédio com teto — gap claim × termos é o ataque que concorrente/advogado desmonta; copy só sai casada com os termos ou com validação jurídica.
- Limite/destino descoberto: veredito LIBERADA COM DECLARAÇÕES — a ALTA bloqueia só o uso externo da copy, não o documento interno cercado (RASCUNHO, selos de hipótese); robustez também se registra: ataques que a entrega já resistia foram descartados, sem inflar a lista.
