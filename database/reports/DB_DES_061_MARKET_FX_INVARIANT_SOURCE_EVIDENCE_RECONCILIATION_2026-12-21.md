# DB-DES-061 — Market/FX Invariant Source Evidence Reconciliation

تاریخ: 2026-12-21  
وضعیت: SOURCE-REVIEWED REFINEMENT — G2 OPEN; LIVE SCHEMA UNVERIFIED  
دامنه: تطبیق دقیق migration DDL، Market/FX ingestion code و candidateهای منتخب DB-DES-060  
مراجع: DB-DES-054، DB-DES-055، DB-DES-056، DB-DES-060؛ `src/migrations/runner.py`؛ `src/ingestion/market/*`؛ `src/ingestion/fx/*`؛ `src/ingestion/service.py`

## 1. نتیجهٔ اجرایی

بازبینی مستقیم source، شواهد Market/FX را دقیق‌تر کرد؛ اما هنوز هیچ candidate واجد شرایط promotion به executable G2 نیست.

**Market Jalali identity**
- clean migration v10 / historical-v9 v11: partial unique indexهای natural key و triggerهای INSERT/UPDATE برای رد tuple ناقص.
- clean migration v12 / historical-v9 v13: triggerهای INSERT/UPDATE برای اعتبار واقعی اجزای تاریخ جلالی؛ tuple کاملاً absent برای Market/FX مجاز است، tuple partial یا invalid رد می‌شود.
- Market ingestion نیز تاریخ جلالی را با helper معتبر می‌سنجد و هویت اقتصادی ticker/date را در batch کنترل می‌کند.
- migrationهای v10 و v12 پیش از افزودن guardها دادهٔ موجود را بررسی می‌کنند؛ این preflight فقط شاهد وضعیت در زمان اجرای migration است و جایگزین inventory فعلی یا query تاریخی نیست.

**FX rate/date**
- مسیر `ingest_fx_rates` نرخ را finite و مثبت، precision را محدود، rate_type را allowlist، و هویت تاریخ را به‌صورت یکی از Jalali کامل یا Gregorian date الزام می‌کند؛ ترکیب مبهم هر دو رد می‌شود.
- migration v10/historical-v9 v11، rate_type domain، Jalali natural-key uniqueness و partial-tuple trigger را اضافه می‌کند.
- migration v12/historical-v9 v13، اعتبار واقعی Jalali date و complete/absent بودن tuple را با trigger پوشش می‌دهد.
- از source بررسی‌شده، SQLite trigger یا CHECK برای positivity/finite بودن FX rate اثبات نشد؛ این قاعده در write path است. نباید آن را constraint دیتابیسی معرفی کرد.
- validator مستقل `src/ingestion/fx/validator.py` در برابر مسیر اصلی `ingest_fx_rates` شاهد ضعیف‌تری است: آن validator به‌تنهایی همهٔ کنترل‌های finite/precision/date ambiguity را پوشش نمی‌دهد؛ قرارداد candidate باید به مسیر اصلی persistence ارجاع دهد.

## 2. Exact migration evidence

### 2.1 Migration 10 — clean v10 / historical-v9 v11

تابع `_apply_market_fx_approval_scope_schema`:
1. پیش‌نیازهای جدول‌های Market/FX و canonical را بررسی می‌کند.
2. duplicate Market natural keys و FX Jalali natural keys را پیش از ساخت index رد می‌کند.
3. وجود tupleهای Jalali نیمه‌پر را در هر دو جدول رد می‌کند.
4. `uq_market_daily_jalali_identity` را روی (company_id, jalali_year, jalali_month, jalali_day) با شرط non-NULL بودن هر سه جزء ایجاد می‌کند.
5. `uq_fx_jalali_identity` را روی (jalali_year, jalali_month, jalali_day, currency_from, currency_to, rate_type) با همان شرط ایجاد می‌کند.
6. برای هر جدول، triggerهای INSERT و UPDATE ایجاد می‌کند تا tuple نیمه‌پر را با `JALALI_IDENTITY_INCOMPLETE` رد کنند.
7. rate_type table rebuild/check را برای fx_rates و fx_conversion_rules اجرا می‌کند.

### 2.2 Migration 12 — clean v12 / historical-v9 v13

تابع `_apply_valid_jalali_and_derived_input_guards`:
1. وجود ستون‌های Jalali مورد نیاز را بررسی می‌کند.
2. برای Market/FX، tuple کاملاً absent را می‌پذیرد، اما tuple partial یا تاریخ نامعتبر را پیش از نصب guard رد می‌کند.
3. triggerهای INSERT و UPDATE با predicate تاریخ جلالی معتبر می‌سازد.
4. بنابراین migration v10 صرفاً completeness را می‌بندد؛ اعتبار تقویمی واقعی در v12 اضافه می‌شود.

این توصیف، source migration است؛ اثبات وجود/بدنهٔ triggerها در فایل دیتابیس مالک نیست.

## 3. Service/write-path evidence

| Domain | Established admission rule | Not established |
|---|---|---|
| Market | valid Jalali components; ticker/date economic key; ticker/company identity; close/value finite and precision-bounded; volume/trade_count integer and bounded; no overwrite/conflicting duplicate | algebraic OHLC relation is not invoked in the inspected CSV adapter/persistence path; all historical rows comply |
| FX | finite positive rate; rate precision bounds; supported rate_type; exactly one valid date identity path; non-empty bounded currency pair; duplicate/conflict handling | DB-level positivity constraint; historical compliance before service enforcement |

توجه: تابع مستقل `is_valid_ohlc_row` وجود دارد، اما در `load_ohlc_csv_rows` و مسیر `ingest_ohlc_csv` بررسی‌شده فراخوانی نمی‌شود. وجود helper به معنی enforce شدن OHLC algebra در persistence نیست.

## 4. G2 candidate disposition

| Candidate | Disposition | Remaining requirement |
|---|---|---|
| Market Jalali tuple completeness | Source semantics substantially established; not yet REGISTRY_APPROVED | exact query/result contract; legacy scope; synthetic vectors; live trigger proof remains separate |
| Market Jalali calendar validity | Source semantics substantially established | same as above; explicitly distinguish all-NULL from partial/invalid |
| Market natural-key uniqueness | Native partial UNIQUE control | schema inventory + integrity/catalog; do not duplicate as business query without independent reason |
| FX Jalali tuple completeness/calendar validity | Source semantics substantially established | exact query/result contract; Gregorian-vs-Jalali identity semantics; legacy scope; synthetic vectors |
| FX Jalali natural-key uniqueness | Native partial UNIQUE control | schema inventory + integrity/catalog; do not duplicate as business query |
| FX positive finite rate | Write-path rule only in reviewed sources | cutoff and historical retroactivity/exception policy; query contract |
| FX rate_type domain | Migration CHECK/rebuild source | exact live DDL inventory; native control rather than duplicate business query |
| Market OHLC algebra | Not enforced in inspected persistence path | owner policy decision before any invariant is defined |

## 5. Safe next step

گام بعدی می‌تواند طراحی synthetic-only query contract برای tuple completeness/calendar validity باشد، اما فقط پس از تثبیت:
- آیا query باید فقط rows دارای حداقل یک Jalali component را ارزیابی کند؟
- رفتار رکوردهای Gregorian-only FX چگونه در result schema بازتاب یابد؟
- آیا بررسی صرفاً current-state است یا فقط از cutoff migration v12/v13 به بعد؟
- برای رکوردهای تاریخی پیش از cutoff چه نتیجه‌ای باید INDETERMINATE بماند؟

بدون این مرزبندی‌ها، expected result و comparator نباید نوشته شوند. در صورت نبود تصمیم قابل استنتاج از قراردادهای موجود، candidate به OWNER_POLICY_REQUIRED برمی‌گردد.

## 6. Gate and safety boundary

- G2: OPEN; no executable query_id, SQL registry entry, expected result or comparator created.
- Phase B: NOT READY.
- Historical-v9 v28 forward upgrade remains HOLD; no v29 allocation or execution.
- No operational database, backup, WAL/SHM or snapshot was opened.
- No SQLite query, migration, application, or test was run.
- No source code, schema, migration, trigger or data was changed.
- This is source-only evidence reconciliation from GitHub master.
