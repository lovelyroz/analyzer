# DB-AUD-001 Package A — migration lineage endpoint delta

**Date:** 2026-12-17  
**Task:** 001 / DB-AUD-001  
**Purpose:** Supersede only the stale terminal-version crosswalk in the historical Package A inventory. This is a source-level documentation delta, not a migration or installed-schema claim.

## Current registered migration endpoints

| Lineage | Exact registered prefix | Terminal migration identity | Source |
|---|---:|---|---|
| Clean install | v1–v20 | v20 `migration_2_foreign_key_retrofit` | `src/migrations/runner.py::_migration_list()` |
| Historical-v9 recovery | v1–v21 | v21 `migration_2_foreign_key_retrofit_after_legacy_v9` | `src/migrations/runner.py::_legacy_v9_recovery_migration_list()` |

The historical-v9 lineage has its own v9 identity (`codal_excel_source_metadata`) and therefore continues from v10. Its migration numbers are not interchangeable with clean-install migration numbers. The Runner validates an exact contiguous prefix and the exact registered name for each version before applying further migrations.

## Delta from the historical Package A endpoint

The prior Package A inventory recorded clean v1–v18 and historical-v9 v10–v19. Those endpoints are stale. The current source adds:

- Clean v19: `nullable_check_integrity_guards`
- Clean v20: `migration_2_foreign_key_retrofit`
- Historical-v9 v20: `nullable_check_integrity_guards_after_legacy_v9`
- Historical-v9 v21: `migration_2_foreign_key_retrofit_after_legacy_v9`

The historical-v9 sequence begins with the already recorded prefix through v9; the terminal continuation is v10–v21.

## Acceptance boundary

This delta corrects the source registry crosswalk only. It does not assert that any installed database has either terminal version, does not establish a live application connection identity, and does not replace owner-supplied installed-schema evidence. No database was opened, no migration was run, no data/schema was changed, and no pytest was executed by the assistant.


## Superseding endpoint correction — Industry seed history migration (2026-12-17)

The terminal endpoints in the original delta above are now superseded by the additive Industry seed-history migration:

| Lineage | Exact registered prefix | New terminal migration identity |
|---|---:|---|
| Clean install | v1–v21 | v21 `industry_catalog_seed_history` |
| Historical-v9 recovery | v1–v22 | v22 `industry_catalog_seed_history_after_legacy_v9` |

The previous retrofit migrations remain unchanged at clean v20 and historical-v9 v21. The new migration creates `industry_catalog_seed_history` and SQLite triggers that reject UPDATE and DELETE. No earlier migration identity or ledger row is rewritten. This remains source-registry evidence only; installed-schema identity requires owner-supplied read-only evidence. No pytest or migration was run by the assistant.
