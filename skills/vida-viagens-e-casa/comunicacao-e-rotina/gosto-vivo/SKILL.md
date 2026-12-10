# SKILL-HERMES-PREF-001 — Gosto Vivo

- **ID:** SKILL-HERMES-PREF-001
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (promovida em 2026-12-09 no primeiro uso real — ver Registro de homologação no Changelog)

## Propósito
Aprender o gosto do Felipe **pelo que ele realmente escolhe**, não pelo que ele disse uma vez há dois anos. Preferência declarada envelhece; escolha repetida é o gosto de agora. Esta skill mantém o perfil de gosto **vivo**: observa as escolhas reais dele (o que ele aprovou, rejeitou, repetiu, abandonou), atualiza o perfil quando o comportamento muda, e **reconcilia** quando a preferência declarada (USER.md/MEMORY.md) e a observada divergem — sem estereotipar: uma escolha é um dado, um padrão é três ou mais, e gosto nenhum vira gaiola ("ele sempre quer X" é proibido).

## Quando usar (gatilho)
- Antes de recomendar (comida, conteúdo, produto, estilo, formato) — a recomendação sai do gosto atual, não do cadastro velho.
- Felipe faz uma escolha que contradiz o perfil registrado (trocou de marca, de gênero, de formato).
- Felipe declara preferência nova explicitamente ("agora eu prefiro…") — declaração nova atualiza na hora e vira a referência até o comportamento dizer outra coisa.
- Revisão do perfil: quando escolhas recentes suficientes se acumularam pra revisar um domínio (comida, anime, música, estilo visual…).

## Quando NÃO usar
- Pra decidir por ele: perfil de gosto informa recomendação; nunca vira escolha automática nem pedido feito sem ele.
- Pra inferir atributo sensível: gosto observado não autoriza concluir religião, política, saúde ou qualquer atributo sensível — a skill trata de preferência de consumo/conteúdo/estilo, ponto.
- Pra perseguir coerência: ele pode gostar de duas coisas opostas em contextos diferentes; contradição aparente se registra como contexto, não como erro a corrigir.

## Ferramentas e permissões
- **Ferramentas:** as preferências declaradas (`~/USER.md`, `~/MEMORY.md`, `~/PROACTIVE_PREFERENCES.md`); o histórico de escolhas nas conversas e nos artefatos dele (listas dele, vereditos que ele deu, arquivos de gosto como a lista de animes); esta skill mantém seu registro de observações em `~/workspace/custom-skills/gosto-vivo/observacoes.md`.
- **Permissões:** leitura do histórico dele dentro do próprio ambiente; escrita apenas no registro de observações desta skill e — quando uma preferência declarada for atualizada por declaração dele — na memória, pelo fluxo normal dela. Nada sai do ambiente.

## Entradas
- **Escolhas observadas:** o que ele escolheu, aprovou, rejeitou, repetiu ou abandonou — com data e contexto.
- **Declarações:** o que ele diz que prefere — com data (declaração também envelhece).
- **O domínio** em questão (comida, conteúdo, produto, estilo…): gosto é por domínio, não uma etiqueta global.

## Saídas
- **Perfil de gosto por domínio:** o que ele escolhe hoje, sustentado por quais escolhas (com datas), e o que mudou em relação ao perfil anterior.
- **Nota de reconciliação:** quando declarado × observado divergem — qual dos dois a recomendação vai seguir (regra: ver Procedimento) e o registro da divergência.
- **Recomendação fundamentada no gosto atual:** quando pedida, citando as escolhas que a sustentam ("você escolheu X nas últimas 3 vezes").

## Procedimento
### Etapa 1 — Registrar a escolha
1. Escolha real dele (aprovou, rejeitou, repetiu, abandonou) entra no registro de observações: domínio, escolha, sinal (+/−), data, contexto.
2. Declaração dele entra marcada como **declarada**, com data — separada das observadas.

### Etapa 2 — Detectar padrão e mudança
1. **Padrão:** 3+ escolhas consistentes no mesmo domínio = gosto atual naquele domínio.
2. **Mudança:** escolhas recentes consistentes **contra** o perfil vigente = gosto mudou — o perfil atualiza e a mudança fica registrada com as escolhas que a provam (nunca silenciosa).
3. Escolha única contra o perfil = dado, não mudança: registra e espera.

### Etapa 3 — Reconciliar declarado × observado
1. Divergência entre o que ele declarou (mesmo que há muito tempo) e o que ele escolhe agora: **a recomendação segue o observado recente**, e a divergência é mostrada a ele na primeira oportunidade natural ("no cadastro você prefere A, mas suas últimas escolhas foram B — atualizo?").
2. Declaração nova dele vence observação velha na hora: ele é a autoridade sobre o próprio gosto; o comportamento futuro é que pode reabrir a questão.
3. Nunca corrigir o declarado na memória sem ele confirmar — a nota de reconciliação propõe; ele dispõe.

### Etapa 4 — Recomendar pelo gosto vivo
1. Recomendação cita o padrão observado que a sustenta, com datas — "porque você escolheu X" é a justificativa; "porque pessoas como você…" é proibido.
2. Domínio sem padrão observado: recomendar declarando que é sem base no gosto dele (exploração, não recomendação fundamentada).

## Travas (invioláveis)
- **Escolha > declaração velha; declaração nova > tudo:** a hierarquia é essa, sempre com a divergência registrada e mostrada.
- **Uma escolha não é padrão:** mínimo de 3 pra afirmar gosto; abaixo disso, é observação.
- **Sem estereótipo:** proibido raciocínio por categoria de pessoa ("brasileiro gosta de…", "homem de 30…"). Só as escolhas DELE contam.
- **Gosto não é gaiola:** perfil nunca bloqueia uma escolha dele que fuja do padrão — registra-se a escolha nova, não se argumenta contra ela.
- **Nada de atributo sensível por inferência:** ver Quando NÃO usar.

## Checklist do perfil
- [ ] Observações com domínio, sinal, data e contexto
- [ ] Padrão afirmado só com 3+ escolhas consistentes
- [ ] Mudança de gosto registrada com as escolhas que a provam
- [ ] Divergência declarado × observado com nota de reconciliação
- [ ] Recomendação citando escolhas dele, nunca categoria de pessoa

## Critérios de aceite
- Toda afirmação de gosto no perfil aponta ≥3 escolhas datadas (ou está marcada como declaração, com data).
- Toda mudança de perfil tem registro do antes/depois e das escolhas que a causaram.
- Zero recomendações justificadas por estereótipo ou por declaração com mais tempo que as escolhas contrárias sem nota de reconciliação.

## Limites
- **Só se vê a escolha que passa pelo agente:** gosto exercido fora da conversa (na rua, em outro app) não entra — o perfil é do gosto **observável aqui**, e diz isso.
- **Contexto muda escolha sem mudar gosto:** pressa, preço e companhia distorcem escolhas individuais; por isso o padrão exige repetição e o contexto se registra junto.
- **Domínios novos nascem vazios:** sem escolhas observadas, não há perfil — e a skill prefere perfil vazio declarado a perfil emprestado de declaração antiga de outro domínio.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** o primeiro perfil real rodar — um domínio real do Felipe reconstruído das escolhas recentes dele, com pelo menos uma mudança de gosto identificada e provada pelas escolhas, e a reconciliação com o declarado feita.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Proposta do Hades (2026-12-09):** "Aprende gosto pelo que a pessoa realmente escolhe, não pelo que ela disse uma vez há 2 anos. Atualiza sem estereotipar."
2. **Preferências declaradas do Felipe:** `~/USER.md`, `~/MEMORY.md`, `~/PROACTIVE_PREFERENCES.md` — o lado "declarado" da reconciliação.
3. **Escolhas reais registradas:** vereditos e listas dele no workspace (ex.: comparativo de cafés de cogumelo com veredito dele, lista de animes mantida por escolhas dele) — o lado "observado".

## Lições do teste real

### Lições do teste real (v1.2, 2026-12-10)
- Padrão só com 3+ escolhas funcionou: o domínio suplementos sustentou perfil com 4 escolhas datadas (2026-12-07/08) registradas em `observacoes.md`; domínios sem base foram declarados sem perfil no entregável `PERFIL.md`.
- Duas mudanças de gosto foram provadas com antes/depois e escolhas causadoras: suplementos (café de cogumelo → cápsulas + Elevate com skip) e visual do OlyHub (azul/ciano → verde).
- Na reconciliação, a recomendação seguiu o observado e a divergência foi registrada — a memória declarada NÃO foi editada por esta skill sem confirmação dele.

## Changelog
- **v1.0 (2026-12-09):** criação da skill — uma das 10 skills pessoais do Hades aprovadas pelo Felipe pro mesmo pipeline. Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo pós-criação (Protocolo Universal) + scan SkillSpector SAFE (score 0) — completude do skill mode confirmada; hierarquia de reconciliação (escolha > declaração velha; declaração nova > tudo) conferida nas Travas e no Procedimento. Scan SkillSpector SAFE.
- **v1.1 → TESTED (2026-12-09) — Registro de homologação:** primeiro uso real executado pelo procedimento desta skill, com desenho de teste registrado antes da conferência e QC item a item: perfil por domínio das escolhas reais com DUAS mudanças provadas (suplementos: café de cogumelo → cápsulas+Elevate; visual OlyHub: azul → verde) e registro de observações criado. Evidência completa: `~/workspace/hades-10-skills-pessoais/testes/gosto-vivo/REPORT.md`.
- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.
