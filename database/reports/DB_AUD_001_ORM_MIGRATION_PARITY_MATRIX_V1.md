# Task 001 — ORM ↔ Migration DDL Parity Matrix V1

**Scope:** Source-level comparison of active SQLAlchemy ORM declarations with migration DDL in both supported lineages.  
**Evidence boundary:** This is not a live-database inspection. No migration, test, PRAGMA, or SQLite execution was performed for this report.  
**Current source lineage mapping (revalidated 2026-12-13):** Clean install uses migrations 1–19. Historical-v9 continuation uses a separate migration list 10–20 and reuses the relevant migration functions with version offsets. These are source-defined paths, not installed-database evidence.

## Executive result

The in-scope source comparison is complete. The important distinctions are:

1. A confirmed lineage-dependent FK omission remains in migration 2 for three ALTER-added legacy columns (recorded earlier in DB-WL-058).
2. Market/FX Jalali CHECK constraints declared by ORM are not physically added by the historical ALTER path; later migration-12 triggers provide runtime enforcement and are stricter for actual Jalali date validity. This is a DDL-shape mismatch with compensating enforcement, not proof of a currently exploitable data-integrity gap.
3. The migration-created `canonical_approvals` schema has server defaults for `is_active` and `scope_json` that are not declared as server defaults in ORM metadata. The `scope_json` column itself is introduced by ALTER in the FX/approval-scope migration.
4. The migration-13 addition of `canonical_report_versions.template_version_id` has the same nullable FK target and `ON DELETE RESTRICT` semantics as the ORM.
5. The migration-17 template-root rebuild matches the current model's declared columns, FK actions, CHECK expressions and partial unique indexes. The previously recorded nullable-CHECK/SQL-NULL issue remains applicable. The rebuild recreates managed objects, not arbitrary external indexes/triggers.

## Consolidated discrepancy register

| ID | Area / lineage | ORM contract | Migration source | Classification | Impact / disposition |
|---|---|---|---|---|---|
| P-A01 | Migration 2; legacy tables missing columns | `financial_metrics.parent_metric_id` references `financial_metrics.metric_id` with `ON DELETE SET NULL`; `normalized_financial_facts.raw_fact_id` references `raw_financial_facts.raw_fact_id`; `mapping_decision_id` references `mapping_decisions.mapping_decision_id`. | `_apply_mapping_and_derived_schema` adds all three with bare `INTEGER` definitions. | **Confirmed source-level, lineage-dependent FK mismatch** (DB-WL-058). | A pre-v2 database whose columns are added by ALTER does not receive these FKs; later `create_all` does not retrofit them. Clean creation of these tables from metadata does include the declared FKs. Required acceptance evidence: construct the legacy pre-v2 shape, upgrade, inspect FK lists and reject orphan references. |
| P-A02 | Market/FX Jalali columns; clean v5/v6 then v12, legacy v11/v12/v13 offsets | `MarketDaily` and `FXRate` declare month/day range CHECKs and all-or-none Jalali identity CHECKs, plus their natural-key partial unique indexes. | Migrations 5/6 add the three Jalali columns as bare nullable INTEGERs. Migration 10 (clean) / 11 (legacy) rebuilds FX tables to extend the rate_type CHECK with EXCHANGE_CENTER, copies all columns and replays table-owned SQL indexes/triggers; it also creates the unique partial Jalali identity indexes for MarketDaily/FXRate and incomplete-tuple INSERT/UPDATE guards. It does not add the ORM Jalali CHECK clauses. Migration 12 (clean) / 13 (legacy) adds full Jalali date-validity triggers, including month/day and leap-year validation. | **DDL-shape mismatch with compensating trigger enforcement.** | Physical schema CHECK inventory differs from ORM metadata. The migration triggers enforce the complete/valid date invariant and include stronger year/leap-day validation. Do not report this as an unmitigated runtime hole without further evidence. Acceptance should compare CHECK inventory and test equivalent/relevant INSERT/UPDATE rejection in both lineages. |
| P-A03 | `canonical_approvals`; both lineages | `CanonicalApproval.scope_json` is non-null with client-side `default="{}"`; `is_active` is non-null with client-side `default=True`. Neither field declares `server_default`. | Migration 9 / legacy migration 10 creates the table with `is_active BOOLEAN NOT NULL DEFAULT 1`, initially without `scope_json`. Migration 10 / legacy migration 11 adds `scope_json TEXT NOT NULL DEFAULT '{}'`. | **Confirmed ORM-vs-migration server-default mismatch.** | Direct SQL inserts omitting these fields behave differently between metadata-created schema and migration-created schema. The migration behavior is explicit and compatible with existing rows; decide in a later implementation review whether ORM metadata should declare matching server defaults or whether migration defaults are intentionally migration-only. |
| P-A04 | `canonical_report_versions.template_version_id`; clean migration 13 / legacy migration 14 | Nullable integer FK to `company_table_template_version.template_version_id`, `ON DELETE RESTRICT`. | `_apply_company_report_template_catalog` adds the column as `INTEGER REFERENCES company_table_template_version(template_version_id) ON DELETE RESTRICT` when absent. | **Aligned.** | Nullability, target and delete action match. No discrepancy identified in this addition. |
| P-A05 | `company_table_template`; clean migration 17 / legacy migration 18 | Root model defines `template_id`, `scope_type`, `company_id`, `industry_code`, `report_type_id`, `created_at`, `created_by`; three RESTRICT FKs; two CHECKs; two scope-specific partial unique indexes. | When scope columns are absent, the rebuild DDL recreates the same columns/defaults, all three RESTRICT FKs, both CHECK expressions, copies existing roots as COMPANY scope, then recreates the two partial unique indexes. It recreates root identity UPDATE/DELETE triggers and the template-version approval guard. | **Aligned for managed schema objects; conditional preservation limitation.** | No missing model FK/index/CHECK was found in the rebuild definition. The migration does not generically snapshot/replay arbitrary third-party indexes/triggers attached to the root; only the known managed objects are recreated. This matters only if such external objects exist. The standard catalog path creates the current model tables in migration 13/14 before the scope migration. |
| P-A06 | Template scope CHECK and preflight; clean migration 17 / legacy migration 18 | `chk_company_template_scope` has nullable `industry_code` and SQL three-valued logic can yield UNKNOWN for INDUSTRY + NULL. | Rebuild uses the same CHECK expression. The subsequent preflight uses `WHERE NOT (<scope expression>)`, which also does not select UNKNOWN rows. | **Known nullable-CHECK/NULL-validation candidate**, already documented in DB-WL-053/057. | Not a new finding. It remains in the test-gap assessment: explicit INDUSTRY + NULL rejection must be proven or the predicate hardened. |
| P-A07 | `canonical_approvals` raw table DDL; both lineages | ORM metadata declares the same columns, key/uniqueness intent and nullability. | Raw migration creates `approval_id INTEGER PRIMARY KEY`, `approval_ref ... UNIQUE`, the compound identity UNIQUE and server default for `is_active`; scope_json is appended later. | **Mostly aligned structure; current server defaults aligned in ORM (see P-A03 historical correction).** | No additional PK/unique/FK defect identified from the source comparison. |

## Rebuild and ALTER preservation review

### FX rebuild (migration 10 clean / 11 historical-v9)

- The helper only accepts `fx_rates` and `fx_conversion_rules`; it refuses the rebuild if another table has an FK referencing the target.
- It derives the replacement CREATE TABLE from the existing table SQL, modifies the `rate_type IN (...)` list, copies every existing column by name, drops/renames the table, then replays SQL-backed indexes and triggers attached to that table.
- Inline/table UNIQUE and CHECK constraints embedded in the original CREATE TABLE statement survive. Explicit SQL-backed indexes and triggers are replayed. SQLite autoindexes have no standalone SQL text and remain represented by the table DDL.
- Jalali columns were previously added with bare ALTER statements, so their model CHECKs are not retrofitted by this rebuild. Migration 10/11 adds unique partial identity indexes and all-or-none tuple guards; migration 12/13 adds full date-validity triggers as described in P-A02.
- No FK is declared on either FX model table; no FX-table FK omission was identified.

### Template root rebuild (migration 17 clean / 18 historical-v9)

- Rebuild is conditional on `scope_type` / `industry_code` being absent. It turns foreign keys off only for the rebuild transaction, snapshots prior FK violations, recreates the root with explicit RESTRICT FKs and CHECKs, copies existing company roots, and checks that the rebuild introduces no new FK violations before commit.
- It recreates the two declared partial unique indexes and known identity/approval triggers.
- It does not generically preserve arbitrary custom root indexes/triggers. No evidence was found in the reviewed source that such external objects are part of the supported contract.
- If scope columns already exist, it does not rebuild or retrofit constraints; the normal preceding catalog migration creates the current model schema from metadata.

### Canonical/template ALTER additions

- `canonical_report_versions.template_version_id`: FK and delete action match ORM (P-A04).
- `canonical_approvals.scope_json` and `is_active`: current ORM metadata declares matching server defaults; the older P-A03 mismatch statement is superseded by the 2026-12-18 source reconciliation.
- `canonical_fact_provenance.source_token`: nullable TEXT addition matches the nullable ORM field.
- `canonical_financial_facts.value_conversion_policy` (migration 16 clean / 17 legacy): nullable column intentionally preserves historical NULL rows; INSERT/UPDATE triggers enforce the new policy for writes. This is an intentional transition design, not a mismatch requiring backfill.

## Lineage mapping

| Schema operation | Clean-install lineage | Historical-v9 continuation |
|---|---:|---:|
| Mapping/derived ALTERs | 2 | Pre-existing historical baseline; legacy continuation does not replay clean migration 2 |
| Market Jalali columns | 5 | Pre-existing legacy schema |
| FX Jalali columns | 6 | Pre-existing legacy schema |
| FX + approval scope change | 10 | 11 |
| Template catalog creation / template_version_id | 13 | 14 |
| Value-conversion policy | 16 | 17 |
| Template shared BANK scope rebuild | 17 | 18 |
| Final Forecast-output removal | 18 | 19 |
| Nullable integrity guards | 19 | 20 |

## Overall Package A conclusion

The migration 10/11, 12/13, 13/14, 16/17, 17/18, 18/19 and 19/20 source comparisons are now reconciled to the current clean v1–v19 / historical-v9 v10–v20 lineages. The source-level discrepancy register is consolidated above. The main confirmed structural divergence is P-A01; P-A03 is a server-default metadata divergence; P-A02 is a CHECK-DDL shape divergence with compensating trigger enforcement; P-A05 is aligned for declared/managed objects with a conditional external-object preservation limitation. Previously logged nullable CHECK candidates remain open for Package B rather than being silently treated as resolved.

**No application code, migration source, model, or tests were modified. No tests or migrations were executed. No operational database was inspected.**

## Current-source delta — 2026-12-13

- Current clean lineage ends at v19 `nullable_check_integrity_guards`; historical-v9 continuation ends at v20 `nullable_check_integrity_guards_after_legacy_v9`. The prior v1–18 / v10–19 endpoint statement is historical.
- P-A02 version attribution is corrected: Migration10/11 extends the FX rate_type CHECK with EXCHANGE_CENTER and creates unique partial Jalali identity indexes plus incomplete-tuple guards; Migration12/13 adds full Jalali date-validity triggers. The DDL-shape mismatch remains, but the source includes compensating physical enforcement.
- Migration16/17 adds nullable `canonical_financial_facts.value_conversion_policy` and write guards; old facts intentionally remain NULL. Migration17/18 performs the shared BANK root rebuild. Migration18/19 removes forecast persistence tables. Migration19/20 installs the six nullable-integrity guard families.
- The latest Task 013 source test file now includes F-02 six-case direct-SQL INSERT/UPDATE coverage across metadata-created, clean-migrated and historical-v9-migrated fixtures; F-03 default parity across those three schema paths; and F-04 Jalali direct-SQL invalid/incomplete date checks across clean and historical-v9 paths. These tests were authored/reviewed in source but have not yet received a new owner-run result.
- F-01 remains the confirmed migration-2 omission. The new matrix does not create the required pre-v2 legacy shape with the three columns absent; owner decision and dedicated pre-v2 fixture remain separate blockers.

**Status:** Task 001 remains PARTIAL. This is a source-only lineage/parity update; no tests, migrations, SQLite/PRAGMA or installed database were executed or inspected.

## Current-source crosswalk — Company and Industry (2026-12-17)

**Scope and method:** static source comparison of `src/models/entity.py`, the current migration runner, seed implementation and registered migration histories. This section supersedes earlier lineage endpoint statements in this matrix. It does not assert installed-schema parity; no database, PRAGMA, migration or test was executed.

### ORM contract

| Object | ORM declaration | Effective schema contract / observations |
|---|---|---|
| `industries` | `industry_id INTEGER PK AUTOINCREMENT`; `industry_code VARCHAR(50) NOT NULL UNIQUE`; `industry_name VARCHAR(150) NOT NULL`; nullable self-FK `parent_industry_id → industries.industry_id ON DELETE SET NULL`. | No additional Industry CHECK, named index or explicit server default is declared in the model. The seven approved seed codes/names are application seed policy, not a SQL CHECK constraint. |
| `companies` | `company_id INTEGER PK AUTOINCREMENT`; nullable unique `national_id VARCHAR(20)`; non-null `ticker VARCHAR(50)`; non-null `company_name VARCHAR(200)`; non-null `industry_id → industries.industry_id` (default NO ACTION); nullable `codal_symbol VARCHAR(50)`, `fiscal_year_end VARCHAR(10)`; non-null `status VARCHAR(30)`; non-null `is_active BOOLEAN`; nullable `created_at DATETIME`. | Table-level metadata declares global unique index `uq_company_ticker(ticker)` and partial unique index `uq_company_codal_symbol(codal_symbol) WHERE codal_symbol IS NOT NULL`. These index declarations are the current ORM contract. |
| `industry_catalog_seed_history` | Separate ORM model: `seed_version INTEGER PK`, non-null `catalog_name VARCHAR(100)`, non-null `definition_sha256 VARCHAR(64)`, non-null `applied_at DATETIME`; CHECKs require positive version and 64-character hash. | It is migration-owned, not part of baseline bootstrap. Migration 21/22 installs the table and three SQLite guards; ORM metadata alone does not provide append-only behavior. |

### Migration lineage crosswalk

| Contract element | Clean lineage | Historical-v9 lineage | Result |
|---|---|---|---|
| Initial `industries` and `companies` tables | Migration 1 `baseline_schema` uses current Base metadata for non-canonical tables. | Historical v1 baseline is pre-existing; continuation begins at v10. | Columns, nullability, PKs and declared FKs originate from the baseline schema. A legacy v1 schema is not proven identical merely by the continuation registry. |
| Company ticker/codal-symbol uniqueness | Migration 9 `canonical_jalali_excel_writer` preflights duplicate ticker and non-null codal_symbol values, then creates the two named unique indexes. | Migration 10 `canonical_jalali_excel_writer_after_legacy_v9` runs the same connection-level function. | The migration DDL matches the current model index intent. A duplicate causes fail-closed refusal before index creation. |
| Industry catalog seed definitions | Seed script validates the approved seven-code catalog; it does not create a SQL CHECK constraint over `industry_code`. | Same application seed contract. | Catalog membership/name correctness is enforced by seed preflight and persistent version evidence, not by a database CHECK/FK to a catalog-code table. |
| Seed version history | Migration 21 `industry_catalog_seed_history`. | Migration 22 `industry_catalog_seed_history_after_legacy_v9`. | Both call the same connection-level DDL function; table PK/CHECKs plus UPDATE/DELETE immutability and monotonic INSERT triggers are migration-installed. |
| Company → Industry FK | Baseline metadata declares a normal FK with NO ACTION delete behavior. | Depends on the pre-existing historical-v9 baseline; no later Company/Industry FK retrofit was identified in the continuation. | Source-level declaration is clear; exact physical FK presence in a particular installed historical database remains owner evidence, not inferred. |
| Industry self-FK | Baseline metadata declares `parent_industry_id` with `ON DELETE SET NULL`. | Depends on the pre-existing historical-v9 baseline; no continuation retrofit identified. | Same installed-schema caveat. |

### Discrepancy and evidence register

1. **Company unique indexes — aligned in current source.** Earlier metadata omission was fixed: ORM now declares the same global ticker index and partial non-null codal-symbol index that migration 9/10 installs. This is source alignment, not an owner-run physical-schema assertion.
2. **Industry catalog membership — intentionally application-enforced.** The seven-code approved set is not encoded as a SQL CHECK or FK to a catalog lookup table. Seed execution rejects unapproved existing codes, name drift, DB-ahead-of-code, history gaps and fingerprint mismatch before writes. Direct SQL can still create an unapproved Industry unless a separate database guard is designed and approved; do not describe the seed script as universal DB enforcement.
3. **Seed-history append-only controls — migration-dependent.** The ORM model carries PK/CHECK declarations but cannot express the SQLite mutation/monotonic triggers. Generic metadata bootstrap is explicitly prevented from creating this table; seed requires the migration-owned trigger definitions. Clean v21 and historical-v9 v22 source paths are registered.
4. **Historical baseline uncertainty.** The historical-v9 continuation does not recreate `companies`/`industries`; it assumes the legacy baseline. The owner-supplied installed inventory and FK check are evidence for one local file only, not all deployments or proof of the live process target.
5. **No deletion/rename policy inferred.** The model's Industry parent FK permits SET NULL for parent deletion; Company's Industry FK defaults to NO ACTION. No broader immutable Industry-row policy is inferred from the ORM. Catalog seed drift is fail-closed, but that is not equivalent to a database-wide UPDATE/DELETE trigger.

### Current lineage endpoints

| Path | Registered source endpoint |
|---|---|
| Clean | v1–v21; terminal `industry_catalog_seed_history` |
| Historical-v9 | v1–v22; v9 remains `codal_excel_source_metadata`, continuation v10–v22; terminal `industry_catalog_seed_history_after_legacy_v9` |

**Disposition:** This Company/Industry segment of Task 001's crosswalk is delivered at source level. Task 001 remains PARTIAL: full crosswalk for all ORM tables, compiled metadata-vs-physical DDL comparison, complete installed-schema evidence and owner verification remain open. Task 003 remains PARTIAL because catalog/data-state and dynamic/external caller evidence remain owner-gated. No test, migration, database or data operation was performed.


## Current-source crosswalk — FinancialPeriod, Report and ReportVersion (2026-12-17)

**Scope and method:** static comparison of `src/models/period.py`, `src/models/report.py`, baseline metadata bootstrap and the registered clean / historical-v9 migration lists in `src/migrations/runner.py`. No database, PRAGMA, migration or test was executed. This is source-level evidence only.

### ORM contract

| Object | ORM columns and constraints | Defaults / indexes |
|---|---|---|
| `financial_periods` | `period_id` integer PK autoincrement; non-null `company_id` FK to `companies.company_id`; non-null `period_type VARCHAR(20)`; non-null `start_date DATE`, `end_date DATE`; non-null `fiscal_year INTEGER`; nullable `fiscal_quarter INTEGER`; non-null `months_length INTEGER`; non-null `is_ytd BOOLEAN`. CHECKs: `end_date >= start_date`; period_type in MONTH, QUARTER, SEMI_ANNUAL, NINE_MONTH, ANNUAL, TTM. UNIQUE(`company_id,fiscal_year,period_type,end_date`). | `is_ytd` has SQLAlchemy client-side default False only; no server default. No CHECK is declared for fiscal_quarter range or months_length positivity. |
| `reports` | `report_id` integer PK autoincrement; non-null `company_id` FK to companies; non-null `report_type VARCHAR(100)`; nullable unique `codal_tracking_id VARCHAR(100)`; non-null `title VARCHAR(300)`; non-null `financial_period_id` FK to financial_periods; nullable `source_url VARCHAR(500)`; nullable self-FK `original_report_id`; non-null `is_correction BOOLEAN`; nullable `created_at DATETIME`. | `is_correction` client-side default False; `created_at` client-side UTC-naive default. No named secondary index declared. SQLite UNIQUE permits multiple NULL codal_tracking_id values. |
| `report_versions` | `report_version_id` integer PK autoincrement; non-null `report_id` FK to reports; non-null `version_number INTEGER`; non-null `publication_datetime DATETIME`; non-null `is_current_version BOOLEAN`; non-null `is_restated BOOLEAN`; nullable self-FK `supersedes_version_id`; nullable `created_at DATETIME`. UNIQUE(`report_id,version_number`). | Client defaults: version_number=1, is_current_version=True, is_restated=False, created_at UTC-naive. Partial unique index `uq_report_current_version(report_id) WHERE is_current_version IS TRUE`. |

### Migration lineage mapping

| Schema element | Clean lineage | Historical-v9 continuation | Source-level conclusion |
|---|---:|---:|---|
| FinancialPeriod, Report, ReportVersion table creation | Migration 1 `baseline_schema` calls `Base.metadata.create_all` for all non-canonical tables. | Pre-existing historical baseline; continuation starts at v10 and does not recreate these three tables. | Their columns, FKs, CHECKs, UNIQUE constraints and model indexes originate in the respective baseline. Historical-v9 continuation assumes those tables already exist. |
| One-current-version partial unique index | Migration 1 metadata bootstrap may create the ORM-declared partial index; Migration 4 `one_current_report_version` explicitly preflights duplicate current rows and issues `CREATE UNIQUE INDEX IF NOT EXISTS`. | The continuation does not contain a corresponding migration 4; historical-v9 baseline must already carry the index or equivalent enforcement. | Clean path has explicit preflight + idempotent index installation. Historical-v9 physical presence is not established by continuation source and requires installed-schema evidence. |
| ReportVersion (report_id, version_number) uniqueness | Migration 1 metadata bootstrap. | Historical-v9 baseline dependency. | No later dedicated retrofit was identified. |
| Report / FinancialPeriod FKs and constraints | Migration 1 metadata bootstrap. | Historical-v9 baseline dependency. | No later dedicated retrofit for these table constraints was identified in the continuation. |

### Findings and discrepancy register

1. **FinancialPeriod declared constraint set:** date ordering, six-value period type domain, and company/fiscal-year/type/end-date uniqueness are declared in ORM and are therefore created by the clean metadata baseline. No separate later migration adds or changes these constraints. The model does not constrain `fiscal_quarter` to 1–4 or require positive `months_length`; do not claim those validations exist at DB level.
2. **Report uniqueness semantics:** `codal_tracking_id` is nullable and unique. Under SQLite semantics, multiple NULL values remain allowed; this is consistent with optional external tracking IDs. The Report self-FK for `original_report_id` and company/period FKs are baseline-created, with default NO ACTION delete behavior.
3. **ReportVersion version identity:** the composite UNIQUE(report_id, version_number) is baseline metadata. The self-reference `supersedes_version_id` is nullable and has default NO ACTION delete behavior. No additional monotonic version-number or supersedes-cycle constraint is declared by this model/migration set.
4. **Current-version invariant:** the partial unique index permits at most one row with `is_current_version=1` per report; it does not require every report to have one current version. Clean Migration 4 first rejects existing duplicate-current groups and then installs the index. The ORM also declares the same partial unique index, so a metadata-created clean schema receives the index at table creation; Migration 4 is an explicit defensive/idempotent enforcement step.
5. **Historical-v9 evidence gap:** because the historical-v9 path assumes a pre-existing schema and its continuation has no version-4 equivalent, source inspection cannot establish whether every historical-v9 installation has the current-version partial index. The local owner inventory's FK/integrity results do not replace a targeted index inventory. Do not silently add an index or new migration here without a verified owner target and migration design.
6. **Defaults are client-side, not server-side:** the listed SQLAlchemy defaults for FinancialPeriod/Report/ReportVersion are Python-side defaults, not DDL server defaults. Direct SQL inserts omitting those fields may therefore behave differently from ORM inserts. No server-default parity should be inferred.

### Updated disposition

The FinancialPeriod / Report / ReportVersion source crosswalk segment is delivered. Together with the preceding Company/Industry segment, four principal ORM entities plus seed history are now mapped at source level. Task 001 remains PARTIAL: remaining ORM entities, compiled metadata-vs-physical DDL comparison, historical-v9 installed index/FK evidence and owner verification remain open. No source code or migration was modified; no test, migration, PRAGMA, operational database or data operation was performed.


## Current-source crosswalk — FinancialMetric / Raw & Normalized Facts / Mapping / Derived provenance (2026-12-17)

**Scope and method:** static comparison of `src/models/normalized.py`, `src/models/normalized_provenance.py`, and the registered clean / historical-v9 migration paths in `src/migrations/runner.py`. This section describes source contracts, not the physical state of an installed database. No tests, migrations, PRAGMA calls, or database access were performed for this segment.

### ORM contract

| Object | Keys, relationships and constraints | Important limits / observations |
|---|---|---|
| `raw_financial_facts` (`RawFinancialFact`) | Integer autoincrement PK `raw_fact_id`; non-null FKs to Company, ReportVersion and FinancialPeriod; required `raw_item_name`; optional item code, value, unit, currency and source coordinates. | No natural-key UNIQUE constraint or explicit CHECK is declared. `value` is `NUMERIC(30,4)`; this is a schema capability for fractional values and must not be confused with approval to store decimal financial values under the current BANK policy. |
| `financial_metrics` (`FinancialMetric`) | Integer autoincrement PK; unique non-null `metric_code`; required name/category/flow-or-stock; nullable Industry FK with `ON DELETE SET NULL`; nullable self-FK `parent_metric_id` with `ON DELETE SET NULL`. CHECKs constrain flow/stock, optional statement type and sign convention. | `value_type`, `sign_convention` and `is_derived` use client-side defaults, not server defaults. The model has no uniqueness rule for parent/child position or metric name. |
| `mapping_rules` (`MappingRule`) | Integer autoincrement PK; UNIQUE(`rule_code`, `rule_version`); description nullable; active flag non-null. | `is_active` has a client-side default only. No DB CHECK constrains rule-code/version syntax or enforces a single active version. |
| `mapping_decisions` (`MappingDecision`) | Integer autoincrement PK; required FK to RawFinancialFact; nullable FKs to FinancialMetric and MappingRule; CHECKs for method, review status, composition role and confidence range 0–100. | No uniqueness constraint prevents multiple decisions for the same raw fact. Reviewer/timestamp are nullable; confidence is `NUMERIC(5,2)`. `review_status` has a client-side default only. |
| `normalized_financial_facts` (`NormalizedFinancialFact`) | Integer autoincrement PK; required FKs to Company, FinancialPeriod, FinancialMetric and source ReportVersion; nullable FKs to RawFinancialFact and MappingDecision; UNIQUE(company, period, metric, source_report_version); CHECK on quality status. | `normalization_rule_id` is a nullable INTEGER with no declared FK. `value_irr` is `NUMERIC(30,4)`; quality status has a client-side default. |
| `normalized_financial_fact_inputs` (`NormalizedFinancialFactInput`) | Integer autoincrement PK; required FKs to NormalizedFinancialFact, RawFinancialFact and MappingDecision; CHECK on input role; UNIQUE(normalized_fact_id, raw_fact_id, mapping_decision_id). | This is the multi-source provenance bridge. All three identity columns are non-null, so the declared composite UNIQUE has no nullable-key ambiguity. |
| `derived_financial_facts` (`DerivedFinancialFact`) | Integer autoincrement PK; required FKs to Company, FinancialPeriod, FinancialMetric and source ReportVersion; UNIQUE(company, period, metric, formula code, formula version, source report version); CHECK on quality status. | Formula identity is versioned, but there is no FK to a formula registry. `value_irr` is `NUMERIC(30,4)`; calculated timestamp has a client-side default. |
| `derived_financial_fact_inputs` (`DerivedFinancialFactInput`) | Integer autoincrement PK; required FK to parent DerivedFinancialFact; nullable FKs to either NormalizedFinancialFact or another DerivedFinancialFact; CHECK requires exactly one of those two input references; UNIQUE(parent derived fact, normalized input, derived input, role). | The composite UNIQUE remains as a broad row-identity constraint. Two additional partial unique indexes (`uq_derived_input_normalized_source_role` and `uq_derived_input_derived_source_role`) prevent duplicate links by source kind and role. These two indexes are now declared in `DerivedFinancialFactInput.__table_args__` with SQLite predicates matching Migration 12; their physical enforcement is migration-owned on migrated databases. |

### Creation and lineage crosswalk

| Schema operation | Clean-install lineage | Historical-v9 continuation | Result |
|---|---:|---:|---|
| RawFinancialFact, FinancialMetric, NormalizedFinancialFact baseline tables | Migration 1 creates these from current `Base.metadata`. | Pre-existing historical baseline; continuation starts at v10 and does not replay Migration 1. | Clean source gets current ORM columns/FKs. Historical physical shape is not inferable from the continuation registry alone. |
| FinancialMetric extension columns | Migration 2 adds `statement_type`, `parent_metric_id`, `sign_convention`, `is_derived` if absent. | No Migration 2 replay; these columns are assumed to exist in the historical-v9 baseline. | ALTER definitions do not create the declared self-FK on `parent_metric_id`; clean metadata-created baseline and legacy ALTER shape can differ. |
| NormalizedFinancialFact extension columns | Migration 2 adds `raw_fact_id` and `mapping_decision_id` if absent. | No Migration 2 replay; historical baseline is assumed to contain them. | ALTER definitions do not create the two declared FKs. This was the confirmed F-01 source-level FK gap. |
| MappingRule, MappingDecision, DerivedFinancialFact, DerivedFinancialFactInput | Migration 2 creates these four tables from current ORM metadata. | Assumed to exist in the pre-existing historical-v9 baseline; no continuation creation migration for them. | Their declared PK/FK/UNIQUE/CHECK definitions are used on clean creation; historical physical parity requires owner evidence. |
| NormalizedFinancialFactInput multi-source bridge | Migration 3 creates the bridge table from ORM metadata. | Assumed to exist in the pre-existing historical-v9 baseline; no continuation replay of Migration 3. | Clean path creates its required FKs, role CHECK and composite UNIQUE. Historical installed presence/shape is not proven by later continuation source. |
| F-01 FK retrofit | Migration 20 `migration_2_foreign_key_retrofit`. | Migration 21 `migration_2_foreign_key_retrofit_after_legacy_v9`. | Both use the same connection-level SQLite rebuild. It validates required tables/columns, rejects orphan references before DDL, repairs exactly three FK relationships, preserves table data and managed SQL objects, and checks resulting FK metadata/actions. |

### Findings and follow-up

1. **F-01 is now represented in the model-to-lineage map.** The three affected relationships are `financial_metrics.parent_metric_id → financial_metrics.metric_id ON DELETE SET NULL`, `normalized_financial_facts.raw_fact_id → raw_financial_facts.raw_fact_id NO ACTION`, and `normalized_financial_facts.mapping_decision_id → mapping_decisions.mapping_decision_id NO ACTION`. Clean v20 and historical-v9 v21 install them. This is source-level evidence; the owner's W1 test result is recorded separately and no installed DB state is inferred here.
2. **Historical-v9 baseline remains a dependency.** Its continuation begins at v10 and does not recreate or independently verify the raw, metric, mapping, normalized, derived or provenance tables. The migration-20/21 retrofit checks the required tables and columns before proceeding, but this crosswalk cannot establish their original full column/constraint parity without the historical baseline DDL or owner-supplied installed-schema inventory.
3. **Derived-input duplicate edge is a schema candidate.** The XOR CHECK is present, but the four-column UNIQUE includes one NULL source column on every valid row. SQLite permits multiple UNIQUE rows when a constrained component is NULL; duplicate source edges may therefore pass. No change is made pending confirmation that duplicate-edge rejection is required and approval of a safe forward-only guard.
4. **Decimal-capable declarations need policy reconciliation.** Raw, normalized and derived fact values use `NUMERIC(30,4)`, and mapping confidence uses `NUMERIC(5,2)`. The current BANK storage policy says financial DB values are not decimal. The source schema permits fractional storage even if current ingestion/application policy intends integer values; whether to constrain/alter this is a separate approved design decision, not silently changed here.
5. **Normalization-rule provenance is incomplete at the FK layer.** `normalization_rule_id` is a nullable integer without a declared target FK. No target model/table or migration contract was established in this segment; do not infer a missing target or add one without a confirmed rule registry.
6. **Mapping decision multiplicity is not constrained.** Multiple decisions can reference one raw fact; this may be intentional for audit/review history. No uniqueness rule is inferred.

**Status:** This completes the third entity segment only. Task 001 remains PARTIAL; remaining models, full caller inventory, compiled-metadata comparison and installed-schema evidence remain open. No source model, migration, test or database was changed or executed for this audit segment.


## Current-source crosswalk — Canonical BANK storage and Template Catalog (2026-12-17)

**Scope:** Static ORM-to-migration review of `src/models/canonical.py`, `src/models/template_catalog.py` and `src/migrations/runner.py`. This is not an installed-schema inspection. No tests, migrations, PRAGMA calls or database operations were performed for this segment.

### Canonical storage entities

| Table / model | Key and relational contract | Uniqueness / checks / enforcement notes |
|---|---|---|
| `canonical_approvals` / `CanonicalApproval` | Integer PK; `approval_ref` required and unique. | Additional UNIQUE(`approval_kind`, `external_identity`, `approval_ref`). `scope_json` is part of current ORM and is added to older canonical installations by Migration 10 when absent. |
| `canonical_identity_bindings` / `CanonicalIdentityBinding` | Integer PK; required FK `approval_ref → canonical_approvals.approval_ref`. | UNIQUE(`identity_kind`, `external_identity`). `internal_id` is polymorphic and has no FK to Company or another target; referential validity is application/trigger policy, not a relational FK. |
| `canonical_company_fiscal_calendars` / `CanonicalCompanyFiscalCalendar` | `company_id` is PK and FK to Company with CASCADE; required approval_ref FK. | CHECK fiscal-year start month 1–12. One calendar row per company. |
| `canonical_ingestion_audits` / `CanonicalIngestionAudit` | `ingestion_id` is both PK and FK to IngestionRun with CASCADE. | Accepted/duplicate/rejected counts are nonnegative. One audit row per ingestion run. |
| `canonical_reports` / `CanonicalReport` | Integer PK; unique external report identity; required Company FK. | `report_type_id` has no declared ORM FK. Migration 13 seeds the two approved report types and installs INSERT/UPDATE triggers to reject unsupported report types. |
| `canonical_report_versions` / `CanonicalReportVersion` | Integer PK; required FK to CanonicalReport; optional self-FK `supersedes_version_id`; optional FK `template_version_id` to TemplateVersion with RESTRICT. Approval references for scenario, extraction standard and template each reference CanonicalApproval. | UNIQUE(report, version_number) and UNIQUE(report, source_identity, revision_identity); positive version number CHECK. Several identity fields (source artifact SHA, extraction standard, template identity/hash, owner) are required but not FK-backed registries. `template_version_id` is added by Migration 13 using ALTER TABLE if absent. |
| `canonical_financial_periods` / `CanonicalFinancialPeriod` | Integer PK; required Company FK. | Natural UNIQUE across company, temporal type and both date component tuples. CHECKs cover INSTANT/DURATION, component ranges, ordering, range semantics and month-length semantics. Gregorian validity of day-of-month (e.g. February length) is not established by these component-range CHECKs alone; Migration 12 adds real Jalali date guards. |
| `canonical_dimension_sets` / `CanonicalDimensionSet` | Integer PK; unique non-null canonical key. | One row per canonicalized dimension-set identity. |
| `canonical_dimension_members` / `CanonicalDimensionMember` | Integer PK; required FK to dimension set with CASCADE; required dimension/value approval refs to CanonicalApproval. | UNIQUE(dimension_set_id, dimension_id). A dimension may occur only once in a set. |
| `canonical_financial_facts` / `CanonicalFinancialFact` | Integer PK; required FKs to CanonicalReportVersion, CanonicalFinancialPeriod, FinancialMetric and CanonicalDimensionSet. | UNIQUE(report version, period, metric, dimension set). CHECKs bind value state to integer/null, origin to state, temporal type to duration basis, and constrain scenario. Migration 12 adds DB triggers for nullable-CHECK cases SQLite would otherwise treat as UNKNOWN; Migration 16 adds conversion-policy triggers; Migration 19 adds additional NULL integrity guards. |
| `canonical_fact_provenance` / `CanonicalFactProvenance` | Integer PK; required unique FK fact_id to CanonicalFinancialFact with CASCADE. | Exactly one provenance row per fact. Source identity, revision, artifact SHA, worksheet/cell coordinates, owner and source decimal text are stored as required provenance fields. `source_token` is added by Migration 10 if absent. |

### Template Catalog entities

| Table / model | Key and relational contract | Uniqueness / checks / enforcement notes |
|---|---|---|
| `canonical_report_types` | String PK. | CHECK restricts IDs to MONTHLY_ACTIVITY and PERIODIC_FINANCIAL. |
| `company_table_template` | String PK; nullable Company FK and nullable Industry FK, both RESTRICT; required report-type FK RESTRICT. | Scope CHECK requires exactly COMPANY with company_id or INDUSTRY with industry_code='BANK'. Separate partial unique indexes enforce one template per company/report type and one BANK industry template per report type. Migration 17/18 rebuilds legacy root schema into this shared BANK scope, preserving rows and caller-owned SQL objects; it replaces the old company-only uniqueness shape. |
| `company_table_template_version` | Integer PK; required template FK RESTRICT; nullable approval FK RESTRICT; composite self-FK (supersedes_version_id, template_id) ensures superseded version belongs to same template. | UNIQUE(template, version number), UNIQUE(template, version label), exact identity UNIQUE, scope identity UNIQUE, and UNIQUE(template, supersedes_version_id). Partial unique index permits at most one APPROVED version per template. CHECKs cover positive version/schema version, SHA-256 shape, lifecycle fields and no self-supersession. Trigger guards enforce lifecycle transitions, approval scope, sequential version/supersession and immutability. |
| `template_worksheet` | Integer PK; required TemplateVersion FK RESTRICT. | UNIQUE(version, sample ordinal), UNIQUE(version, sample name), composite identity UNIQUE(worksheet_id, version); positive ordinal and identity-strategy CHECK. |
| `template_layout_node` | Integer PK; composite FK (worksheet_id, template_version_id) to worksheet scope; composite self-FK (parent_node_id, worksheet_id) keeps parent in same worksheet. | UNIQUE(worksheet, node code), UNIQUE(worksheet, order), composite node/worksheet identity UNIQUE. CHECKs constrain TABLE/SUBTABLE, positive order, bounds and title/marker semantics. Triggers additionally require SUBTABLE parent to be a containing TABLE in same worksheet/version. |
| `template_node_range` | Integer PK; required node FK RESTRICT. | UNIQUE(node, role, range order). CHECKs constrain role, bounds, header-level semantics. BODY containment and mutation protection for active extraction spans are trigger-enforced. |
| `template_header_binding` | Node PK/FK RESTRICT; optional source-node FK RESTRICT. | CHECKs constrain OWN/INHERIT source shape and definition version. Triggers require inherited binding to point to the parent TABLE and prohibit local HEADER ranges/column slots for inherited headers. |
| `template_header_cell` | Integer PK; required node FK RESTRICT. | UNIQUE(node, ordinal) and UNIQUE(node, coordinate); positive ordinal. |
| `template_column_slot` | Integer PK; required node FK RESTRICT. | UNIQUE(node, slot code), UNIQUE(node, ordinal), UNIQUE(node, source column); positive indices and constrained role. |
| `template_extraction_span` | Integer PK; required node FK RESTRICT. | UNIQUE(node, source column, start row, end row) and UNIQUE(node, span order); bounds, fixed BLANK_GRAY_AS_ZERO policy and positive order CHECKs. Triggers reject same-node overlap, cross-node overlap within a worksheet/version, spans outside BODY ranges, invalid slot ownership and mutations that orphan persisted spans. |

### Creation and lineage mapping

| Operation | Clean lineage | Historical-v9 continuation |
|---|---:|---:|
| Canonical root tables (approval, identity, report/version, company fiscal calendar, ingestion audit, period, dimension, fact and provenance) | Migration 9 `canonical_jalali_excel_writer` | Migration 10 `canonical_jalali_excel_writer_after_legacy_v9` |
| Approval scope JSON and provenance source token compatibility additions; related Market/FX schema hardening | Migration 10 | Migration 11 |
| Real Jalali date and derived-input integrity guards | Migration 12 | Migration 13 |
| Template Catalog tables, report-type seeds, canonical report type triggers and template-version link column | Migration 13 | Migration 14 |
| Template lifecycle / parent / inherited-header / span guard hardening | Migration 14 | Migration 15 |
| Template mutation and persisted-span ownership hardening | Migration 15 | Migration 16 |
| Shared BANK scope rebuild of template root | Migration 17 | Migration 18 |
| Canonical value-conversion policy triggers | Migration 16 | Migration 17 |
| Nullable CHECK integrity triggers for canonical period/facts and template lifecycle/scope | Migration 19 | Migration 20 |

The historical-v9 continuation does not replay the clean baseline or historical migrations 1–9. It reuses the same canonical and catalog migration functions with shifted migration numbers. Therefore the source defines the continuation operations, but does not independently establish the full pre-existing historical-v9 baseline shape. The shared-scope migration has explicit fail-closed checks for supported legacy root columns, constraints and FKs before rebuilding `company_table_template`.

### Findings / boundaries

1. **Polymorphic identity binding:** `canonical_identity_bindings.internal_id` is not protected by a relational FK. Do not treat an active binding as proof that the referenced internal row exists without the binding service/approval guards.
2. **Report type enforcement is trigger-backed:** `canonical_reports.report_type_id` is not an ORM FK. The catalog migration installs INSERT/UPDATE triggers against the canonical report-type table. Static metadata-only comparisons will miss this enforcement.
3. **Approval and extraction identifiers are not all registry FKs:** CanonicalReportVersion stores required source/extraction/template identities and hashes, but only approval references and the optional template_version_id are FK-linked. Other identity correctness depends on approval-scope triggers and application contracts.
4. **Canonical period date validity:** component CHECKs bound months to 1–12 and days to 1–31 and enforce ordering; they do not alone establish actual calendar-day validity. Migration 12's SQLite triggers are an additional enforcement layer.
5. **Template integrity is intentionally split between relational constraints and triggers:** composite FKs keep layout parents and worksheet/version scopes aligned; triggers enforce containment, inherited-header behavior, draft-only layout edits, approval/lifecycle transitions and extraction-span non-overlap/ownership.
6. **Migration 17/18 root rebuild is a physical-shape transition:** it replaces legacy company-only scope with COMPANY or shared BANK INDUSTRY scope and replaces the old natural-key uniqueness with two partial unique indexes. It checks legacy shape, preserves original rows and caller-owned SQL objects, and fails closed on unsupported schema drift.
7. **Nullable CHECK hardening is explicit:** Migration 19/20 adds INSERT/UPDATE triggers for six NULL-sensitive combinations. This is separate from the table CHECK declarations and must be included in any effective-constraint inventory.
8. No installed database state, historical-v9 baseline parity or live trigger presence is claimed by this static review.

**Status:** This completes the fourth source crosswalk segment only. Task 001 remains PARTIAL; other model families, full caller inventory, compiled-metadata comparison and owner-supplied installed-schema evidence remain outstanding. No code, tests, migration or database was changed or executed.


## Task 001 — Market / FX / Share / Forecast ORM–DDL–lineage crosswalk (2026-12-17)

### MarketDaily

- ORM table `market_daily`: integer autoincrement PK; required Company FK; nullable legacy Gregorian `trade_date`; nullable Jalali year/month/day; nullable OHLC, adjusted close, volume, value, trade count and source.
- ORM declares legacy UNIQUE(company_id, trade_date), Jalali month/day CHECKs, all-or-none Jalali identity CHECK, and partial unique `uq_market_daily_jalali_identity(company_id, jalali_year, jalali_month, jalali_day)` for complete Jalali tuples.
- Clean Migration 5 / historical-v9 Migration 11 add the three Jalali columns as nullable INTEGER via ALTER; they do not retrofit the ORM CHECK clauses. Clean Migration 10 / historical-v9 Migration 11 approval-scope migration adds the partial unique Jalali index and INSERT/UPDATE incomplete-tuple triggers. Clean Migration 12 / historical-v9 Migration 13 add full Jalali calendar-validity triggers, including leap-day validation.
- Disposition: the ORM CHECK-vs-DDL CHECK shape differs, but migration triggers provide stronger runtime enforcement for the Jalali tuple/date. Legacy Gregorian UNIQUE does not establish Jalali identity; the partial Jalali unique index does. Existing pre-migration duplicate and partial-tuple preflight is fail-closed.

### FXRate and FXConversionRule

- ORM `fx_rates`: integer PK; nullable legacy Gregorian `rate_date`; nullable Jalali components; required currency pair, Numeric(18,4) rate and rate_type; nullable source. Legacy UNIQUE(rate_date,currency_from,currency_to,rate_type), rate_type CHECK, Jalali component/all-or-none CHECKs, and partial unique Jalali identity index across date/currency pair/type.
- ORM `fx_conversion_rules`: integer PK; required metric_type, conversion_method and rate_type; optional description; CHECKs restrict metric_type to FLOW/STOCK/MARKET_VALUE and rate_type to the declared rate family.
- Clean Migration 6 / historical-v9 Migration 12 add nullable Jalali components. Clean Migration 10 / historical-v9 Migration 11 rebuild both FX tables to extend rate_type with EXCHANGE_CENTER, preserving table columns, inline constraints, SQL indexes and triggers; the same migration installs the Jalali partial unique index and incomplete-tuple triggers and adds canonical approval scope/source-token columns. Clean Migration 12 / historical-v9 Migration 13 install complete Jalali date-validity triggers.
- The rebuild rejects external FK dependencies and preserves SQL-backed objects; ORM Jalali CHECKs are not physically added by ALTER/rebuild, but trigger enforcement supplies stronger runtime validation. No FK is declared by either FX ORM model. The Gregorian nullable-key UNIQUE does not ensure uniqueness for Jalali rows; the partial Jalali index does.
- Model rate_type CHECK allows OPERATIONAL/OFFICIAL/ESTIMATED/MANUAL_OPERATOR in addition to the currently approved feed-level FREE_MARKET and EXCHANGE_CENTER types. Treat this as a model's broader technical enum, not permission to ingest those types absent owner-approved feed policy.

### Share history and CorporateAction

- Legacy ORM declarations in `src/models/share_action.py`: `share_count_history` has Company FK, effective Gregorian date, integer shares, Numeric capital and UNIQUE(company_id,effective_date); `corporate_actions` has Company FK, optional announcement date, required effective date/action type, optional old/new counts, Numeric ratio and UNIQUE(company_id,effective_date,action_type). These declarations do not themselves establish an append-only policy, source revision identity, Jalali date semantics, or a CorporateAction-to-share-count writer transaction.
- The current canonical implementation is separate: `CanonicalShareObservation` and `CompanySoftwareLifecycle` are created by clean Migration 11 / historical-v9 Migration 12. The canonical observation has Company CASCADE FK, nonnegative BigInteger shares, required Jalali effective date, server timestamp, optional self-supersedes FK, one successor per predecessor, and partial unique root identity per company/date. Migration triggers enforce append-only observations, lock lifecycle start after observations exist, reject observations before declared software-use start, and require supersession to stay within the same company/effective date with no existing successor. Clean Migration 12 / historical-v9 Migration 13 adds full Jalali date validity.
- No migration in the registered path copies or reconciles legacy `share_count_history` / `corporate_actions` rows into canonical observations. This is a confirmed dual-model / data-lineage disposition gap, not an instruction to migrate or delete legacy rows. Task 010's policy choice (manual audited action vs ingestion unit) and actual writer/caller/transaction boundary remain owner decisions; no silent writer policy is selected here.
- Canonical schema limitation: the supersedes FK is self-referential and UNIQUE prevents multiple successors, while the migration trigger enforces same company/date and no prior successor. The schema does not encode a general CorporateAction relationship; event storage remains a separate unresolved contract.

### Forecast output persistence

- `ForecastVersion` and `ForecastInputRefModel` are intentionally declared under isolated `LegacyForecastBase`, not active application `Base` metadata. The legacy schema includes series/version UNIQUE, horizon/scenario/version CHECKs, input-reference uniqueness and FK actions.
- Clean Migration 7 creates the two legacy output tables; clean Migration 8 drops them. Clean Migration 18 performs a final guarded removal. Historical-v9 continuation does not replay the clean v7/v8 create/drop pair; historical-v9 Migration 19 performs the final guarded removal. The final removal checks external FKs and view/trigger dependencies before dropping.
- Current active ORM metadata cannot recreate these output tables through generic `Base.metadata.create_all()`. The forecast ORM file is retained only to reproduce the historical migration-7 schema. No active persisted Forecast output model is intended by the current migration contract.

### Lineage summary and residuals

| Domain | Clean lineage | Historical-v9 continuation | Source-level result |
|---|---|---|---|
| Market Jalali columns | v5; identity index/guards v10; valid-date guards v12 | v11; identity index/guards v11; valid-date guards v13 | Runtime identity/date guarded; ORM CHECK DDL shape differs |
| FX Jalali + rate enum | v6; rebuild/identity v10; valid-date guards v12 | v12; rebuild/identity v11; valid-date guards v13 | Runtime guarded; rebuild preserves managed SQL objects |
| Canonical share | v11; date guards v12 | v12; date guards v13 | Canonical append-only model and triggers present |
| Forecast output removal | v7 create, v8 drop, v18 final guarded drop | v19 final guarded drop | Legacy-only persistence removed from active schema |
| Legacy ShareCountHistory / CorporateAction | Baseline metadata path only if their modules are registered/imported; no dedicated forward migration or canonical copy path identified | Pre-existing baseline dependency; continuation does not establish their physical presence | Unresolved legacy/canonical disposition and caller/transaction policy |

At the time of this dated crosswalk, registered terminal endpoints were clean v21 and historical-v9 v22; later dated addenda below record the current v22/v23 endpoints. This crosswalk is source-level only. It does not assert installed-schema parity, run tests/migrations, inspect an operational database, or authorize legacy share data migration. Task 001 remains PARTIAL pending the remaining compiled-metadata/caller and owner evidence gates.


## Task 001 — Consolidated current gap register and disposition (2026-12-17)

This section supersedes stale interim status wording in the earlier P-A entries where later W1 implementation has resolved the original finding. It separates source mismatches from actual remaining Task acceptance gates.

| ID | Current item | Status | Disposition / next action |
|---|---|---|---|
| G-01 | Migration-2 ALTER-added FKs on FinancialMetric.parent_metric_id and NormalizedFinancialFact.raw_fact_id / mapping_decision_id | **RESOLVED IN SOURCE; owner-verified** | F-01 forward retrofit is registered clean v20 / historical-v9 v21. W1 owner suite: 198 passed; orphan preflight, exact FK actions, preservation and rollback covered. Historical P-A01 is superseded. |
| G-02 | Canonical approval server-default parity | **RESOLVED IN SOURCE; owner-verified** | W1 F-03 parity correction and final 198-pass owner suite supersede P-A03's earlier mismatch disposition. |
| G-03 | Nullable CHECK / NULL-sensitive integrity cases | **RESOLVED IN SOURCE; owner-verified** | W1 F-02 six NULL guards and final owner suite supersede the earlier P-A06 candidate. |
| G-04 | Market/FX Jalali CHECK DDL shape vs trigger enforcement | **DOCUMENTED; no unmitigated gap established** | ALTER paths do not reproduce all ORM CHECK clauses, but migration guards enforce complete and valid Jalali dates. Keep as metadata-vs-physical-DDL shape difference; do not add redundant migration without a demonstrated contract failure. |
| G-05 | Legacy ShareCountHistory/CorporateAction vs canonical share observations | **PARTIAL — owner policy clarified; no data bridge authorized** | Owner confirms manual entry of changed total share counts and user-managed history. The UI appends canonical observations with explicit supersession; default Stage 5 now uses canonical observations visible at the forecast cutoff, retaining the legacy reader only when no canonical observation is visible and failing closed on incomplete canonical coverage. No migration/dual-write bridges the stores. Future Excel consumption is possible but not confirmed as deployed. Legacy retention/data disposition and any external consumers remain unresolved. |
| G-06 | Market/FX actual Feed profiles and source caller/revision evidence | **OPEN — source/owner evidence required** | Domain and persistence contracts are mapped, but actual source column names/order, date/number formats, source revision/availability metadata and complete dynamic caller inventory are not established by ORM/DDL alone. Existing FX sample only establishes the approved EXCHANGE_CENTER feed choice; it does not establish a FREE_MARKET sample. |
| G-07 | Full compiled Base.metadata vs migration-created schema comparison across both lineages | **PARTIAL — normalized ORM-vs-physical comparator gate owner-verified; broader dispositions/acceptance remain** | `src/tests/test_task001_compiled_metadata_parity.py` compares ORM CHECK/UNIQUE/index/partial-predicate/server-default declarations with physical SQLite inventories on disposable clean-v22 and historical-v9-v23 fixtures; trigger/view SQL is inventoried separately as migration policy. Latest owner-provided `temp.md` run: **5 passed in 2.35s**; both `ORM_DDL_AUDIT[clean]` and `ORM_DDL_AUDIT[historical_v9]` report `differences: []`. The exact table-qualified partial-index predicate normalization resolved the last comparator delta. This verifies the focused comparator on disposable fixtures, not deployed-schema parity or overall Task 001 acceptance. G-07 and Task 001 remain PARTIAL pending remaining policy/acceptance dispositions and owner evidence. |
| G-08 | Complete repository-wide read/write/import/downstream caller inventory | **PARTIAL — static in-repository paths mapped** | Added `DB_AUD_004_MARKET_FX_SHARE_FORECAST_CALLER_INVENTORY_2026-12-17.md`: MarketDaily CSV writer/readers, FX XLSX writer, legacy and canonical share paths, Stage 5 consumers and retired Forecast output persistence are mapped. Dynamic imports, external hosts, scheduled jobs and deployed downstream consumers remain owner-confirmation scope. |
| G-09 | Installed-schema and live connection identity | **PARTIALLY SUPPLIED; residual owner evidence** | Owner supplied a read-only inventory for the declared local SQLite file and integrity/FK checks. This does not independently prove the live process connection identity or every deployment/environment. Do not repeat the same local inventory request unless scope changes; obtain only missing process/deployment evidence. |
| G-10 | Forecast output tables | **INTENTIONALLY REMOVED** | Legacy Forecast metadata exists only to reproduce historical Migration 7; clean v8 and v18, and historical-v9 v19 remove output persistence. This is not a request to recreate forecast output tables. |

### Task 001 remaining executable/owner gates

1. Produce the compiled metadata and exact migration DDL comparison artifact for clean and historical-v9 paths, using disposable fixtures only.
2. Finish the Market/FX/Share/Forecast static caller and downstream inventory, then isolate only genuinely dynamic/external caller questions.
3. Obtain only missing owner evidence: live process DB identity / additional deployment scope; approved legacy share-data disposition and writer policy; actual feed profiles/revision evidence where a real supported feed is claimed.
4. Map the above evidence to the authoritative Task 001 Outcome/AC source and complete the final acceptance reconciliation. No Wave or Task closure is implied by completion of this source crosswalk.

**Current disposition:** the five entity-level source crosswalk segments are complete in this matrix. Task 001 remains PARTIAL; W2 remains OPEN. No pytest, migration, operational database access, or data mutation was performed for this crosswalk.


## Task 001 — Compiled metadata structural parity test added (2026-12-17)

Added `src/tests/test_task001_compiled_metadata_parity.py`. It builds three isolated SQLite files under pytest `tmp_path`: direct `Base.metadata.create_all()`, the complete clean migration path (v21), and the historical-v9 continuation fixture (v22). For each, it compares the full application metadata table inventory, per-table column inventory, primary-key shape and normalized foreign-key signatures. The historical fixture creates the supported v1–v8 baseline, records the documented pre-existing v9 marker/source-metadata columns, then runs the registered historical continuation. The test uses no configured application engine or persistent database.

This is the first executable structural parity layer, not a claim of full DDL parity. A follow-up test now compares the final clean-v21 and historical-v9-v22 SQLite constraint inventories: column types/nullability/defaults, CHECKs, UNIQUE constraints, explicit/partial indexes, PK/FK signatures, and trigger/view definitions. This is cross-lineage equivalence, not proof that every physical constraint is represented in ORM metadata; a normalized ORM-vs-DDL comparison and approved expected-difference register remain. The test is in the existing W2 owner-run module; owner verification is pending. No tests were run by the assistant. Task 001 remains PARTIAL; W2 remains OPEN.


## Task 001 — Static Market / FX / Share / Forecast caller inventory (2026-12-17)

Added `database/reports/DB_AUD_004_MARKET_FX_SHARE_FORECAST_CALLER_INVENTORY_2026-12-17.md`. It maps MarketDaily CSV parsing/persistence/read APIs, FX XLSX adapter and FXRate writer, Stage 5 legacy and canonical readers, manual canonical share writer/UI, canonical share read adapter, forecast in-memory runtime and intentionally retired output persistence. The key confirmed compatibility gap is that default Stage 5 still reads legacy ShareCountHistory/CorporateAction, while the manual share UI writes only CanonicalShareObservation/CompanySoftwareLifecycle; canonical Stage 5 reads the latter only when explicitly opted in. No silent data migration, redirect or dual-write was made.

G-08 is PARTIAL: static in-repository Python paths are mapped; dynamic imports, external hosts, deployed entrypoints, scheduled jobs and downstream consumers remain unverified. G-05 remains OPEN for owner disposition; G-06 remains OPEN for source feed/revision evidence. Task 001 remains PARTIAL; W2 remains OPEN. No tests or DB operations performed.


## Task 001 — Cross-lineage SQLite constraint inventory parity (2026-12-17)

Extended `src/tests/test_task001_compiled_metadata_parity.py` with a disposable clean-v21 versus historical-v9-v22 comparison. The normalized inventory covers column type/nullability/default, CHECK constraints, UNIQUE constraints, explicit and partial indexes, primary keys, foreign keys, and SQLite trigger/view definitions. This tests that the two supported migration histories converge on the same inspected enforcement surface; it does not claim that every migration-owned trigger/index is declared in ORM metadata, nor does it provide a full canonical DDL snapshot. Owner run pending. No tests were run by the assistant. G-07 remains PARTIAL; Task 001 remains PARTIAL; W2 remains OPEN.


## Current-source and owner-evidence reconciliation — 2026-12-18

This addendum supersedes earlier dated statements in this matrix where current source or owner evidence has since advanced. Historical entries above are retained as history.

### Migration lineage and parity evidence

- Current registered terminal endpoints: **clean v22** and **historical-v9 v23**. Migration 22 / 23 adds the manual share-observation audit columns and insert guard.
- Owner-reported focused verification on 2026-12-18: **32 passed in 4.17s** across `test_canonical_share_history.py`, `test_share_history_ui.py`, and `test_task001_compiled_metadata_parity.py`.
- The earlier W2 corrected-module evidence remains separately recorded: `test_migration_2_foreign_key_retrofit.py` 7 passed; `test_canonical_writer.py` 37 passed; `test_task001_compiled_metadata_parity.py` 4 passed. These command results are not added together because the 32-pass focused command overlaps the parity/share-history coverage.
- The parity tests compare Base.metadata table/column/PK/FK shape with clean and historical-v9 disposable schemas, and compare the two migration lineages' physical SQLite constraint inventories. They do **not** yet establish complete normalized ORM-declaration-to-physical-DDL equivalence. G-07 therefore remains PARTIAL.
- The tested local Git revision/SHA was not supplied; no revision attribution is inferred. No configured or operational database was read or modified.

### Share-history reader and manual audit current state

- The default Stage 5 path now selects canonical manual share observations visible at the forecast cutoff. It retains the legacy ShareCountHistory/CorporateAction reader only when no canonical observation is visible; incomplete canonical coverage fails closed, and future-recorded observations cannot switch the source path for an earlier cutoff.
- Owner selected manual option A outside feed / `IngestionRun`. New observations require manually supplied `recorded_by` and `change_reason`; the service generates UTC `recorded_at`; UI owns the transaction; clean v22 / historical-v9 v23 enforce required audit fields on insert.
- Operator identifier is not authenticated. Legacy rows may retain NULL audit fields. No automatic CorporateAction writer, dual-write, backfill, or operational migration is implemented or authorized.
- G-05 is narrowed to legacy data disposition/retention and unverified external consumer policy. G-06 still needs real Market/FX feed profile and source revision/availability evidence. G-08 still needs owner confirmation of external/dynamic/deployed callers. Task 001 remains PARTIAL; W2 remains OPEN.

No new tests were run by the implementer. All test counts above are owner-reported; no operational database, migration, SQL or data mutation was performed.


## G-07 normalized ORM ↔ physical DDL comparison — source audit update (2026-12-18)

**Evidence boundary:** Static review of current Base.metadata model declarations, src/migrations/runner.py, and src/tests/test_task001_compiled_metadata_parity.py. No test, migration, SQLite fixture, PRAGMA, or operational database was executed during this review.

### What the current parity test proves — and does not prove

The current test module proves (1) table/column inventory, primary-key shape and foreign-key shape against compiled metadata for clean v22 and historical-v9 v23 fixtures; and (2) equality of the two migration lineages' physical SQLite inventory after excluding the two documented historical-v9 raw_financial_facts columns. Its physical inventory includes column type/nullability/default, CHECK, UNIQUE, explicit/partial indexes, PK/FK, triggers and views.

It does **not** compare that physical inventory to the ORM's declared CHECK/UNIQUE/index/server-default declarations. The test's own _sqlite_constraint_inventory docstring explicitly limits the comparison to clean-versus-historical lineage parity. Therefore, the 4-pass owner result is not evidence that G-07's normalized ORM-to-DDL comparison is complete.

### Confirmed source-level difference classes for the normalized comparison

| ID | ORM declaration | Migration / physical-schema source | Required disposition |
|---|---|---|---|
| G07-D01 | MarketDaily and FXRate declare Jalali month/day and all-or-none tuple CheckConstraints. | ALTER-added Jalali columns are not retrofitted with those CHECK clauses in the Market/FX migration path. Migration-owned INSERT/UPDATE triggers enforce tuple completeness and later date validity; partial unique indexes enforce natural keys. | Preserve as an explicit CHECK-vs-trigger difference. A comparator must not equate object shape; acceptance must compare effective rejection behavior and separately report the physical DDL difference. |
| G07-D02 | CanonicalApproval.scope_json and is_active have SQLAlchemy client-side defaults but no ORM server_default. | Migration DDL supplies DEFAULT '{}' for scope_json and DEFAULT 1 for is_active. | Confirmed server-default metadata mismatch. Decide whether to add matching server_default declarations or formally retain migration-only defaults; do not silently allowlist without owner/architecture disposition. |
| G07-D03 | CanonicalShareObservation.recorded_by and change_reason are nullable ORM columns to preserve legacy rows; no ORM declaration can express the new-insert audit requirement by itself. | Migration 22 / historical-v9 23 adds a SQLite BEFORE INSERT trigger requiring nonblank, bounded audit fields. | Intentional migration-owned enforcement. Keep nullable model fields for legacy compatibility, but include trigger requirement in the effective-contract comparison and test evidence. |
| G07-D04 | IndustryCatalogSeedHistory ORM declares PK/CHECK shape, not append-only or monotonic mutation semantics. | Migration 21 / historical-v9 22 creates UPDATE/DELETE immutability and monotonic INSERT triggers. | Intentional migration-owned behavior; document as trigger-only contract, not ORM parity. |
| G07-D05 | Several models use SQLAlchemy default= (for example ingestion counters, Company.status, mapping defaults and timestamps) rather than server_default=. | A metadata-created SQLite table does not necessarily encode a client-side Python default as a physical column default; migration-created DDL may also add defaults explicitly. | Comparator must classify client defaults separately from server defaults. The presence/absence of a physical DEFAULT must be compared only against server_default, while Python-side defaults are a separate application contract. |

### Safe next implementation boundary

A normalized comparator should produce three separate inventories rather than one boolean equality assertion:

1. **ORM physical declarations:** columns, nullability, PK/FK, CHECK, UNIQUE, indexes/partial predicates, and server defaults compiled from Base.metadata.
2. **Physical SQLite declarations:** the corresponding inspector/sqlite_master inventory from disposable clean-v22 and historical-v9-v23 fixtures.
3. **Application/migration enforcement:** triggers and other migration-owned behavior, with explicit identifiers and expected effects.

Every difference must be classified as either (a) unintended mismatch, (b) intentional migration-owned enforcement, (c) client-side-only default, or (d) unresolved. G07-D01 through D05 are the currently evidenced categories, not an exhaustive table-by-table diff. The repository has not yet supplied a normalized all-table result or a reviewed complete allowlist. In particular, P-A01's migration-2 FK omission and P-A06's nullable CHECK/preflight candidate remain separately tracked; this section does not close either finding.

**Disposition:** G-07 remains PARTIAL. The source audit narrows the expected comparison contract and prevents the existing lineage-equality test from being overstated. The source audit does not claim a test rerun.


## Current-source reconciliation — 2026-12-18 (G-07 follow-up)

**Evidence boundary:** static inspection of the current `master` model declarations and migration registry only. No tests, migrations, SQLite PRAGMA, or operational database were executed or inspected in this step.

### Corrections to prior discrepancy statements

- **P-A03 is resolved in current ORM source.** `CanonicalApproval.scope_json` now declares both the client-side default and `server_default=text("'{}'")`; `is_active` declares both the client-side default and `server_default=text("1")`. The earlier statement that neither field declares a server default is stale and must not be used as a current finding. The raw migration defaults for these two fields are now aligned at the declared server-default level. Historical migration snapshots remain immutable; this is a current-source reconciliation, not proof about any installed database.
- The current clean migration registry ends at **22** (`manual_share_observation_audit`). The historical-v9 continuation ends at **23** (`manual_share_observation_audit_after_legacy_v9`). Earlier matrix sections referring to clean v19 / historical-v9 v20 describe an older source revision and are superseded for current work.
- The prior report's opening summary and consolidated table should be read with this dated correction: P-A03 is no longer an open ORM-vs-server-default discrepancy in current source.

### Current G-07 comparison layers

| Layer | What is compared | Current evidence / disposition |
|---|---|---|
| ORM declared structure | Tables, columns, PKs, FKs | Existing parity test covers table/column/PK/FK shape against clean-v22 and historical-v9-v23 fixtures; owner previously reported the focused suite passing. |
| ORM declared CHECK / UNIQUE / INDEX | Model `CheckConstraint`, `UniqueConstraint`, and `Index` declarations versus physical SQLite objects | Not yet covered by a complete normalized ORM-to-physical assertion. Existing test inventories physical objects across the two migration lineages only. |
| Physical migration-only enforcement | Triggers, partial indexes, raw migration defaults, and rebuild-created objects | Must remain a separate inventory. A trigger may intentionally enforce an ORM invariant without reproducing a table CHECK; do not treat it as identical DDL shape. |
| Defaults | Client-side `default` versus database `server_default` and migration-added SQL defaults | Must be compared as separate categories. Current CanonicalApproval server defaults are aligned in ORM source; Python-side defaults such as timestamp callables are not server defaults. |

### Confirmed distinctions to carry into the comparator

1. **MarketDaily / FXRate Jalali invariants:** ORM CHECK declarations and migration-created trigger enforcement are different physical mechanisms. Report both the absent physical CHECK and the corresponding trigger family; do not collapse them into a blanket “equivalent” result.
2. **CanonicalShareObservation audit fields:** ORM columns remain nullable to preserve historical rows; migration 22 / 23 adds a database INSERT trigger requiring nonblank `recorded_by` and `change_reason` for new writes. This is intentionally a trigger-enforced write policy, not a NOT NULL column contract.
3. **IndustryCatalogSeedHistory:** append-only / seed-version mutation policy is migration-trigger-owned. Its ORM CHECK declarations cover positive version and hash length, but do not express the full mutation policy.
4. **CanonicalApproval defaults:** current ORM server defaults for `scope_json` and `is_active` remove the earlier P-A03 source-level mismatch. Preserve client and server defaults as distinct comparator fields.
5. **Migration 2 FK retrofit:** P-A01 remains a separately documented legacy-lineage issue. The current clean registry includes migration 20 to retrofit the three FKs; historical-v9 continuation includes the corresponding migration 21. The earlier pre-v2 legacy shape acceptance fixture remains necessary to prove the old path is handled correctly.
6. **Template scope nullable CHECK:** P-A06 remains a separate SQL three-valued-logic / preflight question; do not mark it resolved merely because clean and historical migration inventories match.

### G-07 disposition

G-07 remains **PARTIAL**. The next implementation increment is a normalized comparator that emits three independent result sets—(a) ORM-declared constraints/indexes/defaults, (b) physical SQLite objects for each supported lineage, and (c) explicit trigger-enforced policies—with discrepancy IDs attached to each delta. It must not use a broad allowlist that suppresses unclassified differences. The comparator itself still requires owner-run verification on disposable metadata, clean-v22, and historical-v9-v23 fixtures before G-07 can advance.


## G-07 comparator implementation — 2026-12-18

A source change now adds a normalized ORM-to-physical SQLite contract inventory to `src/tests/test_task001_compiled_metadata_parity.py`:

- ORM layer: CHECK expressions, UNIQUE constraints, indexes (including SQLite partial predicates), and explicit `server_default` values.
- Physical layer: the corresponding SQLite inspector objects for each migrated table.
- Migration-policy layer: trigger/view SQL remains separately inventoried; triggers are not silently counted as equivalent CHECK constraints.
- Difference output: each table/contract delta records `orm_only`, `physical_only`, and an initial `UNCLASSIFIED` disposition. No blanket allowlist is applied. The test emits the categorized delta and trigger/view inventory as `ORM_DDL_AUDIT[clean]` and `ORM_DDL_AUDIT[historical_v9]` JSON lines; run with `pytest -s` to retain the audit output.
- Client-side Python defaults are intentionally excluded from server-default comparison.

The added test creates disposable clean-v22 and historical-v9-v23 SQLite fixtures and exercises the comparator's inventory contract on both supported migration paths. It has **not** been run by the assistant or owner in this step. The first owner-run result must inspect the emitted differences and assign evidence-backed dispositions before any difference can be accepted.

**Status:** G-07 remains PARTIAL. Comparator source is committed; runtime behavior and the actual delta register are not yet verified.


## G-07 comparator reconciliation — 2026-12-18 (source increment 2)

The first owner-run comparator output from `temp.md` completed with 5 passing tests and reported three representation deltas. Source review classified and addressed them:

- **CanonicalApproval unnamed UNIQUE:** SQLite's table-level `UNIQUE` is represented internally as an `sqlite_autoindex`. The physical comparator now inspects `PRAGMA index_list/index_info` and reconciles unnamed unique constraints by column signature, rather than treating an Inspector omission as a schema mismatch.
- **DerivedFinancialFactInput partial uniqueness:** the two Migration 12 partial unique indexes are now declared in `DerivedFinancialFactInput.__table_args__` using SQLAlchemy `Index(..., unique=True, sqlite_where=...)`. The migration definitions remain unchanged; ORM-created metadata now carries the same SQLite partial-index contract.
- **ReportVersion boolean predicate:** SQL normalization now treats SQLite `IS TRUE` and `IS 1` (and corresponding false forms) as equivalent predicate spellings, while retaining the actual index name, uniqueness, columns, and predicate in the inventory.

The comparator now fails on any remaining ORM/physical contract delta after these narrowly scoped normalizations; it does not silently allowlist unknown differences. Both clean-v22 and historical-v9-v23 fixtures remain in scope.

**Verification status:** source changes are committed, but the updated comparator and metadata-created partial indexes have not yet been owner-run. G-07 remains PARTIAL until the focused suite passes and the new audit output shows no unresolved differences on both migration lineages. This is source-level alignment, not a claim about any deployed database.


### G-07 comparator predicate qualification correction — 2026-12-18

The latest owner-provided `temp.md` run still reported one unresolved delta in `report_versions.uq_report_current_version`: ORM predicate `report_versions.is_current_version is 1` versus SQLite Inspector predicate `is_current_version is 1`. The other four tests passed; the focused module result was **1 failed, 4 passed**. This is a repeated unresolved failure, not a passing verification.

A further narrow source correction is now committed in `src/tests/test_task001_compiled_metadata_parity.py` (commit `4e63bdb5ca7843d737c4bceaeeb62c82cee3c6eb`): index predicates alone now pass through `_normalize_index_predicate(value, table_name)`, which removes only the exact current table-name qualifier before comparison. The predicate expression, index identity, uniqueness and indexed columns remain compared. General CHECK/default normalization is unchanged; no broad SQL qualifier stripping or delta allowlist was introduced.

**Verification:** not run after this source correction. G-07 remains PARTIAL pending the owner rerun on both disposable lineages and confirmation that `ORM_DDL_AUDIT[clean]` and `ORM_DDL_AUDIT[historical_v9]` contain no differences. This does not establish deployed-schema parity.


## G-07 normalized ORM ↔ physical DDL comparator — owner verification (2026-12-18)

The latest owner-provided `temp.md` records:

```text
pytest -s src/tests/test_task001_compiled_metadata_parity.py -q
5 passed in 2.35s
```

Both emitted audit summaries are clean:

- `ORM_DDL_AUDIT[clean]`: `differences: []`
- `ORM_DDL_AUDIT[historical_v9]`: `differences: []`

The audit output retains trigger/view inventory separately from ORM CHECK/UNIQUE/index/server-default comparison. The previously unresolved `report_versions.uq_report_current_version` partial-index predicate delta is resolved by the narrowly scoped table-qualifier normalization; the expression and index identity/signature remain compared.

**Disposition:** the focused normalized ORM-to-physical comparator verification gate is **PASSED on owner-reported disposable SQLite fixtures**. The tested local Git revision/SHA was not included in `temp.md`; no revision attribution is inferred. This does not prove deployed/operational schema parity and does not close G-07 or Task 001: remaining migration-policy/acceptance dispositions and owner-only evidence remain open.

No operational database, migration, PRAGMA, or data mutation was performed as part of this documentation reconciliation.


## Task 001 — migration endpoint refresh after Feed Profile, Market correction and authentication increments (2026-12-18)

A fresh static read of `src/migrations/runner.py` confirms the current registered endpoints have advanced beyond the v22/v23 endpoints used by the earlier G-07 owner verification:

- Clean-install lineage: **v1–v26**, terminal migration `application_user_authentication`.
- Historical-v9 continuation: **v1–v27**, with continuation migrations v10–v27, terminal migration `application_user_authentication_after_legacy_v9`.
- The intervening clean migrations are v23 `versioned_feed_profile_catalog`, v24 `market_csv_source_columns`, v25 `market_daily_correction_workflow`, and v26 `application_user_authentication`; the corresponding historical-v9 continuation is v24–v27.

The current `test_task001_compiled_metadata_parity.py` source has already been advanced to build and compare clean-v26 and historical-v9-v27 fixtures. This is a source-level test-scope update only. The previously recorded owner result of 5 passed with empty audit deltas was against disposable clean-v22 / historical-v9-v23 fixtures and **must not be carried forward as runtime verification of the new v26/v27 endpoint**. The normalized ORM-to-physical comparator therefore requires one focused owner rerun on the current endpoints, including review of both emitted audit summaries. No test, migration, PRAGMA, or operational database was executed during this static endpoint refresh.

**Disposition:** current source endpoints are reconciled; current v26/v27 comparator execution remains pending. Task 001 and W2 remain PARTIAL / OPEN.


## Task 001 — current v26/v27 owner comparator verification (2026-12-18)

Owner supplied `temp.md` with the command:

```powershell
python -m pytest -s src/tests/test_task001_compiled_metadata_parity.py -q
```

Result: **5 passed in 2.72s**. Both current disposable lineage summaries report `differences: []`:

- `ORM_DDL_AUDIT[clean]`: no normalized ORM-to-physical differences.
- `ORM_DDL_AUDIT[historical_v9]`: no normalized ORM-to-physical differences.

Each lineage emitted a separate trigger/view policy inventory containing **121 triggers and zero views**. The two inventories are exactly equal by normalized record, including names, target tables and SQL definitions. This is a separate policy inventory and is not conflated with the ORM-declaration difference list.

This owner result closes the focused current-endpoint comparator execution gate for clean v26 / historical-v9 v27. It does not by itself close all of G-07 or Task 001: outstanding policy dispositions (including P-A01/P-A06), legacy share-data decision, external/deployed caller and live-connection scope, Feed Profile/source revision evidence, and authoritative Task Outcome/AC reconciliation remain open. The local tested Git SHA was not included in `temp.md`; no commit-level attribution is inferred. This is owner-run disposable-fixture evidence, not an operational database migration or live-database inspection.


## P-A01 / P-A06 — current implementation and test-coverage reconciliation (2026-12-18)

A static review of current src/migrations/runner.py, src/tests/test_migration_2_foreign_key_retrofit.py, and src/tests/test_schema_integrity_parity.py narrows the remaining status of the two historical high-priority findings.

### P-A01 — Migration-2 foreign-key retrofit

- The original Migration 2 gap is addressed by the forward-only SQLite retrofit registered as clean migration v20 and historical-v9 continuation v21.
- The current dedicated test module constructs pre-retrofit tables with the three FK columns present but without FK declarations; it verifies the three FK definitions, ON DELETE SET NULL for financial_metrics.parent_metric_id, NO ACTION for the two normalized-fact references, row/index/trigger/view/sequence preservation, orphan rejection before rebuild, and rollback of schema plus migration ledger on interruption.
- The same module verifies the clean lineage reaches v26 and historical-v9 reaches v27, with the retrofit entries in their expected ledger positions.

**Boundary:** this is strong disposable-fixture implementation and source-test coverage. The latest temp.md does not contain an owner-run result for test_migration_2_foreign_key_retrofit.py; no runtime pass is claimed from the comparator's 5-pass output. A focused owner result for the dedicated retrofit module remains outstanding unless a separately supplied run artifact is added.

### P-A06 — nullable CHECK / UNKNOWN cases

- The nullable-integrity guard is registered as clean migration v19 and historical-v9 continuation v20.
- Current tests exercise six exact cases (INSTANT months length, DURATION basis, ZERO_FALLBACK value, INDUSTRY code, APPROVED actor, RETIRED actor) with direct-SQL INSERT and UPDATE rejection. The tests assert the specific F02_*_REQUIRED trigger error, remove unrelated lifecycle guards in isolated fixtures where needed to attribute the rejection, and include valid control inserts.
- The dedicated F-02 lineage fixture covers metadata-created, clean-v26 and historical-v9-v27 schemas. Migration preflight tests also verify existing violations and conflicting reserved trigger names fail without partial guard installation.

**Boundary:** source-level coverage is present across all three schema paths. The latest temp.md contains only the focused ORM/DDL comparator command and does not provide an owner-run result for the full test_schema_integrity_parity.py module. Do not treat the comparator's 5-pass output as P-A06 runtime evidence.

### Current disposition

The earlier descriptions of P-A01/P-A06 as wholly unimplemented are stale: both have forward migration guards/retrofit code and dedicated regression coverage. Their implementation/source-coverage work is substantially addressed; the remaining evidence gate is owner-run execution of the dedicated test modules on the current checkout, with tested SHA recorded. Neither finding is closed solely by static inspection. Task 001 and W2 remain PARTIAL / OPEN.


## P-A01 / P-A06 — owner-run focused regression verification (2026-12-18)

Owner supplied the following local checkout evidence:

- Tested Git HEAD: `fdf9026fd677c93eed66ef213e7b148a013d0b05`
- Command: `python -m pytest -q src/tests/test_migration_2_foreign_key_retrofit.py src/tests/test_schema_integrity_parity.py`
- Result: **57 passed in 9.35s**.

This run directly covers the dedicated Migration-2 foreign-key retrofit and nullable-integrity regression modules on the stated checkout. It closes the outstanding focused owner-run execution gate for P-A01/P-A06 source regression coverage. It does not establish operational/deployed database state, external caller scope, migration-policy approval, legacy Share disposition, Feed Profile/source revision evidence, or complete Task001 acceptance reconciliation.

**Disposition:** P-A01/P-A06 focused source regression verification PASSED on owner-reported local checkout `fdf9026fd677c93eed66ef213e7b148a013d0b05`. Task 001 remains PARTIAL and W2 remains OPEN pending the other explicitly listed acceptance/evidence items. No tests or database operations were executed by the assistant.

## G-06 — Feed Profile implementation versus source-provenance evidence (2026-12-18)

A static review of current src/models/feed_profile.py, src/ingestion/feed_profile_contract.py, src/ingestion/feed_profile_repository.py, the Market/FX profile ingestion entrypoints and their focused tests establishes the following boundary.

### What the current Feed Profile implementation proves

- Feed Profiles are versioned, approval-gated configuration records. A profile version stores a deterministic configuration digest, lifecycle/approval state and a typed MARKET or FX configuration.
- MARKET V1 fixes the Jalali CSV contract to the exact source header sequence and ignored columns; its typed config binds company, ticker, market identity and a caller-supplied source_identity.
- FX V1 fixes USD/IRR SELL semantics, rate type, units and multiplier. Both FREE_MARKET and EXCHANGE_CENTER are supported by the contract.
- Profile ingestion resolves an exact approved version, checks the parsed header/ticker or FX conversion semantics, and writes its profile-version ID into IngestionRun. Synthetic tests exercise these controls and audit binding.

### What it does not prove or persist

The current profile/config and ingestion models do not provide evidence fields for the acquired artifact itself:

- no source-issued record/publication ID or source revision/correction ID;
- no source_published_at or source_available_at;
- no artifact SHA-256 / immutable acquisition-manifest reference on IngestionRun or MarketDaily/FXRate;
- no verified download/export URL, request parameters, or transformation lineage;
- no per-row linkage to a publisher record/revision.

The configuration digest is a hash of the approved profile configuration, not a hash of the CSV/XLSX artifact and not a publisher revision identifier. The ingestion profile-version FK proves which approved configuration was selected for a run; it does not authenticate where the workbook/CSV came from.

### Focused test evidence boundary

The Market and FX profile ingestion tests construct temporary CSV/XLSX files and synthetic approved profiles. They prove contract enforcement and transactional/audit behavior, not provenance of the owner's real saman_price_history.csv or dollar-history.xlsx. The existing source-provenance dossier remains authoritative for those artifacts: their local hashes are observed, but publisher record identity, revision, publication/availability timestamps and acquisition transformation remain UNKNOWN/BLOCKED. In particular, FREE_MARKET has no representative real artifact in the current dossier; the existing FX workbook is owner-designated EXCHANGE_CENTER but not linked to an official export/profile.

### G-06 disposition

Feed Profile configuration/versioning is implemented and its synthetic contract tests exist. The remaining G-06 blocker is now more precisely classified as artifact/source provenance and temporal lineage, not absence of a versioned configuration catalog. Do not equate profile approval or config_sha256 with source authenticity.

A future schema/design increment should decide whether to add an immutable ingestion-artifact/acquisition-manifest entity (artifact hash, media type, byte length, acquisition URI/parameters or protected manifest reference, acquired_at, publisher identity/record ID, published_at, first_available_at, source revision/correction ID, transformation version, and row-to-source-record linkage where available). Do not implement this schema without the relevant owner/architecture decision because some publishers may not expose all fields; unavailable publisher fields must remain explicitly UNKNOWN rather than fabricated.

Owner evidence required to advance the current artifacts: (1) the exact non-secret acquisition script/configuration and invocation, or an acquisition manifest, linking the observed SHA-256 to source endpoint and parameters; (2) publisher record IDs/archive/export for the dates represented; (3) source-issued publication/availability/revision/correction metadata if supplied; (4) for FREE_MARKET, a representative original artifact and its source acquisition chain if that feed is claimed as supported in current operations. Task 025 / G-06 remains OPEN until the owner evidence is supplied or the feed is explicitly scoped out.


## G-05 / G-07 status correction after owner verification (2026-12-18)

- P-A01 / P-A06: focused owner-run regression evidence is recorded in this matrix: 57 passed in 9.35s on checkout fdf9026fd677c93eed66ef213e7b148a013d0b05. The dedicated implementation/source-regression execution gate is PASSED; do not retain earlier stale statements that these findings remain unimplemented or lack focused owner execution. This does not resolve unrelated operational/deployment acceptance.
- G-07: current clean-v26 / historical-v9-v27 comparator verification is recorded above: 5 passed in 2.72s, empty normalized differences on both paths, and equal 121-trigger/zero-view inventories. This closes the focused current-endpoint comparator gate, not all policy dispositions.
- G-05: the owner-selected manual audited-action option A is implemented: new canonical share observations require operator-supplied recorded_by/change_reason, with UTC recorded_at, append-only supersession and caller-owned transaction. This is a manual workflow; it does not authenticate the manually entered actor, backfill legacy ShareCountHistory/CorporateAction, dual-write, or establish external consumer behavior. Remaining G-05 scope is legacy retention/data disposition and confirmation of external consumers, not an unselected A/B writer policy.
