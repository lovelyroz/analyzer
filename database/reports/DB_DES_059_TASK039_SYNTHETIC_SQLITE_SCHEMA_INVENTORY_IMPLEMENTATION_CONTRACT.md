# DB-DES-059 — Task 039 Synthetic SQLite Schema Inventory Implementation Contract

Date: 2026-12-21  
Task: 039 / DB-IMPL-004  
Status: IMPLEMENTATION CONTRACT — SYNTHETIC FIXTURES ONLY  
Parent proposal: DB-DES-058

## 1. Outcome and non-goals

Implement a Python inventory API and no-input demonstration CLI. Both operate only on a connection or disposable file explicitly created by tests/CLI. This is a tooling foundation, not Phase B and not a production verifier.

Forbidden: project DB/backup/snapshot/WAL/SHM access, filesystem discovery, data-table scans/counts, virtual-table content reads, extension loading, ATTACH, DDL/DML through the inventory connection, Manifest comparison, semantic DDL canonicalization, migration, restore, Recovery and any production acceptance label.

## 2. Module/API

- Library: src/preflight/sqlite_schema_inventory.py
- API: inventory_connection(connection) -> dict
- Serializer: serialize_report(report) -> canonical compact UTF-8 JSON string
- CLI: python -m src.scripts.inventory_synthetic_sqlite_schema
- Tests: src/tests/test_phaseb_synthetic_schema_inventory.py

The API accepts an already-open sqlite3 connection. It does not open paths, inspect environment variables, infer configured database URLs, enumerate directories or create files. The caller must pass a connection to a test-owned synthetic fixture. Before any inventory query or connection mutation, the API reads PRAGMA database_list and permits only an in-memory main database or a file directly inside a private analyzer-synthetic-sqlite-* directory under the system temporary root. Attached databases and all other file paths are BLOCKED. It then sets PRAGMA query_only=ON and verifies it. Failure is BLOCKED; no fallback.

The CLI accepts no database path or input SQL. It creates a private temporary directory and a built-in synthetic fixture itself, closes the writer, reopens the fixture via mode=ro URI, runs the API, closes the connection and removes the temporary directory.

## 3. Fixed query allowlist

Only fixed SQL and fixed PRAGMA families are permitted:
- SELECT sqlite_version(), sqlite_source_id()
- PRAGMA compile_options
- SELECT type,name,tbl_name,sql FROM sqlite_schema WHERE name NOT LIKE 'sqlite_%' ORDER BY type,name
- PRAGMA table_list
- PRAGMA table_xinfo(quoted_identifier)
- PRAGMA index_list(quoted_identifier)
- PRAGMA index_xinfo(quoted_identifier)
- PRAGMA foreign_key_list(quoted_identifier)
- PRAGMA integrity_check
- PRAGMA foreign_key_check
- PRAGMA database_list (fixed source-identity gate); PRAGMA query_only (read-back after setting ON)

Identifiers are quoted by doubling embedded double-quotes. PRAGMA names are constants; no identifier or SQL comes from a manifest/user string. No arbitrary table row reads or row counts.

## 4. Capability policy

Capture Python sqlite module version, SQLite runtime version, sqlite_source_id and sorted compile options from the active connection. table_list and table_xinfo are required. If a required interface is unavailable or has an unexpected result shape, return BLOCKED with a stable diagnostic. Optional introspection failures produce INDETERMINATE and an explicit limitation; they must never be silently omitted.

Do not assert a global supported SQLite version range. The report describes only the runtime used by that synthetic test.

## 5. Inventory semantics

- Catalog inventory includes user tables, indexes, triggers and views; preserve raw SQL exactly as returned and emit deterministic object counts grouped by type.
- Exclude SQLite internal objects whose names begin sqlite_.
- table_list rows are retained; ordinary/virtual table structures are introspected with table_xinfo/index_list/foreign_key_list. Shadow objects are classified but their content is never read.
- Each index is introspected with index_xinfo. Preserve partial flag and origin from index_list; expression/auxiliary rows remain represented as returned by SQLite.
- Foreign key rows are retained in source order; composite FK grouping/order is not flattened.
- Virtual tables are cataloged only. No module trust claim and no virtual/shadow table data access. Unknown modules create an explicit limitation and prevent INVENTORY_COMPLETE_FOR_FIXTURE.
- No DDL normalization, parser claim, or semantic equivalence comparison is performed.

## 6. Integrity and status

integrity_check and foreign_key_check are independent report sections. Non-ok integrity output or any FK violation yields MISMATCH for the synthetic fixture. Missing required capability, query_only failure or SQL execution failure yields BLOCKED. Unknown virtual modules or optional metadata gaps yield INDETERMINATE. Only complete supported fixture taxonomy with clean checks yields INVENTORY_COMPLETE_FOR_FIXTURE.

Forbidden status values: VALID, EXACT_MATCH, APPROVED, AUTHORIZED, PHASE_B_READY.

## 7. Determinism

- Sort catalog objects and table/index groupings by stable names/type.
- Preserve order-sensitive PRAGMA rows as returned.
- Sort compile options.
- No wall-clock timestamp, absolute path, random ID or environment-specific path in report.
- JSON uses UTF-8, ensure_ascii=False, sort_keys=True, compact separators.
- The report carries schema_version=1 and scope=SYNTHETIC_FIXTURE_ONLY.

## 8. Acceptance criteria

AC1 capability profile and fail-closed required probes.  
AC2 read-only API and verified query_only boundary.  
AC3 deterministic catalog inventory with raw DDL.  
AC4 table/index/FK metadata and composite-order preservation.  
AC5 separate integrity and FK diagnostics.  
AC6 no-input disposable-fixture CLI.  
AC7 deterministic versioned report and restricted status vocabulary.  
AC8 synthetic regression suite and proof of no project-path access.

## 9. Verification

Focused command:
```powershell
.\.venv\Scripts\python.exe -m pytest -q src/tests/test_phaseb_synthetic_schema_inventory.py
```

CLI smoke command:
```powershell
.\.venv\Scripts\python.exe -m src.scripts.inventory_synthetic_sqlite_schema
```

Both commands are local/owner commands when run on the owner's checkout. Agent-side CI/test results, if any, must state the exact environment and tested commit. No test result implies anything about the operational database.

## 10. Gate separation

G1 prefix source verification remains closed, but full G1 snapshot matching remains open. G2–G10 remain independently open/blocked. Phase B remains NOT READY. The historical-v9 v28 forward-upgrade hold remains unchanged.
