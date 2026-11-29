**Task: DB-MIG-001 — Safe Migration and Data Compatibility Plan**

Repository: `analyzer`

Read and reconcile the following before producing the plan:
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` — Task 011 and Sections 9.45–9.50
- `database/reports/DB_AUD_009_ORM_MIGRATION_TEMPLATE_COMPATIBILITY_AUDIT.md`
- `database/reports/DB_AUD_010_RUNTIME_SQLITE_MIGRATION_RECONCILIATION.md`
- `database/reports/DB_DES_009_CANONICAL_FINANCIAL_FACT_PHYSICAL_MODEL.md`
- `database/reports/DB_DES_010_STAGE5_FINANCIAL_FACT_QUERY_MIGRATION_CONTRACT.md`
- `database/reports/DB_IMPL_001_CANONICAL_DATABASE_AND_EXCEL_WRITER.md`
- `database/reports/DB_IMPL_002_CANONICAL_STAGE5_STAGE6_READ_BRIDGE.md`
- `database/reports/DB_IMPL_003_CANONICAL_SHARE_HISTORY_DESIGN.md`
- Current ORM models and the complete migration history in `src/models/` and `src/migrations/runner.py`.

**Required work**

1. Produce a concrete forward-only migration plan covering migration ordering, dependencies, foreign keys, indexes, constraints, and schema-version compatibility.
2. Identify which legacy tables/columns must be retained, transformed, deprecated, or eventually retired. Do not assume any legacy data can be discarded.
3. Specify preservation and compatibility rules for Report/ReportVersion, FinancialPeriod, canonical financial facts, provenance, Market/FX data, and the new canonical share-history entities.
4. Define preflight checks, backup requirements, failure recovery, rollback limitations, idempotency, and post-migration verification.
5. Explicitly list every ambiguity that cannot be resolved from repository evidence and requires a read-only owner database inventory or an owner decision.
6. Reconcile the plan with existing audit/design reports; do not repeat completed audits or silently override approved decisions.

**Restrictions**
- This is a design/planning task only.
- Do NOT execute migrations or access/modify a real database.
- Do NOT modify ORM models, migration code, application code, or production data.
- Do NOT delete or rewrite historical migrations.
- Do NOT edit `WORKFLOW_RULES.md`.
- Do NOT run tests. The owner runs tests.
- Do not mark DB-MIG-001 DONE if actual database-state evidence or owner approval is still required.

**Deliverables**
- Create `database/reports/DB_MIG_001_FORWARD_MIGRATION_AND_DATA_COMPATIBILITY_PLAN.md`.
- Update Task 011 and its evidence in `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`.
- Update `reply.md` with a concise handoff: findings, exact files changed, unresolved blockers, and recommended next task.
- Preserve all unrelated Master Packet content and existing task statuses.

The output must be an actionable migration sequence, not a generic checklist. Clearly distinguish repository-proven facts from assumptions and owner-only verification requirements.