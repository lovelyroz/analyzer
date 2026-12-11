# S7-IMPLEMENT-068 — Task 029 Runtime Parameter Governance Hardening

## مأموریت

پیشبرد اجرایی Task 029 / S7-T007 با تمرکز بر کنترل‌های runtime مربوط به Parameter Versioning، Effective-Date Evidence و جلوگیری از تغییر بی‌نسخهٔ پارامترهای مؤثر بر خروجی Valuation.

این مأموریت صرفاً Audit نیست. باید کد و regression testهای لازم را بررسی و در محدودهٔ قراردادهای موجود پیاده‌سازی کنی.

هدف، بستن تمام بخش‌های فنی قابل‌اثبات Task 029 است؛ نه تولید شواهد تاریخی یا اعلام DONE بدون احراز همهٔ معیارها.

## تصمیم‌های معماری قطعی

1. `ParameterRecord` و `ParameterSetVersion` باید immutable باقی بمانند.
2. `ParameterRegistry` نباید اجازهٔ version key تکراری یا انتخاب مبهم بدهد.
3. انتخاب as-of فقط با نسخه‌ای مجاز است که تاریخ مؤثر معتبر و قابل‌استناد داشته باشد.
4. Genesis بدون تاریخ هرگز جایگزین vintage تاریخی نمی‌شود.
5. هیچ `effective_from` بدون evidence قابل‌ردیابی نباید به‌عنوان تاریخ معتبر تاریخی پذیرفته شود.
6. هیچ تاریخ مؤثر از زمان ایجاد فایل، زمان اجرای برنامه، زمان فعلی یا تاریخ پایان دوره استنباط نشود.
7. تغییر هر پارامتر مؤثر بر خروجی باید در یک نسخهٔ immutable و مستقل قابل‌ردیابی باشد.
8. تغییر پارامتر درون یک نسخهٔ منتشرشده یا بازنویسی نسخهٔ قبلی ممنوع است.
9. نبود evidence یا ambiguity باید fail-closed شود؛ نه اینکه با Genesis یا module constants جبران شود.
10. تاریخچه، vintage، calibration یا validation ساختگی مطلقاً ممنوع است.

## مرحله اول — بررسی کامل مسیر مصرف پارامترها

این فایل‌ها را بررسی کن:

- `src/valuation/parameters.py`
- `src/valuation/engine.py`
- `src/valuation/service.py`
- `src/tests/test_stage7_valuation.py`
- سایر تست‌هایی که مستقیماً `ParameterRegistry`، `ParameterSetVersion` یا `resolve_parameter_set_as_of` را مصرف می‌کنند.

تمام مسیرهای ساخت، ثبت، انتخاب و مصرف پارامتر را شناسایی کن.

مشخص کن:
- کدام پارامترها واقعاً در خروجی Valuation مؤثرند؛
- آیا تمام پارامترهای مصرفی داخل registry هستند؛
- آیا تغییر یک پارامتر می‌تواند بدون تغییر version identity وارد خروجی شود؛
- آیا نسخهٔ انتخاب‌شده همان نسخه‌ای است که در audit metadata ثبت می‌شود؛
- آیا مسیر legacy یا module constant می‌تواند از کنترل versioning عبور کند.

## مرحله دوم — پیاده‌سازی runtime invariants

بر اساس ساختار فعلی، این کنترل‌ها را پیاده‌سازی کن:

### A. Immutable parameter-set publication

- نسخهٔ منتشرشده نباید قابل‌تغییر باشد.
- ساخت نسخهٔ جدید باید identity مستقل داشته باشد.
- تغییر مقادیر مؤثر نباید باعث تغییر محتوای نسخهٔ موجود شود.
- تکرار version identity باید رد شود.
- ثبت نسخه‌ای با محتوای متفاوت ولی identity یکسان باید fail-closed شود.

### B. Model/version consistency

- تفاوت میان model identity و parameter-set identity را حفظ کن.
- اگر در قرارداد موجود هر دو مفهوم مستقل هستند، آن‌ها را یکی نکن.
- تغییر پارامترهای مؤثر باید با یک version identity جدید قابل‌ردیابی باشد.
- از تحمیل تغییر معنایی یا financial policy جدید به `MODEL_VERSION` خودداری کن.
- اگر قرارداد فعلی برای تشخیص تغییر material کافی نیست، دقیقاً مرز فنی را مشخص کن و fallback نساز.

### C. Effective-date evidence boundary

- نسخهٔ تاریخ‌دار بدون evidence قابل‌ردیابی نباید در انتخاب تاریخی واجد شرایط باشد.
- نسخهٔ فاقد evidence نباید با صرف داشتن `effective_from` معتبر تلقی شود.
- ترتیب زمانی نسخه‌ها و هم‌پوشانی تاریخ‌ها باید کنترل شود.
- backdating بدون شواهد باید fail-closed شود.
- Genesis همچنان undated و غیرقابل‌استفاده برای انتخاب تاریخی باقی بماند.

برای تعریف evidence schema، فقط از قراردادهای موجود و تأییدشده استفاده کن. اگر قرارداد مشخصی برای نوع evidence، authority، زمان ثبت و منبع آن وجود ندارد، هیچ ساختار یا معنای تأییدنشده‌ای جعل نکن. در این حالت، مرز پذیرش را fail-closed نگه دار و مانع را مستند کن.

### D. Consumer enforcement

بررسی کن که Engine و Service فقط پارامترهای متعلق به نسخهٔ انتخاب‌شده را مصرف کنند.

- fallback خاموش به module constants ممنوع است.
- snapshot ثبت‌شده باید دقیقاً با پارامترهای مصرف‌شده تطبیق داشته باشد.
- نسخهٔ نامعتبر یا فاقد پارامتر اجباری باید قبل از محاسبه رد شود.
- در metadata نباید ادعای PIT یا historical validity بدون evidence ثبت شود.

## مرحله سوم — Regression tests

تست‌های هدفمند اضافه کن برای:

1. تغییر پارامتر پس از انتشار نسخه.
2. ثبت دوبارهٔ version identity با مقادیر متفاوت.
3. استفاده از `effective_from` بدون evidence.
4. تاریخ‌گذاری backdated بدون مدرک.
5. هم‌پوشانی نسخه‌های تاریخ‌دار.
6. انتخاب as-of در نبود نسخهٔ واجد شرایط.
7. جلوگیری از انتخاب Genesis به‌عنوان نسخهٔ تاریخی.
8. اطمینان از تطابق consumed parameter snapshot و نسخهٔ انتخاب‌شده.
9. جلوگیری از fallback به module constants.
10. عدم تغییر رفتار مسیرهای مستقل Valuation.

هیچ assertion موجودی را برای سبزکردن تست‌ها حذف یا تضعیف نکن.

## مرحله چهارم — مرزهای خارج از اختیار این Batch

موارد زیر را تولید یا جعل نکن:

- Historical Parameter Vintages واقعی
- Calibration records
- Validation records
- Historical Benchmark P/E observations
- EPS source mapping یا period basis
- Publication/availability timestamps
- Market-history pairing rules

وابستگی‌های 023، 024 و 052 را مستقل نگه دار.

هیچ دیتابیس عملیاتی، backup، snapshot، WAL/SHM، SQL، ORM یا Migration را لمس نکن.

## مرحله پنجم — گزارش و تحویل

در `reply.md` گزارش کامل این Batch را ثبت کن:

- تغییرات فایل‌به‌فایل
- invariants جدید
- مسیرهای runtime تحت پوشش
- تست‌های جدید
- مواردی که واقعاً بسته شده‌اند
- مواردی که به شواهد اصیل یا تصمیم مالی نیاز دارند
- محدودیت‌های باقی‌مانده برای Task 029
- وابستگی‌های 023، 024 و 052

وضعیت Task 029 را فقط بر اساس شواهد واقعی تغییر بده. رسیدن به ۸/۸ در شمارش ظاهری یا ثبت تست به‌تنهایی مجوز DONE نیست.

وضعیت Dashboard و Taskهای دیگر را بدون شاهد جدید تغییر نده.

## محدودیت اجرا

- تست اجرا نکن؛ مالک پس از Sync اجرا خواهد کرد.
- Migration، database write و دسترسی به دیتابیس عملیاتی ممنوع است.
- هیچ commit یا push انجام نده.
- فقط کد، تست و گزارش لازم را تغییر بده.
- نتیجه را با فهرست فایل‌های تغییرکرده و فرمان‌های دقیق تست برای مالک تحویل بده.

**معیار موفقیت:** تقویت واقعی runtime governance پارامترها، بدون جعل temporal evidence و بدون ادعای تاریخی یا PIT غیرقابل‌اثبات.