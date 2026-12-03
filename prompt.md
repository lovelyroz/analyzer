# PROMPT 6 — Migration 14 and Persistent BANK Template Catalog Verification

## Agent Block

### Objective

Continue **Task 013 / DB-MIG-003** after Prompt 5.

Perform a focused implementation audit of the persistent BANK company/report template catalog, its ORM representation, and the migration lineage. Fix verified code or test defects within the defined scope.

This is a **code-and-test-definition task**. Do not execute tests.

### Initial files to review

1. `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
2. `database/reports/DB_MIG_003_ORM_MIGRATION_SCHEMA_ALIGNMENT_AUDIT.md`
3. `database/reports/DB_DES_008_COMPANY_TABLE_TEMPLATE_RELATIONAL_SCHEMA_PROPOSAL.md`
4. `src/models/template_catalog.py`
5. `src/models/canonical.py`
6. `src/models/report.py`
7. `src/migrations/runner.py`
8. `src/ingestion/excel/template_repository.py`
9. `src/ingestion/excel/template_lifecycle.py`
10. `src/ingestion/approval_catalog.py`
11. `src/tests/test_template_catalog_repository.py`
12. `src/tests/test_historical_v9_recovery_lineage.py`
13. `src/tests/test_migration_12_constraints.py`

Use `index.md` only as a navigation map. Do not review every file listed there.

If another file is genuinely necessary, first record its exact repository path and a concise technical reason in `reply.md`. Then inspect only that additional file. Do not perform repository-wide searches or expand the task scope.

### Tasks

**1. Migration lineage and idempotency**

Audit the new template-catalog migration implementation, especially the distinction between:

- Clean-install lineage ending at migration 13.
- Historical-v9 continuation lineage ending at migration 14.

Verify that both paths create the intended physical schema without rewriting historical migration records or confusing migration identities.

Check transaction boundaries, SQLite DDL behavior, preflight validation, repeated invocation behavior, and failure atomicity.

Do not execute a migration or connect to any existing database.

**2. ORM-to-schema alignment**

Compare the template catalog ORM definitions with the actual migration DDL and the approved logical design.

Review:

- Primary and foreign keys.
- Nullable versus non-nullable fields.
- Unique and partial unique constraints.
- Check constraints.
- Supersession identity and ordering.
- Template/version immutability.
- Lifecycle transitions.
- Approval references and scope validation.
- Canonical report-version template FK.
- Indexes and triggers that exist only in migration DDL.

Identify any ORM/schema mismatch or missing integrity rule supported by concrete evidence.

Do not invent new business rules or reopen owner-approved decisions.

**3. Persistent repository and lifecycle integration**

Verify that repository resolution is restricted to the exact company and report type, and that only a valid APPROVED template can be resolved.

Check that approval, retirement, supersession, and repository operations respect caller-owned transaction boundaries and do not commit independently.

Confirm that the BANK-only restriction is enforced. Do not implement templates or standards for other industries.

**4. Focused regression coverage**

Review the existing tests for migration 14, clean-install migration 13, catalog constraints, repository resolution, approval and lifecycle behavior.

Add or correct only the missing targeted tests needed to prove the identified contracts. Tests must use isolated temporary/in-memory databases and must not reference the user's real database files.

Do not run any tests. Provide exact PowerShell commands for the owner to run.

**5. Documentation and reporting**

Update the relevant DB-MIG-003 report and Master Packet evidence only where the source changes or new test definitions justify it.

Do not mark Task 013 DONE merely because tests are added or pass. Actual owner-run migration/schema verification and complete contract reconciliation remain separate acceptance requirements.

### Fixed constraints

- Active industry scope: BANK only.
- Parsian remains `CANDIDATE_ONLY_NOT_APPROVED`; do not approve or promote it.
- Do not modify `WORKFLOW_RULES.md` or `STAGE7_MASTER_WORKING_PACKET.md`.
- Do not modify `reply.md`, `zErrors.md`, or `temp.md`.
- Do not run tests, migration commands, database scripts, or workbook inspections.
- Do not open, modify, replace, migrate, restore, or delete any existing database, backup, staging, or recovery database.
- Do not perform Git operations.
- Do not change unrelated production behavior or other industry implementations.

### Required report format

For every task, use the same task number and title.

Report:

1. Result: DONE / PARTIAL / NOT DONE / BLOCKED.
2. Exact files changed.
3. Verified findings, with file and line references.
4. Defects fixed and why the correction is safe.
5. Tests added or changed, without executing them.
6. Exact PowerShell test commands for owner execution.
7. Remaining acceptance gates for Task 013.

Clearly distinguish source inspection, test definitions, and owner-run evidence. Do not claim database or migration verification that was not performed.

---

## User Block

فایل‌های موردنیاز برای این مرحله همان ۱۳ فایل فهرست‌شده در Agent Block هستند. اگر ایجنت به فایل دیگری نیاز داشت، باید مسیر و دلیل آن را در `reply.md` ثبت کند.

1. **Task 013:** ممیزی و اصلاح هم‌ترازی Migration 13/14، ORM و schema کاتالوگ پایدار قالب‌های BANK.
2. **Regression coverage:** تکمیل تست‌های هدفمند برای lineage، قیود دیتابیس، repository و lifecycle، بدون اجرای تست.

**نتیجهٔ مورد انتظار:** کد و تست‌های مرتبط با Migration 14 و کاتالوگ پایدار به‌صورت مستند و قابل‌راستی‌آزمایی اصلاح شوند؛ هیچ دیتابیس یا migration واقعی اجرا نشود.