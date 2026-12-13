# DB-MIG-001 â€” Forward Migration and Data Compatibility Plan

**Date:** 2026-12-02  
**Status:** PLAN COMPLETE; DB-MIG-001 remains PARTIAL pending target-specific read-only evidence, external-consumer inventory, and owner acceptance. Historical-v9 continuation is implemented in source and owner evidence records a restored v13 target.
**Scope:** Safe rollout sequencing and data compatibility for the current SQLite migration chain and the canonical financial/share-history transition.  
**Mode:** Repository/document review only. No database was opened, changed, backed up, or migrated; no tests were run.

## 1. Decision and immediate stop condition

This plan does not authorize running MigrationRunner.upgrade() against any owner or production database. Current source supports a clean-install path through v12 and a separate historical-v9 continuation through v13. Owner evidence records the restored historical-v9 database at v13; this review did not reopen it. The application database URL is relative (sqlite:///./tehran_stock.db), so the target file still depends on process working directory and must be proven before any future database operation.

The safe next action is a read-only owner inventory through the exact application connection and launch context. Until it identifies the target file and reconciles its full migration ledger and schema with an exact source revision, do not run `init_db.py`, `migrate_db.py`, cleanup scripts, or the migration runner; do not change a ledger row to make it match this checkout.

### PROMPT 4 source reconciliation â€” 2026-12-03

Source and migration tests were reviewed without executing them or opening a database. The two paths remain distinct: clean initialization registers versions 1â€“12, while the historical v9 lineage keeps its legacy v9 name and continues through lineage-specific versions 10â€“13. Current tests assert the clean path ends at 12 and exercise historical-v9 prerequisites and continuation. The migration plan's source evidence, prerequisite gates, migration-created partial indexes, rebuild/preflight behavior, trigger inventory and version-aware model expectations are the implementation record for Task 011. No migration was run as part of this review.

Task 011 / DB-MIG-001 remains **PARTIAL**. Completing a source plan does not establish the exact target lineage, deployment-side consumers, or owner acceptance. No task/dashboard status is promoted.

## 2. Evidence labels and reconciliation

| Label | Repository evidence or report | Use in this plan |
|---|---|---|
| **Current source fact** | src/migrations/runner.py registers clean-install versions 1-12 and a separate historical-v9 continuation at versions 10-13. It validates recorded names against the selected lineage and refuses conflicts. | Describes source only; it does not establish current target state. |
| **Historical source snapshot** | DB-AUD-009 inspected an earlier runner containing versions 1â€“8 and found no Alembic setup. | Its compatibility findings remain useful; its migration count is superseded by current source. Do not introduce Alembic as a parallel system. |
| **Owner-reported runtime evidence** | DB-AUD-010 records SQLite 3.45.3, ledger versions 1â€“9 with v9 `codal_excel_source_metadata`, two reports with `CODAL_XLSX_TEMP_TEST`, and 505 populated raw-fact rows with `source_sheet` and `source_column_header`. | Historical, owner-supplied and not independently tied to the current application file. Recheck read-only; do not infer present state or promote the test report type. |
| **Current design/implementation evidence** | DB-DES-009/010 remain proposals/contracts with unresolved decisions. DB-IMPL-001/002/003 and current ORM/runner describe implemented `canonical_*` tables, the fail-closed read bridge, and share history. | These are not automatically interchangeable: DB-DES-009's proposed names/shape (including `financial_facts`) differ from the implemented `canonical_financial_facts` family. Owner/design reconciliation is a gate before any further physical migration. |

DB-AUD-010 also documents that the application resolves the relative SQLite URL from its process CWD, whereas audit/cleanup scripts used the repository root path. `PRAGMA database_list` from the real application connection and `Path.resolve()` in that same launch context are required to prove target identity. A reported SQLite version alone does not prove that the audit examined the application database. This older observation does not override the now-supported historical-v9 recovery path; see the 2026-12-02 source reconciliation at the end of this plan.

## 3. Forward-only sequence

No new schema migration is proposed for immediate execution. Steps 0-3 remain safety gates. The clean-install path is versions 1-12; historical-v9 continuation is versions 10-13 under distinct names. Future changes must be numbered after the verified target maximum.

### Step 0 â€” Freeze and identify the target (owner, read-only)

1. Record the exact application commit/build, launcher/working directory, resolved database path, file size/mtime, SQLite version, journal mode, and `PRAGMA database_list` from the same connection the application uses. Stop if the expected file does not exist; never let SQLite silently create an empty candidate.
2. Export, read-only, `schema_migrations` ordered by version; `sqlite_master` table/index/trigger/view definitions; `PRAGMA table_info`, `foreign_key_list`, and `index_list`; `PRAGMA foreign_key_check`; and `PRAGMA integrity_check`. Record exact output and a database-file fingerprint.
3. Record row counts and relevant duplicate/null/orphan summaries for every retained table, especially the data classes in Â§4. Recheck the reported v9 metadata columns and report-type values without treating the 2026-11-18 observations as current facts.
4. Compare that inventory to the exact deployment source revision, not just this checkout. Do not write to the database in this step.

**Gate:** if target path, schema, migration lineage, or source revision is ambiguous, stop. Owner resolves it before any migration plan is applied.

### Step 1 â€” Create and prove a restorable backup (owner, before any write)

1. Quiesce application writers and record the backup point. For SQLite, make a consistent backup using SQLite's backup API or a documented checkpoint-and-copy procedure that accounts for WAL/SHM files; do not assume copying only the main file is consistent while writers are active.
2. Store the backup outside the migration workspace with access controls and retention metadata. Record source path, timestamp, size, hash, SQLite version, and schema ledger.
3. Open a separate copy read-only and verify `integrity_check`, `foreign_key_check`, key row counts, and that it restores/opens as expected. Preserve an untouched pre-migration copy.

**Gate:** no verified restore means no migration. A backup is a recovery point, not approval to discard source rows or provenance.

### Step 2 - Reconcile historical version 9 before touching later versions

The clean-install runner uses canonical_jalali_excel_writer at v9; the supported historical lineage preserves codal_excel_source_metadata at v9 and uses a separate v10-v13 continuation.

- If the database has the supported historical v9 name, use the explicit legacy-v9 continuation only after all v10 prerequisites have been verified; incomplete schemas fail closed. Do not relabel, delete, or recreate the v9 ledger entry; do not run cleanup_incomplete_migration_9.py --apply. Unknown v9 names or incompatible v10+ history remain hard stops.
- If the exact v9 source cannot be recovered, preserve all observed objects and values, including `source_sheet`/`source_column_header`; mapping 505 non-null rows in the earlier report does not prove those columns are redundant.
- Only when the target ledger and schema are proven to match one supported lineage may that corresponding path proceed.

**Gate:** the owner approves a written reconciliation and target-specific plan. No inferred equivalence between migration names is acceptable.

### Step 3 â€” Apply or verify the existing chain, in order

Run only on a restored staging copy first. Confirm each completed version and its expected objects before proceeding. The runner inserts each ledger row after the migration function returns; migration functions can contain multiple transactions, so a process interruption can leave partial schema changes with no ledger row. If schema objects exist without the matching ledger record, stop and reconcile; do not blindly rerun or drop them.

| Version | Current runner name | Dependencies and material effects | Data compatibility / gate |
|---:|---|---|---|
| 1 | `baseline_schema` | Base tables from current metadata, excluding the canonical tables reserved for v9/v11. | For an existing non-empty database without a ledger, runner records `legacy_baseline` as v1; this is not proof that every current ORM constraint exists. Inventory before accepting it. |
| 2 | `mapping_and_derived_schema` | Adds mapping/derived tables; adds columns to `financial_metrics` and `normalized_financial_facts`. | Additive, but compare definitions and backfilled defaults. Preserve raw/normalized rows. |
| 3 | `normalized_fact_multi_source_provenance` | Creates `normalized_financial_fact_inputs`, FK-linked to normalized/raw/mapping records. | Preserve existing provenance and verify no orphan references. |
| 4 | `one_current_report_version` | Preflights multiple current versions; creates partial unique index on `report_versions(report_id)` for current rows. | Stop on duplicates; owner must classify/fix explicitly, retaining all report versions. |
| 5 | `market_daily_jalali_components` | Adds nullable Jalali year/month/day to `market_daily`. | No Gregorian-to-Jalali inference is permitted. Existing NULLs remain NULL until approved source evidence supports an update. |
| 6 | `fx_rates_jalali_components` | Adds nullable Jalali year/month/day to `fx_rates`. | Same no-inference rule; preserve the original `rate_date` and all rows. |
| 7 | `forecast_version_repository` | Creates `forecast_versions` and `forecast_input_refs`. | Inventory contents even if these tables are expected empty; retain/export records before v8. |
| 8 | `remove_forecast_output_persistence` | Drops `forecast_input_refs` and `forecast_versions`. | Destructive. Do not apply where either table has rows until an owner-approved preservation/retention destination and verified export/archive are established. Once dropped, forward-only rollback requires restoring a backup or a separately designed recovery migration; recreating empty tables is not data recovery. |
| 9 | `canonical_jalali_excel_writer` | After v1â€“8: checks duplicate company ticker/CODAL symbols; creates canonical approvals, identity/report/version, fiscal calendar, ingestion audit, Jalali periods, dimensions, facts and provenance tables. | Stop on duplicate symbols. Additive with respect to legacy facts. Do not backfill legacy rows or remove `source_sheet`/`source_column_header`; preserve all existing schema objects. Require exact v9 name/source reconciliation above. |
| 10 | `market_fx_approval_scope_schema` | Requires SQLite and completed v9 tables; checks duplicate/partial Jalali Market/FX identities; rebuilds FX tables to extend `rate_type`; adds approval `scope_json`, fact-provenance `source_token`, partial unique indexes and completeness triggers. | Stop on duplicates/partial identities or unexpected FK references. Compare all original FX table DDL, indexes and triggers before/after the rebuild; preserve rows exactly and verify all schema objects, not only values. Do not auto-populate Jalali keys from Gregorian dates. |
| 11 | `canonical_share_history` | Creates company software-use lifecycle and append-only share observations; adds immutability, effective-start, correction-lineage, update/delete guards. FKs depend on `companies` and self-reference. | Additive and separate from legacy `share_count_history`/`corporate_actions`; do not import or merge those histories. Review `ON DELETE CASCADE` implications and prohibit company hard-delete while retained share history exists unless the owner approves an archival policy. |
| 12 | valid_jalali_and_derived_input_guards | Requires v11 tables; checks duplicate derived-input sources, complete/valid Jalali tuples and ordered canonical periods; adds two branch-specific partial unique indexes and direct-SQL validity/order triggers. | Preflight rejects conflicts and invalid dates before DDL; no rows are rewritten. |

Clean installs proceed from v9 through v12. Historical-v9 databases preserve v9 codal_excel_source_metadata and continue with lineage-specific v10-v13 names; each sequence applies the corresponding canonical writer, Market/FX scope, share-history and Jalali/derived-input guards. Each path requires matching ledger names and schema prerequisites. Matching version/name alone does not prove matching DDL.

### Step 4 - Reconcile any future canonical physical-design changes after the current migration chains

DB-DES-009 proposes a distinct physical layout (for example `report_types`, redesigned Jalali `financial_periods`, dimension catalogs/set-members and `financial_facts`); current DB-IMPL-001 instead implements the `canonical_*` family and Migration 9/10. DB-DES-010 remains a proposed Stage 5 query contract, while DB-IMPL-002/003 implement opt-in reads against current canonical tables and preserve the legacy branch. Before authoring another migration, the owner and design authority must issue one reconciled physical contract mapping each proposed entity/field/constraint to the implemented schema and explicitly decide which proposal is superseded, extended, or still required.

After approval, future migrations must be additive and versioned after the verified current maximum (12 on the clean-install path or 13 on the historical-v9 path; owner evidence records historical v13, but this review did not verify a target DB). In dependency order: catalogs/identity and immutable ReportVersion metadata; period semantics and dimension identities; fact tables and value checks; provenance; then approved consumers/feature flags. Make new columns nullable or tables additive during coexistence; populate/backfill only by deterministic, auditable, owner-approved mapping; validate before tightening constraints. If a table rebuild is unavoidable in SQLite, use a dedicated reviewed migration that copies every row and preserves/recreates all indexes, triggers, views, and inbound FKs; preflight reserved names and dependent objects. Do not dual-write or silently union old/new facts. Do not convert Stage 5/6 consumers until parity and owner acceptance under DB-DES-010/DB-IMPL-002 are complete.

## 4. Retention and compatibility matrix

| Data/object family | Plan disposition | Compatibility rule |
|---|---|---|
| `companies`, `industries` | Retain as identity roots. | Preserve PKs, unique company identifiers, and inbound FKs. Do not merge company rows without an owner identity map. Canonical share lifecycle currently cascades on company delete, so operational hard deletion must be blocked or explicitly governed. |
| `reports`, `report_versions` | Retain all report/version history; extend only through reviewed additive changes. | Preserve report IDs, version IDs, publication times, current/restatement flags, `supersedes_version_id`, and partial current-version index. Do not rewrite historical report type or assign a template/standard/revision key by guess. Current `reports.report_type` is free text; earlier reported `CODAL_XLSX_TEMP_TEST` requires classification. |
| Legacy `financial_periods` and facts | Retain schema and rows during transition; do not reinterpret Gregorian dates. | `FinancialPeriod` currently uses Gregorian `Date` columns; DB-DES-009 proposes canonical Jalali periods. Do not overwrite/convert dates without a proven source mapping and owner approval. Preserve period and fact PKs/FKs. |
| `raw_financial_facts`, `normalized_financial_facts`, normalized provenance, mapping and derived facts | Retain, including every row, column, FK and provenance locator. Deprecated for new canonical Excel writes only after that boundary is approved; not retirement-authorized. | No automatic backfill into canonical tables and no dual-write. The prior audit reported 505 raw rows with both `source_sheet` and `source_column_header` populated; verify current target. Preserve auditability and legacy readers until separately migrated. |
| Current `canonical_*` financial tables | Retain and migrate only via their exact approved chain. | Preserve report/revision identity, integer values and value-state distinctions (`REPORTED_VALUE`, `REPORTED_NULL`, `ZERO_FALLBACK`), Jalali period identity, dimensions, approval references and provenance. Never replace a missing or reported NULL with zero. No bulk normalization absent a reviewed mapping. |
| Ingestion runs/audits and provenance | Retain as operational/audit records. | Keep run outcomes and source/approval/version references. Do not cascade-delete or flatten provenance as a cleanup shortcut. Validate FK integrity and source identities after any rebuild. |
| `market_daily`, `fx_rates`, `fx_conversion_rules` | Retain rows; preserve Gregorian and nullable Jalali identities and existing uniqueness. Apply v10 only under its preflight. | Do not derive Jalali values from Gregorian dates without approved evidence. Preserve rate type, approvals, source tokens, exact values and conversion rules. Check duplicates before partial unique indexes. |
| Legacy `share_count_history`, `corporate_actions` | Retain untouched for legacy consumers. | Do not copy to canonical manual observations or merge semantics. Canonical mode never falls back to these tables. |
| `company_software_lifecycle`, `canonical_share_observations` | Retain as separate append-only operational history after v11. | Preserve all observations, microsecond UTC recording instants and explicit supersession lineage. No backfill before software-start date; no weighted-average persistence. Confirm company-delete behavior before rollout. |
| `forecast_versions`, `forecast_input_refs` | v8 deprecates/drops persistence; migration is potentially data-destructive. | Count and export before v8, retain an owner-approved archive if populated, verify consumers do not require these rows, and get explicit retention decision. Runtime forecasts remain read-only/in-memory under current contract. |
| Unknown/user-created indexes, triggers, views, tables | Preserve until inventoried and mapped. | Never assume ORM metadata describes the entire SQLite schema. In particular compare every dependent object around v10 FX table rebuild. |

## 5. Foreign keys, indexes, and constraint verification

Before/after inventories must verify these dependency families in topological order: `industries â†’ companies`; `companies â†’ reports / financial_periods / market_daily / canonical fiscal calendar / share history`; `financial_periods + report_versions + companies â†’ raw/normalized facts`; `raw facts + mapping rules â†’ mapping decisions â†’ derived facts and input provenance`; `reports â†’ report_versions` and the ReportVersion supersession self-reference; `ingestion_runs â†’ canonical ingestion audit`; canonical reports â†’ versions â†’ canonical facts; canonical periods, financial metrics and dimension sets â†’ canonical facts â†’ fact provenance; approvals â†’ identity bindings, fiscal calendars, report versions and dimension members; and company/share observation self-reference for correction lineage. Validate every FK with `PRAGMA foreign_key_check` while `PRAGMA foreign_keys` is enabled on the application connection.

Compare uniqueness and checks by name and definition, not only by ORM model intent: one current ReportVersion partial unique index; company ticker/CODAL symbol uniqueness added by v9; canonical report version/source-revision identities; canonical period identity; canonical fact identity `(report_version_id, period_id, metric_id, dimension_set_id)`; Market/FX Jalali partial natural keys; and share-history unique root identity/successor plus nonnegative/value/date checks. DB constraints that are partial, trigger-based, or SQLite-specific must be confirmed in `sqlite_master`; table reflection alone can miss them.

## 6. Preflight, execution, recovery, idempotency, verification

### Preflight stop conditions

- Application file path cannot be proven; database file missing; inconsistent/active writer state; no verified restorable backup.
- Migration ledger has gaps, duplicate versions, unknown names, a maximum higher than this source, or schema objects that do not match the recorded version. Specifically any v9 name other than `canonical_jalali_excel_writer` is a hard stop for this runner.
- `integrity_check` is not `ok`; `foreign_key_check` returns rows; orphaned references; unknown dependent objects; duplicate current ReportVersions, company symbols, or Market/FX Jalali identities; partial Jalali identities; or unexpected FX inbound FKs.
- v8 forecast tables contain data without explicit retention disposition; report type/source revision mappings are guessed; legacy fact conversion/backfill lacks deterministic lineage; semantic/period/unit/dimension mappings remain ambiguous.
- SQLite version/features do not satisfy the migration operation, or foreign keys are not enabled. The owner-reported 3.45.3 is historical evidence only; verify target runtime.

### Execution and failure recovery

1. Rehearse on a restored copy of the exact target; record exact source revision and migration output.
2. Apply one version at a time in ascending order; capture pre/post ledger and schema fingerprints and row counts. Do not combine data repair with schema migration unless a reviewed plan explicitly makes that repair deterministic and atomic.
3. On error, stop writers and preserve the failed file and logs. Inspect ledger and schema read-only. Because a migration body may commit partial DDL before the runner records its version, do not rerun blindly. Decide whether to restore the pre-migration backup or write a reviewed forward repair; do not hand-edit `schema_migrations`.
4. There is no general down-migration guarantee. Before accepted post-migration writes, restore the verified backup to recover. After new writes, restoration loses those writes; reconcile them first or use a separately reviewed forward recovery. Do not promise rollback by dropping new tables or recreating an older schema.

### Idempotency and post-migration checks

Current migrations use `IF NOT EXISTS`/add-column guards in places but are not universally atomic or safe against a partial unledgered run. Treat the ledger as necessary but insufficient. Confirm exact expected DDL, every FK/index/trigger, row counts and stable key/value checksums for retained data, source lineage, `integrity_check='ok'`, zero `foreign_key_check` rows, and expected current version/name sequence. Compare preserved legacy columns/values and canonical provenance samples against the pre-migration inventory. Run owner-approved tests on the staging copy with the same application interpreter, then a read-only smoke check through the actual application connection. Production cutover requires separate owner approval; this plan does not perform it.

## 7. Unresolved inventory and owner decisions

These items cannot be resolved from the checked-out repository. The owner must provide a read-only inventory or an explicit decision; no value may be inferred.

| ID | Required evidence/decision | Why it blocks |
|---|---|---|
| U1 | Exact target DB resolved from the running app's actual CWD/connection, file identity/fingerprint, SQLite version and journal mode. | Relative URL may point to a different file than repository-root audit scripts. |
| U2 | Full current ledger and exact application/deployment source revision, including complete v9 implementation and DDL. | Current source's v9 name conflicts with owner-reported `codal_excel_source_metadata`; v10/11 cannot safely follow until reconciled. |
| U3 | Whether the prior `source_sheet`/`source_column_header` columns exist on the target, their row-level values, dependents, and approved preservation/mapping. | Earlier report found 505/505 populated; cleanup is destructive and lineage unresolved. |
| U4 | Counts/retention decision for `forecast_versions` and `forecast_input_refs` before v8 drops them; archive format, owner, and retention duration if nonempty. | Prevents silent loss of forecast history/provenance. |
| U5 | Actual duplicate/orphan/null/partial-date inventory for ReportVersions, company symbols, Market/FX, every FK family, and all custom tables/indexes/triggers/views. | v4, v9 and v10 may stop or rebuild structures; ORM metadata is not the complete deployed schema. |
| U6 | Classification of every distinct `reports.report_type`, including whether `CODAL_XLSX_TEMP_TEST` is disposable test data or must be retained/mapped. | DB-DES-009's `MONTHLY_ACTIVITY` and `PERIODIC_FINANCIAL` catalog is proposed; don't coerce text. |
| U7 | Owner/design decision reconciling DB-DES-009 proposed entity names/period design (`financial_facts`, Jalali `financial_periods`, report/template/standard links) with implemented `canonical_*` schema and migrations 9â€“11. | Avoid two competing canonical schemas or a destructive redesign. |
| U8 | Per-environment row counts and source fidelity for `raw_financial_facts`, normalized/derived facts and provenance; whether any consumers outside this repository read/write them. | No automatic backfill, dual-write, or retirement can be justified by a single local empty-table snapshot. |
| U9 | Whether any existing canonical or legacy data needs backfill into the implemented canonical tables, with an approved row-level mapping and reconciliation totals. | Current contracts prohibit inferred semantic equivalence; design often calls for no automatic backfill. |
| U10 | Company hard-delete policy and retention/archive decision for v11 share-history rows with `ON DELETE CASCADE`. | A company deletion could remove append-only share history. |
| U11 | Supported SQLite minimum across all deployment targets; v10's table rebuild compatibility and any trigger/index/view dependencies. | Owner-reported 3.45.3 covers one reported runtime only; source implementation has SQLite-specific rebuild behavior. |
| U12 | Which deployed clients/consumers require legacy FinancialPeriod, forecast persistence, normalized facts, share history, Market/FX fields, and report-version behavior. | Deprecation and retirement require consumer evidence, not just repository grep. |

## 8. Reconciliation with existing decisions and status

This plan follows DB-AUD-009's custom-runner/additive-migration findings while replacing its historical 1â€“8 count with current source 1â€“11. It carries forward DB-AUD-010's version-9 and path mismatch as unresolved owner evidence, including the populated metadata columns; it does not repeat or reverse their prior audits. It honors DB-DES-009's non-destructive transition, integer/Decimal/value-state/provenance decisions and open physical-model gates, while explicitly reconciling its proposed names with DB-IMPL-001's implemented `canonical_*` schema. It follows DB-DES-010's no implicit legacy/canonical union, PIT/version/provenance, no persisted derived outputs, and staged consumer switch constraints. DB-IMPL-002 and DB-IMPL-003 keep canonical reads opt-in, legacy behavior intact, and share histories separate. Its older migration count and historical-v9 stop condition are superseded by the dated source reconciliation at the end of this plan.

DB-MIG-001 is **PARTIAL**: the actionable repository-level plan is delivered, but target-specific migration approval is blocked on U1â€“U12, especially the exact target path and migration-9 lineage. DB-MIG-001 must not be marked DONE based on this document alone. Recommended next task: **DB-MIG-002A â€” Read-only target database and Migration-9 lineage inventory**, with owner-supplied read-only output and no schema writes; only after that, obtain explicit approval of this plan and scope the implementation task.

## 9. Owner inventory addendum â€” 2026-11-29

The owner subsequently ran the read-only inventory from the application working directory. The actual target is `D:\\winprojects\\analyzer\\tehran_stock.db` (CWD `D:\\winprojects\\analyzer`), 688,128 bytes, modified `2026-11-18T11:52:53.995774+00:00`, SQLite 3.45.3, journal mode `delete`. `PRAGMA database_list` confirmed the same file and `PRAGMA query_only=1` was active.

The current ledger contains versions 1â€“8 only, with names matching the current runner's v1â€“v8 sequence and no reported ledger anomalies. There is no v9 row. The target contains 505 `raw_financial_facts`; `source_sheet` and `source_column_header` are absent. It contains one company, two reports (both `CODAL_XLSX_TEMP_TEST`), two report versions, two financial periods, seven industries and eight financial metrics. `forecast_versions` and `forecast_input_refs` are absent. All current canonical financial and share-history tables are absent; legacy `share_count_history` and `corporate_actions` are present but empty. No Migration 10/11 named indexes/triggers were found. Foreign-key check is clean and integrity check is `ok`.

This target therefore does not currently contain the alternate v9 ledger entry described by DB-AUD-010. The old evidence reflects a prior state. Its file modification time matches to the second (after converting UTC to Tehran time) the historical backup filename `tehran_stock_before_migration9_cleanup_20261118_152253.db`. That is strong circumstantial evidence the old cleanup script was applied, but the backup must be located and verified before relying on it. The 505 raw fact rows remain in the current file.

The current target appears to be at the current runner's v8 boundary, so the alternate-v9 ledger-name guard is not presently triggered. This does not authorize migration. Verify the cleanup backup and compare the full target schema against exact v1â€“v8 definitions and current v9 preconditions; review custom objects/external consumers; classify the two temporary reports; then obtain explicit approval for a staging-copy rehearsal. Migrations 9â€“11 remain unapplied and unauthorized.

The owner-run inventory output is recorded in `reply.md`. The diagnostic script itself was not found on GitHub `master` during independent review; commit/upload `src/scripts/inspect_database_migration_state.py` before considering it a maintained repository utility. No write, backup, migration, or test was performed for this addendum.


## 10. Owner backup comparison and legacy locator disposition â€” 2026-11-29

The owner verified the pre-cleanup backup `tehran_stock_before_migration9_cleanup_20261118_152253.db` in read-only mode. It passes `PRAGMA integrity_check` (`ok`) and contains ledger versions 1â€“9, with version 9 named `codal_excel_source_metadata`. Its 505 `raw_financial_facts` rows all have non-NULL `source_sheet` and `source_column_header`; there are 23 distinct source-column headers.

The owner compared the backup with the current target `tehran_stock.db`:
- Both contain exactly 505 `raw_financial_facts` rows and the same complete set of `raw_fact_id` values.
- All 12 columns shared by the two schemas are byte/value-identical across all 505 rows (zero differing rows).
- The complete non-SQLite schema-object inventories each contain 21 objects; there are no objects only on either side. The only changed object definition is `raw_financial_facts`.
- The table DDL differs only by the two columns `source_sheet` and `source_column_header`. Its primary key, three foreign keys, and index inventory are otherwise identical.
- The backup and target hashes differ, as expected for distinct schema states. No data was written during these checks.

### Disposition of the two historical columns

**Do not restore `source_sheet` or `source_column_header` to the current database or the active `RawFinancialFact` ORM model.** This is the compatibility decision for the current V1 design, not a claim that the historical values never existed or had no audit value.

Rationale:
1. The approved Master Packet Â§3.4/Â§3.11 decisions require minimum provenance (company, report/version and period) but do not require a permanent per-fact workbook/sheet/cell locator; the exact locator is optional when a concrete need exists. The 2026-11-13 reconciliation explicitly removed the blanket exact-locator persistence requirement.
2. The active legacy ORM `RawFinancialFact` and current ingestion DTO/writer expose `source_section`, `source_row`, and `source_column`, but not these two fields. Reintroducing database-only columns would create schema/ORM drift and would not restore a supported write/read contract.
3. The 505 records are attached to the two currently inventoried `CODAL_XLSX_TEMP_TEST` reports, not proven production financial inputs. Their classification remains a separate open decision; no automatic reclassification or deletion is authorized.
4. The approved BANK periodic header dictionary retains its explicitly approved raw-header variants. Future canonical records identify their source artifact, extraction standard and template version through the canonical report-version contract; the old per-row locator fields are not the active canonical provenance design.

**Preservation rule:** retain the verified pre-cleanup backup unchanged as historical evidence until the legacy/test report disposition and any external-consumer review are closed. Do not copy its two columns back, discard the backup, delete the 505 legacy facts, or treat the old v9 implementation as equivalent to current Migration 9. If a later, evidenced consumer requires the old values, recover them from this backup through a separately reviewed, explicit export/mappingâ€”not by silently changing the active ORM/schema.

This comparison confirms the current target is at ledger v8 and that the former alternate v9 state is represented by the verified backup, not the live target. The backup-verification gate is closed. The exact historical v9 source remains unrecovered; retain that as a historical lineage gap, but it does not justify relabeling the ledger or restoring the old migration. U1 (target identity) and U3 (two-column preservation/disposition) are resolved by owner evidence and the decision above; U4 (v7 forecast tables before v8) is resolved because both tables are absent from the current target. U2 is narrowed: target ledger v8 matches the current v1â€“v8 names, while the old v9 source is historical and not in the live ledger. The independent schema-comparison gate is now closed by the owner-run result in Â§11 below. Remaining gates are review of external consumers/custom objects (U8/U12), classification/retention decision for the two `CODAL_XLSX_TEMP_TEST` reports (U6), and the remaining physical-design/deployment decisions (U5/U7/U9/U10/U11 as applicable). No migration or staging rehearsal was run or authorized by this addendum.


## 11. Owner-run historical v1â€“v8 schema comparison â€” 2026-11-29

The owner executed `src/scripts/compare_database_schema_v1_v8.py` from the application working directory. The expected schema is based on the frozen historical commit `5c0608e5e06dd6934c4fdb2196160ccfc39faa87` (post-v8/pre-v9), not the current ORM metadata or current migration runner.

Recorded execution evidence:

- Working directory: `D:\\winprojects\\analyzer`
- Historical baseline commit: `5c0608e5e06dd6934c4fdb2196160ccfc39faa87`
- Target: `D:\\winprojects\\analyzer\\tehran_stock.db`
- `PRAGMA query_only=1`
- Target and expected SQLite version: `3.45.3`
- Result: **`status: MATCH`**
- Compared: tables, columns, nullability, PKs, FKs, indexes, triggers and views
- Scope: schema only; no row values read

This closes the target-schema comparison gate against the exact historical v1â€“v8 baseline. No migration, database write, backup operation or staging rehearsal was performed. This result does not recover the source/DDL for the old `codal_excel_source_metadata` v9, nor resolve external-consumer/custom-object review, disposition of the two temporary reports, the remaining physical-design/deployment decisions, or owner authorization. DB-MIG-001 remains **PARTIAL** and DB-MIG-002 remains **OPEN**.

## Repository dependency and disposition audit ? 2026-11-29

**Status remains PARTIAL.** This addendum records the repository-level consumer scan for DB-MIG-001 / DB-MIG-002A, based on current checked-out sources and owner-provided target/backup evidence in Master Packet ??9.52?9.54. Per owner preference, no Git command was run. Repository search cannot establish the absence of external deployment consumers.

### A1. Dependency matrix

| Table / model / columns | Exact repository consumer(s) | Kind / reachability | Migration exposure and action |
|---|---|---|---|
| `raw_financial_facts` / `RawFinancialFact`: company, report version, period, raw item/value/unit/currency/source fields | `src/ingestion/service.py::ingest_codal_report`; `src/scripts/audit_legacy_raw_fact_links.py`; `audit_legacy_raw_fact_provenance.py`; `audit_migration_9_database_state.py`; `audit_migration_9_column_usage.py`; `cleanup_incomplete_migration_9.py` | ORM writer callable as service; maintenance SQL. No app host caller found; production reachability uncertain. Owner evidence records 505 rows; old locator columns absent from current target/model. | v8 drops only forecast-output tables; current v9 adds canonical structures and indexes. Historical v9 `codal_excel_source_metadata` is unrecovered and must not be equated to current v9. Preserve facts; do not restore locators. Check external consumers separately. |
| `normalized_financial_facts` / `NormalizedFinancialFact`: company, period, metric, `value_irr`, source version, optional raw/mapping IDs | `src/forecast/queries.py::_period_rows`, `load_financial_fact_periods`, `load_financial_facts`; called from `src/forecast/service.py::generate_forecast` when canonical bindings are omitted | ORM PIT reader; service branch is callable. No app caller identified; external Python caller uncertain. | v2/v3 add mapping/provenance structures; v8 drops forecast result persistence, not normalized facts; current v9?11 otherwise separate/additive. Preserve legacy path and do not silently switch consumers. |
| `financial_periods`, `reports`, `report_versions` / `FinancialPeriod`, `Report`, `ReportVersion` | `src/ingestion/service.py::ingest_codal_report`; `src/forecast/queries.py::_period_rows`/`load_share_history`; `src/core/point_in_time.py::select_report_version`; `src/forecast/canonical_adapter.py::load_stage5_input` uses legacy forecast period | ORM ingestion, PIT joins and period selection; callable services, no UI host found. | v4 creates partial unique `uq_report_current_version`; v9 canonical family is separate. Preserve history and v4 index; `reports.report_type` remains free text. |
| Mapping/derived/provenance legacy tables | Definitions `src/models/normalized.py`, `normalized_provenance.py`; created in `src/migrations/runner.py::_apply_mapping_and_derived_schema` (v2) and `_apply_normalized_provenance_schema` (v3); inspected by `src/scripts/audit_normalized_derived_fact_links.py` | Migration/schema and maintenance SQL; no production writer/reader found in source. | Do not infer deletion from a prior zero-row snapshot. `DerivedFinancialFactInput` has a confirmed SQLite nullable-UNIQUE gap; see DB-MIG-003 audit. |
| `forecast_versions`, `forecast_input_refs` / `LegacyForecastBase` | `src/models/forecast.py`; runner v7 `_apply_forecast_version_repository`, v8 `_apply_remove_forecast_output_persistence`; results/references are in-memory in `src/forecast/service.py` and consumed by `src/valuation/engine.py` | Migration-only persistence in repository; runtime DTO use. No runtime DB writer found. | v8 drops both tables. Owner evidence says target already v8 and tables absent. Preserve the no-output-persistence boundary; verify no external SQL reader before future migration. |
| `share_count_history`, `corporate_actions` / legacy share models | `src/forecast/queries.py::load_share_history`; `src/forecast/builder.py::build_weighted_average_shares`; legacy branch in `src/forecast/service.py::generate_forecast` | ORM read/calculation; no app caller identified. | v11 adds separate canonical history and triggers; it does not rewrite legacy tables. Preserve legacy branch; canonical mode must not fall back. |
| `canonical_*`, approvals, dimensions, provenance | `src/ingestion/canonical_admission.py`; `canonical_writer.py`; `src/forecast/canonical_queries.py`/`canonical_adapter.py`; `src/kpi/canonical_adapter.py` | Canonical writer and opt-in readers; no real production caller/binding found. | v9 creates; v10 extends approval/provenance and Market/FX rules; v11 separate. Keep fail-closed approvals; no production mapping is evidenced. |
| `market_daily`, `fx_rates`, `fx_conversion_rules` / Market/FX ORM | `src/ingestion/market/ingestion.py::ingest_market_daily`; `src/ingestion/market/queries.py`; `src/ingestion/service.py::ingest_fx_rates`; `src/ingestion/fx/ingestion.py`; `src/ingestion/common/identity.py` | ORM ingestion/queries and workbook adapters; no application launcher found, so external reachability unknown. | v5/v6 add Jalali components; v10 preflights duplicates/partial dates, rebuilds FX checks and creates partial indexes/triggers. On any approved rehearsal compare row values/checksums and all DDL before/after; never infer Jalali dates from Gregorian. |
| `schema_migrations` | `src/migrations/runner.py::MigrationRunner.upgrade`; read-only scripts `src/scripts/inspect_database_migration_state.py` and migration-9 audits | Migration ledger and diagnostics. | Current source v1?11; owner evidence: target v1?8 and backup old v9 name. Never relabel. |

The matrix is evidence about this checkout only. It does not establish absence of external SQL, scheduled jobs, copied database deployments or callers. Owner evidence says the exact target was `D:\winprojects\analyzer\tehran_stock.db`, ledger 1?8, with owner-run read-only v1?v8 `status: MATCH`; this batch did not reopen it.

### A2. `CODAL_XLSX_TEMP_TEST`

`src/models/report.py::Report.report_type` is required free text without enum/check/FK. `src/ingestion/service.py::ingest_codal_report` accepts and normalizes the caller string without special handling for this literal. Current canonical admission requires explicit approvals; `src/ingestion/canonical_writer.py::_validate_report_calendar` only admits `PERIODIC_FINANCIAL` for its reviewed BANK calendar path. Search found no production branch resolving the temporary literal. Owner inventory records two reports, but neither intended operational type nor fixture status is established. A deterministic reclassification is unsafe; no record was read or changed here.

**Owner decision, per each report:** (1) retain as unclassified legacy/test (preserves data but unavailable to approved canonical BANK path); (2) name an evidence-backed approved operational report type (requires the exact type/source evidence or risks misclassification); or (3) authorize a separately reviewed archival/removal plan (affects report/version/raw-fact history and must state retention/export requirements). No update/delete is authorized.

### A3. Migration-9 lineage and staging-copy question

Known: current source names v9 `canonical_jalali_excel_writer`; backup ledger was owner-reported as `codal_excel_source_metadata`; its exact source revision, function, DDL and imports remain UNKNOWN. Existing current models/tests/schema evidence does not reconstruct that implementation. Current runner deliberately stops when an existing v9 ledger name differs. No equivalence is assumed.

The owner-verified v8 target/schema match is a viable starting point for a **separate verified staging copy**. A rehearsal of current-source v9?v11 could be meaningful if labeled only as current implementation behavior and the old lineage remains explicitly unrecovered; it cannot establish what historical v9 did or authorize production. It was not run. Before it: owner authorization, verified duplicate plus integrity/FK checks, custom-object/external-consumer review, report disposition and explicit acceptance of the lineage risk.

**Open gates:** recover/record historical v9 gap; owner disposition of both reports; deployment-side consumer/custom-object inventory; explicit staging-copy approval; reconcile proposed DB-DES physical design with implemented `canonical_*`. DB-MIG-001 stays **PARTIAL**, DB-MIG-002 stays **OPEN**. No tests, Git commands, migration, database access or rehearsal were performed by agent.

## 12. Owner-run successful current-source v9?v11 staging rehearsal ? 2026-12-01

**Superseding evidence note:** This owner-run log postdates earlier sections that state no staging rehearsal had occurred. Those statements remain accurate as historical notes for their dates; for the current rehearsal result, this section supersedes them. The rehearsal used a separate staging database:

`D:\migration-staging\analyzer_migration_rehearsal_20261201_124354.db`

The UTF-16LE `migration-staging/migration_rehearsal.log` records SQLite **3.45.3**, `REHEARSAL_RESULT=PASS`, and these successful current-source migrations and retained-data checksums:

| Version | Current migration name | Result | Retained-data SHA256 |
|---:|---|---|---|
| 9 | `canonical_jalali_excel_writer` | PASS | `5acd62b9377da29cdd74a863ab9eed979708a94b0aaaf357f7c584bdb6878f48` |
| 10 | `market_fx_approval_scope_schema` | PASS | `32c112170026619a1381aa7fb1d8aac5dd7248fb7a3dcab15bbc6bfe26450685` |
| 11 | `canonical_share_history` | PASS | `69b312c18283c6f4b99494edbfb278ac9498881b0dea425d43ac18fcc03efdb6` |
| 12 | valid_jalali_and_derived_input_guards | Requires v11 tables; checks duplicate derived-input sources, complete/valid Jalali tuples and ordered canonical periods; adds two branch-specific partial unique indexes and direct-SQL validity/order triggers. | Preflight rejects conflicts and invalid dates before DDL; no rows are rewritten. |

The final ledger contains versions 1?12 with the expected current-source names: `baseline_schema`, `mapping_and_derived_schema`, `normalized_fact_multi_source_provenance`, `one_current_report_version`, `market_daily_jalali_components`, `fx_rates_jalali_components`, `forecast_version_repository`, `remove_forecast_output_persistence`, `canonical_jalali_excel_writer`, `market_fx_approval_scope_schema`, and `canonical_share_history`. Final schema SHA256: `2ce26a84d51a1bfc22feb72cd2411f66289ebd524291afa3a8aa11456555a237`.

The log records source SHA256 before and after as `0587f13ebfc5634cf0a4fcdbec9eb49117783e3081cf1ed8f331d6e0e8689818`, and backup SHA256 before and after as `3c0c1480685f6874ae4a5c2d2ee625f51a370c0e89bffa5978607eb50ff86cfd`. `ORIGINAL_AND_BACKUP_UNCHANGED=1`; no source or backup data changed.

**Scope and limits:** This proves only that the current-source migrations 9?11 ran successfully on an independently verified staging copy made from the v1?v8 target. It does not recover the historical `codal_excel_source_metadata` v9 implementation, classify or modify the two `CODAL_XLSX_TEMP_TEST` reports, or establish the absence of external consumers or deployment-side custom objects. No production/live database migration was performed. This rehearsal does not close the remaining acceptance or deployment gates; DB-MIG-001 remains **PARTIAL** and DB-MIG-002 remains **OPEN**.

## 13. Migration 12 ? database-enforced Jalali validity and derived-input uniqueness ? 2026-12-01

Migration 12 (`valid_jalali_and_derived_input_guards`) was added to the current runner as forward-only SQLite DDL. Migrations 1?11 and Migration 2's table constraint were left intact. This records implementation and authored tests only; per owner instruction, no migration or test was executed by the agent.

**Date-column inventory and previous coverage:** `market_daily(jalali_year, jalali_month, jalali_day)` and `fx_rates(jalali_year, jalali_month, jalali_day)` previously allowed all-null or complete tuples and bounded month/day, but did not enforce positive/representable year or month-specific day counts. `canonical_financial_periods(start_year/start_month/start_day, end_year/end_month/end_day)` bounded components and ordered the range, but allowed impossible month/day combinations. `canonical_share_observations(effective_jalali_year/month/day)` and `company_software_lifecycle(software_use_start_jalali_year/month/day)` bounded year/month/day separately, without actual month lengths or leap-day validation. The nullable four-column UNIQUE constraint on `derived_financial_fact_inputs` was insufficient for duplicates because SQLite treats NULL values as distinct.

Migration 12 preflights the required v11 tables/columns, duplicates in both derived-input source branches, every existing Jalali date tuple, and canonical period order before creating any index or trigger. Invalid or incomplete existing values produce an explicit RuntimeError; rows are not deleted, rewritten or inferred. The two indexes are `uq_derived_input_normalized_source_role` on `(derived_fact_id, normalized_fact_id, input_role)` with `normalized_fact_id IS NOT NULL`, and `uq_derived_input_derived_source_role` on `(derived_fact_id, derived_input_fact_id, input_role)` with `derived_input_fact_id IS NOT NULL`.

SQLite INSERT/UPDATE guards cover both optional Market/FX tuples, both canonical-period endpoints, share-observation effective dates, and company software-use start dates. Two additional canonical-period triggers protect start/end ordering. All names are prefixed `trg_` and distinguish table/date role and operation. Market/FX accept all three NULL components or a valid complete tuple; partial tuples are rejected.

**Leap-year compatibility:** the implementation was checked against the installed `jdatetime` **6.1.1** source. `jdatetime.date.isleap()` returns true when `year % 33` is one of `{1, 5, 9, 13, 17, 22, 26, 30}`; its constructor also limits years to 1?9377. The SQLite expression encodes that same rule and range, alongside the month-length rules. No Python UDF or Gregorian-date conversion is used.

Added `src/tests/test_migration_12_constraints.py` for both uniqueness branches, accepted source variants, duplicate preflight preservation, leap/date boundaries, and exhaustive parity checks comparing the actual Migration 12 SQLite predicate with `jdatetime` for every supported year 1â€“9377 (including explicit lower/upper bounds), direct SQL INSERT/UPDATE guards on all date tables, period ordering, idempotency and data/schema preservation. An initially incorrect test expectation for 1406/12/30 was corrected; the accepted-date cases now include a verified leap-day case (1403/12/30) and the maximum supported year (9377/12/30). Existing migration-version assertions were advanced to 12 in the related migration/canonical-share/integrity/constraint tests. Syntax was checked with Python AST parsing only. Tests and migrations remain unrun; owner execution is required before acceptance. Task 011 / DB-MIG-001 remains PARTIAL; Task 012 / DB-MIG-002 remains OPEN; Task 013 / DB-MIG-003 remains PARTIAL.



## 14. Owner-run Migration 12 and full-suite regression evidence â€” 2026-12-01

The owner ran the focused Migration 12 test file and reported **32 passed**. The owner then ran the consolidated regression batch covering Migration 12, Jalali contracts, Task 017 constraints, canonical share history/UI/queries/writer, and canonical Stage 5/6 adapters; the reported result was **137 passed, 0 failed**.

After correcting the remaining test compatibility issues, the owner ran the complete project suite using:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

The captured output reports **2,014 passed in 176.38 seconds (2:56), with no failures**. The repository's `pytest.ini` restricts discovery to `src/tests`, avoiding accidental collection from installed packages under the local environment.

The test-only corrections covered:
- Stage 6 test fixtures now construct the current in-memory `ForecastRecord` contract without obsolete `forecast_id` / `forecast_version` constructor arguments; model-version isolation continues to use `model_version`.
- Market query/service tests simulate legacy schemas in disposable test databases when they need to exercise defensive duplicate or incomplete-date handling. The current model/database constraints were not weakened.
- Migration runner tests now expect the current version 12 for an empty database and explicitly assert fail-closed behavior when an incomplete legacy schema lacks Migration 10 prerequisites.

The agent reports that no production code was changed in this correction batch, no tests were executed by the agent, and no migration or database (live, staging, or backup) was run or modified. The owner-run test results are evidence of code/test-suite behavior only; they do not constitute a Migration 12 staging rehearsal or authorize any production migration.

**Status remains unchanged:** Task 011 / DB-MIG-001 **PARTIAL**; Task 012 / DB-MIG-002 **OPEN**; Task 013 / DB-MIG-003 **PARTIAL**. The full test pass does not resolve the historical v9 lineage gap, external-consumer inventory, report disposition, production mapping approvals, or application-shell integration. No task or dashboard percentage is promoted by this test evidence alone.


## Current source reconciliation -> 2026-12-02

This section supersedes earlier migration-count and historical-v9 stop-condition statements above. Source review of src/migrations/runner.py establishes these supported paths:

| Path | Ledger sequence | Required interpretation |
|---|---|---|
| Fresh/clean install | v1 baseline_schema -> v2 mapping_and_derived_schema -> v3 normalized_fact_multi_source_provenance -> v4 one_current_report_version -> v5 market_daily_jalali_components -> v6 fx_rates_jalali_components -> v7 forecast_version_repository -> v8 remove_forecast_output_persistence -> v9 canonical_jalali_excel_writer -> v10 market_fx_approval_scope_schema -> v11 canonical_share_history -> v12 valid_jalali_and_derived_input_guards | v1-v8 prerequisites precede canonical v9. v8 drops forecast output tables; v9 adds canonical inputs. v10 needs canonical v9 and eligible Market/FX schema; v11 adds lifecycle/share history; v12 validates exact Jalali dates and derived-input uniqueness. |
| Supported historical v9 | Existing v1-v8 plus preserved v9 codal_excel_source_metadata -> v10 canonical_jalali_excel_writer_after_legacy_v9 -> v11 market_fx_approval_scope_schema_after_legacy_v9 -> v12 canonical_share_history_after_legacy_v9 -> v13 valid_jalali_and_derived_input_guards_after_legacy_v9 | Do not rewrite v9. Migration 10 requires the completed v9 canonical/Market/FX schema and fails closed when it is incomplete. Every already-applied v10+ name must match this continuation. |

Migration 8 is the only explicitly destructive table drop in this chain (forecast_versions and forecast_input_refs); use the existing preservation gate. Migration 10 rebuilds fx_rates and fx_conversion_rules to adjust rate_type checks, then installs partial unique indexes uq_market_daily_jalali_identity and uq_fx_jalali_identity plus four completeness triggers (INSERT/UPDATE for each table). Migration 11 installs triggers trg_company_use_start_immutable, trg_company_use_start_no_delete, trg_share_observations_no_update, trg_share_observations_no_delete, trg_share_observation_insert_guard, and trg_share_observation_supersedes_guard. Migration 12 on clean installs (v13 on historical lineage) adds uq_derived_input_normalized_source_role and uq_derived_input_derived_source_role; date triggers trg_{market,fx,canonical_period_start,canonical_period_end,share_effective,software_use_start}_jalali_valid_{insert,update}; and trg_canonical_period_date_order_{insert,update}. Names in braces are expanded by runner.py to exact table-specific names.

The owner-recorded historical target state is v13, as captured in Master Packet ?9.59, but no database was opened in this review. This is repository/source reconciliation, not target readiness or migration authorization. The runner does not maintain checksums or a schema fingerprint; matching ledger names alone is insufficient. Preserve existing records, legacy tables, user objects, and all eight non-BANK FZAR/METALS fractional rows. Do not infer BANK facts or rewrite legacy data.

The current runner tests include clean-path max version 12 and failure on an incomplete historical-v9 schema; the repository also has tests for mixed-lineage refusal, migration 12 schema/data guards, date validity, period identity, and source-input uniqueness. Test execution was not performed for this documentation update.

## PROMPT 5 catalog migration — 2026-12-03

The clean lineage now ends at migration 13 (`company_report_template_catalog`); the historical-v9 continuation ends at migration 14 (`company_report_template_catalog_after_legacy_v9`). The new increment preflights legacy `canonical_reports.report_type_id` values and refuses unsupported types without reclassification. It then creates the normalized catalog, seeds only `MONTHLY_ACTIVITY` and `PERIODIC_FINANCIAL`, adds nullable `canonical_report_versions.template_version_id` when absent, and installs guarded type/lifecycle/layout triggers. The migration uses a physical `BEGIN IMMEDIATE` SQLite transaction so a failure rolls back DDL and data changes together. Historical canonical rows remain unbound rather than receiving inferred template identities.

New authored migration tests cover both lineage tails, catalog/FK presence, and unsupported-type preflight rollback. No test, migration, or database was executed by the implementer. Task 013 / DB-MIG-003 remains PARTIAL pending owner-run disposable-database schema and rollback verification.

## 17. Current-source lineage extension and destructive-operation revalidation — 2026-12-13

This addendum supersedes the 2026-12-02 version table above as a statement of current repository source. It does not establish that any installed database has reached these versions.

### 17.1 Current source lineages

| Path | Current source ledger sequence |
|---|---|
| Clean install | v1–v19; final migration: nullable_check_integrity_guards |
| Historical v9 continuation | preserved legacy v9 codal_excel_source_metadata, then v10–v20; final migration: nullable_check_integrity_guards_after_legacy_v9 |

The source delta after the prior v12/v13 plan is:

| Clean | Historical-v9 | Current name / material effect |
|---:|---:|---|
| 13 | 14 | company_report_template_catalog — creates normalized template/catalog tables, seeds the two supported report types, adds template version reference and guards. Preflights unsupported legacy report types. |
| 14 | 15 | template_catalog_guard_hardening — rebuilds version/node/binding and related guards. |
| 15 | 16 | template_catalog_mutation_hardening — adds cross-node span, BODY-range, slot and binding mutation guards. |
| 16 | 17 | canonical_value_conversion_policy — adds nullable per-fact conversion policy and INSERT/UPDATE validation triggers; historical rows remain NULL. |
| 17 | 18 | shared_bank_template_scope — rebuilds company_table_template to support shared BANK/industry scope, temporarily disables FK enforcement, preserves the original FK setting and compares pre-existing versus resulting FK violations. |
| 18 | 19 | forecast_output_persistence_removed_final — checks external FK/view/trigger dependencies and drops forecast_input_refs then forecast_versions. |
| 19 | 20 | nullable_check_integrity_guards — preflights six existing NULL/UNKNOWN violations and installs direct-SQL INSERT/UPDATE guards. |

### 17.2 New stop conditions and review requirements

1. The prior plan's statement that Migration 8 is the only destructive Forecast table drop is no longer current. Migration 18 clean / 19 historical-v9 also drops forecast_input_refs and forecast_versions. The current implementation checks external FK/view/trigger dependencies but does not preflight whether either table contains rows before DROP TABLE. Do not apply this migration to any target until the owner supplies read-only row counts and explicitly approves the disposition of any retained rows. A dependency-free table may still contain business/audit data.
2. Migration 17 clean / 18 historical-v9 rebuilds company_table_template. Its source uses PRAGMA foreign_keys=OFF, BEGIN IMMEDIATE, removes/recreates a root-table-dependent trigger, and compares prior and resulting FK violation sets. This is a specialized rebuild, not a generic safe-rebuild abstraction. Require exact trigger SQL, index, FK and row/key preservation evidence on the target-specific rehearsal.
3. Migrations 13–16 and 19/20 add catalog tables, multiple trigger families, conversion policy and nullable integrity guards. Their existence in source does not establish that the installed main DB or every supported environment has applied them. The F-02 guard behavior in v19/v20 still requires the current owner-run test command and exact lineage ledger verification.
4. Migration 16 leaves existing canonical value_conversion_policy rows NULL intentionally; the canonical reader rejects those rows until explicitly re-ingested. No backfill or inference is authorized by this plan.
5. The owner-run historical-v9 recovery/restoration evidence in Master Packet §9.59 establishes a restored target at v13 on 2026-12-01. The owner-run numeric storage audit in §9.60 is a bounded read-only data profile, not a full current environment inventory. No owner-run evidence was located here proving the restored application DB has applied v14–v20 or that all other environments match the current source.

### 17.3 Required next owner evidence

- For each environment: exact application build/commit, launcher working directory, resolved SQLite path from the application connection, SQLite version/journal mode, PRAGMA database_list, complete schema_migrations version/name ledger, sqlite_master table/index/trigger/view definitions, PRAGMA table_info/foreign_key_list/index_list, integrity_check, foreign_key_check, and non-sensitive row/duplicate/null summaries.
- For Migration 18/19: explicit owner disposition of forecast_versions and forecast_input_refs, including whether either table exists or contains rows on each target; no automatic drop based solely on source migration code.
- For Migration 17/18: target-specific schema/trigger/FK preservation evidence and owner-run regression output for both clean and historical-v9 lineages.
- For Migration 19/20: owner-run full F-02 behavior matrix and exact final ledger/source revision match.

**Status:** Task 011 / DB-MIG-001 remains PARTIAL; Task 012 / DB-MIG-002 remains PARTIAL. The current source chain is now v1–v19 / historical-v9 v10–v20, while the owner-recorded restored target is v13. This discrepancy is a planning/evidence gate, not permission to run migrations. No database, backup, staging or recovery artifact was opened or changed; no migration or test was executed for this addendum.