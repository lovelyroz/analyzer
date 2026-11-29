# Historical SQLite schema baseline (migrations 1?8)

## Source and scope

The frozen schema in `src/migrations/historical_v1_v8_schema.py` was produced from commit `5c0608e5e06dd6934c4fdb2196160ccfc39faa87`. Historical inputs were `src/migrations/runner.py`, `src/core/database.py`, and the ten model files imported by that runner: audit, entity, forecast, fx, market, normalized, normalized_provenance, period, report, and share_action. The historical runner at that commit defines and applies only migrations 1?8; migrations 9?11 are absent from this baseline.

## Independence and safety

The frozen module contains executable DDL captured from the historical migration sequence. The comparator imports only that module for its expected schema; it does not import current ORM models or the current migration runner. The historical database URL was redirected in-memory during baseline generation, and the resulting frozen reference contains no database records. The real target is opened using SQLite `mode=ro`; `PRAGMA query_only=ON` is set and verified. Comparison queries schema metadata only and does not read financial row values. No migration was run against the real database.

The comparator reports the pinned commit at runtime. A schema match has not been claimed; the project owner must run the command below and review its output.

## Owner command

```powershell
.\.venv\Scripts\python.exe src/scripts/compare_database_schema_v1_v8.py
```
