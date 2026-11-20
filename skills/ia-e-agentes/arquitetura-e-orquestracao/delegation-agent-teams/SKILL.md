# SKILL-SL-051 — Delegation & Agent Teams

- **ID:** SKILL-SL-051
- **Fonte:** Skills Library (Hermes) — manual local `Delegation & Agent Teams`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Capacita a delegar trabalho a agentes (e aceitar delegação) com escopo explícito e verificável: classificar a tarefa por reversibilidade, escrever um brief limitado e precificado, definir o método de verificação antes do trabalho, verificar a entrega por evidência, registrar o resultado, revisar as cercas (caps/escopos) e converter falhas verificadas em melhorias do template de brief.

## Quando usar (gatilho)
- Trabalho será executado por outro agente ou subagente em nome do principal.
- Uma tarefa envolve publicar, pagar, deletar, enviar externamente ou outro ato irreversível.
- Um lote de unidades similares será delegado em paralelo.
- É preciso auditar trabalho produzido por outro agente (cross-audit sobre a obra, não sobre o log).

## Entradas
- Tarefa a delegar e sua classificação: reversível/interna, reversível/externa ou irreversível.
- Contexto estritamente need-to-know que a tarefa toca (não a conversa inteira).
- Limites e caps (dinheiro, volume, rate), formato da entrega, condições de parada e evidência de conclusão esperada.
- Método de verificação definido antes do início.

## Procedimento
1. **Classify the task.** Reversible/internal, reversible/external, or irreversible. The class decides the approval route before any work starts.
2. **Write the delegation brief.** Task, context the delegate needs (and only that), scope limits, caps, deliverable format, stop conditions, and what evidence of completion looks like.
3. **Set the verification method in advance.** Re-read the output, run the tests, open the published post, reconcile against the source system. If no verification method exists, the task is not ready to delegate.
4. **Let the delegate work; do not hover.** Intervene on stop conditions and blockers, not on style. Mid-task steering is reserved for errors that would propagate.
5. **Verify on delivery.** Check the work product against the brief yourself or via a cross-audit; only verified results are reported upward, with failures and gaps stated plainly.
6. **Close the loop.** Record the outcome where the team keeps its memory (status docs, history log), including what failed.
7. **Review the fences periodically.** Caps and scopes that were right for a test are wrong for production in both directions; adjust them as trust is earned by verified deliveries.
8. **Debrief failures into the brief template, not into blame.** Every verified failure answers: what would the brief have needed to say — a limit, a stop condition, a context item, a verification method — for this failure to be impossible or caught earlier? Add that line to the template.
9. **Run one item first in any batch delegation.** When delegating many similar units, the first unit goes end to end — brief, execution, verification — before the rest are released.

## Saídas
- Brief de delegação escrito e limitado.
- Entrega verificada por evidência (artefato re-checado), com falhas e lacunas declaradas.
- Registro do resultado na memória compartilhada da equipe e, quando aplicável, novas linhas no template de brief.

## Ferramentas/permissões
nenhuma ferramenta específica — conhecimento procedimental. Autoridade é concedida por classe de ação, não por agente: interno+reversível o agente decide; externo+reversível o agente age, verifica e reporta; externo+irreversível (publicar, pagar, deletar, enviar) exige aprovação prévia de Felipe; credenciais e movimento de dinheiro ficam só na camada de plataforma.

## Limites
- Delegação move o trabalho, nunca a accountability: o delegante assume o erro do delegado no reporte para cima.
- Profundidade de delegação é finita — no portfólio, no máximo dois níveis; além disso, re-brief a partir da fonte original.
- Silêncio não é status: sinais de check-in/conclusão são definidos no brief e um sinal perdido é tratado como achado a investigar.
- Auditor da mesma família de modelo que o autor é uma checagem mais fraca e deve ser rotulado como tal.
- Conflitos entre regras permanentes e brief não são resolvidos silenciosamente pelo delegado: sobem ao delegante com os dois textos citados.

## Critério de pronto/teste
- Task classified by reversibility before delegating
- Brief written: task, context, limits, caps, deliverable, stop conditions
- Irreversible steps routed to Felipe's approval, no exceptions
- Verification method defined before work starts
- Delegate's output checked against evidence, not taken on report
- Failures and gaps reported upward plainly, owned by the delegator
- Outcome recorded in the team's shared memory
- Caps and scopes reviewed after each completed round
- Brief contains only need-to-know context; no unrelated personal or financial detail
- Delegation depth within the operation's maximum; deeper work re-briefed from source
- Check-in/completion signals defined; a missed signal treated as a finding
- Batch delegations piloted on one unit before the rest are released
- Verified failures converted into new brief-template lines
