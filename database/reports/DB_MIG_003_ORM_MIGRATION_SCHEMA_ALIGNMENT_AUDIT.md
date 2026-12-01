# DB-MIG-003 — ORM / migration / schema-contract alignment audit

**Review date: 2026-12-01. Status: PARTIAL.** This report reconciles the earlier static discrepancy review with the owner-verified historical-v9 recovery, migrations 10–13, independent candidate audit, and controlled restoration recorded in Master Packet §9.59. The restored application database is at migration version 13 with historical v9 lineage preserved. This report does not claim that every logical design proposal is fully implemented or that all legacy numeric behavior is reconciled.

## Current discrepancy and evidence matrix

| Area | Current finding | Evidence / safe disposition |
|---|---|---|
| Historical schema and migration lineage | Historical v9 is `codal_excel_source_metadata`; current clean-install v9 is a different migration. The runner now has an explicit legacy-v9 continuation path using versions 10–13, without rewriting the old v9 row. | Owner-run synthetic lineage tests: 3 passed. Recovery candidate and restored main DB report exact v1–v13 legacy ledger. Keep lineage names immutable. |
| Existing table/data preservation | All 19 pre-existing tables were compared between the historical working copy and recovery candidate; columns and row content matched. All 505 raw facts and both source metadata fields were retained. | Independent audit PASS; restored DB SHA256 `5419c5aaa7525fe4ac2040b56b277798a9f90c3bd09763e7bac5b4ca0bad6463`. |
| Derived input XOR + uniqueness | The former nullable composite UNIQUE defect has a forward-only correction: two branch-specific partial unique indexes for normalized-source and derived-source rows. | Migration 12 in the legacy lineage (recorded as version 13) and independent audit confirm required indexes. Preflight checks duplicates before DDL. |
| Jalali date validity | Direct-SQL calendar validity is now enforced for Market/FX date tuples, canonical period endpoints, share observations, and software lifecycle dates. Period start/end ordering is also enforced. | Migration 12 (legacy lineage version 13) installs SQLite triggers. Audit confirms required trigger presence; Migration 12 tests include leap-year parity and invalid-date cases. |
| Market/FX Jalali identity | Market/FX completeness and identity constraints were introduced by the forward migration path; FX rate-type vocabulary includes `EXCHANGE_CENTER`. | Owner-run independent audit confirms relevant triggers and FX DDL constraints. |
| Canonical/share-history schema | Canonical tables and share-history/lifecycle tables exist; required indexes and append-only/date guards were independently inspected. | Candidate audit confirms 13 expected canonical/lifecycle tables, required indexes and triggers. The owner's prefix-only query counted 12 `canonical_%` tables; `company_software_lifecycle` is the 13th table and does not share that prefix. |
| Legacy numeric storage and reads | **Still unresolved.** Legacy `RawFinancialFact.value`, `NormalizedFinancialFact.value_irr`, and `DerivedFinancialFact.value_irr` use SQLAlchemy `Numeric(30,4)`; legacy Stage 5 query converts values to Python `float`. Owner-run read-only inventory of the restored DB found 505 non-null raw values: 497 stored by SQLite as INTEGER and 8 as REAL with fractional parts. The normalized and derived financial fact tables currently contain zero rows. This is not equivalent to the approved integer persistence / Decimal input contract. | Preserve existing legacy behavior and data. The eight fractional raw values must not be rounded or truncated without source-level interpretation and an explicit owner decision. Do not perform an in-place type conversion or formula change without a separate data-contract decision, full read-only value/precision inventory, boundary/round-trip tests, and forward-only migration plan. |
| FK actions and ORM relationships | FK actions vary; no SQLAlchemy `relationship()` declarations were found in the inspected model modules. | Not a defect unless the contract requires ORM cascade semantics. Database FK behavior remains authoritative with SQLite foreign-key enforcement enabled. |
| Migration-created objects | Some indexes/triggers are raw SQLite migration DDL and are not represented by `Base.metadata.create_all()`. | The independent audit checked the required indexes/triggers for the recovered v1–13 database. Any future migration must extend the explicit DDL inventory and verification. |
| Canonical/legacy boundary and derived output | Canonical adapters remain opt-in/fail-closed; legacy branch remains separate. Derived forecast/KPI/weighted-share outputs remain runtime-only under the existing design. | No change to formulas, legacy branch, or output persistence was part of recovery. Production caller/mappings remain open under DB-IMPL-002. |
| Application-shell integration | The Analyzer application shell/navigation is not yet implemented; share-history menu registration cannot yet be connected to a real host. | DB-IMPL-003 remains PARTIAL. Do not create a disconnected placeholder application shell solely to close this item. |

## Resolved since the prior audit

1. Historical v9 lineage is no longer an unreconciled runner blocker: an explicit legacy continuation path is implemented and exercised on the populated historical database copy.
2. Nullable derived-input uniqueness is corrected forward-only using two partial unique indexes.
3. Direct-SQL Jalali calendar validity and period-order guards are implemented by migration triggers.
4. Historical recovery candidate was independently audited; the owner-authorized restore to the application database passed and the restored database was read-only verified.

## Remaining work to close DB-MIG-003

1. Reconcile the legacy `NUMERIC(30,4)` / Python-float path with the owner-approved integer/Decimal policy. Complete a read-only inventory of the eight fractional raw values (including exact decimal precision and source headers/rows), identify affected consumers and source workbook semantics, and decide whether these are legitimate reported fractional amounts or ingestion artifacts. Do not alter data or formulas.
2. Complete a version-aware ORM-to-physical-schema matrix for all current model tables, including column types, nullability, PK/FK actions, indexes, checks, triggers, and intentionally migration-only objects. Distinguish legacy and canonical contracts.
3. Resolve any remaining mismatch between the implemented `canonical_*` physical model and proposed logical design documents through an explicit mapping/disposition; do not assume naming equivalence.
4. Obtain owner acceptance for the relevant regression suite after the latest runner and recovery-lineage changes. Previously reported full-suite result (2,014 passed) predates the final historical-v9 recovery work; the synthetic lineage test (3 passed) is separately recorded.
5. Keep DB-IMPL-002 production mappings/caller and DB-IMPL-003 application-shell integration as separate blockers; they are not silently cleared by database restoration.

## Acceptance boundary

DB-MIG-003 remains **PARTIAL**. The recovered database's physical integrity, historical data preservation, migration ledger, and selected migration-created objects have strong owner-run evidence. This is not equivalent to complete ORM/schema/logical-contract reconciliation, nor does it authorize a broad numeric migration. No tests or database operations were run by the agent for this report update.
