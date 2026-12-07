## نتیجهٔ مأموریت

تطبیق hash موفق بود: `excel/parsian_periodic.xlsx` مقدار SHA-256 برابر با مقدار مرجع پرامپت دارد:

`55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85`

گزارش‌های استخراج نیز به همین hash اشاره می‌کنند و ۱۷ جدول، ۱۵ زیرجدول، ۴۵۹ سلول خاکستری مالک‌دار، ۶۰ بازهٔ استخراج، ۸۹ سلول خاکستری خالی و ۱۰۱ محدودهٔ ادغام‌شده را ثبت کرده‌اند. ۳۶۸ سلول خارج از محدودهٔ جدول‌ها هم به‌عنوان شواهد جانبی نگه داشته شده‌اند، نه دادهٔ مالک‌دار.

نگاشت عنوان جدول به Standard Header برای هر ۱۷ عنوان ثبت شده است: ۱۶ تطبیق مستقیم و T12 با حذف دونقطهٔ پایانی. این نگاشت ساختاری است و به‌معنی نگاشت Metric نیست. محدودهٔ worksheet برابر A1:L411 است؛ یعنی ۱۲ ستون فیزیکی، اما تعداد مسیرهای معنایی یکتای ستون‌ها در ماتریس معنایی فعلی ثبت نشده است.

گزارش DB-ING-009 قبلاً محتوای سطرها را در سطح خانوادهٔ ۱۷ جدول توصیف می‌کرد، اما ماتریس اجراییِ ردیف×ستون برای ۴۵۹ سلول وجود ندارد. در نتیجه، هیچ‌یک از این سلول‌ها Metric ID تأییدشده ندارد. شمار دقیق `MAPPED / UNCLASSIFIED / AMBIGUOUS` در سطح تک‌سلول از شواهد موجود قابل استخراج نیست؛ چهار مورد unresolved گزارش‌شده نیز شمار سلول‌های مبهم نیستند.

## اصلاح معنایی انجام‌شده

در فایل [DB-ING-009](/D:/winprojects/analyzer/database/reports/DB_ING_009_PARSIAN_CURRENT_WORKBOOK_ROW_SEMANTIC_MAPPING_PROPOSAL.md:45)، مورد T17/A405 را با شواهد JSON هم‌hash اصلاح کردم. A405 عدد `-44764295`، از نوع عددی و بدون فرمول است؛ سلول خاکستری و متعلق به T17 است و زیر عنوان A404 دربارهٔ سود انباشته در پایان سال مالی گذشته قرار دارد. بنابراین داده است، نه برچسب ردیف. همچنین مقدارهای B405 تا E405 و معنای قابل استنباط از سرستون‌هایشان ثبت شده‌اند. تاریخ دقیق دوره و Metric ID همچنان تعیین نشده‌اند. شمار ۲۱۸ مورد در استخراج خام را نباید بدون اصلاح A405، تعداد برچسب‌های توصیفی معتبر تلقی کرد.

محدودیت‌های ساختاری و کد از شواهد موجود:

- هر ۱۵ زیرجدول از هدر والد استفاده می‌کنند (`PARENT`). کد Catalog برای scope مشترک BANK، یکتایی بر اساس نوع گزارش و resolve بدون fallback به Template شرکتی پیاده‌سازی شده است. مسیر approval نیز دامنهٔ BANK، نوع گزارش، Template، نسخه و hash را کنترل می‌کند.
- Adapter و Writer ورودی‌های فاقد انتخاب/نگاشت صریح را fail-closed می‌پذیرند و دوره و شواهد را در سطح هر Fact نگه می‌دارند.
- Reader محدوده‌های ادغام‌شده را استخراج می‌کند، اما Matcher آن‌ها را در fingerprint مقایسه نمی‌کند. این محدودیت در اسناد ثبت شده؛ پرامپت هم اضافه‌کردن enforcement بدون تصمیم مالک را منع می‌کند.
- Candidate هنوز `CANDIDATE_ONLY_NOT_APPROVED` است. هیچ Template در Catalog ثبت یا تأیید نشده و پذیرش با workbook دورهٔ مستقل اثبات نشده است.

## وضعیت Taskها

| Task | وضعیت مستند فعلی | شواهد و مانع اصلی | وضعیت پیشنهادی |
|---|---|---|---|
| 007 / DB-DES-002 | PARTIAL | crosswalk عنوان‌ها موجود است؛ نگاشت معنایی ردیف/ستون، Metric/Dimension و تطبیق موارد تکراری کامل یا تأیید نشده | PARTIAL |
| 008 / DB-DES-003 | PARTIAL | قرارداد و پشتیبانی دوره در سطح Fact وجود دارد؛ تخصیص واقعی دوره، مبنای زمانی و وضعیت comparative/forecast برای سلول‌های workbook هنوز کامل نیست | PARTIAL |
| 014 / DB-ING-001 | DONE | Master Packet در §9.102 آن را در محدودهٔ candidate/DTO و approval boundary بسته اعلام کرده است | DONE |
| 015 / DB-ING-002 | DONE | Writer، مدل canonical و شواهد آزمون مالک در Master Packet ثبت شده‌اند؛ پذیرش عملیاتی DB و migration خارج از این Task است | DONE |
| 016 / DB-ING-003 | PARTIAL | اتصال کد Reader/Matcher/Adapter وجود دارد؛ Template و نگاشت تولیدی مصوب و آزمون end-to-end با workbook واقعی باقی است | PARTIAL |
| 033 / DB-ING-006 | PARTIAL | Candidate ساختاری و تعریف machine-readable موجود است؛ ثبت و تأیید واقعی و آزمون drift با workbook مستقل باقی است | PARTIAL |

وضعیت‌ها و داشبورد Master Packet را تغییر ندادم. پیشنهاد مستنداتی این است که Taskهای 007، 008، 016 و 033 باز بمانند و 014 و 015 مطابق §9.102 بسته بمانند. برای هم‌ترازی مستندات، باید در بازبینی بعدی اصلاح T17/A405 در DB-ING-009 و باقی‌ماندن ماتریس ۴۵۹ سلولی به‌عنوان مانع Task 007 ثبت شود.

## فایل‌ها و اعتبارسنجی

تنها فایل تغییرکرده در این مأموریت، [DB-ING-009](/D:/winprojects/analyzer/database/reports/DB_ING_009_PARSIAN_CURRENT_WORKBOOK_ROW_SEMANTIC_MAPPING_PROPOSAL.md:45) است. کد و تست‌ها را تغییر ندادم و تست، اسکریپت، migration یا عملیات دیتابیس اجرا نکردم.

در `PROMPT.md` نتیجهٔ آخرین اجرای مالک برای مخزن آزمون Template Catalog به‌صورت ۲۵ موفق ثبت شده، درحالی‌که Master Packet §9.105 نتیجهٔ ۲۱ موفق را برای آن ماژول و ۲۲۸۷ موفق را برای کل مجموعه ثبت می‌کند. این اختلاف را اجرا نکردم و با اجرای تازه حل نکردم؛ هر دو همچنان شواهد ثبت‌شدهٔ مالک هستند.

اگر مالک بخواهد مجموعهٔ مرتبط را اجرا کند، این دستور PowerShell آزمون‌های موجود را اجرا می‌کند:

```powershell
.\.venv\Scripts\python.exe -m pytest -q src\tests\test_template_catalog_repository.py src\tests\test_excel_template_catalog.py src\tests\test_excel_template_matching.py src\tests\test_excel_adapter.py src\tests\test_excel_canonical_ingestion_integration.py src\tests\test_excel_canonical_input.py src\tests\test_excel_observation_dto.py src\tests\test_canonical_ingestion_admission.py src\tests\test_canonical_writer.py
```

نکتهٔ محدودیت: بررسی خودکار، خواندن فایل مهارت صفحه‌گسترده را به‌دلیل قرارداشتن بیرون از ریشهٔ پروژه رد کرد. از مسیر جایگزین برای آن فایل استفاده نکردم؛ شواهد سلولی را از JSON موجود و هم‌hash با workbook بررسی کردم و خود workbook را تغییر ندادم.

(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q src\tests\test_template_catalog_repository.py src\tests\test_excel_template_catalog.py src\tests\test_excel_template_matching.py src\tests\test_excel_adapter.py src\tests\test_excel_canonical_ingestion_integration.py src\tests\test_excel_canonical_input.py src\tests\test_excel_observation_dto.py src\tests\test_canonical_ingestion_admission.py src\tests\test_canonical_writer.py
............................................................................................................. [ 73%]
........................................                                                                      [100%]
149 passed in 23.44s