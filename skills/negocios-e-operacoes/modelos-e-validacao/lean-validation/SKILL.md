# SKILL-SL-049 — Lean Validation

- **ID:** SKILL-SL-049
- **Fonte:** Skills Library (Hermes) — manual local "Lean Validation"
- **Versão:** 1.0.1
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Propósito
Keep a portfolio of ventures honest by running every initiative as a falsifiable experiment: name the riskiest assumption, write a hypothesis card with metric, threshold, checkpoint date, and decision rule, build the smallest test that produces a real behavioural signal, and decide persevere / pivot / kill on the record at the checkpoint.

## Quando usar (gatilho)
- A new venture, format, channel, price, or offer is proposed and needs validation before scaling
- A pilot (e.g., a 90-day channel pilot, private format tests) is being designed or reviewed
- Deciding whether to continue, change, or stop an initiative
- Ordering the portfolio's test queue or reviewing accumulated untested assumptions

## Quando NÃO usar

- Com limiar definido depois de ver o resultado — teste que não pode falhar é marketing, não validação.
- Validando oferta paga com elogio, like ou contagem de seguidores — comportamento (o segundo pagamento) é o sinal; opinião não valida.
- Testando formato, preço, canal e audiência ao mesmo tempo — um experimento ensina uma coisa só.
- Redesenhando no meio do teste — julga-se no checkpoint; exceção só pra artefato quebrado, com o fix logado e a janela de medição reiniciada.

## Entradas
- The venture and its assumption stack (assumptions whose falsity would kill, shrink, or limp it)
- The cheapest artefact that can produce a behavioural signal (private format test, pilot episode, proof copy)
- A metric source decided in advance (platform analytics, payment records, retention cohorts) and a baseline where one exists
- Felipe's approval bandwidth and the cap on simultaneous experiments

## Saídas
- A hypothesis card per experiment (assumption, artefact, metric, threshold, checkpoint, pass/fail actions)
- An experiment log: date started, hypothesis, artefact, metric, threshold, actual, decision
- A checkpoint decision record per test, with pivots issued as new cards and the assumption stack kept as the validation-debt register

## Procedimento
1. Name the riskiest assumption: the one assumption whose falsity ends the venture; test that one first.
2. Write the hypothesis card: assumption, test artefact, metric, threshold, checkpoint date, decision rule (if metric ≥ threshold → persevere/scale; if below → pivot or kill).
3. Build the smallest test: private before public where possible (test formats on unlisted videos, order one physical proof, show the pilot to a small real audience); keep spend proportional to uncertainty.
4. Instrument before you run: decide exactly where the metric comes from and capture a baseline if one exists.
5. Run to the checkpoint — no mid-test redesign: note observations, but judge at the scheduled point. Exception: if the artefact itself is broken (a file that won't play, a checkout that errors), fix the breakage, log it with the date, and restart the measurement window if the breakage plausibly consumed results.
6. Decide on the record: at the checkpoint, compare actuals to the pre-written threshold and record the decision (persevere / pivot / kill) with its numbers.
7. Feed the learning forward: a pivot names what changes and what stays; a kill frees budget and attention for the next hypothesis in the portfolio queue.
8. Write the pivot as a new hypothesis card, not an edit to the old one: the old card stays in the log with its result as the evidence the pivot is based on.
9. Cap the portfolio's simultaneous experiments: queue hypotheses, run the highest uncertainty × cost first, and let finished tests release their slot.

## Ferramentas/permissões
- Nenhuma ferramenta específica — conhecimento procedimental (metric sources are the platforms' own analytics and payment records, decided per test)

## Limites e riscos
- A test that cannot fail is marketing, not validation: thresholds are set before the test, never after seeing results
- Behaviour beats opinion: compliments, likes, and follower counts are not validation of a paid offer; a second payment is close to proof
- One experiment teaches one thing: a pilot testing format, price, channel, and audience at once produces an uninterpretable result
- Small samples demand bigger effects: at pilot scale, a metric near the threshold is a tie — resolve ties by running longer or choosing the cheaper option, never by rounding up
- Some decisions are cheap and reversible and don't deserve a formal test; one-way doors (a channel name, an imprint, a price ladder's first rung) deserve the full card treatment
- Validation has a shelf life: a passed test describes the audience, offer, and moment in which it ran; a launch long after the test re-opens the cheapest decisive step
- Hypothesis: the specific thresholds chosen for each pilot are reasoned starting points, not yet calibrated — the first completed pilot's actuals calibrate the next one

## Critérios de aceite
- Riskiest assumption identified and named in one sentence
- Hypothesis card written: metric, threshold, checkpoint date, decision rule
- Test artefact is the smallest version that produces a behavioural signal
- Test runs privately or at pilot scale before any public commitment
- Metric source decided and baseline captured where one exists
- No redesign mid-test; observations logged separately
- Decision recorded at the checkpoint with actual numbers
- Test queue ordered by uncertainty × cost of being wrong
- Expected effect sized to the sample (small test, large signal — near-threshold counts as a tie)
- Broken-artefact fixes logged with dates; measurement window restarted when needed
- Pivots written as new hypothesis cards; original cards and thresholds never edited
- Simultaneous experiments capped so pilots don't contaminate each other

## Evidências e testes
- Nenhum teste foi executado nesta auditoria; o status permanece DOCUMENTED.
- Os casos e critérios acima são propostos pelo manual de origem, não executados.
