# DB-AUD-003 — Company / Industry in-repository caller inventory

**Date:** 2026-12-17  
**Task:** 003 / DB-AUD-003  
**Scope:** Static inspection of current `master` source. This inventory does not establish installed database row state, dynamic/external consumers or deployed runtime reachability.

## Executive result

The repository has a small, identifiable Company/Industry write surface and several read paths. No REST/API router or independent Industry administration UI was found in the inspected `src/` tree; the exposed management surface is the desktop UI. The Industry seed script is the only located Industry row writer. Company registration is centralized in `register_company()`.

The existing owner decision to retain Company extras and avoid physical field removal remains controlling. In particular, `national_id` is still captured and written by the current UI/service, while `is_active` is read by the fiscal-calendar UI. Those fields are therefore not safe to remove as an incidental cleanup. No migration or data change is proposed by this inventory.

## 1. Company write and read paths

| Surface | Source / symbol | Observed behavior |
|---|---|---|
| Company registration UI | `src/ui/company_registration.py::_save` | Captures ticker, company name, user-entered CODAL symbol, optional national ID, Industry selection and fiscal-year start month; calls `register_company()`. |
| Company registration service | `src/companies/service.py::register_company` | Validates user-entered CODAL symbol and Industry ID; creates Company via `create_company()`; creates a company CanonicalApproval and CanonicalIdentityBinding; then records the fiscal calendar. The CODAL identity is explicitly not externally verified. |
| Base Company writer | `src/companies/service.py::create_company` | Writes ticker, company name, industry_id, optional national_id and optional codal_symbol. |
| Fiscal-calendar service | `src/companies/fiscal_calendar_service.py::set_company_fiscal_year_start_month` | Reads Company and Industry, requires exactly one active company binding, resolves approval scope by industry_code, then creates/updates CanonicalCompanyFiscalCalendar and its approval. |
| Fiscal-calendar UI | `src/ui/company_fiscal_calendar.py::_load_companies` | Reads Company rows filtered by `Company.is_active = true`; displays company_name, ticker and company_id. Selection is explicit. |
| Fiscal-calendar UI save | `src/ui/company_fiscal_calendar.py::_save` | Calls the fiscal-calendar service; does not write Company fields. |
| Excel template resolution | `src/ingestion/excel/template_repository.py::resolve` | Resolves active company binding, reads Company.industry_id and Industry.industry_code, requires BANK and resolves the industry-owned template. |
| Excel template draft | `src/ingestion/excel/template_repository.py::create_draft` | Optionally reads Company for compatibility validation; resolves Industry and creates an INDUSTRY-scoped BANK template. It does not create Company rows. |
| Template approval lifecycle | `src/ingestion/excel/template_lifecycle.py::approve` | Reads Company/Industry and active identity bindings; validates BANK Industry binding and approval scope before approving/retiring template versions. |
| Stage 5 Industry branch | `src/forecast/queries.py::load_industry_code` | Joins Company to Industry and returns industry_code for forecast branch selection. |
| Stage 5 canonical BANK adapter | `src/forecast/canonical_adapter.py::load_approved_bank_fiscal_start_month` | Reads Company, canonical company binding, fiscal calendar and approvals; requires BANK scope. |

No other Company writer was identified in the inspected production source. Direct writes in tests and disposable migration fixtures are not counted as production call sites.

## 2. Industry read/write paths

| Surface | Source / symbol | Observed behavior |
|---|---|---|
| Industry writer | `src/scripts/seed_data.py::seed_initial_data` / `_seed_locked_industries` | Only located production writer for the seven approved Industry rows. Current implementation is versioned, idempotent and fail-closed; persistent history is recorded through the new terminal migration. |
| Industry selection UI | `src/ui/company_registration.py::_load_industries` | Reads all Industry rows ordered by industry_name/industry_id; requires explicit user selection and does not silently choose the first row. |
| Company services | `src/companies/service.py::register_company`; `src/companies/fiscal_calendar_service.py` | Read Industry by primary key and use industry_code in company/fiscal approval scope. |
| Template repository/lifecycle | `src/ingestion/excel/template_repository.py`; `src/ingestion/excel/template_lifecycle.py` | Reads Industry rows and validates BANK code; lifecycle also requires an active Industry canonical binding and approval. |
| Forecast branch selection | `src/forecast/queries.py::load_industry_code` | Reads Industry.industry_code through Company.industry_id. |
| KPI dispatch | `src/kpi/industry.py::IndustryKPIEngine.get_industry_kpis` | Dispatches from a supplied industry_code; it does not itself query the Industry table. |

No Industry maintenance/editor screen or additional production Industry writer was found in the inspected source tree.

## 3. Field-level legacy-consumer crosswalk

| Field | Current source evidence | Disposition |
|---|---|---|
| `Company.ticker` | Registration input; fiscal-calendar UI display; global unique index in Migration 9 and matching ORM metadata. | Core V1 identity; retain. |
| `Company.company_name` | Registration input; fiscal-calendar UI display. | Core V1 identity; retain. |
| `Company.industry_id` | Registration input; Company/fiscal services; template repository/lifecycle; forecast query; FK targets Industry. | Core V1 identity; retain. |
| `Company.codal_symbol` | Registration UI input; `register_company()` persists it and uses it as the internal canonical external identity; partial unique index. User-entered, not CODAL-verified. | Owner-approved V1 extra; retain. |
| `Company.fiscal_year_end` | No direct production reader/writer located in the inspected source. | Owner-approved V1 extra; retain; no cleanup inferred. |
| `Company.national_id` | Optional registration UI input; `create_company()` writes it; unique when non-NULL. No production reader located. | Outside fixed V1 identity but active write path; cannot remove without explicit UI/service and data disposition. |
| `Company.is_active` | Defaulted by ORM; read by fiscal-calendar UI to filter selectable companies. No explicit lifecycle writer/state transition located. | Outside fixed V1 identity but has a current consumer; do not remove until the UI selection rule is migrated and approved. |
| `Company.status` | ORM default `ACTIVE`; no production reader/writer located in inspected source. | Outside fixed V1 identity; legacy field with no located app consumer. Keep pending owner data/caller disposition. |
| `Company.created_at` | ORM default; no production reader located in inspected source. | Outside fixed V1 identity; no located app consumer. Keep pending owner data/caller disposition. |
| `Industry.parent_industry_id` | Self-referential nullable FK with SET NULL; no production reader/writer or hierarchy UI located. | Outside current flat seven-industry V1; do not remove without installed-data and deployment inventory. |

## 4. Relationship constraints affecting lifecycle

- Company is referenced by legacy FinancialPeriod, Report, NormalizedFinancialFact and canonical tables; most are restrictive/default NO ACTION relationships. `CanonicalCompanyFiscalCalendar.company_id` uses ON DELETE CASCADE. Deleting Company is not a harmless catalog cleanup.
- `FinancialMetric.industry_id` is a nullable FK to Industry with ON DELETE SET NULL.
- `CompanyTableTemplate.industry_code` is an FK to `industries.industry_code` with ON DELETE RESTRICT. Industry codes are also used in canonical identity/approval scope and BANK template resolution; code changes require coordinated lifecycle design.
- `CanonicalIdentityBinding.internal_id` is polymorphic and has no physical FK to Company/Industry; application-level binding/approval validation is part of the read/write contract.
- The seven Industry codes and names are treated as immutable approved V1 definitions by the current seed. Unknown existing codes and changed approved names fail closed; no automatic deletion/rename/merge occurs.

## 5. Explicit limits and remaining owner evidence

This is a static in-repository inventory, not proof of every external integration, dynamically imported consumer, deployment-specific caller or live application process. It does not inspect any database.

Still required from the owner:
- sanitized actual Industry code/name counts and any unrecognized code;
- counts of blank/NULL and duplicate Company ticker values, plus existence of both approved symbol indexes on each relevant target;
- population counts for national_id, status, is_active, created_at, fiscal_year_end and parent_industry_id, without row-level sensitive values;
- confirmation whether seed_data.py runs only in bootstrap/development or also in deployed environments;
- confirmation of any external API/DTO, scheduled job, plugin or separately deployed process not represented in this repository.

The existing W4 read-only inventory's aggregate counts (1 Company / 7 Industries) are not repeated as a new request; they do not include the field-population and code/name breakdown above.

## Safety / status

No source code, ORM, migration, workbook, candidate JSON, operational database or data was changed for this inventory. No pytest or migration was run. Task 003 remains PARTIAL and W2 remains OPEN; static caller inventory is improved, but owner catalog/data and external-caller evidence remain outstanding.


## Addendum — seed invocation-path cross-check (2026-12-18)

A follow-up static check traced the desktop launcher and automation entrypoints: repository root `run_app.py` imports and calls only `src.ui.application.main()`; `src/scripts/init_db.py` calls only `init_db()` under its direct-execution guard and does not import or call `seed_initial_data()`; the inspected `src/ui/application.py` entrypoint does not invoke the seed function; and `.github/workflows/tests.yml` installs dependencies and runs `pytest src/tests -v` without invoking the seed script. Combined with the direct-execution guard in `src/scripts/seed_data.py`, no automatic seed invocation was located in the repository's desktop startup, DB bootstrap or CI test paths. This supports a repository-local conclusion only; external deployment wrappers, scheduled jobs and operator runbooks remain outside the checked repository and cannot be inferred. No code, tests, database or data were changed or executed during this static cross-check.


## Owner decision addendum — mandatory pre-registration and report-intake gate (2026-12-18)

The owner requires a dedicated pre-registration / initial-setup step for every company. Required initial inputs are company name, trading ticker, Industry, user-entered CODAL symbol, fiscal-year starting month, initial total shares outstanding, and the Jalali effective date of that initial share count. National ID remains optional under the existing contract.

A company must not be eligible for any report upload/import/ingestion or ReportVersion creation until all required company identity/configuration fields and the first valid canonical total-share observation exist. The initial share value must be written as the first CanonicalShareObservation; do not infer it from reports, capital, CorporateAction or legacy data. The final completion transition and required initial share observation must be atomic. Existing companies must also pass the eligibility check before accepting new reports.

Current source gap: src/ui/company_registration.py collects ticker, name, CODAL symbol, optional national ID, Industry and fiscal start month, then immediately calls register_company(). src/companies/service.py::register_company() creates Company, canonical identity binding and fiscal calendar but does not collect or persist the initial share observation. Thus the current UI is not yet the required pre-registration workflow.

This addendum records an owner-approved requirement, not implementation evidence. All report intake entrypoints and service/writer boundaries still need a separate static caller audit and server-side eligibility enforcement design. No code, tests, migration, database or data was changed.