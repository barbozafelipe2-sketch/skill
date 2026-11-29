# Etapa 24/40 — Unified transactional admission (prototype)

`unified_store.py` implements one SQLite BEGIN IMMEDIATE transaction that checks tenant-specific active skill version + manifest digest, reserves budget and persists the queued operation. Duplicate idempotency keys return the existing operation only for identical request hashes.

Run: `python -m unittest -q test_unified24`.

Scope: trusted local SQLite prototype. It does NOT migrate prior `Catalog` tables, validate cryptographic publisher signatures, enforce dependency locks, replace CatalogPipeline, or guarantee activation remains unchanged until execution. A separate execution-time recheck / transactional claim is still required. Existing separate catalog and worker are not silently rewired. Never run unknown code based solely on this check. No commercial deployment.
