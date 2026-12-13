# Task 001 / DB-AUD-001 — Final Consolidation and Closure Decision V1

**Decision:** KEEP PARTIAL — do not close Task 001.
**Date:** 2026-12-13.
**Authority:** `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` controls official Task identity, scope, acceptance and status.
**Inputs:** `DB_AUD_001_ORM_MIGRATION_PARITY_MATRIX_V1.md` (Package A); `DB_AUD_001_TEST_COVERAGE_RISK_MATRIX_V1.md` (Package B); `DB_OUTCOME_FIRST_REMAINING_TASK_REDESIGN_V1.md`; Master Packet §§4.3–4.5, Phase A Task 001 entry, and §§9.223–9.228.
**Evidence boundary:** GitHub source/document inspection only. No local/operational database, SQLite, PRAGMA, migration, pytest, or runtime execution was performed. No source code, ORM model, migration, or test was changed.

## 1. Executive decision

Packages A and B are complete as source-audit deliverables. They establish a useful, evidence-backed ORM/migration parity register and a test-coverage/risk crosswalk. They do **not** satisfy the complete official Task 001 acceptance scope.

Task 001 remains **PARTIAL** for four independent reasons:

1. The parity work is a bounded migration/DDL comparison, not yet an exhaustive crosswalk of every active schema declaration and every supported migration operation.
2. The repository-wide read/write/import/caller and downstream-consumer inventory remains incomplete. The Master Packet itself records this as open.
3. The active SQLAlchemy metadata has not been programmatically cross-checked against its fully compiled metadata contract, including unnamed/inline constraints, generated indexes, dialect-specific predicates, and relationships.
4. The installed schema and environment-specific state cannot be inferred from GitHub source. No owner-supplied schema inventory for the relevant environments is included in this package evidence.

No official acceptance checkbox is closed by this report. No Master Packet status change is justified. The existing official PARTIAL status is retained.

## 2. Reconciliation against official Task 001 acceptance

The outcome-first Task 001 checklist requires:
- a complete inventory of schema, models, migrations, constraints and indexes with file/line references;
- mapping all read/write paths and downstream consumers to database entities;
- classification of current-vs-target discrepancies with impact, severity, dependency and evidence;
- explicit limits on static discovery and dynamic paths, without assuming an unobserved path does not exist.

| Official acceptance area | Evidence from Packages A/B | Decision |
|---|---|---|
| Schema/model/migration/constraint/index inventory | Detailed active-model declaration inventory and migration-lineage crosswalk exist in Master Packet §§9.223–9.227; Package A completes selected DDL parity/rebuild comparisons and consolidates discrepancies. A fully exhaustive per-object crosswalk across all active tables and migrations is not yet demonstrated. | PARTIAL |
| All read/write paths and downstream consumers | Master Packet §§4.5 and 9.228 identify major ORM/service callers, but explicitly leave complete repository-wide call-site/entry-point coverage open. Packages A/B focus on DDL and tests, not completion of this inventory. | PARTIAL |
| Discrepancy classification and evidence | Packages A/B provide source locations, lineage impact, coverage gaps and risk priorities for the reviewed findings. This criterion is substantially advanced for the reviewed scope, but cannot close the whole Task while the inventory itself is incomplete. | PARTIAL |
| Static/dynamic limitations and installed-schema boundary | The reports explicitly distinguish source evidence from runtime facts and identify uninspected dynamic paths. No installed-schema or environment inventory is available in this work. | PARTIAL |

## 3. Consolidated finding register

### 3.1 Confirmed source-level implementation/schema defects or enforcement gaps

| ID | Finding | Classification and impact | Priority | Required closure evidence |
|---|---|---|---|---|
| F-01 / P-A01 | Migration 2 adds three legacy columns without their ORM-declared foreign keys: `financial_metrics.parent_metric_id` (SET NULL), `normalized_financial_facts.raw_fact_id`, and `normalized_financial_facts.mapping_decision_id`. | Confirmed source-level, lineage-dependent defect. It affects only pre-v2 legacy tables where the columns are absent and supplied through additive ALTER. Clean baseline creation from active metadata is different. Existing-table `create_all` does not retrofit these FKs. | HIGH | A pre-v2 fixture missing the columns; upgrade through the supported path; inspect both `PRAGMA foreign_key_list` results; prove orphan rejection and the parent_metric_id delete action. If implementation is changed, repeat on clean and supported legacy paths. |
| F-02 / P-A06 + B nullable cases | Five CHECK expressions have nullable operands for which SQLite CHECK may evaluate to UNKNOWN rather than FALSE, allowing invalid NULL combinations unless another guard rejects them. Cases: INSTANT + NULL months_length; DURATION + NULL duration_basis; ZERO_FALLBACK + NULL value_integer; INDUSTRY + NULL industry_code; APPROVED + NULL approved_by / RETIRED + NULL retired_by. | Confirmed constraint-expression weakness at source level; exact installed behavior and whether another guard compensates each branch remain unverified. These are not five independent migration defects: they are five concrete negative cases across the declared CHECK contract. | HIGH | Add explicit NULL-rejection semantics or documented compensating guards. Test each exact combination with direct SQL INSERT and UPDATE, changing only the targeted NULL operand, on clean and historical-v9 upgraded schemas. Verify failure is caused by the intended constraint/guard. |
| F-03 / P-A03 | Migration-created `canonical_approvals` has server defaults for `is_active` and `scope_json`; ORM declarations use client defaults without matching server defaults. | Confirmed schema-contract mismatch between metadata-created and migration-created paths for raw SQL inserts omitting these columns. Not proof that normal ORM writes are broken. | MEDIUM | Decide one authoritative default contract; align ORM server_default and migration DDL (or document why paths intentionally differ); compare compiled/installed defaults and test raw SQL inserts omitting each column on both paths. |

### 3.2 Conditional differences with compensating enforcement

| ID | Finding | Classification and impact | Priority | Required closure evidence |
|---|---|---|---|---|
| F-04 / P-A02 | ORM MarketDaily/FXRate models declare Jalali range/all-or-none CHECKs; additive migrations 5/6 do not retrofit those CHECK clauses. Migration 12 adds INSERT/UPDATE triggers with complete and stronger date validation. | DDL-shape mismatch is confirmed; an unmitigated runtime integrity hole is **not** established for the clean lineage because triggers compensate and strengthen validation. Historical-v9 direct-SQL parity is not yet proven by the inspected tests. | MEDIUM | Add equivalent historical-v9 direct-SQL invalid-date INSERT/UPDATE matrix and compare trigger/index inventory across both lineages. Do not label this an active defect unless the parity test exposes a missing guard. |
| F-05 / P-A05 | Migration 17/18 rebuilds the template root table to add shared BANK scope, recreating declared constraints, indexes and managed triggers. It does not generically snapshot/replay arbitrary external root-table indexes/triggers. | Declared managed-schema parity is source-confirmed. Loss of an arbitrary external object is conditional on such an object existing and being within the supported preservation contract; no such object was evidenced here. | MEDIUM / conditional | Define whether externally attached objects are supported. If yes, add a fixture with custom SQL index/trigger before rebuild and assert survival; if no, document the explicit unsupported-object/stop policy and preflight behavior. |
| F-06 / P-A07 | `canonical_approvals` migration table structure is mostly aligned with ORM apart from the defaults above. | No separate confirmed defect beyond F-03 based on inspected evidence. | LOW–MEDIUM | Include the table in the full metadata-vs-migration schema inventory; avoid duplicate tracking of the default mismatch. |

### 3.3 Aligned or already covered items — do not track as defects

- **P-A04:** `canonical_report_versions.template_version_id` FK and `ON DELETE RESTRICT` are aligned between ORM and migration source. Existing tests inspect FK presence and rebuild preservation; explicit delete-action behavioral proof remains a coverage enhancement, not evidence of a current mismatch.
- The two derived-input branch-specific partial unique indexes have direct clean-lineage SQL behavioral tests and duplicate-preflight coverage. Historical-v9 direct-SQL parity and complete index inventory remain coverage gaps.
- Company ticker/CODAL-symbol uniqueness, current ReportVersion uniqueness, and several template lifecycle/scope behaviors have existing focused coverage. Their existence does not replace a complete all-lineage physical schema inventory.

## 4. Test and schema-evidence gaps that remain distinct from defects

The following are missing acceptance evidence, not independently confirmed implementation defects:

1. Historical-v9 direct-SQL negative Jalali matrix for Market/FX and equivalent guard parity.
2. Exact raw-SQL default behavior comparison between metadata-created and migration-created `canonical_approvals`.
3. Full template-root rebuild assertions for every declared CHECK, FK action, partial-index predicate and managed trigger.
4. FX rebuild test proving survival of custom SQL indexes/triggers attached before the rebuild, if external objects are supported.
5. Full index inventory using `sqlite_master`, `PRAGMA index_list`, and `PRAGMA index_xinfo`, including partial predicates, across both supported lineages.
6. Full FK inventory including source/target columns and delete/update actions across both lineages.
7. Direct-SQL post-migration uniqueness behavior for every relevant partial unique index on both lineages.
8. A representative set of actual historical database variants, beyond the synthetic historical-v9 fixture, if those variants are part of the supported upgrade domain.

These gaps should be closed as one consolidated schema-acceptance suite after the remediation decisions, not as unrelated micro-tasks.

## 5. Required completion sequence

### Workstream 1 — Resolve integrity semantics and confirmed mismatches
- Correct or explicitly disposition the three Migration-2 FK omissions for supported pre-v2 legacy databases.
- Make the five nullable CHECK cases reject invalid NULL combinations at the database boundary, or document and prove an equivalent immutable database guard.
- Align the two `canonical_approvals` server defaults between ORM and migration paths.
- Preserve the already aligned P-A04 FK and the compensating Jalali trigger design unless acceptance evidence shows a real failure.

### Workstream 2 — One consolidated migration-lineage acceptance suite
- Exercise clean-install and historical-v9 continuation paths.
- Include direct-SQL invalid INSERT/UPDATE, FK orphan/delete behavior, server defaults, partial unique indexes, template rebuild, FX rebuild object policy, and complete FK/index inventories.
- Include pre-v2 legacy shape for F-01; do not mistake a current-v1–v8 fixture for a pre-v2 fixture.

### Workstream 3 — Finish Task 001's broader inventory
- Complete active metadata cross-check and exhaustive migration-to-object crosswalk.
- Complete repository-wide read/write/import/caller/entry-point and downstream-consumer mapping, including dynamic references and Session ownership.
- Record unresolved dynamic discovery limits and classify each as covered, owner evidence required, or explicitly out of scope.
- Obtain owner-supplied read-only installed-schema/environment evidence where required by the official acceptance boundary. Do not infer it from source or use an assistant-side database inspection.

## 6. Closure gate

Task 001 may be promoted to DONE only when all of the following are evidenced:

- [ ] F-01 is remediated or formally shown not applicable to every supported legacy baseline, with pre-v2 FK/orphan/delete acceptance evidence.
- [ ] All five nullable CHECK cases are rejected by the database contract or by explicitly documented and tested compensating database guards on both supported lineages.
- [ ] F-03 defaults have one consistent, tested contract across metadata and migration paths.
- [ ] F-04 historical-v9 direct-SQL parity is demonstrated; no unsupported claim of equivalent lineage behavior remains.
- [ ] F-05 external-object preservation policy is explicit and its applicable behavior is tested.
- [ ] Complete FK/index/constraint inventory and migration crosswalk are finished for the approved schema scope.
- [ ] Repository-wide read/write/caller/downstream-consumer inventory is complete with explicit dynamic-path limitations.
- [ ] Any required owner-supplied installed-schema/environment evidence is attached and scoped to environment/snapshot time.
- [ ] Owner-run acceptance commands and results are recorded. Source inspection alone is not a pass result.

**Final recommendation: PARTIAL.** Packages A and B are complete. Package C is complete as a decision/reporting package, but Task 001 itself is not complete. The blockers above are finite and grouped into three outcome workstreams; no further fragmentation into per-file micro-tasks is recommended.

## 7. Limitations

- All conclusions are based on GitHub source and repository documentation at the reviewed master revision.
- No tests were run; no test pass result is claimed.
- No migration, SQLite DDL, PRAGMA, live database, local database, backup, WAL/SHM file, or operational environment was inspected.
- No code, model, migration, or test source was changed.
- This report does not authorize schema changes, migration execution, data repair, or production operations.

## 8. Current-source and test-matrix reconciliation — 2026-12-13

This addendum supersedes the Package A/B source snapshots above where later migration/test source exists. It does not close any official Task 001 acceptance area or claim a test pass.

- Package A is updated to current source lineages: clean v1–v19 and historical-v9 v10–v20. P-A02 attribution is corrected: Migration10/11 creates unique partial Jalali identity indexes and incomplete-tuple guards; Migration12/13 adds full Jalali date-validity triggers. Migration16/17 conversion-policy, Migration17/18 template-root rebuild, Migration18/19 forecast-output removal and Migration19/20 nullable guards are included.
- Package B is updated for current `src/tests/test_schema_integrity_parity.py`: F-02 six NULL/UNKNOWN cases with direct-SQL INSERT/UPDATE coverage across metadata-created, clean and historical-v9 fixtures; F-03 default parity across those three paths; and F-04 Jalali direct-SQL invalid/incomplete date matrix across clean and historical-v9 paths.
- These expanded tests have not yet received a new owner-run result. The historical 13-pass result predates the expansion and cannot be used as evidence that the new matrix passes.
- F-01 / P-A01 remains open: no pre-v2 fixture currently demonstrates the three ALTER-added columns absent before Migration 2, then proves FK list, orphan rejection and ON DELETE SET NULL after upgrade.
- Full active metadata/schema inventory, complete FK/index/CHECK/trigger parity, dynamic read/write/caller coverage and installed-schema evidence remain incomplete. Template-root rebuild external-object policy remains conditional and not closed by the new F-02 tests.

**Current decision remains KEEP PARTIAL.** Packages A/B are current as source-audit artifacts, but Task 001 is not complete. Owner must run the consolidated new regression suite and provide required installed-schema evidence; no test or migration was run by the agent.