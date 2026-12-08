## Task: READ-ONLY REVIEW — Period Assignment DTO Integration Audit

Repository: `D:\winprojects\analyzer`

### Objective
Independently review the newly added period-assignment DTO and determine whether it is safe and sufficient to integrate into the existing Excel ingestion workflow.

### Exact files to inspect
1. `src/ingestion/excel/period_assignment.py`
2. `src/ingestion/excel/canonical_input.py`
3. `src/ingestion/excel/adapter.py`
4. `src/ingestion/canonical_admission.py`
5. `src/ingestion/canonical_writer.py`
6. `src/tests/test_period_assignment.py`
7. `src/tests/test_excel_adapter.py`
8. `database/reports/DB_ING_012_PARSIAN_BANK_PERIODIC_COLUMN_PERIOD_CROSSWALK.md`
9. `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` — sections §9.137–§9.142 only.

### Questions to answer
1. Does `apply_period_assignment_groups()` preserve every existing semantic selection correctly?
2. Are coordinate coverage, duplicate, overlap, out-of-scope and evidence checks sufficient?
3. Can malformed or semantically invalid Jalali periods pass this DTO and, if so, are they reliably rejected at the existing Candidate boundary?
4. Is the current Adapter integration contract correct, or is a small explicit integration point needed?
5. Does the implementation preserve the BANK `PERIODIC_FINANCIAL` YTD-only rule without affecting `MONTHLY_ACTIVITY`?
6. What is the safest next implementation step to connect period groups to a future report-ingestion workflow?

### Strict restrictions
- READ ONLY. Do not modify, create, delete, rename or format any file.
- Do not edit `reply.md`, `zErrors.md`, the Master Packet, or any report.
- Do not run tests, scripts, the application, migrations or database operations.
- Do not change Git state, stage, commit or push anything.
- Do not redesign the approved BANK extraction template.
- Do not infer missing period semantics from workbook dates alone.

### Deliverable
Return a concise technical review directly in your response:
- Findings classified as BLOCKER / ISSUE / ACCEPTABLE.
- Exact file and function references.
- Any concrete missing regression tests.
- Recommended next step.

Do not ask the owner questions already answered in project documentation. Do not implement your recommendations.