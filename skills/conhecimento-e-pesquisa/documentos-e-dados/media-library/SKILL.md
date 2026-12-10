---
name: media-library
description: "Find, search, and retrieve the user's photos from Jarvis uploaded library or connected device galleries using media-library CLI and device photo tools. Use when the user asks to find, show, identify, date, or locate a personal photo."
type: workflow
lifecycle: active
---

# Media Library

## When to use
- User asks to find, show, identify, date, or locate a personal photo.
- Searching uploaded library or connected device photo galleries.
- Need richer descriptions, GPS, or metadata from photos.

## When NOT to use
- General image generation or external web image search.
- When the request is not about the user's own photos.

## Purpose
Find the user's photos in Jarvis's uploaded library or a connected device gallery. The media-library CLI covers uploaded photos only.

## Device Photos

Search connected galleries for explicit gallery requests, or when uploaded or attached images are insufficient for a personal photo request.

1. **Discover.** Call `device.list`, then `device.describe`. Choose a reachable device advertising `photos.search` in `commands`: user-named first, then `is_request_origin`, then another phone. Clarify ambiguity.
2. **Search.** Invoke `photos.search`, narrowing with its advertised filters; albums mean folders. Respect permission denial and retry after required setup succeeds. Follow pagination and report incomplete coverage rather than claiming no matches.
3. **Upload.** Search returns metadata. For viewing or comparison, upload a shortlist using the advertised commands. Wait for completion and account for partial failures; acceptance is not completion.
4. **Locate.** After completion, run `/opt/hatch/bin/media-library recent --limit 20` for paths/IDs. Match capture dates, filenames, and GPS against device results; use `get` for details and date/GPS searches for older or already-uploaded photos. Filenames or recency alone cannot prove identity. Read confidently matched images; report uncertainty rather than guessing paths.

## Tooling
Use `exec` to run `/opt/hatch/bin/media-library <subcommand> [options]` for uploaded photos.

Subcommands:
- `stats` — library overview (total count, date range, description status)
- `search [--query "<terms>"] [--after YYYY-MM-DD] [--before YYYY-MM-DD] [--lat <f64>] [--long <f64>] [--radius <km>] [--has-gps] [--path <prefix>] [--limit N]` — when `--query` is present, FTS ranked by BM25; otherwise structured filtering sorted by taken date
- `recent [--limit N]` — latest uploads by upload time (default 20, max 50)
- `scan [--ids <id1,id2,...>] [--query "<terms>"] [--after YYYY-MM-DD] [--before YYYY-MM-DD] [--limit N]` — richer summaries with full descriptions; requires at least one narrowing option
- `get <media_id>` — full detail for one photo (JSON)

Output contract:
- `stats`: plain text with `Total photos`, `Date range`, and description status counts.
- `search` / `recent`: compact lines with media_id, path, date, location, summary.
- `scan`: text blocks with summary and detail.
- `get`: full JSON including description nested fields.

The `path` field in results is relative to the home directory.

## Operating Rules

1. **Workflow.** `stats` on first use → `search` or `recent` → `scan` for richer detail on candidates → `get` for full info → `read` the image only if the user wants to see it or the description is insufficient. Most queries can be answered from descriptions alone.
2. **Stats interpretation.** If total is 0, the uploaded library is empty or not set up yet — mention this briefly and check a connected device gallery. If total is low (under ~20), note the library is small. If many are pending, text search will miss undescribed items — prefer `recent` or date-filtered searches.
3. **Opportunistic vs primary use.** Quick probe with `stats` + `search`/`recent` when it may help; iterate harder when the user explicitly asks to find/show a photo.
4. **Uploaded-library searches are cheap local PostgreSQL lookups.** Run many queries with different terms/filters as needed.
5. **FTS semantics.** Bare terms are implicit OR, ranked by BM25. Use AND, date, or GPS to narrow.
6. **Start with the user's words**, not guessed content. Broaden only after direct queries fail.
7. **Location.** City/county names work in search. For GPS proximity, geocode then use `--lat/--long/--radius`.
8. **People.** Use physical descriptions, not names.
9. **Memory.** Cross-reference memory for dates and locations.
10. **When finding a specific photo**, show what you found and confirm it's the right one.

## Available connectors
- This skill uses native tools and does not require an account connector.
- Use muse.connector_search to find other connectors and muse.skill_search to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with Custom Connectors and MCPs, or build a custom connector.

## Verification checklist
- [ ] stats run to understand library state
- [ ] Search used user's terms first; broadened only if needed
- [ ] Device gallery searched when uploaded library insufficient
- [ ] Matches confirmed with metadata/GPS/date, not assumed by filename
- [ ] Uncertainty reported rather than guessed paths
- [ ] Image read only when description insufficient or user requests view
