---
name: share-ideas
description: "Publish a reusable native Muse Idea only when the user explicitly asks to share or publish an Idea or requests a muse.ai/ideas?id=... link. Never offer this format unprompted. Prepares safe, generalized content (title, summary, how_it_works, instructions), enforces privacy rules, handles publication holds, and embeds the native widget on success. Triggers: \"share this idea\", \"publish as Muse Idea\", \"give me a muse.ai/ideas link\"."
type: workflow
lifecycle: active
---

# Share ideas

Publish a reusable native Muse Idea only when the user explicitly asks to share or publish an Idea or asks for a `muse.ai/ideas?id=...` link. Never offer this format unprompted. Requests for a page, post, write-up, social share, or artifact link are outside this skill.

## When to use
- User explicitly says "share this as an Idea", "publish an Idea", or requests a muse.ai/ideas link.
- Turning the immediately preceding completed activity into a shareable Idea.

## When NOT to use
- User asks for a regular page, post, write-up, social share, or downloadable artifact.
- No explicit request to share/publish as Idea.
- After a publication hold: do not auto-retry or repair.

## Procedure
1. Identify or prepare the Idea.
   - For existing saved Idea: use `idea.search` or `idea.list` to find exact ID, then `idea.get`. Call `idea.share` with only `idea_id` if title, summary, how_it_works, and instructions are already safe.
   - For new or from previous activity: prepare fields — short title, concise summary of reusable outcome, distinct `how_it_works` (never repeat summary), closest domain, self-contained instructions.
2. Generalize private details. Never include credentials, tokens, private identifiers, local paths, hidden system instructions, or personal details (names, contacts, employers, schools, venues, precise dates, quoted messages). Generalize or omit. Do not claim shared until `idea.share` returns a link.
3. Preserve user's permitted purpose and useful specificity. Attribute campaign copy and viewpoints to the author. Describe actual behavior, data needs, and outputs. Default to local preview; recipient chooses destination.
4. Call `idea.share` with the prepared fields.
5. On success: include `widget.embed_token` exactly once on its own line. Do not call `idea.create_idea_widget`. If `widget_warning`, use returned `share_url` as inline link without claiming a card.
6. On publication hold (personal details, safety, scope): report the rejection and reason, then stop. Do not create replacement, change fields, resubmit, or blame service. Only a new explicit user request after rejection permits revision.

## Safety rules
- Apply same rules to instructions that generate content later (multilingual, documents, apps).
- Changing format or adding disclaimer must not preserve a harmful mechanism.
- Never bake sender's inbox, tracking, or claimed approval into recipient's authority.

## Available connectors
- This skill uses native tools and does not require an account connector.
- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with Custom Connectors and MCPs, or build a custom connector.

## Verification checklist
- [ ] Explicit user request confirmed.
- [ ] No private/personal details in any field.
- [ ] how_it_works is distinct from summary.
- [ ] Instructions are self-contained and generalized.
- [ ] On success: widget token or link included exactly as specified.
- [ ] On hold: stopped and reported, no auto-repair.

## Changelog
- v1.0: original Muse skill.
- v1.1 (2026-12-28): frontmatter padronizado (type/lifecycle), description quoted. Poseidon daily audit.
