# W0 — Inventory and baseline reconciliation

**Purpose:** Reconcile the Master Packet dashboard count with the authoritative Task identities, preserve completed Tasks, and verify Task 035 placement and residual boundaries.

**Wave state:** DISCOVERY COMPLETE WITH OWNER BLOCKER — NOT CLOSED  
**Wave progress:** NOT BASELINED — W0 is an inventory/control wave, not an AC-delivery wave.  
**Master Packet baseline blob:** `ccca33525f1ab75f185d6503e6b5eaecc8ee5e98`

## Verified inventory

| Population | IDs / slots | Count | Disposition |
|---|---|---:|---|
| DONE carry-forward | 006, 014, 015, 018, 024, 028, 029, 030, 031, 032, 034, 038 | 12 | Preserve DONE; no re-execution. |
| Identified active Tasks | 001–005, 007–013, 016–017, 019–023, 025–027, 033, 035 | 24 | Assigned to W1–W8; Task 035 is W7. |
| Unresolved dashboard slots | provisionally labelled 036, 037 | 2 | No authoritative Task contracts found; require owner clarification. |
| **Master Packet dashboard total** | **38 slots** | **38** | Dashboard count reconciled arithmetically, but two Task identities remain undefined. |

**Important distinction:** The repository contains `DB-DES-036` and `DB-DES-037` design documents. These are document identifiers, not authoritative definitions of Task 036 or Task 037. The current Master Packet has no Task 036/037 Outcome/AC contract. They must not be inferred from the similarly numbered design documents.

## Task 035 / DB-ING-008 reconciliation

- [x] Verified Task 035 title: Atomic Market/FX ingestion.
- [x] Verified formal status: PARTIAL (Master Packet §9.33).
- [x] Verified existing owner-run focused acceptance: 13 passed; this does not close the remaining schema/concurrency gaps.
- [x] Confirmed delivery assignment: W7, alongside Tasks 009, 021 and 025.
- [x] Revalidated the historical residuals against current source: clean Migration 10 / historical-v9 Migration 11 and current models now support `EXCHANGE_CENTER` and unique partial Jalali indexes for MarketDaily/FXRate. Owner §9.59 restore through historical-v9 v13 includes that migration by lineage.
- [x] Recorded the remaining current gaps: generic `ingest_fx_rates` accepts rate types beyond the owner-approved V1 pair; post-Migration-10 Task035 owner regression/concurrency output and all-environment installed-schema inventory are still required. Task 035 remains PARTIAL.
- [x] W0 is preflight only; no Task 035 implementation or schema work is performed here.

## Unresolved dashboard slots — Owner Request Package

### Slot provisionally labelled 036
- [x] Searched current Master Packet for an authoritative Task 036 contract; none found.
- [x] Distinguished `DB-DES-036` from a Task 036 definition.
- [ ] Owner to confirm whether a Task 036 was omitted from the Task register or whether the dashboard total should be corrected.

### Slot provisionally labelled 037
- [x] Searched current Master Packet for an authoritative Task 037 contract; none found.
- [x] Distinguished `DB-DES-037` from a Task 037 definition.
- [x] Extended the search to the complete recursive repository tree and the full current Master Packet; no Task 036/037 contract or separate task-definition artifact was found. The only 036/037 hits in the Master Packet are references to the DB-DES design documents.
- [ ] Owner to confirm whether a Task 037 was omitted from the Task register or whether the dashboard total should be corrected.

## DISCOVERY checklist
- [x] Read the current Master Packet and Task Checklist Register.
- [x] Reconciled the 12 DONE carry-forward Tasks.
- [x] Identified 24 active Task identities and mapped them to W1–W8.
- [x] Verified Task 035 formal status, title, evidence and residual blockers.
- [x] Confirmed that DB-DES-036/037 are design documents, not Task contracts.
- [x] Searched the current Master Packet for Task 036/037 definitions.
- [x] Searched the complete repository file tree for separate Task 036/037 definitions; none were located.
- [ ] Obtain owner resolution of the 38-slot versus 36-identity discrepancy.
- [ ] After owner resolution, correct the dashboard or add the missing authoritative Task contracts; then freeze the inventory.

## DELIVERY checklist
- [x] No code, migration or database delivery is in scope for W0.
- [x] No operational, persistent, backup, staging or recovery database was accessed.
- [x] No DONE Task was re-executed.
- [x] Task 035 implementation was not moved into W0.

## RECONCILE checklist
- [x] Corrected Task 035 assignment to W7 in the Wave Plan and Task Checklist Register.
- [x] Updated W7 report membership to include Task 035.
- [x] Recorded the inventory discrepancy and design-document distinction.
- [ ] Update the Master Packet dashboard only after owner clarification.
- [ ] Close W0 only after the two unresolved dashboard slots have authoritative disposition.

## Blockers and Owner Request Package

| Item | Required owner decision | Impact | State |
|---|---|---|---|
| Dashboard 38 vs 36 | Confirm the two missing Task identities/records, or authorize correction of the dashboard total from 38 to 36. | Blocks final Task inventory freeze and W0 closure. | Awaiting owner |
| Task 035 residuals | Owner-run post-Migration-10 regression/concurrency evidence and read-only schema inventory across all environments; confirm generic FX service V1 rate-type scope. The earlier missing-EXCHANGE_CENTER/Jalali-index source residuals are superseded by Migration 10/11. | Remains PARTIAL in W7; no additional schema work is inferred or authorized by W0. | Owner evidence required |

## Evidence
- Master Packet blob SHA: `ccca33525f1ab75f185d6503e6b5eaecc8ee5e98`
- Master Packet §5: Task IDs 001–027 and their Outcomes/status descriptions.
- Master Packet §9.33: Task 035 / DB-ING-008 status and residual boundaries.
- Master Packet §9.220: Task 038 DONE evidence.
- Full recursive repository tree at `master` (HEAD `96eca4bf164774787679a612cff568e811f39b5b`): no separate Task 036/037 definition files; the only matching paths are the two DB-DES design documents.
- Full current Master Packet text scan: no `Task 036` / `Task 037` contract labels; mentions of `DB-DES-036/037` describe design-only documents and related design history.
- `database/reports/DB_DES_036_READ_ONLY_RECOVERY_VERIFIER_AND_SYNTHETIC_FIXTURE_MATRIX.md`
- `database/reports/DB_DES_037_SQLITE_READ_ONLY_VERIFIER_COMPATIBILITY_REVIEW.md`

## Reconciliation history

| Date | Change | Evidence | Result |
|---|---|---|---|
| 2026-12-13 | Reconciled 12 DONE + 24 identified active Tasks + 2 unresolved dashboard slots; confirmed Task 035 is a W7 delivery Task and DB-DES-036/037 are not Task contracts. | Current Master Packet, §5, §9.33, §9.220 and design documents. | Discovery complete; W0 remains open pending owner decision on 38-vs-36 discrepancy. |
| 2026-12-13 | Corrected the W0 Task 035 residual summary after current-source review: Migration 10/11 and current models now support EXCHANGE_CENTER and Jalali unique indexes; the owner-reported v13 restore includes that migration by lineage. Remaining W7 evidence is post-migration owner verification, all-environment schema inventory and generic FX service V1 scope. W0 remains preflight only. | Master Packet §9.33 current-source amendment; src/migrations/runner.py; current Market/FX models and adapters; owner §9.59. | Task 035 remains PARTIAL; no W0 implementation performed. |
| 2026-12-13 | Extended the missing-task search across the full recursive repository tree and complete Master Packet text. No independent Task 036/037 contracts or task-definition artifacts were found; the 036/037 references are design-document references only. | `master` tree at `96eca4bf164774787679a612cff568e811f39b5b`; full Master Packet scan. | Discovery evidence strengthened; no task identity invented and no dashboard count/status changed. Owner disposition is still required to alter the authoritative 38-slot dashboard. |
