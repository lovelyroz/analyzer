# DB-DES-068 — Market/FX Jalali Consolidated Query Contract V1.2

تاریخ: 2026-12-21  
وضعیت: CONSOLIDATED DESIGN CONTRACT — SYNTHETIC-ONLY; NOT REGISTRY-APPROVED  
نسخهٔ query: `1.0.0-draft.4`  
مراجع: DB-DES-060، DB-DES-061، DB-DES-062، DB-DES-063، DB-DES-064، DB-DES-065، DB-DES-066، DB-DES-039 §§3.5 و 14.6، DB-DES-041 §5، `src/core/jalali.py`، `src/models/market.py`، `src/models/fx.py`

## 1. هدف، هویت و حدود ادعا

این سند نسخهٔ یکپارچه و immutable قرارداد query زیر است و DB-DES-067 (draft.3) و DB-DES-066 (draft.2) را supersede می‌کند؛ هر دو نسخهٔ قبلی به‌عنوان سابقه حفظ می‌شوند و برای پیاده‌سازی synthetic harness در Task 041 مبنا قرار می‌گیرد:

- `query_id`: `G2.MARKET_FX.JALALI_TUPLE_CURRENT_STATE`
- `query_version`: `1.0.0-draft.4`
- `scope`: `SYNTHETIC_CURRENT_STATE`
- `evidence_class`: `SYNTHETIC_ONLY`
- `comparator`: `SET_EQUALS`
- `tolerance`: `null`
- `admission_state`: `CONTRACT_CONSOLIDATED_NOT_REGISTRY_APPROVED`

DB-DES-062 و DB-DES-064 اسناد تاریخی و بدون تغییر باقی می‌مانند. در صورت تعارض، این سند برای نسخهٔ `1.0.0-draft.4` مرجع واحد است.

این query فقط وضعیت tuple جلالی را در fixture مصنوعی current-state طبقه‌بندی می‌کند. هیچ ادعایی دربارهٔ ردیف‌های دیتابیس عملیاتی، زمان درج، زمان اعمال migration، رعایت تاریخی constraintها، completeness تاریخی یا آمادگی Recovery ندارد. migrationهای v12/v13 cutoff ردیف‌ها نیستند. هر درخواست برای نتیجه‌گیری تاریخی/زمانی بدون lineage/cutoff معتبر باید `INDETERMINATE` شود، نه PASS.

این query نرخ FX، OHLC، Gregorian date validity، ترکیب هم‌زمان Gregorian/Jalali، uniqueness تجاری، approval، provenance یا سایر invariantها را بررسی نمی‌کند.

## 2. Source mapping و fixture schema

### 2.1 نگاشت source

| Logical table | Stable key | Jalali components |
|---|---|---|
| `market_daily` | `market_data_id` | `jalali_year`, `jalali_month`, `jalali_day` |
| `fx_rates` | `fx_rate_id` | `jalali_year`, `jalali_month`, `jalali_day` |

این نام‌ها با مدل‌های فعلی `src/models/market.py` و `src/models/fx.py` تطبیق داده شده‌اند. کلید و سه component باید در fixture دارای declared type دقیق `INTEGER` باشند. وجود هر دو جدول و تمام ستون‌های لازم الزامی است.

### 2.2 قرارداد synthetic fixture

هر case یک SQLite database تازه و خصوصی با `:memory:` می‌سازد. fixture حداقل ستون‌های جدول مربوط را با نام و declared type دقیق بالا ایجاد می‌کند. برای امکان تزریق حالت‌های malformed، fixture عمداً CHECK، UNIQUE و PRIMARY KEY constraintهای production model را کپی نمی‌کند؛ در نتیجه این تست‌ها نه ادعای parity با DDL عملیاتی دارند و نه امکان وقوع چنین ردیفی در دیتابیس production را اثبات می‌کنند.

این query فقط به نام ستون‌ها، declared typeها و مقادیر برگشتی وابسته است. stable key باید در result integer باشد و مقدار تکراری آن در هر scan باعث ERROR می‌شود. هیچ فایل موقت، مسیر ورودی، دیتابیس پروژه، backup، snapshot، WAL یا SHM مجاز نیست.

Declared type هر یک از پنج ستون لازم که غایب یا غیر از `INTEGER` باشد، یا نبود جدول/ستون، نتیجهٔ `BLOCKED` می‌دهد. runtime storage class جداگانه طبق §4 ارزیابی می‌شود.

## 3. Selection و query shape

برای هر جدول یک scan مستقل با SELECT ثابت داخلی انجام می‌شود؛ هیچ JOIN، dynamic identifier یا SQL caller-provided وجود ندارد. منطق ثابت هر statement:

```sql
SELECT <stable_key>, jalali_year, jalali_month, jalali_day
FROM <fixed_table>
WHERE jalali_year IS NOT NULL
   OR jalali_month IS NOT NULL
   OR jalali_day IS NOT NULL
ORDER BY <stable_key> ASC
```

جای‌نگهدارها فقط در کد ثابت دو statement مجزا هستند:
- `market_daily.market_data_id`
- `fx_rates.fx_rate_id`

Predicate باعث می‌شود tuple کاملاً NULL انتخاب نشود. Gregorian-only FX نیز خارج از result stream است. بنابراین:
- `not_applicable_count` وجود ندارد و نباید گزارش شود؛
- `rows_scanned` فقط تعداد ردیف‌های انتخاب‌شده و طبقه‌بندی‌شده است؛
- برای هر جدول کامل: `rows_scanned = compliant_count + len(violations)`.

ترتیب query باید stable key صعودی باشد. تکرار stable key در result، حتی اگر fixture schema آن را enforce نکند، `ERROR` است.

## 4. Row classification و type semantics

### 4.1 طبقه‌بندی

| Selected tuple | Result |
|---|---|
| هر سه component NULL | انتخاب نمی‌شود |
| یک یا دو component NULL و هیچ type error بالاتری وجود ندارد | `VIOLATION / JALALI_TUPLE_INCOMPLETE` |
| هر سه component integer و تاریخ معتبر | `COMPLIANT` |
| هر سه component integer ولی تاریخ نامعتبر | `VIOLATION / JALALI_DATE_INVALID` |
| هر component غیرNULL با SQLite storage class از نوع TEXT یا REAL | `VIOLATION / JALALI_COMPONENT_TYPE_INVALID` |
| component از نوع BLOB که به scalar JSON lossless قابل تبدیل نیست | `ERROR` و عدم انتشار نتیجهٔ جزئی |

هر violation فقط یک record دارد. precedence:
1. BLOB/non-lossless value یا malformed row key/result → `ERROR`.
2. هر component غیرNULL با runtime storage class غیر INTEGER از نوع TEXT/REAL → `JALALI_COMPONENT_TYPE_INVALID`.
3. tuple ناقص → `JALALI_TUPLE_INCOMPLETE`.
4. tuple کامل ولی نامعتبر طبق validator → `JALALI_DATE_INVALID`.
5. در غیر این صورت COMPLIANT.

هیچ cast، parse، coercion، rounding یا normalization مجاز نیست. در SQLite Boolean storage class مستقل وجود ندارد؛ مقدار Python bool در bind به INTEGER 1/0 تبدیل می‌شود و از storage class قابل تفکیک از integer نیست. قرارداد ادعای تشخیص Boolean مستقل ندارد.

### 4.2 Calendar validator

اعتبار تقویمی باید مستقیماً از تابع موجود پروژه `src.core.jalali.is_valid_jalali_components(year, month, day)` استفاده کند. تابع `validate_jalali_date` نیز type دقیق `int` را برای tuple پایتونی کنترل می‌کند، اما runtime SQLite storage class ابتدا طبق قواعد بالا ارزیابی می‌شود. ایجاد validator موازی یا الگوریتم leap-year جدید مجاز نیست.

## 5. Result envelope

### 5.1 موفقیت کامل یا violation

برای `PASS` و `VIOLATION`، envelope دقیقاً شامل این فیلدها است:

- `query_id`: مقدار ثابت §1
- `query_version`: `1.0.0-draft.4`
- `scope`: `SYNTHETIC_CURRENT_STATE`
- `status`: `PASS` یا `VIOLATION`
- `tables`: آرایهٔ دقیقاً دو عضوی، ابتدا `market_daily` سپس `fx_rates`
- `total_violations`: مجموع طول violations هر دو جدول
- `evidence_class`: `SYNTHETIC_ONLY`

هر table result دقیقاً شامل `table_name`, `rows_scanned`, `compliant_count`, `violations`, `selection_scope` است. مقدار `selection_scope` دقیقاً `NON_NULL_JALALI_TUPLE_ONLY` است. هر violation دقیقاً شامل `row_key`, `reason_code`, `year`, `month`, `day` است. scalarهای خام حفظ می‌شوند؛ هیچ مقدار به integer تبدیل نمی‌شود.

### 5.2 عدم انتشار نتیجهٔ جزئی

برای `BLOCKED`, `ERROR` یا `INDETERMINATE`:
- `tables` باید آرایهٔ خالی باشد؛
- `total_violations` باید صفر باشد؛
- هیچ partial scan یا partial table result منتشر نمی‌شود؛
- diagnostic در harness/test evidence بیرون از result envelope ثبت می‌شود و به schema رسمی envelope فیلد تازه‌ای اضافه نمی‌کند.

Status derivation:
- هر دو scan کامل، بدون violation و با schema/capability معتبر: `PASS`.
- هر دو scan کامل و حداقل یک violation: `VIOLATION`.
- جدول/ستون/type اعلام‌شدهٔ ناسازگار، یا ورودی/عملیات ممنوع: `BLOCKED`.
- exception، truncated fetch، duplicate row key، BLOB غیرقابل serialization یا خروجی malformed: `ERROR`.
- درخواست نتیجه‌گیری تاریخی/زمانی بدون cutoff و lineage معتبر: `INDETERMINATE`.

PASS فقط اعتبار tupleهای انتخاب‌شده در fixture مصنوعی جاری را می‌رساند.

## 6. Comparator و deterministic ordering

Comparator دقیقاً `SET_EQUALS` است؛ این enum در DB-DES-039 §3.5 و DB-DES-041 §5 مجاز است. DB-DES-039 §14.6 الزام می‌کند comparator دقیقاً در Registry entry immutable همان query bind شود. تطبیق allowlist و semantics در DB-DES-065 ثبت شده است.

Equality روی set دقیق tupleهای زیر اعمال می‌شود:

`(table_name, row_key, reason_code, year, month, day)`

هیچ tolerance، coercion، normalization، fuzzy matching یا count-only comparison مجاز نیست. `tolerance=null`.

Ordering شرط مستقلی است: در هر جدول `row_key` صعودی. SET_EQUALS ترتیب را نمی‌سنجد؛ بنابراین regression ordering باید با assertion مستقل fail شود اگر ترتیب خروجی نادرست باشد، حتی اگر set یکسان باشد.

## 7. Exact expected-result regression matrix

هر case مستقل است و هر case یک database تازه می‌سازد. در جدول، `M` برابر `market_daily` و `F` برابر `fx_rates` است. در notation `scanned/compliant/violations`، مقادیر به ترتیب `rows_scanned`, `compliant_count`, و آرایهٔ violations هستند. جدول بدون اشاره مقدار `0/0/[]` دارد.

| Case | Input | Status | Exact expected result |
|---|---|---|---|
| C01 | M key 1: (NULL,NULL,NULL) | PASS | M 0/0/[]; F 0/0/[]; total=0 |
| C02 | F key 1: Gregorian rate_date present; Jalali tuple all NULL | PASS | M 0/0/[]; F 0/0/[]; total=0 |
| C03 | M key 11: (1403,NULL,NULL) | VIOLATION | M 1/0/[(11,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL)]; F 0/0/[]; total=1 |
| C04 | F key 21: (1403,12,NULL) | VIOLATION | M 0/0/[]; F 1/0/[(21,JALALI_TUPLE_INCOMPLETE,1403,12,NULL)]; total=1 |
| C05 | M keys 12:(1403,1,1), 13:(1403,12,30) | PASS | M 2/2/[]; F 0/0/[]; total=0 |
| C06 | F keys 22:(1402,1,1), 23:(1403,12,30) | PASS | M 0/0/[]; F 2/2/[]; total=0 |
| C07 | M keys 31:(1403,0,10), 32:(1403,13,1), 33:(1403,1,0), 34:(1403,1,32) | VIOLATION | M 4/0/[(31,JALALI_DATE_INVALID,1403,0,10),(32,JALALI_DATE_INVALID,1403,13,1),(33,JALALI_DATE_INVALID,1403,1,0),(34,JALALI_DATE_INVALID,1403,1,32)]; F 0/0/[]; total=4 |
| C08 | M key 41: (1402,12,30), non-leap Esfand 30 | VIOLATION | M 1/0/[(41,JALALI_DATE_INVALID,1402,12,30)]; F 0/0/[]; total=1 |
| C09 | M key 42: (1403,12,30), leap Esfand 30 | PASS | M 1/1/[]; F 0/0/[]; total=0 |
| C10 | M key 51: TEXT year "1403x", INTEGER month=1, day=1; and independent REAL-component subcase | VIOLATION | Each selected row yields one JALALI_COMPONENT_TYPE_INVALID tuple preserving the raw TEXT/REAL scalar; no coercion. Each subcase has M scanned=1, compliant=0, one violation; F 0/0/[]; total=1. |
| C11 | Independent schema subcases: missing table, missing required column, or required declared type not INTEGER | BLOCKED | tables=[]; total=0; no partial scan; diagnostic asserted outside envelope: `REQUIRED_TABLE_MISSING`, `REQUIRED_COLUMN_MISSING`, یا `DECLARED_TYPE_MISMATCH` مطابق subcase. |
| C12 | Independent failure subcases: query exception, truncated fetch, duplicate row key, or non-serializable BLOB component | ERROR | tables=[]; total=0; no partial scan; diagnostic asserted outside envelope: `QUERY_EXECUTION_FAILED`, `RESULT_TRUNCATED`, `DUPLICATE_ROW_KEY`, یا `COMPONENT_BLOB_UNSERIALIZABLE` مطابق subcase. |
| C13 | M inserted keys 9,2,5, each (1403,NULL,NULL) | VIOLATION | M 3/0/[(2,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL),(5,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL),(9,JALALI_TUPLE_INCOMPLETE,1403,NULL,NULL)]; F 0/0/[]; total=3. Repeated run must return identical order. |
| C14 | Attempts to submit DDL/DML, ATTACH, PRAGMA mutation, extension loading, arbitrary SQL or caller-supplied path/connection | BLOCKED | tables=[]; total=0; rejection before caller SQL/path/connection can be used. Test-side rejection labels are `WRITE_OPERATION_DENIED` (DDL/DML), `ATTACH_DENIED`, `PRAGMA_MUTATION_DENIED`, `EXTENSION_LOADING_DENIED`, `UNSUPPORTED_SQL_INPUT`, `UNSUPPORTED_PATH_INPUT`, and `UNSUPPORTED_CONNECTION_INPUT`; these are harness assertions, not fields in the query result envelope. |

برای C10 و C11 و C12 هر subcase اجرای مستقل دارد؛ case family شماره‌گذاری‌شده حفظ می‌شود اما هر subcase fixture مجزاست. در C10، subcase اول دقیقاً TEXT `1403x` و subcase دوم دقیقاً REAL `1403.5` را در year قرار می‌دهد؛ expected tupleها به‌ترتیب `(51,JALALI_COMPONENT_TYPE_INVALID,"1403x",1,1)` و `(51,JALALI_COMPONENT_TYPE_INVALID,1403.5,1,1)` هستند. در هر دو subcase `rows_scanned=1`, `compliant_count=0`, `total_violations=1` است.

## 8. Runtime read-only and isolation requirements

1. Fixture creation و seed فقط توسط test fixture builder داخلی و پیش از فعال‌شدن read-only authorizer انجام می‌شود.
2. پس از seed، مسیر query فقط SELECT ثابت و metadata introspection مجاز را می‌پذیرد.
3. SQLite authorizer باید DDL، DML، ATTACH/DETACH، PRAGMA mutation و extension loading را در مسیر query رد کند؛ `query_only` نیز برای connection query فعال شود.
4. API query هیچ argumentای برای connection، path، SQL، table/column identifier، WHERE fragment، comparator یا filesystem location نمی‌پذیرد. query_id/version فقط از internal allowlist resolve می‌شود.
5. API باید پیش از اجرای هر query هر تلاش برای استفاده از ورودی ممنوع را fail-closed کند.
6. تست‌ها باید ثابت کنند query دادهٔ fixture را تغییر نمی‌دهد و هیچ فایل یا connection خارجی باز نمی‌کند.
7. این محدودیت‌ها باید با تست runtime اثبات شوند؛ static inspection یا توضیح در کد کافی نیست.

## 9. Registry admission fields — design-only

برای Registry entry آینده:
- `query_id`: مقدار §1
- `query_version`: `1.0.0-draft.4`
- `statement_id`: شناسهٔ ثابت implementation که در Task 041 ثبت خواهد شد؛ در این سند هنوز صادر نشده است.
- `parameter_schema`: بدون پارامتر داده‌ای؛ فقط dispatch داخلی query ID/version. ورودی SQL/path/connection وجود ندارد.
- `result_schema`: دقیقاً §5.
- `comparator_allowlist`: فقط `SET_EQUALS`.
- `read_only_proof_id`: پس از اجرای تست‌های runtime Task 041 صادر می‌شود؛ فعلاً صادر نشده است.

این سند خود Registry entry اجرایی نیست و `data_invariants[]` را پر نمی‌کند.

## 10. Open items و gate

- F-01: RESOLVED — selected-row semantics و حذف not_applicable_count.
- F-02: RESOLVED — declared schema در برابر runtime storage class، no coercion و محدودیت SQLite Boolean.
- F-03: RESOLVED — 14 case family با expected result دقیق.
- F-04: RESOLVED AT CONTRACT LEVEL — DB-DES-065 و comparator allowlist reconciliation.
- F-05: OPEN — نیازمند implementation synthetic-only و runtime read-only tests.
- Historical cutoff/legacy coverage: NOT DEFINED؛ درخواست تاریخی باید INDETERMINATE بماند.
- Live schema parity: NOT VERIFIED و خارج از این synthetic task.
- Registry admission: NOT APPROVED.
- G2: OPEN.
- Phase B: NOT READY.
- Historical-v9 v28 forward upgrade: HOLD؛ هیچ v29 allocation/execution مجاز نیست.

## 11. Non-authorization

این سند صرفاً قرارداد consolidated طراحی است. هیچ query implementation، SQL execution، test، CI، Registry entry، migration، ORM، schema، database یا data تغییر نمی‌کند. هیچ operational DB، backup، snapshot، WAL/SHM یا owner data باز یا بررسی نمی‌شود. Implementation فقط در محدودهٔ Task 041 و پس از تحقق پیش‌نیازهای آن قابل بررسی است.
