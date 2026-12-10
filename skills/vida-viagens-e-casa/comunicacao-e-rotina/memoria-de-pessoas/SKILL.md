# SKILL-HERMES-REL-001 — Memória de Pessoas

- **ID:** SKILL-HERMES-REL-001
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (promovida em 2026-12-09 no primeiro uso real — ver Registro de homologação no Changelog)

## Propósito
Ninguém próximo vira estranho a cada conversa. Esta skill **opera sobre o sistema de memória de pessoas que o Felipe já tem** (`~/memory/people/`, uma página por pessoa + `INDEX.md`, e `~/memory/groups/`) e garante que, antes de qualquer interação ou menção relevante, o agente saiba: **quem é a pessoa, qual a relação dela com o Felipe, o que ela está vivendo, qual foi a última conversa/interação registrada e o que NÃO deve ser perguntado ou repetido de novo**. A skill não cria um segundo cadastro: ela lê, usa e — quando o Felipe compartilha fato novo — alimenta o arquivo que já existe, no formato que já existe.

## Quando usar (gatilho)
- Felipe menciona uma pessoa (nome, apelido, "o cara do…") e o contexto dela importa pra resposta.
- Antes de redigir mensagem, preparar conversa, ligação ou encontro com alguém.
- Felipe conta algo novo sobre alguém ("o Lorenzo entrou pro…", "a Alice vai…") — fato novo é candidata a registro na página da pessoa.
- Dúvida sobre quem é quem entre homônimos ou apelidos.

## Quando NÃO usar
- Pra criar dossiê de estranhos: pessoa sem relação com o Felipe e sem página não ganha página por curiosidade — página nasce de relação ou de menção recorrente dele.
- Pra investigar terceiros em fontes externas: esta skill usa o que o Felipe compartilhou e o que está nos arquivos dele; não é OSINT.
- Pra vigiar pendência emocional aberta com a pessoa: detectar o que está **aberto** (promessa, conversa não resolvida) é do `radar-de-pendencia-emocional` (REL-002) — esta skill lembra os fatos; a REL-002 vigia o que está pendente entre eles.

## Ferramentas e permissões
- **Ferramentas:** `~/memory/people/INDEX.md` e as páginas `~/memory/people/<slug>.md`; `~/memory/groups/` pras comunidades; busca em memória (`muse.memory_search`) pras menções fora das páginas.
- **Permissões:** leitura livre dentro do sistema de memória do próprio Felipe. Escrita nas páginas de pessoas **só** com fato que o Felipe compartilhou nesta conversa ou que consta em registro dele — e a escrita segue o formato da página (fatos consolidados, não transcrição). Nenhum dado sai do ambiente dele.

## Entradas
- **A pessoa** (nome, apelido ou descrição) e o motivo da consulta (briefing, mensagem, contexto).
- **Fato novo** sobre a pessoa, quando o Felipe o compartilha — com a data em que ele contou.

## Saídas
- **Briefing da pessoa:** quem é, relação com o Felipe, o que está vivendo agora (do que está registrado), última interação/conversa registrada, e a lista **"não perguntar de novo / não repetir"** (o que já foi respondido, decidido ou é sensível).
- **Registro atualizado:** fato novo gravado na página da pessoa, no formato dela, com a data da fonte (quando o Felipe contou).
- **Declaração de lacuna:** pessoa sem página ou tópico sem registro → dito explicitamente ("não tenho registro disso"), nunca preenchido por suposição.

## Procedimento
### Etapa 1 — Localizar
1. Buscar a pessoa no `INDEX.md` de people (e groups, se for comunidade). Apelido que não está no índice: grep nas páginas antes de declarar ausência.
2. Sem página: buscar menções na memória geral. Achou menção solta, usa como contexto **declarando que não há página**; não achou, declara a lacuna.

### Etapa 2 — Ler a página inteira
1. Ler a página da pessoa por completo antes de resumir — briefing feito de índice sozinho perde justamente o "o que não perguntar de novo".
2. Extrair: identidade/relação, momento atual dela, última interação registrada, tópicos sensíveis/decididos.

### Etapa 3 — Briefing
1. Entregar o briefing curto na ordem: quem é → o que vive → última conversa → não repetir.
2. Toda afirmação do briefing vem da página ou de menção localizada — briefing é citação organizada, não redação livre.

### Etapa 4 — Registrar fato novo (quando houver)
1. Fato contado pelo Felipe sobre a pessoa entra na página dela, consolidado, com a data em que foi contado.
2. Fato que **contradiz** a página: o novo prevalece e o registro diz que substituiu o anterior (nunca empilhar duas versões como se fossem compatíveis).
3. Relêr a página após gravar.

## Travas (invioláveis)
- **O arquivo é a fonte; a skill não tem memória paralela:** fato que não está na página nem foi contado pelo Felipe não entra no briefing como fato.
- **Nunca inventar última conversa:** sem registro de interação, o briefing diz "sem interação registrada" — não estima, não aproxima.
- **Privacidade é do dono:** o conteúdo das páginas é do Felipe, sobre a vida dele; nada disso vai pra terceiros, relatórios externos ou outros contextos sem a ordem dele.
- **"Não perguntar de novo" é trava, não sugestão:** tópico marcado como decidido/sensível na página não volta como pergunta casual do agente.
- **Leitura não autoriza escrita em massa:** fato novo se registra um a um, do que o Felipe contou — nada de "atualizar" páginas por inferência de outras fontes.

## Checklist do briefing
- [ ] Pessoa localizada (página, índice ou declaração de lacuna)
- [ ] Página lida por inteiro antes do resumo
- [ ] Briefing cobre: quem é, o que vive, última interação, não repetir
- [ ] Cada afirmação rastreável à página ou a menção localizada
- [ ] Fato novo (se houve) gravado com data da fonte e página relida

## Critérios de aceite
- 100% das afirmações de um briefing conferem com a página/menção citada — zero fato de fora das fontes.
- Toda pessoa consultada sem registro recebe declaração explícita de lacuna, nunca briefing fabricado.
- Fato novo registrado aparece na página correta, no formato dela, com data.

## Limites
- **A memória é a do Felipe:** a página guarda o que ele compartilhou; a vida da pessoa além disso está fora — e a skill não finge que está dentro.
- **Página desatualizada é risco conhecido:** se o último registro é antigo, o briefing diz a data do registro mais recente; atualidade não se presume.
- **Apelidos ambíguos existem:** duas pessoas com o mesmo apelido exigem desambiguação pelo contexto — e, sem contexto, pergunta-se.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** o primeiro briefing real (pessoa real, pedido real do Felipe ou desta missão) for produzido por este procedimento com cada afirmação conferida contra a página-fonte, e o registro de um fato novo (se o teste o incluir) estiver gravado e relido.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Proposta do Hades (2026-12-09):** "Lembra quem é quem, última conversa, o que a pessoa está vivendo e o que não deve ser perguntado de novo. Não trata todo mundo como estranho toda vez."
2. **Sistema de memória do Felipe:** `~/memory/people/INDEX.md` + páginas individuais e `~/memory/groups/` — a base que esta skill opera (não substitui).
3. **Skills primas (fronteiras):** `radar-de-pendencia-emocional` SKILL-HERMES-REL-002 (vigia o aberto entre Felipe e a pessoa; esta lembra os fatos).

**Delimitação (v1.2):** Use `memoria-de-pessoas` quando for manter as páginas de pessoas atualizadas e montar o briefing factual de alguém; use `radar-de-pendencia-emocional` quando for vigiar pendências emocionais abertas com essa pessoa.

## Lições do teste real

### Lições do teste real (v1.2, 2026-12-10)
- Briefing de Lorenzo, Alice e Greg Isenberg (entregável `BRIEFING.md`): 13/13 afirmações conferidas contra as páginas-fonte; a lacuna da Alice ("sem interação registrada") foi declarada em vez de preenchida.
- Limite descoberto: páginas podem divergir por dentro — na página do Lorenzo, Facts dizia que o link público ainda não tinha xadrez, mas a History registrava a publicação em 2026-12-07; o briefing seguiu o registro mais recente.
- A Etapa 4 (registrar fato novo na página) não foi exercitada neste teste — cobertura parcial declarada, sem invenção.

## Changelog
- **v1.0 (2026-12-09):** criação da skill — uma das 10 skills pessoais do Hades aprovadas pelo Felipe pro mesmo pipeline. Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo pós-criação (Protocolo Universal) + scan SkillSpector SAFE (score 0) — completude do skill mode confirmada; fronteira com REL-002 reforçada no Quando NÃO usar. Scan SkillSpector SAFE.
- **v1.1 → TESTED (2026-12-09) — Registro de homologação:** primeiro uso real executado pelo procedimento desta skill, com desenho de teste registrado antes da conferência e QC item a item: briefing de Lorenzo, Alice e Greg Isenberg com 13/13 afirmações conferidas contra as páginas-fonte; lacuna da Alice declarada; inconsistência interna da página do Lorenzo registrada (Facts × History 2026-12-07). Evidência completa: `~/workspace/hades-10-skills-pessoais/testes/memoria-de-pessoas/REPORT.md`.
- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.
