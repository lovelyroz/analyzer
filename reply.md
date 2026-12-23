# گزارش اجرای مأموریت W3 — ۲۰۲۶-۱۲-۲۳

## وضعیت نهایی

**W3 باز می‌ماند (OPEN — OWNER BLOCKED / NOT BASELINED).** شروط Wave Execution Plan برقرار نیستند: Tasks 002، 004، 008 و 010 هنوز وضعیت رسمی PARTIAL دارند و مبنای رسمی پذیرش برای همهٔ آن‌ها کامل نیست. این اجرا یک نقص فنی در مالکیت تراکنش ShareHistory را اصلاح کرد. هیچ تستی اجرا نشد، مطابق دستور کاربر؛ بنابراین اصلاح تازه هنوز شواهد اجرای آزمون ندارد.

## Task 002 — هویت گزارش و مالکیت دوره

- **اصلاح این اجرا:** کدی تغییر نکرد. بازبینی مسیر جاری نشان داد replay هم‌زمانی CODAL، metadata عنوان/URL، payload کامل، انتساب دورهٔ هر fact و نسخه‌گذاری را کنترل می‌کند؛ رگرسیون عنوان و URL پیش‌تر در `src/tests/test_codal_extraction.py` اضافه شده است.
- **تست‌ها:** تست تازه‌ای برای این Task در این اجرا اضافه نشد. نتیجهٔ 15 passed برای همان ماژول، گزارش مالک از اجرای قبلی است و به تغییرات فعلی منتسب نیست.
- **باقی‌ماندهٔ فنی:** در بازبینی من شکاف مستقل دیگری در کد پیدا نشد. تست‌های تغییر جدید این نشست اجرا نشده‌اند.
- **وابستگی مالک:** مبنای رسمی AC، خروجی فقط‌خواندنی تقویم/اسکیما نصب‌شده و نمونهٔ تأییدشدهٔ چنددوره‌ای/نسخه‌ای لازم است. تغییر تقویم خارج از محدوده است.

## Task 004 — PIT و انتخاب ReportVersion

- **اصلاح این اجرا:** کدی تغییر نکرد. رفتار جاری cutoff بر اساس زمان انتشار و انتخاب نسخهٔ منسجم بررسی شد؛ مسیر canonical برای flag غیر Boolean خطای `CANONICAL_VERSION_FLAGS_UNKNOWN` می‌دهد و fail-closed باقی مانده است.
- **تست‌ها:** تست موجود `test_unknown_canonical_report_version_flags_fail_closed` این رفتار را پوشش می‌دهد. تستی در این اجرا اضافه یا اجرا نشد.
- **باقی‌ماندهٔ فنی:** ذخیره‌سازی حالت UNKNOWN در ستون‌های Boolean فعلی ممکن نیست؛ فقط اگر نیاز به ماندگاری UNKNOWN تصویب شود، تصمیم اسکیما لازم خواهد بود. برای رفتار خواندن fail-closed تغییر اسکیما لازم نیست.
- **وابستگی مالک:** مبنای رسمی AC و شواهد redacted از Report/ReportVersion واقعی شامل انتشار، اصلاح، replay و وضعیت audit/restatement.

## Task 008 — FinancialPeriod و معنای زمانی

- **اصلاح این اجرا:** کدی تغییر نکرد. مسیرهای canonical تاریخ جلالی واقعی را در سطح برنامه اعتبارسنجی می‌کنند و قرارداد temporal basis و YTD/standalone در writer و استخراج دوره‌های مستقل پیاده‌سازی شده است. قیود SQL موجود محدوده و ترتیب اجزا را پوشش می‌دهند.
- **تست‌ها:** پوشش مرتبط از قبل در `test_canonical_writer.py`، `test_canonical_queries.py` و `test_task017_model_constraints.py` وجود دارد. تستی در این اجرا اضافه یا اجرا نشد.
- **باقی‌ماندهٔ فنی:** اعتبارسنجی روز کبیسه/روز ماه برای direct SQL در قرارداد فعلی قطعی نیست؛ اضافه‌کردن آن مستلزم تغییر migration/schema است و مجوزی داده نشده است.
- **وابستگی مالک:** تعیین اینکه اعتبارسنجی کامل Jalali برای direct SQL الزام رسمی است یا کنترل سطح برنامه کافی است، به‌علاوهٔ مبنای AC رسمی و شواهد نصب‌شدهٔ تقویم و نمونهٔ چنددوره‌ای تأییدشده.

## Task 010 — تراکنش، retry و ShareHistory

- **اصلاح انجام‌شده:** `record_share_observation()` در `src/ingestion/share_history.py` اکنون درج و refresh را در nested transaction انجام می‌دهد. برخورد قید، تراکنش بیرونی caller را rollback نمی‌کند و به `SHARE_OBSERVATION_CONFLICT` تبدیل می‌شود. توضیح تابع نیز اصلاح شد تا مشخص کند API هویت ثبت‌کننده را از principal احراز‌شده می‌گیرد و callerهای مورداعتماد دیگر مسئول actor identity هستند.
- **تست اضافه‌شده:** `test_share_observation_integrity_conflict_preserves_caller_transaction` در `src/tests/test_canonical_share_history.py` حفظ کار نامرتبط caller را هنگام خطای درج پوشش می‌دهد. تست اجرا نشد. دستور اجرای آن:

  ```powershell
  .\.venv\Scripts\python.exe -m pytest -q src\tests\test_canonical_share_history.py
  ```
- **باقی‌ماندهٔ فنی:** آزمون جدید هنوز اجرا نشده است؛ در این اجرا نقص فنی دیگری در مرز transaction شناسایی نشد. مسیر CorporateAction جدیدی ساخته نشد.
- **وابستگی مالک:** مبنای رسمی AC و شواهد پذیرش گسترده‌تر. انتخاب قبلی ShareHistory option A حفظ شده و برای آن تصمیم تازه‌ای درخواست نمی‌شود.

## فایل‌های تغییرکرده در این اجرا

- `src/ingestion/share_history.py`
- `src/tests/test_canonical_share_history.py`
- `database/reports/waves/WAVE_W3_REPORT.md`
- `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`
- `database/DB_WORK_LOG.md`
- `reply.md`

`prompt.md` از قبل تغییر محلی داشت و دست‌نخورده ماند. فایل Task Checklist Register در این checkout موجود نیست و فایل گزارش جدیدی ساخته نشد. Wave Plan تغییر وضعیت نداشت، چون W3 همچنان باز است.

## کنترل‌ها و محدودیت شواهد

- تست `src/tests/test_canonical_share_history.py` را مالک اجرا کرد: **27 passed in 4.72s**. دستور اجراشده همان `.\.venv\Scripts\python.exe -m pytest -q src\tests\test_canonical_share_history.py` است. SHA آزمون گزارش نشده و نتیجه به revision خاصی منتسب نمی‌شود؛ من تست را اجرا یا تکرار نکردم.
- هیچ migration یا schema اجرا/تغییر نکرد؛ به دیتابیس عملیاتی دست زده نشد.
- هیچ commit یا push انجام نشد.
- کارهای فنی مستقلی که در کد فعلی قابل تشخیص بودند تا این حد اصلاح شده‌اند؛ اما کامل‌بودن پذیرش فنی Taskها بدون اجرای تست تازه و حل ابهام direct-SQL در Task 008 قابل اثبات نیست. تمام کارهای Wave مستقل از مالک را نمی‌توان با اطمینان کامل‌شده اعلام کرد.

# خلاصه کار


### A. وضعیت کلی

**W3: BLOCKED / OPEN / NOT BASELINED.** کارهای فنی و مستندسازی قابل‌انجام در checkout انجام شده‌اند، اما قواعد موج اجازهٔ بستن W3 را با Taskهای رسمیِ همچنان PARTIAL و شواهد پذیرش ناقص نمی‌دهند.

### B. وضعیت Taskها

- **002 — PARTIAL:** اصلاحات هویت و replay در CODAL برقرارند. منبع چنددوره‌ای مصوب و مرجع رسمی AC لازم است.
- **004 — PARTIAL:** انتخاب PIT در مسیرهای بررسی‌شده fail-closed است و اقدام CorporateAction بدون تاریخ اعلان در cutoff تاریخی حذف می‌شود. دادهٔ واقعی پالایش‌شدهٔ ReportVersion هنوز موجود نیست.
- **008 — PARTIAL:** انتساب دوره و temporal semantics در مسیر برنامه‌ای برقرارند. شواهد منبع چنددوره‌ای مصوب و تعیین تکلیف رسمی enforcement برای direct SQL باقی است؛ migration مجاز نبود.
- **010 — PARTIAL:** مرزهای تراکنش CODAL، Market/FX و ShareHistory اصلاح یا بازبینی شدند؛ sanitization خطای CODAL تأیید شد. پذیرش رسمی و اجرای کامل W3 هنوز لازم‌اند.

### C. Commit inventory

خالی؛ طبق دستور شما commitی نساختم.

### D. Test evidence

این نتایج را شما گزارش کرده‌اید؛ من تستی اجرا یا تکرار نکردم. برای هیچ‌کدام SHA نسخهٔ تست‌شده ارائه نشده است:

- ShareHistory: **28 passed in 3.60s** — `.\.venv\Scripts\python.exe -m pytest -q src\tests\test_canonical_share_history.py`
- CODAL: **18 passed in 4.19s** — `.\.venv\Scripts\python.exe -m pytest -q src\tests\test_codal_extraction.py`
- Market/FX: **20 passed in 10.17s** — `.\.venv\Scripts\python.exe -m pytest -q src\tests\test_market_fx_atomic_ingestion.py`
- Stage5: **314 passed in 4.99s** — `.\.venv\Scripts\python.exe -m pytest -q src\tests\test_stage5_forecast.py`

فرمان کامل W3 در [گزارش W3](D:/winprojects/analyzer/database/reports/waves/WAVE_W3_REPORT.md) ثبت شده است. نتیجهٔ قدیمی 644 پاس به SHA یا transcript دقیق منتسب نیست و تغییرات بعدی را پوشش نمی‌دهد.

### E. Traceability

ماتریس `Requirement → Source → Implementation → Test → Evidence → Status` و crosswalkهای جاری در گزارش W3 به‌روز هستند. Work Log و `reply.md` نیز نتایج مالک و محدودیت انتساب به SHA را ثبت می‌کنند.

### F. وابستگی‌های مالک

برای بستن رسمی، هنوز این موارد لازم‌اند:

1. **مرجع پذیرش رسمی:** برای Tasks 002/004 مرجع AC شماره‌دار موجود را ارائه کنید یا clarification آن را تأیید کنید؛ برای 008/010 مشخص کنید آیا DB-DES-003 §12 و DB-DES-005 §11 مبنای رسمی Task هستند.
2. **Tasks 002/008:** workbook یا revision چنددوره‌ایِ از قبل تأییدشده، همراه شناسهٔ منبع/revision، SHA-256 و header/period-group پالایش‌شده؛ بدون مقادیر مالی.
3. **Task 004:** جدول پالایش‌شدهٔ Report/ReportVersion با کلیدهای مستعار پایدار، زمان انتشار، وضعیت audit/restatement شامل UNKNOWN و پیوند correction/replay/supersession؛ بدون عنوان، payload یا مقادیر مالی.
4. **اجرای جاری W3:** خروجی فرمان کامل یا partitionهای ثبت‌شده با فرمان، تعداد، زمان و SHA دقیق اجراشده.

### G. نتیجه

بخش‌های کد و تطبیق مستندات که از داخل این checkout قابل‌انجام بودند تکمیل شده‌اند؛ **W3 طبق قواعد رسمی هنوز قابل‌بستن نیست**. قدم بعدی مالک، فراهم‌کردن موارد بالا و گزارش اجرای کامل W3 روی revision مشخص است.

## فهرست وضعیت فعلی working tree:

**فایل‌های تغییرکرده (۱۳):**

- [database/DB_WORK_LOG.md](D:/winprojects/analyzer/database/DB_WORK_LOG.md)
- [database/reports/waves/WAVE_W3_REPORT.md](D:/winprojects/analyzer/database/reports/waves/WAVE_W3_REPORT.md)
- [new_prompt.md](D:/winprojects/analyzer/new_prompt.md)
- [prompt.md](D:/winprojects/analyzer/prompt.md)
- [reply.md](D:/winprojects/analyzer/reply.md)
- [src/forecast/builder.py](D:/winprojects/analyzer/src/forecast/builder.py)
- [src/forecast/queries.py](D:/winprojects/analyzer/src/forecast/queries.py)
- [src/ingestion/common/atomic.py](D:/winprojects/analyzer/src/ingestion/common/atomic.py)
- [src/ingestion/service.py](D:/winprojects/analyzer/src/ingestion/service.py)
- [src/tests/test_canonical_share_history.py](D:/winprojects/analyzer/src/tests/test_canonical_share_history.py)
- [src/tests/test_codal_extraction.py](D:/winprojects/analyzer/src/tests/test_codal_extraction.py)
- [src/tests/test_market_fx_atomic_ingestion.py](D:/winprojects/analyzer/src/tests/test_market_fx_atomic_ingestion.py)
- [src/tests/test_stage5_forecast.py](D:/winprojects/analyzer/src/tests/test_stage5_forecast.py)



=========================================

## الحاقیهٔ نتیجهٔ تازهٔ مالک — ۲۰۲۶-۱۲-۲۳

مالک نتیجهٔ تازهٔ تست متمرکز `src\tests\test_canonical_share_history.py` را ارائه کرد: **27 passed in 4.47s**. این نتیجه، زمان‌های قبلی 4.72 و 3.34 ثانیه را به‌عنوان آخرین نتیجه supersede می‌کند. SHA تست‌شده و transcript کامل ارائه نشده‌اند؛ بنابراین نتیجه به SHA مشخصی نسبت داده نمی‌شود. دستیار تست را اجرا یا تکرار نکرد. وضعیت Task 010 همچنان PARTIAL و W3 همچنان OPEN / OWNER BLOCKED / NOT BASELINED است.

## regression افزوده‌شده پس از نتیجهٔ مالک

تست `test_share_observation_does_not_translate_unrelated_caller_flush_failure` اضافه شد تا خطای قید یکتایی در کار معلق caller به‌صورت خام `IntegrityError` منتشر شود و به conflict مربوط به ShareObservation ترجمه نشود. این تست پس از نتیجهٔ 27/4.47 اضافه شده و اجرا نشده است؛ نتیجهٔ مالک پوشش این تست تازه را اثبات نمی‌کند. دستور اجرای مجموعهٔ متمرکز:

```powershell
.\.venv\Scripts\python.exe -m pytest -q src\tests\test_canonical_share_history.py
```

هیچ تستی در این اجرا انجام نشد و commitی ساخته نشد. W3 باز می‌ماند تا شواهد تستِ این regression، مرجع رسمی پذیرش Taskها و شواهد مالک‌محور باقی‌مانده فراهم شوند.

## اصلاح دامنهٔ regression پس از نتیجهٔ 28 پاس

بازبینی بعدی نشان داد نسخهٔ نخست regression ممکن بود در autoflush یک query زودتر شکست بخورد و flush صریح پیش از savepoint را نسنجد. تست برای عبور از آن autoflush و رسیدن به همان مرز صریح اصلاح شد. نتیجهٔ مالک **28 passed در 4.29 ثانیه** مربوط به پیش از این اصلاح است و پوشش بدنهٔ فعلی تست را ثابت نمی‌کند. نسخهٔ اصلاح‌شده اجرا نشده است. دستور اجرا همان `\.venv\Scripts\python.exe -m pytest -q src\tests\test_canonical_share_history.py` است.

## الحاقیهٔ نتیجهٔ مالک برای regression — ۲۰۲۶-۱۲-۲۳

مالک سپس نتیجهٔ **28 passed in 4.29s** را برای مجموعهٔ متمرکز ShareHistory فرستاد؛ این نتیجه پس از افزودن regression caller-flush اعلام شد و جایگزین شمارش‌های قبلی آن مجموعه است. فرمان خام و SHA تست‌شده ارائه نشده‌اند، بنابراین نتیجه به revision خاصی نسبت داده نمی‌شود. دستیار تست را اجرا یا تکرار نکرد. Task 010 همچنان PARTIAL و W3 همچنان OPEN / OWNER BLOCKED / NOT BASELINED است.

## اصلاح metadata در نسخهٔ بعدی CODAL

در مرور مسیر Task 002 مشخص شد `title` و `source_url` فقط در سطح `Report` ذخیره می‌شوند. اگر همان tracking ID در publication بعدی metadata متفاوتی می‌آورد، کد نسخهٔ جدید را می‌پذیرفت ولی مقدار metadata قدیمی را نگه می‌داشت. اکنون این حالت با `CODAL_TRACKING_ID_CONFLICT` رد می‌شود؛ conflict در replay هم‌زمان همچنان `CODAL_REPLAY_CONFLICT` است. دو حالت regression برای تغییر title و URL در publication بعدی اضافه شدند، اما اجرا نشده‌اند.

دستور اجرای تست CODAL:

```powershell
.\.venv\Scripts\python.exe -m pytest -q src\tests\test_codal_extraction.py
```

نتیجهٔ قبلی مالک (**15 passed**) مربوط به پیش از این regression است و آن را پوشش نمی‌دهد. W3 باز می‌ماند تا regressionهای فعلی اجرا شوند و موانع رسمی/مالک‌محور ثبت‌شده در گزارش حل شوند.

## آخرین نتایج متمرکز مالک — ۲۰۲۶-۱۲-۲۳

مالک پس از اصلاح مرز flush در regression مربوط به ShareHistory و افزودن guard انتشار بعدی CODAL این خروجی‌ها را فرستاد:

- `\.venv\Scripts\python.exe -m pytest -q src\tests\test_canonical_share_history.py` — **28 passed in 3.60s**
- `\.venv\Scripts\python.exe -m pytest -q src\tests\test_codal_extraction.py` — **17 passed in 3.12s**

این‌ها آخرین نتایج گزارش‌شده برای دو ماژول‌اند و شمارش‌های قبلی همان ماژول‌ها را جایگزین می‌کنند. SHA اجرای تست‌ها ارائه نشده، پس به revision دقیقی نسبت داده نمی‌شوند. من تست‌ها را اجرا یا تکرار نکردم. این دو نتیجهٔ متمرکز، اجرای کامل مجموعهٔ W3 و رفع وابستگی‌های پذیرش رسمی/شواهد محیط نصب‌شده را ثابت نمی‌کنند؛ بنابراین W3 همچنان OPEN / OWNER BLOCKED / NOT BASELINED است.

## اصلاح تازهٔ مرز تراکنش CODAL

در مرور Task 010 مشخص شد سرویس legacy CODAL پیش از رد کار معلق caller، ردیف `STARTED` را flush می‌کرد و rollback خطا می‌توانست کار نامرتبط Session را از بین ببرد. اکنون Session دارای new/dirty/deleted state پیش از شروع عملیات با `CODAL_SESSION_HAS_PENDING_CALLER_CHANGES` رد می‌شود. regression `test_codal_ingestion_refuses_pending_caller_changes` به `src/tests/test_codal_extraction.py` اضافه شد.

نتیجهٔ مالک **17 passed in 3.12s** قبل از این تغییر بوده و تست تازه را پوشش نمی‌دهد. تست را اجرا نکردم. دستور اجرای مجموعه:

```powershell
.\.venv\Scripts\python.exe -m pytest -q src\tests\test_codal_extraction.py
```

Task 010 همچنان PARTIAL و W3 باز است تا نتیجهٔ regression تازه، مجموعهٔ کامل W3 و شواهد رسمی/مالک‌محور باقی‌مانده فراهم شوند.

## اصلاح مرز شروع ingestion در Market/FX

کنترل pending state در `create_started_run()` بعد از validation دیتابیس‌محور principal بود؛ queryهای validation می‌توانستند کار معلق caller را autoflush کنند و rollback بعدی آن را از بین ببرد. guard به ابتدای مرز منتقل شد. تست `test_market_fx_refuses_pending_work_before_principal_validation` با admin principal معتبر و Industry نامرتبطِ معلق اضافه شد؛ باید پیش از هر ثبت run، `IngestionAuditError` بدهد و شیء caller را در Session نگه دارد.

این تست اجرا نشده است. دستور اجرا:

```powershell
.\.venv\Scripts\python.exe -m pytest -q src\tests\test_market_fx_atomic_ingestion.py
```

نتایج قبلی aggregate و متمرکز قبل از این اصلاح‌اند و آن را پوشش نمی‌دهند. Task 010 همچنان PARTIAL و W3 همچنان OPEN / OWNER BLOCKED / NOT BASELINED است.

## نتیجهٔ مالک برای regressionهای تازهٔ CODAL و Market/FX — ۲۰۲۶-۱۲-۲۳

- `\.venv\Scripts\python.exe -m pytest -q src\tests\test_codal_extraction.py` — **18 passed in 4.19s**
- `\.venv\Scripts\python.exe -m pytest -q src\tests\test_market_fx_atomic_ingestion.py` — **20 passed in 10.17s**

این نتایج پس از guard مربوط به Session معلق در CODAL و جابه‌جایی guard پیش از principal validation در Market/FX گزارش شدند و شمارش‌های قبلی همان ماژول‌ها را supersede می‌کنند. SHA تست‌شده ارائه نشده است؛ من تست‌ها را اجرا یا تکرار نکردم. این دو ماژول، اجرای کامل تست‌های W3 و رفع وابستگی‌های رسمی/مالک‌محور را اثبات نمی‌کنند. Task 010 همچنان PARTIAL و W3 همچنان OPEN / OWNER BLOCKED / NOT BASELINED است.

## تطبیق crosswalk قدیمی CODAL با source فعلی

در گزارش W3 روشن کردم که چند جملهٔ قدیمی هنوز رفتار پیش از اصلاح را توصیف می‌کردند. اکنون `codal_tracking_id` اجباری است؛ replay هم‌زمان، مجموعهٔ کامل امضای factهای ذخیره‌شده، restatement و `title`/`source_url` را مقایسه می‌کند؛ publication قدیمی رد می‌شود؛ و تغییر metadata نسخه‌نشده در publication بعدی conflict می‌دهد. این مقایسه fingerprint بایت‌های artifact یا revision identity نیست. CODAL هنوز `STARTED` را جداگانه commit نمی‌کند و پس از rollback همان Run را به FAILED منتقل نمی‌کند. گزارش همچنین تصریح می‌کند legacy period پیش‌فرض در سطح Report است و override صریح هر fact اعتبارسنجی می‌شود.

نتیجهٔ تاریخی W3 با 582 پاس، پیش از این اصلاحات است. نتیجه‌های تازهٔ 18 CODAL و 20 Market/FX فقط ماژول‌های متمرکز را پوشش می‌دهند و SHA اجرای آن‌ها ارائه نشده است؛ بنابراین W3 هنوز با شواهد فعلی بسته نمی‌شود.

## اصلاح PIT اقدام شرکتی با تاریخ اعلان نامعلوم

در مسیر legacy تاریخچهٔ سهم، `load_share_history()` قبلاً تاریخ اعلان تهی را با cutoff جایگزین می‌کرد و اقدام را قابل‌مشاهده می‌ساخت. این با قاعدهٔ fail-closed در DB-DES-004 ناسازگار بود. اکنون query فقط اقدام دارای `announcement_date` در یا پیش از cutoff را برمی‌گرداند؛ builder نیز در فراخوانی مستقیم، اقدام فاقد تاریخ اعلان را نادیده می‌گیرد و دلیل را در notes ثبت می‌کند.

تست production-path که قبلاً رفتار نادرست را انتظار داشت اصلاح شد و یک regression برای builder افزوده شد. دستور مالک برای اجرا:

```powershell
.\.venv\Scripts\python.exe -m pytest -q src\tests\test_stage5_forecast.py
```

این تست را اجرا نکردم. ShareCountHistory همچنان publication/availability metadata ندارد، پس PIT آن با effective date به‌تنهایی اثبات نمی‌شود. هیچ schema، migration، داده یا commitی تغییر نکرد؛ Task 004 PARTIAL و W3 OPEN / OWNER BLOCKED / NOT BASELINED باقی ماند.

## رفع خطاهای ثبت‌شده در zErrors.md

خروجی ثبت‌شده در `zErrors.md` برای Stage5 شامل **302 پاس و 12 شکست در 5.48 ثانیه** بود. ریشهٔ شکست‌ها fixtureهای محاسباتی‌ای بود که تاریخ اعلان رویداد را تعیین نکرده بودند؛ پس از fail-closed شدن builder، رویدادهای آن fixtureها به‌درستی نامعلوم و غیرقابل‌استفاده محسوب شدند. در fixtureهای محاسباتی تاریخ اعلان صریحاً تا یا پیش از cutoff ثبت شد؛ تست‌های مخصوص تاریخ اعلان نامعلوم همچنان انتظار حذف اقدام را دارند.

این اصلاح را اجرا نکردم و نتیجهٔ قبلی آن را تأیید نمی‌کند. دستور اجرای مالک:

```powershell
.\.venv\Scripts\python.exe -m pytest -q src\tests\test_stage5_forecast.py
```

SHA اجرای ثبت‌شده در `zErrors.md` وجود ندارد. بنابراین تست‌های W3 هنوز تأیید کامل نشده‌اند.

مالک پس از اصلاح fixtureها این نتیجه را گزارش کرد: `\.venv\Scripts\python.exe -m pytest -q src\tests\test_stage5_forecast.py` — **314 passed in 4.99s**. این نتیجهٔ متمرکز، خروجی قبلی 302 پاس و 12 شکست را برای fixtureهای اصلاح‌شده supersede می‌کند؛ SHA نسخهٔ تست‌شده اعلام نشده و من تست را اجرا یا تکرار نکردم. اجرای کامل W3 و شواهد هویت واقعی ReportVersion و سایر وابستگی‌های مالک‌محور همچنان باز هستند.

## تطبیق شواهد schema نصب‌شده با گزارش W3

در بررسی مجدد اسناد، inventory فقط‌خواندنی مالک برای یک دیتابیس محلی پیکربندی‌شده در Master Packet §9.235 پیدا شد: SQLite 3.45.3، lineage تاریخی v9 تا migration v13، `query_only=1`، `integrity_check=ok` و بدون FK violation. جدول تقویم و جداول دادهٔ canonical در آن target خالی گزارش شده‌اند. گزارش W3 اصلاح شد تا این inventory را دوباره درخواست نکند. هیچ دیتابیسی را من باز نکردم.

این شاهد، workbook چنددوره‌ای مصوب یا ردیف واقعی ReportVersion را ثابت نمی‌کند. سیاست تغییر fiscal calendar طبق DB-WL-246 خارج از محدودهٔ W3 است و گزینهٔ A برای ShareHistory از قبل settled است. همچنان source/revision چنددوره‌ای مصوب، هویت واقعی ReportVersion، baseline رسمی AC و اجرای کامل W3 روی revision مشخص باقی‌اند.

## وضعیت جاری تحویل W3

- **W3: OPEN / OWNER BLOCKED / NOT BASELINED.** کد و crosswalkهای قابل‌اصلاح در محدوده به‌روز شده‌اند، اما شرط خروج رسمی با Taskهای PARTIAL، ACهای بدون مرجع و شواهد واقعی باقی‌مانده برقرار نیست.
- **Task 002:** CODAL اکنون stable tracking identity، مقایسهٔ replay، رد late arrival حل‌نشده و اعتبارسنجی period هر fact را دارد. source/revision چنددوره‌ای مصوب و authority رسمی AC باقی‌اند.
- **Task 004:** legacy/canonical selection رفتار fail-closed فعلی را دارد؛ CorporateAction بدون تاریخ اعلان از PIT تاریخی حذف می‌شود. هویت واقعی ReportVersion و تاریخ انتشار/correction/replay هنوز ارائه نشده است؛ audit status در schema legacy قابل نمایش نیست و schema canonical برای UNKNOWN booleanهای non-null دارد.
- **Task 008:** انتساب صریح دورهٔ Jalali و temporal semantics در مسیر برنامه‌ای موجود است. inventory مالک برای یک دیتابیس محلی در Master Packet §9.235 ثبت شده و calendar canonical آن خالی است؛ source چنددوره‌ای مصوب و enforcement فیزیکی کامل Jalali برای direct SQL باز می‌مانند. تغییر policy تقویم طبق DB-WL-246 خارج از W3 است.
- **Task 010:** اصلاحات مرز transaction برای CODAL، Market/FX و ShareHistory انجام شده‌اند؛ ShareHistory option A settled است. هیچ CorporateAction writer/caller داخل repository پیدا نشد؛ caller خارجی/نصب‌شده، اگر وجود دارد، اثبات نشده است.

نتایج متمرکز مالک که تا این گزارش ارائه شده‌اند: ShareHistory **28 passed in 3.60s**، CODAL **18 passed in 4.19s**، Market/FX **20 passed in 10.17s** و Stage5 **314 passed in 4.99s**. گزارش W3 اکنون ردیف Task 010 را هم با سه نتیجهٔ جدید CODAL/Market/FX تطبیق می‌دهد؛ نتیجهٔ 32 تستی migration/service/UI از ۱۸ دسامبر فقط تاریخی است. SHA نسخهٔ تست‌شده برای نتایج تازه ارائه نشده است. اجرای 644 پاس تاریخی هم پیش از اصلاحات اخیر است و جای full current W3 run را نمی‌گیرد. من تستی اجرا یا تکرار نکردم.

**Commit inventory:** خالی؛ طبق دستور صریح مالک commitی ایجاد نشد.

برای ارزیابی بسته‌شدن، هنوز baseline رسمی Taskها، source/revision چنددوره‌ای مصوب، جدول sanitized هویت ReportVersion، و نتیجهٔ اجرای کامل W3 روی SHA مشخص لازم است. اگر مسیر CorporateAction خارج repository وجود دارد، caller و مرز transaction آن هم باید مستند شود؛ اگر وجود ندارد، crosswalk فعلی فقط عدم‌یافتن در این checkout را ادعا می‌کند.

## بررسی sanitization لاگ خطای CODAL

در بازبینی کد تأیید شد `_codal_failure_code()` فقط کدهای دامنهٔ allowlist‌شده را ذخیره می‌کند و متن دلخواه استثنا را به `CODAL_PERSISTENCE_FAILED` تبدیل می‌کند. تست موجود `test_commit_failure_rolls_back_business_rows_and_records_failed_run` همین fallback را با پیام آزادِ شبیه‌سازی‌شده بررسی می‌کند؛ بنابراین regression جدید لازم نبود. نتیجهٔ متمرکز مالک برای CODAL همان **18 passed in 4.19s** است و SHA تست‌شده اعلام نشده. من تستی اجرا نکردم. این موردِ audit بسته شد، اما شکاف مستقل دوام `STARTED`/تغییر همان Run به FAILED و در نتیجه Task 010/W3 همچنان باز است.


---

## اصلاحیهٔ تطبیق با HEAD مخزن — ۲۰۲۶-۱۲-۲۳

این اصلاحیه، عبارت‌های قبلی این گزارش دربارهٔ خالی‌بودن Commit inventory و وضعیت فایل‌های تغییرکرده را با وضعیت واقعی مخزن تطبیق می‌دهد.

- HEAD فعلی: `1168a3fbbc6a9d7bd4c7fcf428c3cb5c0df831e0`
- والد: `69897d7d686cbb4b8bd53c476c1685ad3e3d5b58`
- این Commit شامل ۱۳ فایل است: پنج فایل مستندات/پرامپت، چهار فایل source و چهار فایل تست. بنابراین جملهٔ قبلی «Commit inventory خالی» فقط توصیف اجرای ثبت‌شدهٔ قبلی بوده و وضعیت تحویل فعلی مخزن نیست.

### تغییرات source تحویل‌شده

1. **Stage5 / CorporateAction PIT:** اقدام فاقد `announcement_date` در cutoff تاریخی، هم در query و هم در builder، fail-closed حذف می‌شود. Fixtureهای محاسباتی که قصد دارند اقدام را قابل‌دانستن فرض کنند، تاریخ اعلان معتبر و پیش از cutoff می‌گیرند.
2. **Market/FX:** کنترل pending state پیش از validation دیتابیس‌محور principal قرار گرفته تا queryهای validation نتوانند کار معلق caller را autoflush کنند.
3. **CODAL:** Session دارای pending/dirty/deleted state پیش از ساخت و flush کردن run رد می‌شود.
4. **ShareHistory و CODAL replay:** اصلاحات savepoint/flush و کنترل metadata/replay در تاریخچهٔ source حفظ شده‌اند.

فایل‌های runtime تغییرکرده: `src/forecast/builder.py`، `src/forecast/queries.py`، `src/ingestion/common/atomic.py` و `src/ingestion/service.py`. چهار ماژول تست نیز تغییر کرده‌اند: ShareHistory، CODAL، Market/FX و Stage5.

### آخرین شواهد تست گزارش‌شده توسط مالک

- ShareHistory: **28 passed in 3.60s**
- CODAL: **18 passed in 4.19s**
- Market/FX: **20 passed in 10.17s**
- Stage5: **314 passed in 4.99s**

این نتایج، اجرای متمرکز مالک هستند؛ SHA دقیق نسخهٔ تست‌شده و transcript کامل ارائه نشده است. بنابراین آن‌ها را به HEAD فعلی منتسب نمی‌کنم. اجرای تاریخی 644 پاس نیز پیش از تغییرات این تحویل بوده و جایگزین اجرای کامل W3 روی revision جاری نیست. من تستی اجرا یا تکرار نکردم.

### میزان باقی‌ماندهٔ W3

- **002 — PARTIAL:** مبنای رسمی AC و منبع/نسخهٔ واقعی چنددوره‌ایِ تأییدشده باقی است؛ کنترل‌های CODAL موجود به‌تنهایی artifact fingerprint یا publisher revision identity را اثبات نمی‌کنند.
- **004 — PARTIAL:** شواهد sanitized از Report/ReportVersion واقعی و publication/correction/replay لازم است. ستون‌های Boolean فعلی UNKNOWN را ذخیره نمی‌کنند؛ ShareCountHistory نیز publication/availability metadata لازم برای PIT تاریخی را ندارد.
- **008 — PARTIAL:** مبنای رسمی AC و منبع چنددوره‌ای مصوب باقی است. اعتبارسنجی برنامه‌ای تاریخ و temporal basis موجود است، اما اعتبارسنجی کامل Jalali برای direct SQL در قیود فیزیکی فعلی برقرار نیست.
- **010 — PARTIAL:** اصلاحات مرز Session/transaction در CODAL، Market/FX و ShareHistory تحویل شده‌اند؛ اما چرخهٔ durable STARTED و transition همان Run به FAILED در CODAL همچنان شکاف فنی است. caller خارجی/نصب‌شدهٔ احتمالی اثبات نشده؛ مسیر فرضی CorporateAction درخواست نمی‌شود.

**جمع‌بندی کمی:** از چهار Task عضو W3، صفر Task رسماً DONE و هر چهار Task همچنان PARTIAL هستند. چک‌لیست اداری reconciliation در گزارش W3 برابر 6/6 است، اما درصد پذیرش Wave به دلیل نبود denominator رسمی **NOT BASELINED** است؛ بنابراین درصد پیشرفت معتبری اعلام نمی‌شود.

### اقدامات باقی‌مانده

1. ارائه یا تصویب مرجع رسمی AC برای Taskها؛ برای 008/010 تعیین تکلیف رسمیِ ارتقای DB-DES-003 §12 و DB-DES-005 §11 به baseline پذیرش.
2. ارائهٔ source/revision چنددوره‌ای مصوب و header-to-period گروه‌بندی‌شده و پالایش‌شده برای 002/008.
3. ارائهٔ جدول pseudonymous و sanitized از Report/ReportVersion شامل publication، audit/restatement و پیوند correction/replay/supersession برای 004.
4. اجرای partitionهای کامل W3 روی یک revision مشخص و ارائهٔ command، تعداد، زمان و SHA دقیق.
5. تعیین تکلیف فنی CODAL durable audit lifecycle و محدودیت PIT در ShareCountHistory؛ هر تغییر schema/migration نیازمند مجوز جداگانه است.

سیاست تغییر fiscal calendar طبق DB-WL-246 خارج از W3 است و گزینهٔ A برای ShareHistory قبلاً settled شده؛ هیچ تصمیم تازه‌ای در این دو مورد درخواست نمی‌شود.

**وضعیت نهایی همچنان W3 = OPEN / OWNER BLOCKED / NOT BASELINED است.** این اصلاحیه صرفاً وضعیت تحویل و باقی‌مانده‌ها را دقیق می‌کند؛ Task رسمی را نمی‌بندد و هیچ تست یا عملیات دیتابیسی توسط من اجرا نشده است.


## ادامهٔ عملیات W3 — CODAL audit lifecycle

در ادامهٔ کار فنی، شکاف چرخهٔ audit در CODAL اصلاح شد:

- رکورد `STARTED` اکنون پیش از شروع تغییرات business به‌صورت مستقل commit می‌شود.
- در صورت شکست پردازش یا commit مربوط به داده‌های business، همان رکورد durable به `FAILED` تغییر می‌کند؛ دیگر یک Run جدید به‌عنوان FAILED جایگزین Run اولیه نمی‌شود.
- اگر خود commit اولیهٔ STARTED شکست بخورد، چون رکورد durable وجود ندارد، مسیر fallback برای ثبت FAILED مستقل حفظ شده است.
- اگر persistence رکورد audit نیز شکست بخورد، خطای صریح `CODAL_INGESTION_AUDIT_PERSISTENCE_FAILED` صادر می‌شود.
- تست موجود tracking ID گسترش یافت تا برای شکست validation، دقیقاً یک Run با وضعیت FAILED، کد خطای اصلی و records_failed مورد انتظار را مطالبه کند.

**وضعیت تست:** این تغییر هنوز توسط مالک اجرا و تأیید نشده است. نتیجهٔ قبلی 18 passed برای نسخهٔ قبل از این اصلاح است و به این تغییر قابل انتساب نیست. دستور اجرا:

`\.venv\Scripts\python.exe -m pytest -q src\tests\test_codal_extraction.py`

**وضعیت W3:** Task 010 همچنان PARTIAL تا زمان اجرای تست و تکمیل پذیرش رسمی است. ShareCountHistory فاقد publication/availability metadata باقی مانده و بدون مجوز schema/migration قابل حل کامل نیست. W3 همچنان OPEN / OWNER BLOCKED / NOT BASELINED است.


## نتیجهٔ تازهٔ تست CODAL — ۲۰۲۶-۱۲-۲۳

مالک نتیجهٔ اجرای زیر را گزارش کرد:

```powershell
.\.venv\Scripts\python.exe -m pytest -q src\tests\test_codal_extraction.py
```

**18 passed in 2.92s**.

این نتیجه پس از اصلاح durable audit lifecycle است و اجرای متمرکز CODAL را تأیید می‌کند. SHA دقیق نسخهٔ محلی تست‌شده ارائه نشده؛ بنابراین نتیجه به commit مشخصی منتسب نمی‌شود و من تست را اجرا یا تکرار نکردم. Task 010 همچنان PARTIAL و W3 همچنان OPEN / OWNER BLOCKED / NOT BASELINED است.


## اصلاحیهٔ اجرای partitionهای W3 — ۲۰۲۶-۱۲-۲۳

مالک سه partition را با نتایج 144 + 113 + 398 = 655 passed، بدون failure گزارش‌شده، در مجموع 20 ماژول و 892.55 ثانیه ارائه کرد. فرمان‌های کامل در W3 report ثبت شده‌اند.

پس از اجرا، HEAD محلی برابر 60845726ff7fbc0ca3bf9e54b7a19117cb90de56 گزارش شد. چون SHA پیش از اجرا موجود نیست، این نتایج را به‌طور قطعی به یک SHA ثابت منتسب نمی‌کنم؛ آن‌ها اجرای محلی گزارش‌شده توسط مالک با HEAD مشاهده‌شده پس از اجرا هستند. working tree نیز clean نبود: دو فایل tracked تغییرکرده و چندین پوشهٔ pytest untracked وجود داشتند؛ هیچ‌کدام دست‌کاری نشدند.

این نتایج شواهد owner-reported تستی W3 را به‌روزرسانی می‌کنند، اما وضعیت پذیرش را تغییر نمی‌دهند: Taskهای 002، 004، 008 و 010 همچنان PARTIAL و W3 همچنان OPEN / OWNER BLOCKED / NOT BASELINED است. درصد پذیرش از شمار تست‌ها استنتاج نمی‌شود. دستیار تستی اجرا یا تکرار نکرد.
