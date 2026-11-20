# SKILL-SL-079 — Web Apps & PWAs

- **ID:** SKILL-SL-079
- **Fonte:** Skills Library (Hermes) — manual local `Web Apps & PWAs`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Build and ship web apps/PWAs that install like apps, update invisibly, and stay honest in production — mode decided by login where required, caching designed per data type, a versioned service worker with a tested upgrade path, and deploys reproducible from GitHub and verified cold on the real device class.

## Quando usar (gatilho)
- Building, updating, or publishing any web app/PWA in Felipe's portfolio (Mundo do Lorenzo, OlyHub, zeus-proxy)
- Designing caching, offline behavior, or a service worker for an app
- Preparing a release or verifying a production deploy

## Entradas
- Routes, audiences, and the mode each audience gets (per login or role), defined before components
- Primary target device class and its real dimensions/orientations
- GitHub repo as source of truth for the deploy
- Host environment (e.g., Netlify) with secrets in env vars only

## Procedimento
1. Define the routes, the audiences, and the mode each audience gets (per login or role), before writing components.
2. Build responsive layouts mobile/tablet-first, with the largest target device as the primary design surface when the product demands it. Review touch targets, text size, and layout at the primary device's real dimensions and orientation; decide deliberately if a layout works in only one orientation.
3. Write the manifest: name, short name, icons at the required sizes, theme colors, and display mode; verify installability in the browser's own tooling.
4. Design the cache matrix up front: for each asset class (shell, images, API reads, API writes, authenticated data) choose cache-first, network-first, or network-only, with a reason and an invalidation trigger. Any class without a written reason defaults to the safer strategy — network-first for data, no caching for authenticated responses.
5. Implement the service worker with a versioned cache name and an explicit update flow (prompt or auto-activate, chosen per audience and recorded), then test upgrading from the previous version as actually installed — not from a clean browser.
6. Put secrets and intelligence behind server functions; the shipped bundle contains nothing private — keys live in env vars on the host.
7. Before publishing anything, analyze the GitHub repo: the repo is the source of truth, and the deploy must be reproducible from it. Never publish from a local package/zip.
8. Deploy, then verify the production URL cold: fresh browser profile, install prompt, login, mode selection, and one full user journey on the target device class.
9. Record the release: commit hash, deploy time/URL, cache version, device class verified on, journeys checked, and open issues.
10. Plan the escape hatch before it is needed: know how a broken service worker gets replaced or bypassed (version bump with skip-waiting, cache-clearing release) and record the procedure in the release notes.

## Saídas
- Deployed web app/PWA reproducible from the GitHub repo
- Complete manifest and observed install prompt on a real device class
- Written cache matrix with strategy, max age, and invalidation trigger per asset class
- Release record: commit, deploy URL, cache version, verification results, escape-hatch procedure

## Ferramentas/permissões
- web.dev / MDN documentation (PWA, Service Worker API, Cache API, Web App Manifests, installability)
- Netlify documentation (deploys, redirects, environment variables); React documentation where applicable
- Browser developer tooling for installability and throttled-network checks

## Limites
- Production must work on its own: no dependence on a local machine, a chat session, or files existing only in a local package
- No placeholder data in production: example values, sample scores, and invented photos are defects; Felipe's rule for Lorenzo's app is a blank start — empty until real data arrives
- Never cache authenticated/personal responses cache-first; on shared devices, logout must clear or partition cached personal data
- Offline is a designed state per feature (deliberate function or honest message), never a frozen stale screen pretending to be current
- One URL, one truth: previews and local builds are drafts; no feature may exist only in a preview
- Update-flow choice is a product decision per audience (never interrupt a child mid-game vs. keep operator tools current), recorded in the release record

## Critério de pronto/teste
- Layout mode decided by login/role where the product requires it
- Primary device class verified at real dimensions, both orientations decided deliberately
- Manifest complete and install prompt observed on a real device class
- Cache matrix written, with a reason per class; authenticated data network-only or network-first
- Service worker versioned, update path tested from the previous release as installed
- Offline behaviour designed per feature: deliberate function or honest message
- No secrets or private data in the shipped bundle
- No placeholder or example data in production
- Deploy reproducible from the GitHub repo
- Cold verification of the production URL completed and recorded
- Service-worker escape-hatch procedure written in the release record
