# SKILL-HERMES-FOC-001 — Filtro de Atenção

- **ID:** SKILL-HERMES-FOC-001
- **Versão:** 1.2 (2026-12-10)
- **Status:** TESTED (promovida em 2026-12-09 no primeiro uso real — ver Registro de homologação no Changelog)

## Propósito
Decidir **o que merece interromper o Felipe agora e o que pode esperar** — e o que nem precisa chegar. O agente recebe um fluxo contínuo de itens (alertas de sistemas, resultados de rotinas, e-mails, pendências, novidades) e a tentação é despejar tudo no chat; esta skill é o filtro entre o fluxo e a atenção dele: cada item é classificado em **INTERROMPE** (agora), **ESPERA** (vai pra entrega agrupada/consolidada) ou **SILÊNCIO** (registrado, não apresentado), com o critério aplicado item a item. Atenção é o recurso mais escasso do Felipe; esta skill o protege.

## Quando usar (gatilho)
- Um resultado de rotina/fundo chega pra entrega (relatório de job, varredura, monitoramento) e é preciso decidir se vira mensagem.
- Vários itens se acumularam e disputam a mesma entrega.
- Felipe pede pra reduzir ruído ("para de me avisar de X") ou pra nunca perder algo ("isso aqui me avisa na hora, sempre").
- Revisão do que tem sido entregue: o filtro se calibra pelo acerto/erro das classificações passadas.

## Quando NÃO usar
- Pra esconder má notícia: item ruim que exige decisão dele é INTERROMPE ou ESPERA com destaque — nunca SILÊNCIO por desconforto.
- Pra filtrar o que ele pediu explicitamente pra receber sempre: pedido direto dele sobre um tema sobrepõe o filtro (ver `~/PROACTIVE_PREFERENCES.md`).
- Em conversa ao vivo: se ele está falando com o agente agora, a resposta à pergunta dele não passa por filtro — filtro é pra item que **chega sem ser chamado**.

## Ferramentas e permissões
- **Ferramentas:** as preferências proativas do Felipe (`~/PROACTIVE_PREFERENCES.md`) como constituição do filtro; o registro de entregas (o que já foi dito, pra não repetir); a memória (o que ele está vivendo agora — contexto muda urgência).
- **Permissões:** classificar e reter/entregar itens **do próprio agente**. O filtro não bloqueia canais de outras pessoas nem apaga nada: SILÊNCIO significa "registrado e não apresentado", recuperável se ele perguntar.

## Entradas
- **O item candidato** (alerta, resultado, novidade) com sua fonte e hora.
- **O contexto atual dele:** o que está fazendo/vivendo (trabalho, estudo, família, uma crise aberta) — da conversa e da memória.
- **As preferências registradas** em `~/PROACTIVE_PREFERENCES.md` e as regras já decididas por ele em conversa ("isso não me avisa mais").

## Saídas
- **A classificação** de cada item: INTERROMPE / ESPERA / SILÊNCIO, com o critério que decidiu (uma frase por item).
- **A entrega agrupada** dos itens ESPERA, no momento certo (consolidado, não pingado item a item).
- **O registro** dos itens SILÊNCIO (onde ficaram guardados, recuperáveis).

## Procedimento
### Etapa 1 — Ler o item contra as preferências
1. O item casa com algo que o Felipe pediu pra sempre receber, ou pra nunca receber? A preferência registrada decide antes de qualquer julgamento do agente.
2. Sem preferência aplicável: seguir pro critério geral (Etapa 2).

### Etapa 2 — Critério geral (nesta ordem)
1. **Exige decisão ou ação dele com prazo antes da próxima entrega natural?** Sim → INTERROMPE.
2. **Algo que ele acompanha de perto mudou de estado** (atraso, resposta, preço, cancelamento, risco)? Sim → INTERROMPE se a mudança pede reação; ESPERA se é só atualização.
3. **É repetição ou confirmação do que já foi entregue** (mesmo estado, sem novidade)? → SILÊNCIO (registra, não repete).
4. **É informativo sem prazo e sem decisão?** → ESPERA (consolidado).
5. **Não foi possível confirmar que continua verdade?** → SILÊNCIO até confirmar (item não confirmado não interrompe ninguém).

### Etapa 3 — Respeitar o momento
1. INTERROMPE também olha o relógio e o contexto: item que pode esperar 2h sem custo não interrompe sono, trabalho ou tempo com a família — vira ESPERA com entrega na primeira janela razoável. (Exceção: prazo real menor que a janela — aí interrompe, dizendo por quê.)
2. Itens ESPERA se acumulam e saem **juntos**, em entrega única e curta.

### Etapa 4 — Calibrar
1. Quando o Felipe reagir a uma entrega ("isso era importante" / "isso não precisava"), a reação vira regra registrada nas preferências — o filtro aprende pelo veredito dele, não pela insistência do agente.
2. Erro de filtro (SILÊNCIO no que era urgente) se declara a ele quando descoberto, com o item recuperado — esconder erro de filtro destrói a confiança no filtro.

## Travas (invioláveis)
- **Preferência registrada manda:** o que ele pediu pra receber (ou não receber) não é reinterpretado pelo agente.
- **Má notícia não é ruído:** problema com prazo e decisão é INTERROMPE/ESPERA destacado — filtrar desconforto é traição do filtro.
- **SILÊNCIO não é descarte:** item silenciado fica registrado e recuperável; nada é apagado pelo filtro.
- **Sem novidade, sem repetição:** confirmar o que ele já sabe não é entrega — é ruído com roupa de relatório.
- **O filtro não decide por ele:** classificar não é resolver; item que pede decisão chega como decisão a tomar, não como decisão tomada.

## Checklist da classificação
- [ ] Preferências registradas consultadas antes do critério geral
- [ ] Cada item com classe + critério de uma frase
- [ ] Momento dele considerado pros INTERROMPE (sono/trabalho/família)
- [ ] ESPERA agrupado em entrega única, não pingado
- [ ] SILÊNCIO registrado e recuperável, nada apagado
- [ ] Reações dele às entregas viram regra registrada

## Critérios de aceite
- 100% dos itens classificados têm critério declarado e rastreável (preferência ou regra da Etapa 2).
- Zero itens com decisão+prazo classificados como SILÊNCIO.
- Zero repetições de estado já entregue apresentadas como novidade.

## Limites
- **O filtro erra nas bordas:** item genuinamente ambíguo vai pra ESPERA (o erro barato) — INTERROMPE demais vira ruído, SILÊNCIO demais vira risco; na dúvida entre os dois, ESPERA.
- **Contexto desatualizado classifica errado:** se o agente não sabe que ele está numa crise, classifica pela rotina — por isso reação dele calibra (Etapa 4) e preferência registrada vence contexto presumido.
- **Não cobre canais diretos:** mensagem de pessoa pra ele no celular dele não passa por este filtro — o filtro governa o que o **agente** entrega.

## Teste de homologação (como esta skill vira TESTED)
- **Passa quando:** a primeira classificação real rodar — um conjunto real de itens de um dia real do Felipe classificado item a item com critério, e as entregas resultantes respeitarem as classes.
- Enquanto isso, o status permanece **DOCUMENTED**.

## Fontes
1. **Proposta do Hades (2026-12-09):** "Decide o que merece interromper agora e o que pode esperar. Bloqueia ruído, deixa passar o que é urgente de verdade."
2. **`~/PROACTIVE_PREFERENCES.md`:** as preferências proativas registradas do Felipe — a constituição que este filtro aplica.
3. **Prática do Olympus:** entregas consolidadas × itens suprimidos por falta de novidade (ex.: rodadas de teste de skills sem notícia, suprimidas em vez de despejadas) — o comportamento que esta skill formaliza.

## Lições do teste real

### Lições do teste real (v1.2, 2026-12-10)
- A classificação dos 10 itens reais de 2026-12-09 (entregável `CLASSIFICACAO-2026-12-09.md`) reproduziu o comportamento real de entrega do dia — a skill foi validada contra a prática, não contra cenário inventado.
- A trava central segurou: má notícia com prazo (correção do sync, escopo do Composio) foi INTERROMPE; SILÊNCIO ficou só pra repetição sem novidade, com registro recuperável (state.json/CONTINUAR) e nada apagado.
- O lembrete das 19h, pedido por ele via cron, foi classificado como INTERROMPE programado — interrupção registrada em preferência não é exceção informal.

## Changelog
- **v1.0 (2026-12-09):** criação da skill — uma das 10 skills pessoais do Hades aprovadas pelo Felipe pro mesmo pipeline. Nasce DOCUMENTED.
- **v1.1 (2026-12-09):** auditoria de conteúdo pós-criação (Protocolo Universal) + scan SkillSpector SAFE (score 0) — removido caractere invisível (soft hyphen U+00AD) que quebrava a palavra "prazo" nos Critérios de aceite; completude do skill mode confirmada. Scan SkillSpector SAFE.
- **v1.1 → TESTED (2026-12-09) — Registro de homologação:** primeiro uso real executado pelo procedimento desta skill, com desenho de teste registrado antes da conferência e QC item a item: classificação dos 10 itens reais de 2026-12-09 em INTERROMPE/ESPERA/SILÊNCIO com critério por item, coerente com as entregas e supressões reais do dia. Evidência completa: `~/workspace/hades-10-skills-pessoais/testes/filtro-de-atencao/REPORT.md`.
- **v1.2 (2026-12-10):** poda de descrição (≤500), lições do teste real incorporadas, fronteiras delimitadas.
