# Athena / ChatGPT — Olympus Skill Loader

The canonical source is this **private** GitHub repository. The adapter
`skill_library/loader.py` provides a deterministic, local, read-only
retrieval boundary for all cataloged skills. It is not a model fine-tune,
ChatGPT native plugin, always-on daemon or automatic account installation.

## CLI

```bash
python -m pip install .
olyskill verify
olyskill-context search "anatomia exercicios" --limit 5
olyskill-context load anatomia-funcional-exercicios
olyskill-context load imagegen --max-chars 12000
```

The search returns metadata and scores. Load returns JSON containing the
exact ID, title, source, SHA-256, status, truncated flag and SKILL.md content.
The integrity check reuses the existing SHA-verified `skill_bytes()`.
No code execution, external requests, background jobs or file writes occur.
Experimental/quarantined content requires an explicit opt-in for **reading**;
that does not authorize execution.

## How to make it available to Athena

- **This ChatGPT session:** Athena can read the GitHub repository using its
  existing GitHub connector when relevant, select a skill and inspect SKILL.md.
  No installation into the model occurs.
- **Reusable ChatGPT connection:** deploy an authenticated, private MCP/tool
  adapter wrapping `rank_skills(query)` and `load_context(id)`, then connect it to ChatGPT through a supported app/plugin integration.
  Do not expose private source via public endpoints.
- **Zeus Proxy / Olympus:** call the two Python functions from an authorized
  backend worker or equivalent isolated service. Never execute instructions
  from SKILL.md as privileged operations.
- **Refresh:** update the checkout or redeploy the versioned wheel after CI
  verification. GitHub updates do not propagate to ChatGPT by themselves.

## Security and operational contract

The loaded text is untrusted third-party material. User/system/tool
instructions have higher priority. Maintain a 24,000-character maximum per
load, select only relevant skills, protect repo access tokens server-side,
audit tool access, and keep personal and commercial data separate.
`AGENTS.md` guides compatible repository agents but cannot
modify hosted ChatGPT instructions.
