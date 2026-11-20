# SKILL-SL-078 — Supabase & Databases

- **ID:** SKILL-SL-078
- **Fonte:** Skills Library (Hermes) — manual local `Supabase & Databases`
- **Versão:** 1.0
- **Status:** DOCUMENTED (não testada — conhecimento documentado, não capacidade certificada)

## Objetivo
Design, secure, and operate Supabase/Postgres databases for Felipe — schema as versioned migrations, Row Level Security on with default deny, keys ranked and custodied, real auth before commerce, and calendared project-state and restore checks — weighted for the asymmetry that exposure and loss are unrecoverable.

## Quando usar (gatilho)
- Creating or changing a Supabase/Postgres schema, RLS policies, or auth for any project (e.g., OlyHub)
- Preparing a database for commercial use or handling user data
- Checking, restoring, or babysitting a hosted project (including free-tier pause/restore windows)

## Entradas
- Entity/relationship model: what is a row, what is a constraint, what is derived
- Policy sketch in words per table, per role, before any SQL
- Project vital signs: project ref, region, plan, key names/locations, migration head
- Supabase's current official documentation for pause/restore terms and key behavior at check time

## Procedimento
1. Model the entities and their relationships on paper first; decide what is a row, what is a constraint, and what is derived. Derived values (totals, counts, implied statuses) are computed in queries/views by default; store one only for a measured performance reason, with the recomputation path documented.
2. Create the schema as migrations in the repo (GitHub is the source of truth); apply to a scratch project before touching the real one. Migrations are append-only: never edit one that has run anywhere; corrections are new migrations.
3. Enable RLS on every table in the same migration that creates it; write policies per role (owner reads own rows, public reads published rows, nothing else). Never enable RLS as a later cleanup step.
4. Wire authentication before features: email or OAuth sign-in, session handling, and a server-side check for privileged actions. Keep the service-role key server/env-only; only the anon/publishable key may ship in a client, under RLS.
5. Test as an attacker — on the real project, not only scratch: with the anon key, try to read another user's rows; with no key, try the REST endpoints directly. Expected result: refusals everywhere.
6. Seed development data that looks like production in shape, never copies of real user data.
7. Add indexes only for queries the app actually runs; verify with EXPLAIN on realistic row counts.
8. Set a project-state routine: a recurring check that each hosted project is active, and a calendar note well before any provider restore deadline (terms read from current official docs, not frozen numbers).
9. Export a backup and perform one restore into a scratch project; record how long it took and exactly which layers the export covers.
10. Record the project's vital signs in one place: project ref, region, plan, key locations (names, not values), migration head, last restore drill date, next state-check date.

## Saídas
- Versioned migrations in the repo that can rebuild the database from empty
- Tables with RLS enabled and per-role policies, attack-tested on the real project
- Key custody table (rank, location, client-shipping rule, rotation date)
- Backup export plus a completed restore drill with duration recorded
- Current vital-signs card for the project

## Ferramentas/permissões
- Supabase (RLS, Auth, migrations, project pausing/restoration, API keys) and PostgreSQL (constraints, indexes, EXPLAIN, pg_dump/pg_restore) per official documentation
- GitHub repo for migrations; env vars/server for service-role key custody

## Limites
- The service-role key bypasses RLS entirely: never in client code, PWA bundles, or repos — a leaked key cannot be un-seen
- Device-ID-only identity with a long session is acceptable for a family beta and unacceptable for paying customers; real auth comes before commerce
- Never edit the production schema in the dashboard, leaving the repo describing a database that no longer exists
- Free tiers sleep: paused projects have finite restore windows; the durable rule is the calendar discipline, and specific thresholds must be re-read in current official docs
- Never copy production data into a development project; never point a dev build at the production project
- Backups never restored are a hope, not a backup

## Critério de pronto/teste
- Schema changes exist as versioned migrations in the repo
- RLS enabled on every user-data table, in the same migration that created it, policies written per role
- Service-role key absent from all client code and bundles
- Real authentication wired before any commercial feature
- Anon-key attack test performed on the real project and refused as expected
- Indexes justified by real queries and checked with EXPLAIN
- Derived values computed, not stored, unless a measured exception is documented
- Project active/paused state checked on a schedule; restore deadline calendared
- Backup exported and one restore drill completed, duration recorded
- Project vital-signs record current (keys by name, migration head, drill date)
