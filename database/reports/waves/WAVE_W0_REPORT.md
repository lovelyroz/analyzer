# W0 — Inventory and baseline reconciliation

**Purpose:** Reconcile the Master Packet dashboard count with the authoritative Task identities, preserve completed Tasks, and verify Task 035 placement and residual boundaries.

**Wave state:** CLOSED — INVENTORY RECONCILED AFTER OWNER AUTHORIZATION  
**Wave progress:** NOT BASELINED — W0 is an inventory/control wave, not an AC-delivery wave.  
**Master Packet baseline blob:** `ccca33525f1ab75f185d6503e6b5eaecc8ee5e98`

## Verified inventory

| Population | IDs | Count | Disposition |
|---|---|---:|---|
| DONE carry-forward | 006, 014, 015, 018, 024, 028, 029, 030, 031, 032, 034, 038 | 12 | Preserve DONE; no re-execution. |
| PARTIAL active Tasks | 001–005, 007–013, 016–017, 019–023, 025–027, 033, 035–037 | 26 | Assigned to W1–W8; Task 035/037 are W7 and Task 036 is W8. |
| **Master Packet dashboard total** | **001–038** | **38** | All 38 numeric Task identities now reconcile to existing Master Packet task scopes and status evidence. |

**Reconciliation finding:** The two missing numeric identities were not DB-DES-036/037. They were the already documented but unnumbered implementation workstreams: Task 036 = `DB-IMPL-001` (Master Packet §9.45–§9.49; canonical database and Excel Writer) and Task 037 = `DB-IMPL-003` (§9.50; canonical share-count history). Both were already counted as PARTIAL in the 26-task dashboard and in the Migration/physical implementation category. The user authorized correction of missing inventory records; their existing scopes/statuses were registered without inventing a new technical outcome. `DB-DES-036/037` remain design-document identifiers only.

## Task 035 / DB-ING-008 reconciliation

- [x] Verified Task 035 title: Atomic Market/FX ingestion.
- [x] Verified formal status: PARTIAL (Master Packet §9.33).
- [x] Verified existing owner-run focused acceptance: 13 passed on 2026-11-20; this predates Migration10/11 and does not close post-migration owner regression/concurrency or all-environment schema verification.
- [x] Confirmed delivery assignment: W7, alongside Tasks 009, 021, 025 and 037.
- [x] Revalidated the historical residuals against current source: clean Migration 10 / historical-v9 Migration 11 and current models now support `EXCHANGE_CENTER` and unique partial Jalali indexes for MarketDaily/FXRate. Owner §9.59 restore through historical-v9 v13 includes that migration by lineage.
- [x] Recorded the remaining current gaps: generic `ingest_fx_rates` accepts rate types beyond the owner-approved V1 pair; post-Migration-10 Task035 owner regression/concurrency output and all-environment installed-schema inventory are still required. Task 035 remains PARTIAL.
- [x] W0 is preflight only; no Task 035 implementation or schema work is performed here.

## Resolved inventory gap — Task 036 / Task 037

- [x] Rechecked the full Master Packet and identified the two implementation workstreams previously omitted from the numbered Task register: DB-IMPL-001 (§9.45–§9.49) and DB-IMPL-003 (§9.50).
- [x] Matched the two workstreams to the two missing numeric slots in chronological task-registration order: Task 036 = DB-IMPL-001; Task 037 = DB-IMPL-003. Task 038 remains DB-IMPL-002.
- [x] Added Task 036 and Task 037 Outcome/status summaries to the Master Packet task map and detailed checklists to گزارش موج مربوط در `reports/waves/`.
- [x] Assigned Task 036 to W8 and Task 037 to W7 based on their canonical Writer/Forecast and Share-history/feed dependencies.
- [x] Preserved both formal PARTIAL statuses and the existing 12 DONE / 26 PARTIAL / 0 OPEN / 38 total dashboard; the two tasks were already counted in those totals.

## DISCOVERY checklist
- [x] Read the current Master Packet and Task Checklist Register.
- [x] Reconciled the 12 DONE carry-forward Tasks.
- [x] Identified 26 active Task identities and mapped them to W1–W8, including the two previously unnumbered DB-IMPL workstreams.
- [x] Verified Task 035 formal status, title, evidence and residual blockers.
- [x] Distinguished DB-DES-036/037 design documents from the two actual DB-IMPL workstreams.
- [x] Reconciled Task 036 = DB-IMPL-001 and Task 037 = DB-IMPL-003 against Master Packet §§9.45–9.50 and their implementation reports.
- [x] Obtained owner instruction to correct missing inventory records and registered both existing workstreams without changing their Outcomes/statuses.
- [x] Updated Master Packet, Task Checklist Register, Wave Plan and W7/W8 membership; the 38-task inventory is now complete.

## DELIVERY checklist
- [x] No code, migration or database delivery is in scope for W0.
- [x] No operational, persistent, backup, staging or recovery database was accessed.
- [x] No DONE Task was re-executed.
- [x] Task 035 implementation was not moved into W0.

## RECONCILE checklist
- [x] Corrected Task 035 assignment to W7 in the Wave Plan and Task Checklist Register.
- [x] Updated W7 report membership to include Task 035.
- [x] Registered Task 036 / DB-IMPL-001 and Task 037 / DB-IMPL-003 in the Master Packet and Task Checklist Register.
- [x] Updated Wave Plan membership: Task 037 → W7; Task 036 → W8.
- [x] Preserved the formal dashboard at 12 DONE / 26 PARTIAL / 0 OPEN across 38 Tasks; no status or denominator was fabricated or changed.
- [x] Closed W0 after all 38 Task identities were reconciled.

## Blockers and Owner Request Package

| Item | Required owner decision | Impact | State |
|---|---|---|---|
| Task 036/037 registration | Resolved by registering DB-IMPL-001 and DB-IMPL-003 from existing Master Packet implementation sections and reports. | None; inventory gap closed. | CLOSED |
| Task 035 residuals | Owner-run post-Migration-10 regression/concurrency evidence and read-only schema inventory across all environments; confirm generic FX service V1 rate-type scope. The earlier missing-EXCHANGE_CENTER/Jalali-index source residuals are superseded by Migration 10/11. | Remains PARTIAL in W7; no additional schema work is inferred or authorized by W0. | Owner evidence required |

## Evidence
- Initial Master Packet baseline blob SHA: `ccca33525f1ab75f185d6503e6b5eaecc8ee5e98`
- Master Packet §5: Task IDs 001–027 and their Outcomes/status descriptions.
- Master Packet §9.33: Task 035 / DB-ING-008 status and residual boundaries.
- Master Packet §9.220: Task 038 DONE evidence.
- Current Master Packet blob SHA: `8f9a8959a7769e569b9cba73de715ee218bacbb6`.
- Master Packet §§9.45–§9.49 and `reports/DB_IMPL_001_CANONICAL_DATABASE_AND_EXCEL_WRITER.md` — Task 036 source contract/status/evidence.
- Master Packet §9.50 and `reports/DB_IMPL_003_CANONICAL_SHARE_HISTORY_DESIGN.md` — Task 037 source contract/status/evidence.
- `database/reports/DB_DES_036_READ_ONLY_RECOVERY_VERIFIER_AND_SYNTHETIC_FIXTURE_MATRIX.md` and `DB_DES_037_SQLITE_READ_ONLY_VERIFIER_COMPATIBILITY_REVIEW.md` remain design docs only; neither was assigned as a Task.

## Reconciliation history

| Date | Change | Evidence | Result |
|---|---|---|---|
| 2026-12-13 | Reconciled 12 DONE + 26 PARTIAL Task identities. Registered Task 036 = DB-IMPL-001 and Task 037 = DB-IMPL-003 from the existing Master Packet implementation workstreams; assigned them to W8 and W7 respectively. Preserved the 38-task dashboard counts and closed W0 inventory. | Master Packet §§1.1, 5, 9.45–9.50; DB_IMPL_001/003 reports; owner instruction to correct missing records. | W0 CLOSED — all 38 Task identities accounted for. |
| 2026-12-13 | Corrected the W0 Task 035 residual summary after current-source review: Migration 10/11 and current models now support EXCHANGE_CENTER and Jalali unique indexes; the owner-reported v13 restore includes that migration by lineage. Remaining W7 evidence is post-migration owner verification, all-environment schema inventory and generic FX service V1 scope. W0 remains preflight only. | Master Packet §9.33 current-source amendment; src/migrations/runner.py; current Market/FX models and adapters; owner §9.59. | Task 035 remains PARTIAL; no W0 implementation performed. |
| 2026-12-13 | Earlier exact-label search found no `Task 036` / `Task 037` headings and initially treated the two slots as unresolved. This finding was incomplete because it did not correlate the unnumbered DB-IMPL-001 and DB-IMPL-003 implementation workstreams. | `master` tree and full Master Packet scan; later crosswalk to §§9.45–9.50 and the two implementation reports. | SUPERSEDED by the reconciliation above: Task 036 = DB-IMPL-001 and Task 037 = DB-IMPL-003; W0 is CLOSED. |
