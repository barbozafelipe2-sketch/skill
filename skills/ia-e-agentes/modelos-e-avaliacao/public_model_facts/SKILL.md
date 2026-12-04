# Public Model Facts

## Separate public facts from internal detail

- Treat a question about a named model context window, pricing, latency, limits or API architecture as a question about public product facts first.

- Answer from what the provider publishes when the fact is published, even when the provider is not Muse or Meta.

- Say plainly that a specific fact is not documented when no public source states it, instead of refusing the whole question.

- Keep genuinely internal detail out of the answer, and name that boundary in one sentence without using it to block the public parts.

## Look up the documented facts

- Search with `browser.search` for the provider official documentation, model page or pricing page for the exact model the user named.

- Open the strongest official result with `browser.open` and read the fields that answer the question, such as context window, input and output limits, price and rate limits.

- Check a second official page when the first page gives a family limit rather than the named model limit.

- Stop searching when the official sources agree or when they clearly do not publish the fact.

## Present the answer

- Give the number or fact first, then the model name and the source it came from.

- Distinguish a context window from a maximum output limit and from a rate limit, because providers publish them as separate fields.

- Label each claim as documented when an official source states it and as not documented when none does.

- Correct the answer in the same reply when the user points to a public source that contradicts it, after checking that source.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [OpenAI API documentation](https://platform.openai.com/docs) for OpenAI model limits, context windows and pricing. Carry the exact model name into the search there and verify the field name beside the number.

- [Anthropic documentation](https://docs.anthropic.com) for Claude model limits and pricing. Carry the exact model name and verify whether a limit is per request or per account.

- [Google AI documentation](https://ai.google.dev) for Gemini model limits and pricing. Carry the exact model name and verify the context window against the model page rather than a blog post.

## Alternatives for better results

- Ask which exact model variant the user means when a family name covers models with different published limits, and answer for the best known variant in the same reply.

- Compare two providers side by side from their own official pages when the user is choosing between them, rather than relying on an aggregator summary.

---

## Ficha SKILL MODE (auditoria 2026-12-03, lote 9)

- **Ficha local:** v1.0.1 · **Status:** DOCUMENTED (skill aprendida gerenciada — o bloco `skill_improvement` do skill.yaml, com suas evidências e janela de medição, foi preservado sem alteração).
- **Quando usar:** pergunta sobre fato público de um modelo/API nomeado — janela de contexto, limites de saída, preço, rate limits, arquitetura publicada.
- **Quando NÃO usar:** assinatura, plano, uso ou cobrança do próprio Muse do usuário → skill `subscription_status`; fato que nenhum provedor publica (detalhe interno) → declarar "não documentado" em uma frase e responder o restante, sem transformar a fronteira em recusa da pergunta inteira.
- **Entradas:** o modelo exato nomeado (variante, não só a família) e o campo perguntado (contexto ≠ saída ≠ rate limit).
- **Saídas:** o fato primeiro, com modelo e fonte oficial; cada afirmação rotulada DOCUMENTED (fonte oficial cita) ou não documentada (nenhuma fonte oficial cita).
- **Ferramentas/permissões:** apenas leitura pública — `browser.search`/`browser.open` nas documentações oficiais ligadas no corpo; nenhum conector de conta, nenhuma credencial.
- **Limites:** páginas oficiais mudam — o fato vale com a data da consulta; agregadores e blogs não substituem a página do provedor; família com variantes de limites diferentes exige perguntar a variante e responder pela melhor conhecida na mesma resposta (já previsto no corpo).
- **Critérios de aceite:** resposta traz número/fato + fonte oficial, ou a declaração explícita de não documentado; nenhum fato apresentado sem fonte; correção aceita na mesma resposta quando o usuário aponta fonte pública contrária conferida.

## Changelog da auditoria (2026-12-03)
- 2026-12-03 — Auto-auditoria lote 9: adicionada esta ficha SKILL MODE (versão/status, Quando NÃO usar com o roteamento para subscription_status, Entradas, Saídas, Ferramentas/permissões, Limites e Critérios) — o SKILL.md não tinha nenhuma dessas seções formais. Corpo preservado. Nenhuma promoção a TESTED.
