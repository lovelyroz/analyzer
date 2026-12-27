

## §9.390 — End-to-end extraction workflow CI verification (2026-12-27)

- Latest branch head at verification: `e09ce40d367c6a13b4a5f92e4ef1b056f8439534`.
- GitHub Actions run ID: `52080748806`; workflow job ID: `161036636347`; job conclusion: `success`.
- Full test suite: **3,025 passed in 64.07 seconds**. All three targeted workflow groups also completed successfully.
- The run verifies the durable persistence service, API routes, desktop integration, migration schema contracts, provider/calendar/acquisition behavior, and existing regression suite at the tested commit. The final head differs only by a documentation-only update after that run.
- PR #12 remains open, draft, and unmerged.
- No migration was executed against any local, development, or production database. No live TSETMC request was made. No database was accessed or changed.
- Remaining release blocker: curated, sourced, complete year-specific Iranian exchange closure coverage. The default calendar intentionally remains unverified and fail-closed; ambiguous intervals cannot be resolved and the corresponding watermark cannot advance until the ledger is reviewed and supplied.
