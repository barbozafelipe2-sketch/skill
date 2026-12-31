---
name: media-library
description: "Find, search and retrieve the user's photos from the Jarvis uploaded library or connected device galleries using the media-library CLI and device photo tools. Use when the user asks to find, show, identify, date or locate a personal photo. Triggers: 'find my photo of', 'show the picture from', 'when was this photo taken', 'locate the image', 'search my gallery'."
type: workflow
lifecycle: active
version: 1.2
---

# Media Library

Search the user's own photos. Prefer descriptions and metadata over reading images. Confirm identity with date, GPS and content, never with filename alone. Report uncertainty.

## When to use
- User asks to find, show, identify, date or locate a personal photo.
- Searching the uploaded library or connected device photo galleries.
- Need richer descriptions, GPS or metadata from photos.

## When NOT to use
- General image generation or external web image search.
- Requests that are not about the user's own photos.

## Purpose
Locate photos in Jarvis's uploaded library or a connected device gallery. The media-library CLI covers uploaded photos only.

## Device Photos
1. Discover: call `device.list` then `device.describe`. Prefer user-named, then `is_request_origin`, then any phone advertising `photos.search`. Clarify ambiguity.
2. Search: invoke `photos.search` with its advertised filters. Respect permission denial. Follow pagination and report incomplete coverage rather than claiming no matches.
3. Upload: search returns metadata. For viewing or comparison, upload a shortlist and wait for completion. Account for partial failures.
4. Locate: after completion, run `/opt/hatch/bin/media-library recent --limit 20`. Match capture dates, filenames and GPS. Use `get` for details. Never assume identity from filename or recency alone.

## Tooling
Run `/opt/hatch/bin/media-library <subcommand> [options]` via `exec` for uploaded photos.

- `stats` — library overview
- `search [--query "<terms>"] [--after YYYY-MM-DD] [--before YYYY-MM-DD] [--lat] [--long] [--radius] [--has-gps] [--path] [--limit]`
- `recent [--limit N]`
- `scan` (requires at least one narrowing option)
- `get <media_id>` — full JSON

Paths are relative to the home directory.

## Operating Rules
1. Workflow: `stats` → `search` or `recent` → `scan` for candidates → `get` → `read` the image only if the user wants to see it or the description is insufficient.
2. If total is 0, note the library is empty and check a connected device. If many items are pending description, prefer date or recent filters.
3. Start with the user's words. Broaden only after direct queries fail.
4. Use physical descriptions, not names, for people. Cross-reference memory for dates and locations.
5. When locating a specific photo, show what was found and confirm it is the right one.

## Verification checklist
- [ ] stats run to understand library state
- [ ] Search used user's terms first; broadened only if needed
- [ ] Device gallery searched when uploaded library insufficient
- [ ] Matches confirmed with metadata/GPS/date, not assumed by filename
- [ ] Uncertainty reported rather than guessed paths
- [ ] Image read only when description insufficient or user requests view

## Armadilhas comuns
- Assumir identidade de foto apenas por nome de arquivo ou recência.
- Não reportar cobertura incompleta em buscas de dispositivo.
- Ler imagem desnecessariamente quando metadados/descrição bastam.
- Ignorar permissão negada ou biblioteca vazia.
- Usar nomes de pessoas em vez de descrições físicas.

## Changelog
- 1.2 (2026-12-31): Adicionada seção Armadilhas comuns; version e triggers expandidos. Procedimento e checklist preservados.
- 1.1: Estrutura inicial sólida com regras de confirmação e workflow CLI.
