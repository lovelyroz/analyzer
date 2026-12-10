# S7-IMPLEMENT-063 — Task 030 · S7-T008
## Runtime Temporal Provenance Integrity — Implementation Package

### مأموریت

یک پیاده‌سازی واقعی و یکپارچه برای تقویت اعتبارسنجی temporal provenance در مرز Stage 5 Forecast و Stage 7 Valuation انجام بده.

هدف این مأموریت صرفاً اضافه‌کردن چند تست یا گزارش‌نویسی نیست. باید قرارداد runtime، رفتار Engine، metadata خروجی و regression coverage با یکدیگر هماهنگ شوند.

### 1. ابتدا وضعیت واقعی کد را تعیین کن

فقط برای شناخت وضعیت فعلی این فایل‌ها را بخوان:

- `WORKFLOW_RULES.md`
- `STAGE7_MASTER_WORKING_PACKET.md`
- `src/forecast/schema.py`
- `src/valuation/engine.py`
- `src/valuation/schema.py`
- `src/valuation/service.py`
- `src/tests/test_stage7_valuation.py`
- `src/tests/test_stage789_service_interface.py`

در Task 029 دو گزارش متناقض در `reply.md` وجود دارد. گزارش اول از تغییرات واقعی در `parameters.py` و `engine.py` خبر می‌دهد و گزارش بعدی ادعا می‌کند هیچ فایل کد یا تستی تغییر نکرده است.

این تناقض را با بررسی کد فعلی و تست‌ها حل کن. گزارش نهایی باید وضعیت واقعی repository را منعکس کند، نه متن گزارش‌های قبلی را.

Task 029 را در این مأموریت دوباره پیاده‌سازی نکن و فایل‌های آن را بدون ضرورت تغییر نده.

### 2. Runtime provenance contract

مسیر فعلی Forecast → Valuation را به‌صورت کامل بررسی و قرارداد زیر را پیاده‌سازی کن:

- هر `ForecastInputRef` ارائه‌شده باید از نظر ساختار و اطلاعات زمانی قابل اعتبارسنجی باشد.
- `fact_key` نباید خالی یا نامعتبر باشد.
- `available_at` باید تاریخ معتبر و قابل نرمال‌سازی به UTC داشته باشد.
- `report_version_id` در صورت وجود باید مقدار معتبر باشد.
- داده‌ای که `available_at` آن پس از `data_cutoff_datetime` است نباید وارد محاسبهٔ Valuation شود.
- ref فاقد زمان نباید به‌عنوان provenance معتبر تلقی شود.
- تفاوت timezoneها نباید باعث پذیرش یا رد اشتباه یک reference شود.
- اگر cutoff موجود نیست، هیچ timestamp جایگزینی اختراع نکن.
- `valuation_date` را جایگزین data cutoff نکن.
- refs ردشده در Stage 5 را با refs پذیرفته‌شده مخلوط نکن.

### 3. وضعیت provenance در خروجی

خروجی Valuation باید وضعیت temporal provenance را به‌شکل صریح و قابل ممیزی مشخص کند.

حداقل باید میان این وضعیت‌ها تمایز وجود داشته باشد:

- provenance معتبر و قابل بررسی برای refs ارائه‌شده؛
- provenance ارائه‌نشده یا غیرقابل اثبات در مسیر legacy؛
- provenance ناقص یا نامعتبر که باید fail-closed شود.

این وضعیت‌ها نباید با یکدیگر اشتباه شوند.

نبود refs نباید به‌عنوان PIT validation موفق گزارش شود. در عین حال، رفتار سازگاری legacy را بدون تصمیم فنی روشن و تست رگرسیون نشکن.

اگر لازم است metadata جدیدی به `ValuationResult` اضافه شود، آن را با قراردادهای فعلی schema و مصرف‌کنندگان سازگار کن.

### 4. اتصال provenance به دادهٔ مصرف‌شده

بررسی کن که refs چگونه از Forecast تولید می‌شوند و چگونه به Valuation می‌رسند.

- مسیر تولیدی موجود را تا حد امکان حفظ کن.
- مشخص کن کدام provenance واقعاً به Forecast پذیرفته‌شده تعلق دارد.
- از ثبت refs ردشده به‌عنوان ورودی مصرف‌شده جلوگیری کن.
- از ساختن `fact_key`، `report_version_id`، تاریخ انتشار یا source reference فرضی خودداری کن.
- اگر قرارداد فعلی امکان اثبات اتصال هر مقدار Forecast به fact مشخص را نمی‌دهد، این محدودیت را صریح و machine-readable ثبت کن؛ ادعای coverage کامل نکن.

### 5. Regression و adversarial tests

تست‌های جامع اضافه کن که حداقل این موارد را پوشش دهند:

1. ref معتبر با cutoff معتبر.
2. ref منتشرشده پس از cutoff.
3. ref بدون `available_at`.
4. `fact_key` خالی یا نامعتبر.
5. `report_version_id` نامعتبر.
6. دو datetime با timezone متفاوت ولی instant یکسان.
7. cutoff برابر با available_at.
8. cutoff موجود نیست.
9. refs خالی در مسیر legacy.
10. تفاوت provenance پذیرفته‌شده و ردشده در Stage 5.
11. جلوگیری از گزارش PIT موفق در نبود refs.
12. جلوگیری از نشت refs ردشده به Valuation.
13. پایداری metadata و وضعیت provenance در اجرای تکراری.
14. حفظ خروجی عددی قبلی برای ورودی‌های معتبر و سازگار.

تست‌ها باید رفتار واقعی Engine و Service را بررسی کنند، نه صرفاً helperهای جداگانه را.

### 6. مرزهای تغییر

فایل‌های اصلی مجاز:

- `src/forecast/schema.py`
- `src/valuation/engine.py`
- `src/valuation/schema.py`
- `src/valuation/service.py` فقط در صورت نیاز واقعی به اتصال قرارداد
- `src/tests/test_stage7_valuation.py`
- `src/tests/test_stage789_service_interface.py`
- `reply.md` فقط برای گزارش نهایی

اگر فایل دیگری ضروری است، پیش از تغییر ضرورت آن را در گزارش توضیح بده.

### 7. محدودیت‌های غیرقابل‌مذاکره

- هیچ فرمول مالی، وزن، threshold، rounding، risk rule یا alert rule را تغییر نده.
- برای D6 هیچ Driver یا فرمول sector-specific جدیدی نساز.
- OA1.5 و تعریف latest-complete-set را بدون قرارداد مصوب پیاده‌سازی نکن.
- هیچ تاریخ تاریخی، publication time، vintage، source reference یا provenance ساختگی ایجاد نکن.
- از metadata به‌عنوان جایگزین evidence واقعی استفاده نکن.
- هیچ ادعای Full PIT یا Historical Validity بدون شواهد معتبر مطرح نکن.
- Migration، database، ORM، schema دیتابیس یا دادهٔ عملیاتی را تغییر نده.
- تست، script، برنامه، lint، benchmark یا فرمان Git اجرا نکن؛ مالک تست‌ها را اجرا می‌کند.
- `STAGE7_MASTER_WORKING_PACKET.md` و `WORKFLOW_RULES.md` فقط خواندنی هستند.

### 8. معیار تحویل

این مأموریت باید یک تغییر واقعی و هماهنگ در قرارداد runtime، Engine و تست‌ها ایجاد کند؛ تغییرات صرفاً مستندسازی یا چند خط guard پراکنده کافی نیست.

در پایان:

- تمام فایل‌های تغییرکرده را با مسیر اصلی repository برگردان.
- فایل‌های بدون تغییر را بی‌جهت در خروجی قرار نده.
- هیچ commit یا Git operation انجام نده.
- Master Packet و درصد Taskها را تغییر نده.
- در `reply.md` فقط یک گزارش نهایی روشن و بدون تکرار اضافه کن.

گزارش نهایی باید شامل این موارد باشد:

1. فایل‌های واقعاً تغییرکرده.
2. قرارداد runtime قبل و بعد.
3. نحوهٔ انتقال provenance از Stage 5 به Stage 7.
4. وضعیت‌های provenance و معنای دقیق آن‌ها.
5. تست‌های افزوده‌شده و رفتار مورد انتظار هرکدام.
6. تأیید صریح اینکه فرمول‌ها و خروجی عددی تغییر نکرده‌اند.
7. محدودیت‌های باقی‌ماندهٔ D7.
8. وضعیت جداگانهٔ D6 و OA1.5 که در این مأموریت بسته نمی‌شوند.
9. فرمان تست پیشنهادی برای اجرای مالک.

**هدف:** یک بستهٔ پیاده‌سازی قابل‌استفاده و قابل‌آزمون برای Runtime Temporal Provenance، نه یک گزارش ممیزی دیگر.