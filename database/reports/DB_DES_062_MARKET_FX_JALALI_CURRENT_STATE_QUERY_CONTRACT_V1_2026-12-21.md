# DB-DES-062 — Market/FX Jalali Current-State Query Contract V1

تاریخ: 2026-12-21  
وضعیت: QUERY CONTRACT DRAFT — SYNTHETIC-ONLY; NOT REGISTRY-APPROVED  
مراجع: DB-DES-060، DB-DES-061، `src/migrations/runner.py`، `src/models/market.py`، `src/models/fx.py`، `src/ingestion/common/parsing.py`

## 1. هدف و محدودیت ادعا

این قرارداد کوچک‌ترین بررسی قابل‌تعریف را برای سه جزء تاریخ جلالی در دو جدول `market_daily` و `fx_rates` مشخص می‌کند. قرارداد صرفاً وضعیت فعلی ردیف‌های موجود در یک fixture مصنوعی را طبقه‌بندی می‌کند.

این query contract:
- دربارهٔ تاریخچهٔ زمان درج ردیف، زمان اجرای migration یا رعایت قاعده در لحظهٔ write ادعایی ندارد.
- cutoff migration v12/v13 را به cutoff داده تبدیل نمی‌کند.
- دادهٔ Gregorian-only در FX را تخلف نمی‌داند.
- دربارهٔ صحت نرخ FX، OHLC، uniqueness، approval یا سایر business invariantها داوری نمی‌کند.
- برای اجرای operational یا اتصال به DB واقعی مجوز صادر نمی‌کند.

**Query identity پیشنهادی:** `G2.MARKET_FX.JALALI_TUPLE_CURRENT_STATE`  
**Contract version:** `1.0.0-draft.1`  
**Admission state:** `CONTRACT_READY_FOR_REVIEW`؛ نه REGISTRY_APPROVED.

## 2. Scope و semantics

### 2.1 جداول و ستون‌ها

| Table | Stable row key | Date components |
|---|---|---|
| `market_daily` | `market_data_id` | `jalali_year`, `jalali_month`, `jalali_day` |
| `fx_rates` | `fx_rate_id` | `jalali_year`, `jalali_month`, `jalali_day` |

نام‌ها با model source فعلی تطبیق داده شده‌اند. پیش از هر اجرای واقعی باید schema inventory مستقل وجود و type ستون‌ها را تأیید کند. عدم وجود جدول/ستون یا type ناسازگار، نتیجه را BLOCKED می‌کند؛ query نباید schema را تعمیر کند.

### 2.2 طبقه‌بندی دقیق هر ردیف

| Tuple state | Classification | Meaning |
|---|---|---|
| هر سه مقدار NULL | `NOT_APPLICABLE` | فاقد Jalali tuple؛ برای Market/FX مجاز است. FX ممکن است Gregorian `rate_date` داشته باشد. |
| دقیقاً یک یا دو مقدار NULL | `VIOLATION` | tuple ناقص |
| هر سه مقدار موجود و تاریخ جلالی معتبر | `COMPLIANT` | tuple کامل و تقویم‌وار معتبر |
| هر سه مقدار موجود ولی تاریخ جلالی نامعتبر | `VIOLATION` | tuple کامل با تاریخ نامعتبر |

اعتبار تاریخ باید با تابع معتبر پروژه `is_valid_jalali_components(year, month, day)` یا پیاده‌سازی مستقلِ اثبات‌شدهٔ معادل تعیین شود؛ range check سادهٔ ماه 1..12 و روز 1..31 کافی نیست. نوع هر سه مقدار باید integer واقعی باشد؛ Boolean، float، رشته یا coercion ضمنی پذیرفته نیست.

### 2.3 FX Gregorian identity

اگر هر سه Jalali component برابر NULL باشند، ردیف FX از این query مستثنا است، صرف‌نظر از `rate_date`. این query اعتبار `rate_date` را ارزیابی نمی‌کند. اگر هر Jalali component وجود داشته باشد، tuple باید کامل و معتبر باشد. ترکیب Gregorian+Jalali ambiguity در سطح write path کنترل می‌شود و در این قرارداد عمداً بررسی نمی‌شود؛ برای آن candidate جداگانه لازم است.

## 3. Query behavior (design only)

Query ثابت و allowlisted برای هر جدول فقط این ستون‌ها را انتخاب می‌کند:
- stable row key
- jalali_year
- jalali_month
- jalali_day

Predicate انتخاب:
`jalali_year IS NOT NULL OR jalali_month IS NOT NULL OR jalali_day IS NOT NULL`

ترتیب قطعی: stable row key صعودی. ردیف‌های all-NULL در خروجی query نیستند و شمارش‌شان نیز از این query قابل استنتاج نیست. SQL در این سند به‌عنوان متن اجرایی Registry ثبت نشده؛ implementation مجاز باید statement ثابت داخلی داشته باشد و SQL دلخواه را از ورودی نپذیرد.

دو scan مستقل انجام می‌شود: یکی برای `market_daily` و دیگری برای `fx_rates`. هیچ JOIN یا cross-table inference لازم نیست.

## 4. Typed input contract

V1 هیچ پارامتر داده‌ای ندارد. ورودی مجاز فقط انتخاب ثابت query_id و version است:
- `query_id`: exact enum؛
- `query_version`: exact supported version;
- `database_connection`: اتصال تزریق‌شده توسط harness مجاز، نه مسیر فایل دلخواه.

هرگونه table name، column name، SQL fragment، WHERE clause، comparator یا filesystem path از caller رد می‌شود. در صورت نبود schema capability لازم، نتیجه BLOCKED است. اتصال عملیاتی در این draft مجاز نیست.

## 5. Result contract

Result envelope پیشنهادی:

| Field | Type | Required | Meaning |
|---|---|---:|---|
| `query_id` | exact string | yes | شناسهٔ این قرارداد |
| `query_version` | exact string | yes | نسخهٔ قرارداد |
| `scope` | enum | yes | `SYNTHETIC_CURRENT_STATE` در تست‌ها |
| `status` | enum | yes | `PASS`, `VIOLATION`, `BLOCKED`, `ERROR`, `INDETERMINATE` |
| `tables` | array[2] | yes | خروجی مجزای Market و FX |
| `total_violations` | nonnegative integer | yes | مجموع violationها |
| `evidence_class` | enum | yes | `SYNTHETIC_ONLY` |

هر table result دقیقاً شامل `table_name`, `rows_scanned`, `compliant_count`, `not_applicable_count`, `violations[]` است. هر violation دقیقاً شامل `row_key`, `reason_code`, `year`, `month`, `day` است. reason_code فقط یکی از `JALALI_TUPLE_INCOMPLETE` یا `JALALI_DATE_INVALID` است. violationها بر اساس row_key صعودی مرتب می‌شوند.

`rows_scanned = compliant_count + not_applicable_count + violation_count` برای هر جدول باید برقرار باشد؛ در این query rows_scanned فقط ردیف‌های انتخاب‌شده (حداقل یک component غیرNULL) است، بنابراین not_applicable_count باید صفر باشد. این شمارش invariant داخلی result است، نه ادعای count کل جدول. اگر implementation نتواند شمارش‌ها را کامل و سازگار تحویل دهد، status=ERROR.

Status derivation:
- هر violation وجود داشته باشد: `VIOLATION`.
- هر دو scan موفق، بدون violation و با capability کامل: `PASS`.
- schema/table/column/type/required capability missing: `BLOCKED`.
- execution exception یا malformed output: `ERROR`.
- cutoff/lineage/temporal claim requested but unavailable: `INDETERMINATE`.

PASS فقط به معنای tuple validity در current-state synthetic fixture است؛ نه تأیید migration، نه historical compliance و نه operational readiness.

## 6. Comparator

Comparator پیشنهادی: `EXACT_VIOLATION_SET` (فقط پس از تأیید اینکه این enum در allowlist DB-DES-039 وجود دارد). Equality روی مجموعهٔ مرتب‌شدهٔ tupleهای:
`(table_name, row_key, reason_code, year, month, day)`
است. Count-only comparison کافی نیست. هیچ tolerance عددی یا fuzzy comparator مجاز نیست.

تا زمان تطبیق با allowlist واقعی DB-DES-039، comparator در وضعیت pending است و promotion ممنوع می‌ماند.

## 7. Synthetic regression matrix (required)

حداقل fixtureهای مستقل زیر لازم‌اند؛ expected outputs باید مستقیماً از همین قرارداد مشتق شوند و هر case مستقل باشد:

1. Market all-NULL Jalali tuple → not selected; no violation.
2. FX all-NULL Jalali tuple with Gregorian date → not selected; no violation.
3. Market year present, month/day NULL → incomplete violation.
4. FX year+month present, day NULL → incomplete violation.
5. Market complete valid leap/non-leap boundary dates → compliant.
6. FX complete valid Jalali dates → compliant.
7. Month 0, month 13, day 0, day 32 → invalid violation.
8. Esfand 30 in a non-leap year → invalid violation.
9. Esfand 30 in a leap year → compliant.
10. Non-integer or Boolean component injected through a synthetic malformed fixture → ERROR/BLOCKED according to adapter type contract; never coerce.
11. Missing table/column or incompatible declared type → BLOCKED.
12. Query exception / truncated result / duplicate result key → ERROR.
13. Deterministic ordering across repeated runs → exact same violation set/order.
14. Query read-only proof: DDL/DML denied, attached DB rejected, arbitrary SQL/path rejected.

Synthetic fixture builder must use private in-memory SQLite or a private temporary directory with the existing Task039 isolation policy. No operational paths, backup paths, WAL/SHM or user-supplied DB path.

## 8. Unresolved policy / admission blockers

1. **Historical cutoff:** v12/v13 is migration source introduction, not row-level timestamp. This contract therefore makes no historical claim. Any future historical audit requires independent row provenance/cutoff policy.
2. **FX mixed date identity:** current ingestion rejects simultaneous Jalali and Gregorian date identity, but existing schema allows both columns. This query intentionally does not evaluate that semantic rule. Owner policy/source evidence required for a separate candidate.
3. **Comparator allowlist:** confirm exact comparator identifier from DB-DES-039 before registry promotion.
4. **Schema compatibility:** exact live schema remains unverified; Task039 synthetic inventory can support a synthetic harness only.
5. **Read-only runtime proof:** must be implemented and tested before any query implementation can be admitted.

## 9. Acceptance criteria for this design step

- Table/key/column identities match current model source.
- All-NULL, partial, valid complete and invalid complete states are unambiguous.
- Gregorian-only FX is explicitly non-applicable, not a violation.
- Query does not claim historical compliance or migration cutoff.
- Result schema and deterministic violation ordering are defined.
- Synthetic positive/negative/boundary/error cases are specified.
- No operational query, migration, DB read/write or application code is authorized.

## 10. Gate disposition

- G2: OPEN — query contract drafted; no query implementation or executable Registry entry.
- DB-DES-060 admission criteria: partially addressed; comparator and independent review remain open.
- DB-DES-061 source evidence: refined by this contract, without live schema proof.
- Phase B: NOT READY.
- Historical-v9 v28 forward upgrade: HOLD; no v29 allocation or execution.
- No operational database, backup, WAL/SHM or snapshot accessed.
- No SQL executed and no tests run.
- No application, model, migration or schema code changed.
