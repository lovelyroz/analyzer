Implement DB-IMPL-003 according to the approved V1 implementation contract in:

`database/reports/DB_IMPL_003_CANONICAL_SHARE_HISTORY_DESIGN.md`

Master tracking document:
`database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` §9.50

**Primary objective:** Implement manual, company-total share-count history from the software-use start date onward, and connect it to canonical Stage 5 weighted-average shares.

### Required behavior
1. User manually enters total company shares and the effective Jalali date through a dedicated company-scoped UI. Do not extract share counts from CODAL files.
2. Store append-only observations. Preserve previous records; corrections must explicitly supersede earlier observations.
3. Use server-generated UTC `recorded_at` for point-in-time visibility.
4. Enforce whole-company scope only. Do not implement share classes or corporate-action ingestion/tables for V1.
5. Never back-project the first observation. A full-period weighted average is unavailable unless the observation history covers the complete calculation window.
6. Use Jalali date arithmetic and the approved `Asia/Tehran` cutoff rule. Reuse an existing correct Jalali utility if available; otherwise implement a focused tested utility.
7. Integrate a canonical share-history reader into canonical Stage 5. Canonical mode must never read or fall back to legacy `ShareCountHistory` or `CorporateAction`.
8. Keep the existing legacy path, weighted-average behavior, EPS formulas, and financial-fact mappings unchanged.
9. Weighted averages must remain runtime-only; do not persist derived values.
10. Preserve missing-versus-zero semantics and expose observation IDs/recorded timestamps in runtime audit details.

### Execution instructions
- Inspect existing company lifecycle fields, ORM conventions, migration patterns, UI navigation/forms, and Jalali utilities before implementation.
- Use the existing company start-of-use mechanism if available. Do not invent historical records or backfill.
- Implement the ORM model, migration, transactional service, validation, UI, canonical PIT query/adapter, and Stage 5 integration.
- Add the regression tests specified in the approved design report.
- Keep legacy tables and data untouched.
- Do not run tests. The owner will run them locally.
- Do not execute migrations against a real database.
- Do not modify `WORKFLOW_RULES.md`.
- Do not change unrelated modules or refactor unrelated code.
- Update the implementation report and Master Packet with exact files changed, implementation status, migration details, and tests added. Do not mark the task DONE before implementation and owner test results are available.
- Update `reply.md` with a concise handoff and exact owner test commands/results requested.

Deliver the implementation, not another design-only assessment.