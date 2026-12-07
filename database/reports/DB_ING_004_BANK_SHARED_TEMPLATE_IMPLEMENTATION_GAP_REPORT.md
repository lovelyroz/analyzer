# DB-ING-004 — گزارش شکاف پیاده‌سازی Template مشترک BANK

تاریخ بررسی: 2026-12-07  
وضعیت: **PARTIAL / ثبت Template تولیدی مسدود است**

## 1. خلاصه وضعیت واقعی

فایل `excel/parsian_periodic.xlsx` در مخزن موجود است؛ اندازهٔ آن 34,450 بایت و SHA-256 محاسبه‌شدهٔ آن `55266751a5ae60666ebce05f1ed4ee1c4df94a4f78fa0c764aa4a0dc4325db85` است. این fingerprint با `source_sha256` در Candidate Register و Candidate Audit فعلی برابر است. هر دو artifact، worksheet را `Recovered_Sheet1` با ordinal برابر 1 معرفی می‌کنند و 17 جدول و 15 زیرجدول candidate ثبت کرده‌اند.

Candidate Audit وضعیت `REVIEW_READY` و کنترل‌های ساختاری خود را موفق گزارش می‌کند؛ اما `approval_status=CANDIDATE_ONLY_NOT_APPROVED` است. این نتیجه، Template مصوب مالک یا آمادگی production را ثابت نمی‌کند. طبق محدودیت صریح این مأموریت، هیچ اسکریپت/برنامه‌ای اجرا نشد؛ بنابراین محتوای سلول‌های XLSX مستقلاً بازخوانی یا audit دوباره نشد. جزئیات زیر، مگر جایی که منبع دیگری مشخص شده، گزارش موجود Candidate Audit/Register است و نه تأیید مستقل تازهٔ سلول‌های workbook.

## 2. فایل‌ها و کدهای بررسی‌شده

- منابع Parsian: `excel/parsian_periodic.xlsx`، `database/reports/parsian_template_candidate_register.json`، `database/reports/parsian_template_candidate_audit_current.json`، `database/reports/PARSIAN_PERIODIC_ANNOTATION_MAP_DRAFT.md`، `database/reports/parsian_periodic_report_3.md` و `database/reports/PARSIAN_PERIODIC_REPORT_3_STRUCTURAL_REVIEW.md`.
- قراردادها و وضعیت پروژه: `database/reports/DB_ING_003_EXCEL_ADAPTER_READINESS.md`، `DB_DES_013_DETERMINISTIC_EXCEL_TEMPLATE_MATCHING_CONTRACT.md`، `DB_DES_008_COMPANY_TABLE_TEMPLATE_RELATIONAL_SCHEMA_PROPOSAL.md` و بخش‌های مرتبط از `database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md`.
- پیاده‌سازی: `src/ingestion/excel/template_repository.py`، `template_lifecycle.py`، `deterministic_matcher.py`، `adapter.py`، `reader.py`، `src/ingestion/canonical_writer.py`، `src/models/template_catalog.py` و `src/ingestion/approval_catalog.py`.
- تست‌ها: `src/tests/test_template_catalog_repository.py`، `test_excel_adapter.py`، `test_excel_canonical_ingestion_integration.py` و `test_canonical_writer.py`.
- منبع audit: `src/scripts/excel_template_annotation_audit.py` فقط بررسی و ساخت Candidate Review می‌کند؛ importer ثبت production نیست. این فایل اجرا نشد.

## 3. اثرانگشت و هویت Workbook

`Get-FileHash` روی فایل موجود، SHA-256 بالا و اندازهٔ 34,450 بایت را تأیید کرد. همین hash در Candidate Register و Candidate Audit آمده است؛ audit، `Recovered_Sheet1`، `used_range=A1:L411` و یک worksheet را ثبت می‌کند. این تطبیق هویتی، محتوای هر سلول را در این نوبت مستقلاً اثبات نمی‌کند.

اسناد قدیمی‌تر hashهای دیگری دارند: annotation map و mapping proofهای DB-DES-015/016 به revision `95f94e739632e48ae6552c562ecbf6c3e8182848718d17977f69bc984a6638b0` اشاره می‌کنند؛ گزارش ساختاری/report 3، hash `69186f1ad2b0e481a3588f2731b7027b0a9d9a543d1ca17fd24fc71d8c5aca06` را برای بستهٔ تاریخی دو-sheet ثبت می‌کند. این مقادیر را به فایل فعلی نسبت ندادم.

## 4. وضعیت ساختار 17 جدول و 15 زیرجدول

Candidate Audit برای هر 17 محدوده، عنوان قرمز و مرز کامل candidate را ثبت کرده است. جدول زیر `header_candidate` را نشان می‌دهد؛ این محدوده الزاماً به معنی آبی‌بودن همهٔ سلول‌های آن نیست.

| شناسه | سلول عنوان | عنوان ثبت‌شده در Audit | محدودهٔ candidate | محدودهٔ header candidate |
|---|---|---|---|---|
| T01 | A8 | صورت سود و زیان | A10:D42 | A10:D11 |
| T02 | A58 | صورت سود و زیان جامع | A60:D68 | A60:D61 |
| T03 | A77 | صورت وضعیت مالی | A79:C119 | A79:C80 |
| T04 | A128 | صورت تغییرات در حقوق مالکانه | A130:L165 | A130:L130 |
| T05 | A174 | صورت جریان های نقدی | A176:D213 | A176:D177 |
| T06 | A236 | مانده تسهیلات اعطایی و ذخیره مطالبات مشکوک الوصول: | A238:I253 | A238:I239 |
| T07 | A264 | مانده سپرده های دریافتی از مشتریان : | A266:C275 | A266:C267 |
| T08 | A277 | اقلام زیر خط: | A279:B283 | A279:B279 |
| T09 | A300 | اطلاعات حق الوکاله و کفایت سرمایه | A302:C308 | A302:C302 |
| T10 | A311 | درآمد حاصل از تسهيلات اعطايي و سپرده گذاري | A313:D332 | A313:D313 |
| T11 | A334 | خالص سود (زیان) سرمایه گذاری‌ ها | A336:C339 | A336:C336 |
| T12 | A351 | وضعیت شرکتهای سرمایه پذیر: | A353:I358 | A353:I354 |
| T13 | A359 | ساير درآمدها و هزینه های عملياتي: | A361:C367 | A361:C361 |
| T14 | A374 | خالص ساير درآمدها و هزینه ها: | A376:C378 | A376:C376 |
| T15 | A384 | هزینه های اداری و عمومی: | A386:C387 | A386:C386 |
| T16 | A393 | هزینه مالی: | A395:C398 | A395:C395 |
| T17 | A403 | برنامه شرکت در خصوص تقسیم سود | A404:E405 | A404:E404 |

Candidate Audit تمام 15 زیرجدول زیر را با `PARENT_HEADER_CANDIDATE` ثبت می‌کند؛ این رابطه هنوز تأیید production نیست:

| شناسه | والد | Marker و متن ثبت‌شده | محدودهٔ candidate |
|---|---|---|---|
| T01-P01 | T01 | A12 — عملیات در حال تداوم: | A12:D31 |
| T01-P02 | T01 | A32 — عملیات متوقف شده: | A32:D34 |
| T01-P03 | T01 | A35 — سود (زیان)پایه هر سهم (ريال) | A35:D42 |
| T02-P01 | T02 | A63 — سایر اقلام سود و زیان جامع: | A63:D68 |
| T03-P01 | T03 | A81 — دارایی ها | A81:C94 |
| T03-P02 | T03 | A96 — حقوق مالکانه | A96:C107 |
| T03-P03 | T03 | A108 — بدهی‌ها | A108:C119 |
| T04-P01 | T04 | A152 — تغییرات حقوق مالکانه در سال ۱۴۰۳/۰۶/۳۱ | A152:L165 |
| T05-P01 | T05 | A178 — جریان­های نقدی حاصل از فعاليت‌هاي عملياتي: | A178:D181 |
| T05-P02 | T05 | A182 — فعاليت‌هاي سرمایه‌گذاری | A182:D190 |
| T05-P03 | T05 | A191 — فعاليت‌هاي تأمين مالي | A191:D213 |
| T07-P01 | T07 | A268 — سپرده های ریالی: | A268:C275 |
| T10-P01 | T10 | A314 — درآمد تسهیلات اعطایی: | A314:D332 |
| T13-P01 | T13 | A362 — ساير درآمدهاي عملياتي: | A362:C365 |
| T13-P02 | T13 | A366 — ساير هزينه هاي عملياتي: | A366:C367 |

Audit شمارش‌های ثبت‌شدهٔ RED_TITLE=17، BLUE_HEADER=96، GREEN_SUBTABLE_MARKER=15، YELLOW_OPTIONAL=178، BLACK_THEME=489، GRAY_POSITIVE=459 و BLUE_OTHER=4 را گزارش می‌کند. همچنین `all_candidate_borders_complete`، تطبیق markerها، عدم هم‌پوشانی محدوده‌های سطح بالا و siblingها و مالکیت یکتای gray-positiveها را موفق گزارش کرده است. این‌ها نتایج ثبت‌شدهٔ همان audit روی hash فعلی‌اند؛ audit دوباره اجرا نشد.

## 5. چه چیزهایی از XLSX فعلی قابل اثبات است

- **مستقیماً در این نوبت:** وجود فایل، اندازه و fingerprint آن با محاسبهٔ محلی هش.
- **ثبت‌شده در Candidate Audit متصل به همان fingerprint:** هویت worksheet، مقدار/سلول عنوان‌ها، محدوده‌های candidate، سلول‌های header آبی مشاهده‌شده، نوع/کامل‌بودن border و آمار رنگ/مالکیت بالا. نمونه: T01 عنوان `صورت سود و زیان` در A8، محدوده A10:D42، header candidate A10:D11 و سلول‌های آبی A10، B10، D10، B11، D11؛ T03 عنوان `صورت وضعیت مالی` در A77، محدوده A79:C119، header candidate A79:C80 و سلول‌های آبی A79، B79، C79، B80، C80.
- **در این نوبت مستقلاً بازخوانی نشد:** متن واقعی تمام headerها و merged-cell pathها، تک‌تک سلول‌های خاکستری/زرد/مشکی، مقادیر مالی، دلایل استثنا و صحت مرزها در برابر خود XLSX. اجرای audit script طبق محدودیت انجام نشد.

## 6. شواهد تاریخی و نگاشت معنایی

DB-DES-015 (T03) و DB-DES-016 (T01) صریحاً proofهای candidate/design-only هستند و متن/مقادیر جزئی خود را به hashهای قدیمی `95f94e…` یا گزارش دو-sheet با hash `69186f…` متصل می‌کنند. خود اسناد هم تأیید می‌کنند که مقادیر و headerهای literal باید روی workbook اصلاح‌شده بازتأیید شوند. در نتیجه:

- محدوده‌ها و labelهای T01/T03 که در بخش قبل آمده‌اند از Candidate Audit فعلی نقل شده‌اند؛ header pathها و مثال‌های عددیِ proofهای 015/016 را به‌عنوان دادهٔ تأییدشدهٔ hash فعلی ارائه نمی‌کنم.
- row-axis/metric، temporal kind، duration basis، report version، scenario، currency و scale برای هر ردیف در Candidate Audit به‌طور کامل ثبت نشده‌اند؛ نگاشت‌های proofهای تاریخی جایگزین این دادهٔ جاری نیستند.
- تصمیم قطعی پروژه، مبالغ پولی به **میلیون ریال** است و در این گزارش بازنگری نمی‌شود. اگر یادداشت منبعِ proof تاریخی فقط «میلیون» را گفته یا currency را unresolved دانسته، آن متن تاریخیِ منبع متفاوت است و باید پس از تطبیق با workbook فعلی به‌روزرسانی شود؛ از آن برای تغییر تصمیم قطعی استفاده نشد.
- EPS و سایر مقادیر غیرپولی نباید تحت قاعدهٔ تبدیل مبلغ پولی ثبت شوند؛ تعریف metric/unit مخصوصشان باید در mapping مصوب موجود باشد. شواهد حاضر برای تولید آن mapping کافی نیست.
- مواردی مانند headerهای چندسطحی/ادغام‌شده، ستون‌های خارج از مرز، متن‌های استثنا و T17 در اسناد تاریخی توضیح دارند؛ چون آن اسناد به hash فعلی متصل نیستند، در این مرحله ادعای بازتأیید محتوایی نمی‌شود.

## 7. اتصال به Catalog مشترک BANK

کد فعلی از یک root با `scope_type=INDUSTRY`، `industry_code=BANK` و `report_type_id` مشخص استفاده می‌کند. `resolve()` ابتدا binding شرکت و صنعت BANK را بررسی می‌کند و به COMPANY-scoped template قدیمی fallback نمی‌کند. یک report type نامعتبر یا binding/approval ناموجود fail-closed است. lifecycle approval صنعت و template را با scope دقیق می‌سنجد. Adapter نسخهٔ resolveشده را به matcher می‌دهد و `template_version_id` را به writer می‌رساند؛ writer هم industry/report type/template/version/hash/approval را تطبیق می‌دهد. هویت شرکت در facts/provenance مستقل از مالکیت industry-scoped template باقی می‌ماند.

تست‌های موجود شامل resolve نسخهٔ یکسان برای دو بانک، جلوگیری از fallback قدیمی، رد draft، رد hash مورد انتظار ناسازگار، رد worksheet/anchor مبهم و حفظ شناسهٔ نسخهٔ مشترک در writer هستند. مدل و lifecycle هنوز مسیر قدیمی COMPANY-scoped را به‌عنوان نوع رکورد می‌شناسند، اما resolver فعلی BANK آن را انتخاب نمی‌کند.

## 8. نقص‌های کشف‌شده و اصلاحات انجام‌شده

در بررسی کد، سه کنترل کم‌بود:

1. `TemplateCatalogRepository.resolve()` اتصال فعال شرکت را می‌خواند، اما approval همان binding را validate نمی‌کرد. اکنون approval با هویت شرکت و scope صنعت BANK بررسی و خطای approval به خطای fail-closed تبدیل می‌شود.
2. `create_draft()` پیش از ذخیره، تعریف را با قواعد ساختاری matcher نمی‌سنجید. تابع اشتراکی `template_definition_diagnostics()` اضافه شده و draft نامعتبر را پیش از persistence رد می‌کند.
3. `TemplateLifecycleService.approve()` تعریف ذخیره‌شده را پیش از تأیید matcher-validate نمی‌کرد. اکنون تعریف را از repository materialize و validate می‌کند و در صورت ناسازگاری تأیید نمی‌کند.

برای پوشش این موارد تست رد approval مفقود شرکت، ساخت draft بدون جدول، و تأیید تعریف ذخیره‌شدهٔ نامعتبر افزوده شد. fixture تست scope approval نیز به‌جای درج نسخهٔ ناقص، از مسیر `create_draft()` با تعریف معتبر استفاده می‌کند.

در این بررسی شکاف دیگری که اصلاحش بدون محتوای مصوب workbook ممکن باشد پیدا نشد. ثبت template معنایی کامل از candidate به‌صورت خودکار انجام نمی‌شود؛ ساخت importer/serializer در این مرحله به قرارداد candidate-to-approved مشخص و اطلاعات تأییدنشده نیاز دارد و پیاده‌سازی نشد.

## 9. تست‌های موجود و پیشنهاد پوشش

تست‌های مرتبط موجود: `test_all_bank_companies_resolve_the_same_industry_template_version`، `test_bank_resolution_never_falls_back_to_legacy_company_template`، `test_bank_resolution_rejects_company_binding_with_missing_approval`، `test_repository_fails_closed_for_an_unapproved_draft`، `test_expected_source_hash_mismatch_is_rejected`، `test_unapproved_template_and_wrong_worksheet_fail_closed`، `test_ambiguous_template_anchor_is_rejected_by_matcher_through_adapter`، `test_writer_keeps_company_identity_while_reusing_one_bank_template_version` و `test_invalid_fact_rolls_back_entire_report_version_batch`.

پوشش افزوده‌شده در این تغییر: ورودی ساختاری نامعتبر در `create_draft()` و تعریف ذخیره‌شدهٔ نامعتبر هنگام approval. پوشش منفی مجزا برای company approval با scope اشتباه/revoked و برای industry/template approval با ref اشتباه/revoked محدود است و می‌تواند در نوبت بعدی افزوده شود؛ این مورد به‌تنهایی مجوز اجرای تست یا تغییر policy نیست.

پیشنهادهای آزمونِ بعد از تأیید مالک: (الف) یک آزمون end-to-end با workbook و hash مصوب که template/version/hash دقیق را از resolve تا writer دنبال کند؛ (ب) آزمون رد approvalهای company/industry/template با scope اشتباه یا ref لغوشده؛ (ج) آزمون مختص هر header path و سلول استثنا که مالک برای T01/T03 نهایی می‌کند. آزمون‌های دو بانک، hash نامنتظره، ambiguity و rollback در حال حاضر پوشش مشابه دارند و تکرارشان پیشنهاد نمی‌شود.

هیچ تستی اجرا نشد. سابقهٔ تست‌های گزارش‌شدهٔ مالک در اسناد/گفتگوی قبلی به‌عنوان اجرای این تغییرات تلقی نمی‌شود.

## 10. موارد BLOCKED

- **تأیید محتوا از روی XLSX فعلی:** بازخوانی/اجرای audit ممنوع بود؛ Candidate Auditِ موجود hash برابر دارد، اما در این نوبت نتیجه‌اش دوباره تولید نشد.
- **تبدیل candidate به definition کامل قابل‌ثبت:** Candidateها هنوز تأیید مالک نیستند؛ همهٔ header pathها، ownership/rangeهای نهایی، استثناها و semantic mapping مصوب در یک ورودی تعریف نهایی جمع نشده‌اند.
- **تأیید production:** هیچ approval رسمی مالک یا TemplateVersion تولیدی وجود ندارد و ایجاد نشد.
- **اعتبارسنجی drift:** workbook مستقل از دورهٔ گزارش‌دهی دیگر برای آزمون matcher/تغییر layout در این کار ثبت نشده است.
- **مقادیر و headerهای proofهای 015/016:** شواهد آن‌ها به fingerprintهای قدیمی وابسته است و نباید به نسخهٔ `552667…` منتسب شود.

## 11. فایل‌های تغییرکرده

- `src/ingestion/excel/deterministic_matcher.py` — اعتبارسنجی ساختار قابل‌استفادهٔ مجدد.
- `src/ingestion/excel/template_repository.py` — validation تعریف draft و company identity approval.
- `src/ingestion/excel/template_lifecycle.py` — validation تعریف پیش از approval.
- `src/tests/test_template_catalog_repository.py` — regression tests کنترل‌های بالا.
- `src/tests/test_canonical_writer.py` — fixture approval مبتنی بر draft معتبر.
- `database/reports/DB_ING_004_BANK_SHARED_TEMPLATE_IMPLEMENTATION_GAP_REPORT.md` — همین گزارش در مسیر درخواستی.

فایل‌های محافظت‌شده، workbook، دادهٔ عملیاتی، schema و migration تغییر نکردند. هیچ template یا approval تولیدی ساخته نشد.

## 12. گام بعدی و وضعیت Taskها

گام بعدی: مالک ابتدا محدوده‌ها، headerها، partitionها و exceptionهای candidate را برای همین fingerprint بازبینی و رسماً تأیید کند؛ سپس mapping معنایی کامل (با واحد قطعی میلیون ریال و قواعد جداگانهٔ EPS/غیرپولی) به یک ورودی ساختاریِ بازتولیدپذیر تبدیل شود. پس از تأیید، همان تعریف از مسیر draft/approval ثبت و با workbook فعلی و یک workbook دورهٔ مستقل از adapter تا writer اعتبارسنجی شود. این گزارش یا Candidate Audit جای approval مالک را نمی‌گیرد.

- **Task 016: PARTIAL** — مسیر کد مشترک و writer موجود است؛ template/mapping تولیدی مصوب و اعتبارسنجی workbook واقعی از مسیر کامل اثبات نشده است.
- **Task 033: PARTIAL** — Candidate Audit فعلی ساختار candidate را گزارش می‌کند؛ approval کامل مرزها، ثبت template مشترک مصوب و آزمون drift مستقل/پذیرش end-to-end باقی است.

هیچ تست، اسکریپت audit، migration، برنامه یا دیتابیس اجرا نشد؛ به پایگاه عملیاتی دسترسی داده نشد. هیچ عملیات Git، commit، push یا تغییر remote انجام نشد.
