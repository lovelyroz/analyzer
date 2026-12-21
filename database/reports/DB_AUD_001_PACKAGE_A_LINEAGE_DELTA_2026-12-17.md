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


## 4. Current runner endpoint correction — 2026-12-21

**This section supersedes the endpoint tables in Sections 2–3 above.** Those sections remain as dated historical deltas and must not be used as the current migration registry.

The current source-level reconciliation in `DB_DES_050_CURRENT_RUNNER_PHASE0_RECONCILIATION_2026-12-21.md` establishes:

| Lineage | Current registered physical prefix | Current terminal migration | Next physical slot |
|---|---:|---|---:|
| Clean install | v1–v27 | v27 `historical_share_effective_dates_before_onboarding` | v28 |
| Historical-v9 recovery | v1–v28 (continuation v10–v28) | v28 `historical_share_effective_dates_before_onboarding_after_legacy_v9` | v29 |

The owner-reported operational database and its precautionary backup have matching recorded historical-v9 ledgers through v28. DB-DES-052 §13 records recovery of the authentic historical v1–v8 Runner source and changes the continuity classification to `PREFIX_SOURCE_VERIFIED`.

**Forward-upgrade boundary:** historical-v9 v29 remains on HOLD and is not allocated or authorized. The hold is no longer attributed to missing historical v1–v8 source; it remains because independent Preflight, schema-snapshot qualification, data-invariant coverage, runtime capability and authorization gates are not yet satisfied. The clean v28 slot is a source registry fact, not authorization to implement or apply a migration.

This correction is source/document reconciliation only. It does not allocate a migration, alter a ledger, authorize an upgrade, or claim installed-schema state beyond the owner-supplied evidence explicitly described in DB-DES-052. No tests or migrations were run for this documentation update.
