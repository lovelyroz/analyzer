کار اسنادی تا محدودهٔ شواهد موجود انجام شد. نتیجهٔ چهار Task:

- **022 / DB-STD-002 — PARTIAL:** قرارداد زمانیِ قابل پشتیبانی از نمونه‌ها ثبت شد؛ ۱۸ Metric و ۷ Dimension همچنان کاندید هستند. ابهام‌های معنایی و تأیید نهایی استاندارد باز مانده‌اند.
- **023 / DB-STD-003 — PARTIAL:** نگاشت عنوان ۱۷ بخش Parsian به Standard Headerهای مصوب و crosswalk زمانی ثبت شد. مختصات جدول‌ها در گزارش‌های موجود تعارض دارند، پس هنوز مبنای Template تأییدشده نیستند.
- **007 / DB-DES-002 — PARTIAL:** مرز نگاشت ساختاری Header از نگاشت معنایی Metric/Dimension روشن شد؛ نگاشت معنایی ردیف و ستون و قواعد reconciliation هنوز شواهد کافی ندارند.
- **008 / DB-DES-003 — PARTIAL:** قرارداد چنددوره‌ای، INSTANT/DURATION، YTD، comparative و PIT با نقش‌های زمانی گزارش‌های BANK تطبیق داده شد؛ بررسی مصرف‌کنندگان و قیود اجرایی باقی است.

اسناد به‌روزشده:

- [DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md](D:/winprojects/analyzer/database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md)
- [DB_STD_002_003_CROSS_TASK_RECONCILIATION_2026-11-19.md](D:/winprojects/analyzer/database/reports/DB_STD_002_003_CROSS_TASK_RECONCILIATION_2026-11-19.md)
- [BANK_SAMAN_MONTHLY_METRIC_DIMENSION_REGISTER_DRAFT.md](D:/winprojects/analyzer/database/reports/BANK_SAMAN_MONTHLY_METRIC_DIMENSION_REGISTER_DRAFT.md)
- [BANK_PERIODIC_METRIC_DIMENSION_MAPPING_PROPOSAL.md](D:/winprojects/analyzer/database/reports/BANK_PERIODIC_METRIC_DIMENSION_MAPPING_PROPOSAL.md)
- [DB_DES_003_REPORT_PERIOD_CONTRACT.md](D:/winprojects/analyzer/database/reports/DB_DES_003_REPORT_PERIOD_CONTRACT.md)

شواهد بیرونیِ باقی‌مانده: workbook تصحیح‌شدهٔ Parsian یا نسخهٔ hash-linked برای حل تعارض مختصات؛ نمونه‌های مستقل دوره‌های ۳ و ۹ماهه و شواهد پایان سال؛ پل تجدید ارائه؛ حل موارد مبهم ماهانه؛ و بازتولید خطای خروجی صورت سود و زیان جامع. این موارد در Master Packet ثبت شدند. چون معیارهای کامل پذیرش هنوز برآورده نشده‌اند، وضعیت Taskها و داشبورد تغییر نکرد.

تست اجرا نکردم و هیچ تغییر کد، ORM، schema، migration یا دیتابیس انجام نشد. Git هم استفاده نشد.

=============================================

ادامهٔ ممیزی ایستا انجام شد. **هیچ فایلی تغییر نکرده** و هیچ تست، migration، Git یا دسترسی به دیتابیس اجرا نشد.

یافته‌های اصلی:

- سیاست عددی روشن است: Master Packet §3.4 و قراردادهای موجود، تبدیل با `Decimal` و یک‌بار `ROUND_HALF_UP` را تصویب کرده‌اند. مسیر پذیرش و writer همین قاعده را اعمال می‌کنند؛ بنابراین یادداشت §9.63 و بخش متناظر گزارش DB-MIG-003 که این سیاست را «تصمیم‌گیری‌نشده» معرفی می‌کنند، با تصمیم ثبت‌شدهٔ مالک ناسازگارند.
- زنجیرهٔ migration فعلی دو مسیر دارد: نصب تازه تا v12، و lineage تاریخی v9 تا v13. طرح DB-MIG-001 هنوز در بخش‌هایی وضعیت قدیمی v1–v11 را به‌عنوان وضعیت فعلی شرح می‌دهد و باید با این شواهد به‌روز شود.
- ۸ مقدار اعشاری قدیمی مربوط به داده‌های آزمایشی METALS هستند. آن‌ها خارج از کار BANK می‌مانند و نباید تغییر کنند.
- در بررسی مسیرهای BANK که انجام شد، نقص اجرایی مشخصی که تغییر کد را ایجاب کند پیدا نکردم. تطبیق کامل و نسخه‌به‌نسخهٔ همهٔ مدل‌ها با schema فیزیکی هنوز انجام‌نشده است؛ به همین دلیل وضعیت DB-MIG-001 و DB-MIG-003 همچنان **PARTIAL** می‌ماند.

بازبینی خودکار، ویرایش پیشنهادی گزارش DB-MIG-003 را رد کرد چون متن می‌توانست احتیاط لازم دربارهٔ بررسی مقدار دقیق و مختصات منبعِ آن ۸ رکورد قدیمی را کم‌رنگ کند. دستور بازبینی این بود که رد را با راه‌حل غیرمستقیم دور نزنم؛ بنابراین گزارش و Master Packet را تغییر ندادم. برای اصلاح این دو سند با حفظ صریح آن احتیاط، لطفاً اجازه بدهید ویرایش مستندات را دوباره اعمال کنم.

=================================================
پرامپت فعلی **PROMPT 3** بود؛ ممیزی را انجام دادم و یافته‌ها را در سه گزارش ثبت کردم:

- [DB_ING_003_EXCEL_ADAPTER_READINESS.md](/D:/winprojects/analyzer/database/reports/DB_ING_003_EXCEL_ADAPTER_READINESS.md)
- [DB_ING_006_VISUAL_TABLE_REGION_DETECTION.md](/D:/winprojects/analyzer/database/reports/DB_ING_006_VISUAL_TABLE_REGION_DETECTION.md)
- [DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md](/D:/winprojects/analyzer/database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md) — پیوست جدید §9.65

Reader، matcher، candidate builder، admission و writer در مخزن وجود دارند؛ اما `TemplateVersion` به شرکت و نوع گزارش متصل نیست، و catalog/resolver فعال و رابطی برای مدیریت و انتخاب template پیدا نشد. طرح relational مربوط به این قابلیت هنوز پیشنهادی است. از طرف دیگر، register پارسیان صریحاً `CANDIDATE_ONLY_NOT_APPROVED` است؛ پس template تولیدی یا mapping معنایی از روی آن نساختم.

وضعیت هر چهار Task بدون تغییر **PARTIAL** است: 014، 015، 016 و 033. کد، schema، migration، workbook و دیتابیس تغییر نکردند؛ تست اجرا نکردم و Git هم به‌کار نبردم. workbook پارسیان را مستقیماً باز نکردم و نتیجه‌های ساختاری بالا را از گزارش‌ها و register موجود برداشتم.

برای اجرای regression متمرکز توسط شما:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_prompt3_20261202 src/tests/test_excel_source_reader.py src/tests/test_excel_observation_dto.py src/tests/test_excel_template_matching.py src/tests/test_excel_canonical_input.py src/tests/test_excel_adapter.py src/tests/test_canonical_ingestion_admission.py src/tests/test_canonical_writer.py
```


(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_prompt3_20261202 src/tests/test_excel_source_reader.py src/tests/test_excel_observation_dto.py src/tests/test_excel_template_matching.py src/tests/test_excel_canonical_input.py src/tests/test_excel_adapter.py src/tests/test_canonical_ingestion_admission.py src/tests/test_canonical_writer.py
.............................................................................................................    [100%]
109 passed in 517.00s (0:08:37)