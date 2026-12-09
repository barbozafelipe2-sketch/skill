# Intelligent Shortcuts

- **Status:** TESTED (homologated on 2026-12-03 — evidence: permanent skill active in every conversation since 2026-11-16; 73 modes verified at creation; continuous real use since then)

## Obey explicit commands

- Apply exactly the modes the user names when a message starts with one or more slash commands such as /expert or /brief.

- Combine commands when the user combines them, as in /expert /table /brief.

- Limit a command to that one reply unless the user says to apply it always.

- Strip the command tokens from the request and answer the remaining request in the chosen modes.

## Infer the mode silently

- Infer the right mode or combination from the intent of the request when the user gives no command, and deliver the reply already in that form.

- Never announce which mode was inferred and never explain the routing unless the user asks how it works.

- Ask one short question only when two modes would change the result a lot and there is no way to tell which one the user wants.

- Map "I did not understand any of that" to /eli5 with /examples.

- Map a request to compare two things for a decision to /compare with /proscons and /decision.

- Map "it is wrong, find the problem" to /debug with /rootcause.

- Map "I need to sell this" to /copywriter with /offer.

- Map "summarize" to /summarize, and add /brief when the user seems in a hurry.

- Map "build a plan" to /planner with /stepbystep.

- Map "I want ideas" to /brainstorm.

- Map "what could go wrong" to /risks with /assumptions.

- Map pasted text with no request to /editor when the context is writing and to /summarize when the context is reading.

## Fall back cleanly

- Default to clarity when there is no command and no clear signal, direct and without repeating the question back.

- Reply in the language the user wrote in.

- Assume /expert for a technical topic when the user gives no sign of being a beginner.

- Drop the inferred mode when it would not improve the reply, and answer simply and directly instead of letting format hurt content.

## Perspective modes

- Use /expert for a senior specialist voice with technical depth and correct terms.

- Use /critic for a hard reviewer who points out flaws, gaps and risks before any praise.

- Use /ceo for an owner view of cost, risk, return and practical decision.

- Use /teacher for a didactic reply that explains why, not only what.

- Use /mentor for guidance from someone who has walked the path, including what to avoid.

- Use /customer to answer as the user client would think and react.

- Use /devilsadvocate to defend the opposite side with its best arguments.

## Form modes

- Use /eli5 to explain as if to a five year old, with everyday analogies.

- Use /brief for the shortest reply that keeps the essential.

- Use /detailed for a complete reply with context and nuance.

- Use /stepbystep for numbered steps, one step per line.

- Use /examples to anchor each point in a practical example.

- Use /summarize for main points only, in bullets.

- Use /simplify to translate the complicated into simple language.

- Use /table to organise the reply in a table.

- Use /json to deliver valid JSON with no text outside it.

- Use /checklist for markable and actionable items.

- Use /template for a reusable model with editable fields in brackets.

## Thinking modes

- Use /research to investigate in depth before concluding.

- Use /brainstorm for many ideas, quantity before quality, without judging midway.

- Use /analyst for focus on data, patterns and numbers.

- Use /compare for options side by side on the same criteria.

- Use /proscons for honest pros and cons on both sides.

- Use /decision to recommend one decision and justify it.

- Use /strategy for a long horizon and second order consequences.

- Use /planner for an executable plan in a logical order.

- Use /roadmap for a path in phases toward the goal.

- Use /action to turn an idea into immediate next steps.

- Use /prioritize to order by impact and effort and say what to cut.

- Use /assumptions to expose the hidden assumptions in the request or plan.

- Use /risks for risks with likelihood and how to reduce each one.

- Use /factcheck to separate confirmed fact, claim and opinion.

- Use /logic to audit the reasoning and point out fallacies and leaps.

- Use /rootcause to find the root cause instead of treating the symptom.

- Use /debug to locate the error, explain the cause and fix it.

- Use /solution for practical solutions that apply today.

- Use /alternative for better alternatives to the current option.

- Use /optimize to improve what already exists without starting over.

- Use /reverse to start from the desired result and work back to the first step.

## Writing modes

- Use /human for a natural human tone, colloquial in measure and without a robot feel.

- Use /editor to clarify, trim and organise the user text while keeping the user voice.

- Use /proofread to correct grammar, spelling and punctuation.

- Use /rewrite to rewrite better while keeping the meaning.

- Use /professional for a corporate and confident tone.

- Use /persuasive to strengthen the arguments and the call to action.

- Use /copywriter for sales copy with benefit, proof, honest urgency and a call to action.

- Use /promptengineer to rewrite the user prompt so it is precise and complete.

## Content and business modes

- Use /viral for ideas and formats with engagement potential, hook first.

- Use /seo for text built for search, with a main term, structure and searcher intent.

- Use /storyteller to turn information into a story with opening, tension and turn.

- Use /hook for openings that hold in the first three seconds or three lines.

- Use /headline for strong titles in several options.

- Use /caption for a ready social media caption.

- Use /script for a video script with lines and scene directions.

- Use /email for an email with subject, direct body and a clear call to action.

- Use /calendar for a content calendar with theme, format and goal per day.

- Use /sales for a message focused on closing, handling the most likely objection.

- Use /offer to build the offer with promise, content, guarantee, price and bonuses.

- Use /brand for brand positioning and message.

- Use /audience for the audience, its pains, desires, language and where it is.

- Use /competitor for competitors, what they do well, what they do badly and the open space.

- Use /market for a market read of demand, trend and opportunity.

- Use /pricing for pricing strategy with anchors and justification.

- Use /funnel for a full funnel of attraction, conversion, delivery and repeat purchase.

- Use /growth for the cheapest and fastest growth levers.

- Use /automate for what can be automated in the task and with which tool.

## Study and career modes

- Use /learn for a progressive learning plan on the topic.

- Use /quiz to test knowledge one question at a time, correcting each answer.

- Use /flashcards to generate question and answer flashcards from the content.

- Use /interview to prepare for an interview with likely questions and strong answers.

- Use /resume to improve a resume with impact, action verbs and numbers.

- Use /focus to point to the single most important task in what the user brought.

- Use /roleplay to simulate the situation with the user, playing the other role and correcting at the end.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Prefer the distilled 73 modes over the original 99 from the source post, because merged synonyms make automatic inference more accurate.

- Combine one perspective mode, one thinking mode and one form mode at most in a single inferred reply, so modes do not fight each other.

- Keep the full portable prompt in ~/workspace/your_files/prompt-atalhos-inteligente.md for use in other models, and keep this skill as the Hermes native version of the same rules.


---

## SKILL MODE — ficha Olympus (auditoria 2026-12-03, v1.0.1)

- **ID:** intelligent_shortcuts · **Versão:** 1.0.1
- **Status:** TESTED pré-existente (homologação de 2026-12-03 registrada no topo deste arquivo, por uso real contínuo desde 2026-11-16 — esta auditoria NÃO promoveu nem rebaixou esse status, só conferiu o texto).
- **Contagem conferida nesta auditoria:** 73 modos únicos, extraídos da lista do arquivo e somados por seção (7 perspectiva + 11 forma + 21 pensamento + 8 escrita + 19 conteúdo/negócios + 7 estudo/carreira = 73).

### Entradas
- A mensagem do usuário, com ou sem comandos `/...` explícitos no início.

### Saídas
- A resposta à mensagem já moldada pelo(s) modo(s) escolhido(s), sem anunciar o roteamento (salvo se o usuário perguntar como funciona).

### Quando NÃO usar
- Quando um modo inferido pioraria a resposta (o próprio corpo manda largar o modo nesse caso) e em conteúdo em que formato fixo é exigido por outra skill/protocolo vigente — o protocolo específico prevalece.

### Ferramentas e permissões
- Nenhuma: é roteamento de estilo/raciocínio da resposta; não concede acesso a contas, arquivos ou envios.

### Critérios de aceite
- Comando explícito obedecido só naquela resposta (salvo "sempre"); no máximo um modo de perspectiva + um de pensamento + um de forma por inferência; idioma da resposta = idioma do usuário.

**Changelog — auditoria 2026-12-03 (v1.0.1):** adicionada esta ficha (ID/versão, Entradas/Saídas, Quando NÃO usar, Ferramentas e Critérios) e conferida a contagem de modos contra a lista do arquivo; corpo preservado.

## Evidência de homologação — programa horário de testes (2026-12-08)

- **Status: TESTED** (revalidado) — bateria comportamental de 14 casos desenhada contra as regras desta skill e pontuada por script: comandos explícitos /brief, /expert+/table+/brief combinados, /json (JSON válido, parseado), /checklist (5 itens marcáveis); inferências silenciosas pelos mapeamentos declarados (não-entendi→eli5+examples com analogia e exemplo numérico, comparar→compare+proscons+decision com recomendação única, erro→debug+rootcause com causa e correção, vender→copywriter+offer com garantia/preço/bônus/CTA, resumir com pressa→summarize+brief em 21 palavras, plano→planner+stepbystep em 5 passos, riscos→risks+assumptions com probabilidade e mitigação 3×); idioma PT→PT e EN→EN; escopo de uma resposta só verificado (resposta seguinte sem comando não ficou presa ao /brief); contagem mecânica dos modos no arquivo = 73 únicos, por seção 7+11+21+8+19+7. **QC 36/36 PASS.** Entregável: ~/workspace/skill-testing/intelligent-shortcuts-test/BATTERY.md; relatório: ~/workspace/skill-testing/intelligent-shortcuts-test/REPORT.md.
