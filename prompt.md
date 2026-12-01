# PROMPT 1 — Complete BANK Standards and Financial Mapping

Repository: `lovelyroz/analyzer`

## Scope
Execute and advance these existing tasks as one coordinated work package:

- Task 022 — DB-STD-002: BANK monthly activity report standard
- Task 023 — DB-STD-003: BANK periodic financial report standard
- Task 007 — DB-DES-002: Financial Metric identity and mapping
- Task 008 — DB-DES-003: Report/Period and multi-period contract

Read the current `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` first. It is the authoritative task and decision register. Then inspect every source document referenced by these tasks, especially:

- `database/dictionaries/header_dictionary.json`
- `database/reports/DB_STD_002_003_CROSS_TASK_RECONCILIATION_2026-11-19.md`
- BANK monthly and periodic sample-review reports
- `database/reports/DB_DES_003_REPORT_PERIOD_CONTRACT.md`
- `database/12_Database_Architecture_V1.1.md` or its actual current repository path

Resolve actual paths from the repository. Do not assume a referenced file exists at an outdated path.

## Binding owner decisions — do not reopen

1. Active industry scope is BANK only. Do not develop standards for INVESTMENT, PETROCHEMICAL, METALS, CEMENT, FOOD, PHARMACEUTICAL or any other industry.
2. BANK monthly activity reports and BANK periodic financial reports are two independent report types.
3. Monthly BANK taxonomy has exactly six top-level categories:
   - درآمدهای عملیاتی
   - درآمدهای غیرعملیاتی
   - هزینه‌های عملیاتی
   - هزینه‌های غیرعملیاتی
   - مانده‌ها و وضعیت‌ها
   - مقادیر و حجم عملیات
4. Do not apply monthly taxonomy to 3/6/9/12-month periodic reports.
5. BANK periodic dictionary has 17 approved Standard Headers. The dictionary is the authoritative source; do not invent additional headers or silently rename approved ones.
6. Periodic extraction uses the approved inverse-scope rule: extract only sections semantically matching approved dictionary headers. Unmatched narrative sections are excluded. Ambiguous sections stop the entire report for clarification; if unresolved, reject the whole report. No quarantine or partial report acceptance.
7. Periodic 3/6/9/12-month figures are cumulative YTD. Standalone quarters are runtime-derived from compatible cumulative periods and are not persisted.
8. Preserve all report versions and apply the approved audit/restatement/publication ranking and PIT restrictions. Never leak later publications into earlier cutoffs.
9. Missing values are not zero. Do not infer income/expense meaning from signs alone. Do not double-count totals and details.
10. Use existing approved sample evidence. The three Parsian reports are not three independent reporting periods. The disputed Postbank sample must not be treated as an authenticated independent issuer sample unless its identity is independently established.

## Work to perform

A. Reconcile DB-STD-002 and DB-STD-003 against all existing evidence. Identify which acceptance gates are already satisfied, which can be completed from existing evidence, and which genuinely require a new owner-provided source or confirmation.

B. Complete the BANK monthly Metric/Dimension register where the evidence supports it. Resolve temporal basis, value type, reconciliation and ambiguity handling only from documented owner decisions and source evidence. Do not convert candidate metrics into approved metrics merely to make the task appear complete.

C. Complete the BANK periodic mapping between the 17 Standard Headers and actual row/column/table structures. Keep structural Header mapping separate from semantic Metric/Dimension mapping. Do not infer a Metric from a section title alone.

D. Reconcile temporal mapping with the existing INSTANT/DURATION, YTD, comparative-period and PIT contracts. Ensure that the same report can contain facts belonging to different periods and temporal roles.

E. Update the relevant standard/design reports and the Master Packet. Preserve historical decisions and audit trail; do not erase superseded history.

## Restrictions

- Documentation and BANK-specific design/code only.
- No non-BANK standards or test fixtures.
- Do not modify `WORKFLOW_RULES.md`, `reply.md`, `zErrors.md` or `temp.md`.
- Do not change ORM, schema, migrations or database files in this work package.
- Do not invent missing evidence or ask the owner to repeat decisions already recorded.
- Do not run tests.

## Acceptance and delivery

For each task ID, report DONE / PARTIAL / BLOCKED with evidence and exact remaining work. Update the Master Packet task status and progress dashboard only when justified by completed acceptance criteria.

Deliver:
1. Updated BANK standard/design documents.
2. Updated Master Packet.
3. A concise list of genuinely unresolved external evidence requirements.
4. Exact changed-file list and change summary.
5. No Git commit, push, upload or database operation.

Do not stop after writing another review report. Complete all work that can be completed from the existing repository evidence.