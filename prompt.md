# DB-IMPL-003 — Fix PIT Recording Timestamp Precision

Review and fix the `recorded_at` precision issue in canonical share history.

Current issue:
- `CanonicalShareObservation.recorded_at` uses SQLite `CURRENT_TIMESTAMP`, which has only second-level precision.
- Two observations/corrections recorded within the same second can become indistinguishable in PIT queries.
- This can cause incorrect historical visibility.

Required implementation:
1. Generate `recorded_at` on the application/server side in UTC with microsecond precision when `record_share_observation()` creates an observation.
2. Do not accept `recorded_at` from UI or external callers.
3. Preserve the existing SQLite UTC-naive storage convention if required by SQLAlchemy, but normalize consistently when reading and returning timestamps.
4. Keep a database default only as a safe fallback for direct database inserts; normal service writes must use the high-precision server-generated timestamp.
5. Add tests proving:
   - Two observations created within the same second can have distinct recorded timestamps.
   - A PIT cutoff between those timestamps sees only the earlier observation.
   - Correction visibility remains correct at earlier and later cutoffs.
6. Do not change the approved share-history model, correction semantics, or Stage 5 formulas.
7. Do not run tests. The owner will run them.
8. Update the DB-IMPL-003 report, Master Packet §9.50, and `reply.md` with the exact change and final test command.
9. Do not modify `WORKFLOW_RULES.md` or run migrations against a real database.

Keep DB-IMPL-003 PARTIAL because the repository still has no application UI host/navigation. Do not claim the UI is integrated.