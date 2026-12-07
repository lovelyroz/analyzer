پرامپت را انجام دادم. دو گپ کدی را برطرف کردم و provenance فعلی را با خود فایل‌های مخزن تطبیق دادم؛ قالب واقعی و آمادهٔ تولید هنوز قابل ثبت یا تأیید نیست، چون workbook منبع در مخزن نیست و آثار موجود نه هم‌نسخه‌اند و نه تأیید مالک را ثبت می‌کنند.

**فایل‌های بررسی‌شده**

مسیرهای اصلی بررسی شامل `src/ingestion/excel/template_repository.py`، `template_lifecycle.py`، `deterministic_matcher.py`، `adapter.py`، `src/ingestion/canonical_writer.py`، `src/models/template_catalog.py`، `src/ingestion/approval_catalog.py`، `src/ingestion/excel/reader.py` و اسکریپت بررسی annotation در `src/scripts/excel_template_annotation_audit.py` بودند. تست‌های کاتالوگ، adapter، یکپارچه‌سازی ingestion و writer را هم بررسی کردم. برای provenance، فایل‌های candidate register و audit، پیش‌نویس annotation و خروجی audit نهایی را خواندم.

**مسیر ثبت قالب**

ابزار ثبت یا importer پشتیبانی‌شده‌ای که candidate register را به قالب production تبدیل کند پیدا نشد. مسیر فعلی کد این است:

1. `TemplateCatalogRepository.create_draft()` در [template_repository.py:341](D:/winprojects/analyzer/src/ingestion/excel/template_repository.py:341) ورودی `TemplateVersion` می‌گیرد: شناسه و نسخه، SHA-256 منبع، نام و شمارهٔ worksheet و مجموعهٔ `TableRule`ها. هر جدول می‌تواند headerها، محدوده‌های استخراج و استثناها و `PartitionRule`ها را داشته باشد. این داده‌ها به worksheet، nodeها، header binding/cellها، محدوده‌ها و slotهای ستون تبدیل می‌شوند.
2. `TemplateLifecycleService.approve()` در [template_lifecycle.py](D:/winprojects/analyzer/src/ingestion/excel/template_lifecycle.py:17) تأییدیهٔ صنعت و قالب را با scope دقیق بررسی می‌کند و نسخهٔ قبلی را بازنشسته می‌کند.
3. `TemplateCatalogRepository.resolve()` در [template_repository.py:246](D:/winprojects/analyzer/src/ingestion/excel/template_repository.py:246) شرکت BANK را resolve می‌کند و نسخهٔ industry-scoped را انتخاب می‌کند؛ fallback به قالب قدیمی company-scoped ندارد.
4. `adapt_excel_source()` نسخهٔ resolve‌شده را به matcher می‌دهد؛ reader هش workbook ورودی را از bytes محاسبه می‌کند؛ matcher هویت نسخه را در نتیجه نگه می‌دارد؛ writer نیز شناسه، نسخه، هش و تأییدیهٔ صنعت را هنگام نوشتن کنترل می‌کند.

اسکریپت annotation فقط audit و گزارش candidate تولید می‌کند؛ خودش قالب یا approval در catalog ثبت نمی‌کند. `create_draft()` هش تعریف و آرگومان هش را با هم تطبیق می‌دهد، اما workbook منبعی برای هش‌کردن دریافت نمی‌کند. هش واقعی هنگام ingestion از محتوای فایل خوانده می‌شود؛ پس برای ثبت منبع، هش باید بیرون از این تابع از workbook تأییدشده به دست آمده و با نسخهٔ مورد تأیید تطبیق داده شود.

**گپ‌های اصلاح‌شده**

- پیش از این، `create_draft()` تعریف ساختاری نامعتبر را ذخیره می‌کرد و `approve()` نیز تعریف ذخیره‌شده را با قواعد ساختاری matcher نمی‌سنجید. حالا هر دو مرحله همان اعتبارسنجی تعریف را استفاده می‌کنند: [deterministic_matcher.py:196](D:/winprojects/analyzer/src/ingestion/excel/deterministic_matcher.py:196)، [template_repository.py](D:/winprojects/analyzer/src/ingestion/excel/template_repository.py:353) و [template_lifecycle.py](D:/winprojects/analyzer/src/ingestion/excel/template_lifecycle.py:31).
- `resolve()` اتصال فعال شرکت را می‌خواند، اما تأییدیهٔ هویت آن را بررسی نمی‌کرد. حالا approval شرکت با هویت و scope صنعت BANK تطبیق داده می‌شود: [template_repository.py:260](D:/winprojects/analyzer/src/ingestion/excel/template_repository.py:260).

**فایل‌های تغییرکرده**

- [src/ingestion/excel/deterministic_matcher.py](D:/winprojects/analyzer/src/ingestion/excel/deterministic_matcher.py) — ارائهٔ اعتبارسنجی ساختار برای استفادهٔ همسان در ثبت draft و تأیید.
- [src/ingestion/excel/template_repository.py](D:/winprojects/analyzer/src/ingestion/excel/template_repository.py) — رد ساختار نامعتبر و بررسی approval هویت شرکت هنگام resolve.
- [src/ingestion/excel/template_lifecycle.py](D:/winprojects/analyzer/src/ingestion/excel/template_lifecycle.py) — رد تعریف ذخیره‌شدهٔ نامعتبر پیش از تأیید.
- [src/tests/test_template_catalog_repository.py](D:/winprojects/analyzer/src/tests/test_template_catalog_repository.py) — تست رد تعریف بدون جدول و تعریف نامعتبر هنگام تأیید؛ تست approval مفقود شرکت نیز اضافه شده است.
- [src/tests/test_canonical_writer.py](D:/winprojects/analyzer/src/tests/test_canonical_writer.py) — به‌روزرسانی fixture تأیید تا از draft معتبر و تعریف قابل‌بارگذاری استفاده کند.

تست‌ها فقط اضافه/به‌روزرسانی شدند و اجرا نشدند. تست موجود `test_all_bank_companies_resolve_the_same_industry_template_version` دو شرکت را به همان نسخه وصل می‌کند؛ آزمون fallback company-scoped، رد شرکت غیر-BANK، hash mismatch ورودی، worksheet/anchor مبهم و rollback writer نیز در مجموعهٔ مرتبط وجود دارند. پوشش منفی برای approval با scope اشتباه/لغوشده و آزمون مستقیم ناهماهنگی hash ساختاری در `_load_definition()` هنوز محدود است.

**یافته‌های provenance**

- Candidate register و candidate audit هر دو هش `55266751…325db85` دارند؛ audit وضعیت `REVIEW_READY` دارد، اما صریحاً `CANDIDATE_ONLY_NOT_APPROVED` است.
- پیش‌نویس annotation هش `95f94e73…6638b0` را ثبت می‌کند و وضعیتش provisional/not owner-approved است.
- برخلاف مقدار ذکرشده در `PROMPT.md`، محتوای فعلی `template_annotation_audit_parsian_final_output.txt` هم هش `95f94e73…6638b0` و یک worksheet به نام `Recovered_Sheet1` را نشان می‌دهد. هش `69186f1a…c5aca06` در پیش‌نویس به گزارش تاریخی دو-sheet نسبت داده شده؛ همان پیش‌نویس می‌گوید worksheet موقت `Sheet1` حذف شده است.
- رابطهٔ قابل‌اثباتی بین revision با هش `552…` و revision با هش `95…` پیدا نشد؛ candidate audit فقط ثابت می‌کند که خودش register دارای هش `552…` را بررسی کرده است. هیچ‌یک از این اسناد approval مالک برای قالب production نیستند. فایل `excel/parsian_periodic.xlsx` نیز در حال حاضر وجود ندارد.

**حداقل handoff برای ثبت واقعی**

باید workbook تأییدشده و هش محاسبه‌شده از همان فایل، report type، هویت دقیق worksheet، تعریف کامل تأییدشدهٔ جدول‌ها/partitionها/headerها و محدوده‌های استخراج، و هویت دقیق `template_id`/نسخه/هش ساختاری ارائه شود. همچنین approvalهای فعال با scope دقیق صنعت BANK و همان report type/template/version/hash لازم‌اند. پیش از production باید همان workbook از adapter تا writer پذیرفته شود و provenance نسخه ثبت‌شده با ورودی تطبیق داشته باشد. اسناد candidate فعلی جایگزین این شواهد نیستند.

هیچ تست، اسکریپت، لینتر، migration، برنامه یا عملیات پایگاه‌داده اجرا نکردم؛ به پایگاه عملیاتی دسترسی نداشتم و هیچ دستور Git اجرا نکردم. فایل‌های محافظت‌شده، هندسه و رنگ‌های قالب و سیاست مشترک BANK را تغییر ندادم. تسک‌های 016 و 033 را DONE اعلام نکردم.