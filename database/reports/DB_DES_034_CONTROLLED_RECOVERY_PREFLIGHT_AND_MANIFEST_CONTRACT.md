# DB-DES-034 — قرارداد Preflight و Recovery کنترل‌شده برای پایگاه فاقد Migration History

تاریخ: 2026-12-09  
وضعیت: DESIGN ONLY — بدون مجوز پیاده‌سازی  
محدوده: تعریف قرارداد read-only preflight، manifest نسخه‌دار، provenance و تأیید مالک برای پایگاه دارای schema و فاقد history  
مراجع: DB-DES-024 تا DB-DES-033؛ به‌ویژه DB-DES-029، DB-DES-031، DB-DES-032 و DB-DES-033

## 1. هدف و مرز تصمیم

DB-DES-033 مقرر کرد که upgrade عادی نباید schema غیرخالی با history غایب/خالی را به‌صورت خودکار adopt کند. این سند قرارداد لازم برای ارزیابی چنین پایگاهی در مسیر recovery مستقل را مشخص می‌کند.

این قرارداد مجوز اجرای recovery، درج history، تغییر schema یا اصلاح داده نیست. هدف آن جلوگیری از تبدیل شباهت ظاهری schema به ادعای نادرست دربارهٔ lineage است. تا زمان صدور مجوز اجرایی مستقل، رفتار مجاز فقط توقف fail-closed و تهیهٔ طرح/گزارش است.

## 2. طبقه‌بندی ورودی و تصمیم اولیه

Recovery preflight باید ابتدا وضعیت ورودی را به یکی از طبقات زیر تقسیم کند:

| وضعیت ورودی | شرط قابل مشاهده | نتیجه |
|---|---|---|
| EMPTY_DATABASE | هیچ جدول کاربری و هیچ migration history وجود ندارد | فقط مسیر clean install؛ خارج از recovery |
| KNOWN_CLEAN | history کامل و منطبق با manifest CLEAN | مسیر upgrade عادی طبق validator |
| KNOWN_LEGACY_V9 | history کامل و دارای prefix واقعی اثبات‌شده و manifest معتبر | فقط پس از بازیابی evidence v1–v8 |
| HISTORY_ABSENT_SCHEMA_PRESENT | schema برنامه غیرخالی و history غایب/خالی | توقف Runner عادی؛ ارجاع به recovery مستقل |
| HISTORY_PARTIAL_OR_MALFORMED | history ناقص، دارای gap، نام ناسازگار، ترتیب نامعتبر یا lineage مختلط | hard stop؛ recovery فقط با evidence اختصاصی |
| UNKNOWN_SCHEMA | schema با هیچ manifest معتبر منطبق نیست | hard stop؛ بدون حدس یا adoption |
| UNREADABLE_OR_UNSTABLE | خطای خواندن، تغییر هم‌زمان، snapshot ناپایدار یا inventory ناقص | preflight نامعتبر؛ تکرار فقط پس از تثبیت منبع |

وجود جدول `schema_migrations` به‌تنهایی نشانهٔ history معتبر نیست. صفر ردیف، جدول ناقص یا محتوای غیرقابل‌خواندن باید جداگانه ثبت شود.

## 3. اصل بنیادین: جداسازی مشاهده، تطبیق و مجوز

سه مرحله باید مستقل بمانند:

1. **Observation:** ثبت دقیق آنچه در فایل دیتابیس و محیط قابل مشاهده است، بدون تفسیر lineage.
2. **Manifest matching:** مقایسهٔ inventory مشاهده‌شده با یک manifest نسخه‌دار و دارای منشأ مشخص.
3. **Authorization:** تصمیم صریح مالک برای اجرای recovery مشخص روی یک snapshot مشخص.

قبولی در مرحلهٔ اول یا دوم، مجوز مرحلهٔ سوم نیست. امضای تأیید مالک نیز mismatch یا فقدان evidence فنی را معتبر نمی‌کند.

## 4. قرارداد Backup و تثبیت منبع

پیش از هر recovery اجرایی، باید:

- مسیر و هویت فایل منبع، اندازه، زمان snapshot و SHA-256 فایل backup ثبت شود.
- backup مستقل و قابل بازیابی تهیه شود؛ صرف کپی فایل در حالی که connection یا writer فعال است کافی نیست.
- روش backup با وضعیت SQLite سازگار باشد؛ در حضور WAL، snapshot باید با روش SQLite-aware گرفته شود و فایل اصلی به‌تنهایی بدون تعیین تکلیف WAL/SHM، backup کامل فرض نشود.
- integrity check و foreign-key check روی **نسخهٔ backup** انجام شود، نه دیتابیس عملیاتی.
- نسخهٔ SQLite و تنظیمات مؤثر محیط ثبت شود.
- hash منبع پس از inventory مجدداً بررسی شود تا تغییر ناخواستهٔ snapshot آشکار شود.
- اگر امکان تهیهٔ backup معتبر یا تثبیت منبع وجود ندارد، preflight به وضعیت BLOCKED برود.

هیچ مرحله‌ای نباید دیتابیس عملیاتی را برای «امتحان کردن» recovery تغییر دهد.

## 5. Schema Inventory و Fingerprint نسخه‌دار

Fingerprint باید از inventory ساختاری canonical و قابل بازتولید محاسبه شود؛ hash مستقیم خروجی خام یا متن نامرتب `sqlite_master` کافی نیست.

### 5.1 اقلام الزامی inventory

- جدول‌ها و تعریف SQL آن‌ها از `sqlite_schema/sqlite_master`، شامل نوع object و نام؛
- ستون‌ها با `PRAGMA table_xinfo`، شامل ترتیب، نوع اعلام‌شده، nullability، default، PK و hidden/generated status؛
- تمام indexها، ترتیب ستون‌ها، unique بودن، partial predicate و SQL تعریف index؛
- تمام triggerها، جدول متصل، زمان‌بندی و متن SQL کامل؛
- تمام viewها و متن SQL کامل؛
- تمام FKها با `PRAGMA foreign_key_list`، شامل target، ستون‌ها، ترتیب، on_update، on_delete و match؛
- `sqlite_sequence` برای جدول‌های AUTOINCREMENT؛
- CHECK constraintها، collationها، generated columns و table options قابل مشاهده در DDL؛
- وضعیت و نتیجهٔ `PRAGMA integrity_check` و `PRAGMA foreign_key_check`؛
- اشیای ناشناخته یا خارج از namespace برنامه، بدون حذف یا نادیده‌گرفتن آن‌ها.

### 5.2 Canonicalization

- ترتیب objectها و فیلدهای inventory باید deterministic باشد.
- متن SQL نباید با regex ساده به‌گونه‌ای normalize شود که تفاوت معنایی از بین برود.
- هم inventory خام و هم representation canonical ذخیره شوند.
- الگوریتم hash و نسخهٔ canonicalization صریحاً ثبت شود؛ تغییر الگوریتم به معنی نسخهٔ جدید fingerprint است.
- fingerprint کلی به‌تنهایی کافی نیست؛ hashهای جداگانه برای هر object و بخش‌های حساس نیز لازم‌اند تا mismatch قابل توضیح باشد.
- SQLite core تابع عمومی SHA-256 ندارد؛ محاسبهٔ fingerprint در ابزار کنترل‌شدهٔ بیرون از SQL انجام شود و نتیجه با inventory همان snapshot پیوند بخورد.

### 5.3 داده و وابستگی

Schema fingerprint، محتوای داده را اثبات نمی‌کند. برای recoveryهایی که به داده یا cardinality وابسته‌اند، preflight باید فقط queryهای read-only و manifest-defined را اجرا کند و شمارش‌ها، nullها، duplicateها، orphanها و دامنه‌های کلیدی را جداگانه ثبت کند. این شواهد باید از fingerprint ساختاری متمایز بمانند.

## 6. Recovery Manifest

هر manifest باید immutable، نسخه‌دار و دارای هویت مستقل باشد و حداقل شامل موارد زیر شود:

1. `manifest_id`، نسخه، تاریخ ایجاد، مالک فنی و وضعیت approval؛
2. lineage هدف و محدودهٔ version/schema که قرار است اثبات شود؛
3. منبع evidence، شناسهٔ artifact، SHA-256، provenance و زنجیرهٔ نگهداری؛
4. نسخهٔ SQLite و محدودهٔ نسخه‌های پشتیبانی‌شده؛
5. canonicalization version و الگوریتم fingerprint؛
6. inventory کامل مورد انتظار و hash هر object؛
7. اشیای الزامی، اختیاری، مجازِ اضافه و ممنوع؛
8. شروط داده‌ای read-only، cardinality و invariantهای لازم؛
9. FK/integrity baseline و نحوهٔ مقایسهٔ دقیق؛
10. postconditionهای مورد انتظار پس از recovery؛
11. عملیات مجاز و ممنوع، از جمله هر جدول/ستون/trigger که نباید تغییر کند؛
12. روش backup، restore و rollback؛
13. ابزار و نسخهٔ verifier و hash آن؛
14. شناسهٔ گزارش preflight و approval لازم.

Manifest فاقد source evidence یا manifest ساخته‌شده از روی همان دیتابیس ناشناخته، نمی‌تواند به‌تنهایی lineage تاریخی را اثبات کند.

## 7. سیاست تطبیق

تطبیق باید سه‌حالته باشد، نه یک boolean ساده:

- **EXACT_MATCH:** تمام objectهای الزامی و حساس دقیقاً مطابق manifest هستند و هیچ object ناشناخته/ممنوع یا mismatch حل‌نشده وجود ندارد.
- **EXPLAINED_VARIANCE:** تفاوت‌ها فقط در allowlist صریح manifest هستند و هر مورد با evidence و اثر فنی مشخص شده است. این وضعیت به‌تنهایی اجازهٔ اجرا نیست و به approval اختصاصی نیاز دارد.
- **MISMATCH / INDETERMINATE:** هر تفاوت توضیح‌نداده‌شده، object ناشناخته، evidence ناقص، inventory ناقص یا نتیجهٔ متناقض. نتیجه hard stop است.

موارد زیر هرگز با امتیاز شباهت، نام جدول یا حدس نسخه قابل پذیرش نیستند:
- history ناقص یا prefix ناشناخته؛
- trigger/index/view مفقود یا اضافهٔ توضیح‌نداده‌شده؛
- FK متفاوت یا violation جدید؛
- ستون، default، CHECK، collation یا ترتیب کلید ناسازگار؛
- نسخهٔ نامعلوم schema یا artifact فاقد provenance؛
- snapshot ناپایدار یا hash متغیر.

برای legacy-v9، حتی تطبیق schema با continuation v10–v18، فقدان prefix تاریخی v1–v8 را جبران نمی‌کند. تا evidence معتبر آن prefix بازیابی نشود، positive recovery manifest برای آن lineage صادر نمی‌شود.

## 8. گزارش Preflight و Provenance

گزارش باید immutable و به snapshot مشخص متصل باشد و شامل این فیلدها باشد:

- `preflight_id` و زمان UTC؛
- منبع و مشخصات backup، SHA-256 و hash مجدد پس از inventory؛
- نسخهٔ verifier، runtime، SQLite و canonicalizer؛
- manifest ID/version/hash؛
- schema fingerprint و object-level hashes؛
- نتیجهٔ integrity/FK و تمام queryهای read-only اجراشده؛
- فهرست دقیق match، variance، mismatch و unknown object؛
- محدودیت‌ها، خطاها و evidence مفقود؛
- نتیجهٔ نهایی: EXACT_MATCH، EXPLAINED_VARIANCE، MISMATCH، INDETERMINATE یا BLOCKED؛
- توصیهٔ فنی و عملیات recovery پیشنهادی، بدون اجرای آن؛
- شناسهٔ backup و دستورالعمل restore؛
- پیوند به approval مالک در صورت صدور.

گزارش باید قابل ممیزی باشد؛ تغییر snapshot یا manifest، preflight جدید می‌خواهد.

## 9. تأیید صریح مالک

Approval باید به همهٔ این موارد bind شود:

- شناسه و SHA-256 backup/snapshot؛
- `manifest_id`، نسخه و hash؛
- `preflight_id` و hash گزارش؛
- عملیات دقیق و ترتیب آن؛
- lineage و مقصد history؛
- محدودهٔ جداول/داده‌هایی که مجاز به تغییرند؛
- postconditionها و روش rollback؛
- هویت تأییدکننده و زمان تأیید.

Approval عمومی مانند «دیتابیس را درست کن» یا تأیید یک گزارش قدیمی کافی نیست. هر تغییر در backup، manifest، عملیات یا نسخهٔ ابزار، approval قبلی را نامعتبر می‌کند. مالک نمی‌تواند با approval، evidence گمشده یا mismatch فنی را waive کند؛ چنین مواردی نیازمند evidence جدید و manifest اصلاح‌شده‌اند.

## 10. اجرای Recovery — قرارداد آینده، نه مجوز فعلی

در صورت صدور مجوز اجرایی جداگانه، recovery باید در ابزار مستقل و خارج از مسیر upgrade عادی انجام شود:

1. verify دوبارهٔ hash backup، manifest، preflight و approval؛
2. بازکردن فقط snapshot/working copy تأییدشده؛
3. اجرای preconditionهای manifest؛
4. اجرای عملیات صریح و محدود، بدون ساخت history از روی حدس؛
5. ثبت lineage/recovery identity مستقل و provenance عملیات؛
6. اجرای postconditionها و مقایسهٔ FK/integrity با baseline؛
7. ثبت نتیجهٔ recovery و hash نهایی؛
8. توقف و حفظ working copy در صورت هر mismatch؛
9. انتشار جایگزین فقط پس از تأیید نهایی و امکان restore.

Recovery نباید پایگاه ناشناخته را به CLEAN یا LEGACY_V9 تبدیل‌نام کند. شناسهٔ recovery باید provenance مستقل خود را حفظ کند. هیچ ردیف history نباید صرفاً برای عبور از Runner درج شود.

## 11. Rollback، شکست و وضعیت مبهم

- backup اصلی هرگز overwrite نمی‌شود.
- هر عملیات اجرایی باید یا کاملاً commit شود یا working copy کنار گذاشته و از backup بازیابی شود.
- شکست precondition، postcondition، FK check، integrity check یا ثبت provenance به معنی عدم پذیرش recovery است.
- قطع ارتباط یا crash در نقطهٔ نامعلوم، وضعیت را AMBIGUOUS می‌کند؛ retry کور ممنوع است.
- برای تعیین وضعیت، working copy باید دوباره inventory شود و با preflight و postconditionهای همان عملیات مقایسه گردد.
- history دستی، حذف shadow table ناشناخته، اصلاح بی‌سند trigger یا ادامه از روی `MAX(version)` ممنوع است.
- اگر restore معتبر ممکن نیست، recovery متوقف و escalation لازم است؛ تغییر بیشتر برای «درست کردن وضعیت» ممنوع.

## 12. ماتریس پذیرش طراحی

| ID | سناریو | نتیجهٔ لازم |
|---|---|---|
| D34-01 | schema غیرخالی، history غایب | توقف upgrade عادی، بدون DDL/DML |
| D34-02 | history خالی با schema موجود | همان hard stop؛ با clean اشتباه نشود |
| D34-03 | schema و history هر دو خالی | فقط clean-install path |
| D34-04 | inventory object ناقص/ناپایدار | BLOCKED |
| D34-05 | trigger/index/view ناشناخته | MISMATCH، بدون حذف |
| D34-06 | FK mismatch یا violation جدید | MISMATCH |
| D34-07 | exact manifest match روی backup | فقط واجد شرایط بررسی approval؛ نه اجرای خودکار |
| D34-08 | explained variance در allowlist | نیازمند approval اختصاصی و precondition تکمیلی |
| D34-09 | unknown variance | hard stop |
| D34-10 | hash backup پس از preflight تغییر کند | preflight و approval نامعتبر |
| D34-11 | manifest یا verifier عوض شود | preflight جدید و approval جدید |
| D34-12 | legacy-v9 بدون evidence v1–v8 | عدم صدور positive manifest |
| D34-13 | قطع ارتباط در حین recovery | AMBIGUOUS؛ بدون retry کور |
| D34-14 | شکست postcondition | عدم انتشار working copy؛ restore |
| D34-15 | recovery history provenance مستقل ندارد | رد |
| D34-16 | owner approval به snapshot دیگری متصل است | رد |
| D34-17 | foreign_keys یا integrity baseline نامعلوم است | BLOCKED |
| D34-18 | backup در حضور WAL به‌صورت ناسازگار کپی شده | BLOCKED |

## 13. ترتیب وابستگی و Gateهای آینده

1. بازیابی artifact معتبر legacy-v9 v1–v8؛ در صورت عدم بازیابی، آن lineage برای auto-upgrade بسته می‌ماند.
2. تعریف manifestهای معتبر فقط از source evidence مستقل و قابل hash.
3. طراحی verifier read-only و canonical inventory؛ اجرای آن فقط روی backup/fixture مجاز.
4. تعریف backup/restore و failure injection در fixtureهای موقت.
5. طراحی ابزار recovery مستقل با approval binding.
6. اجرای recovery فقط با مجوز صریح، روی نسخهٔ backup/working copy؛ هرگز روی DB عملیاتی برای آزمایش.
7. پس از recovery، اتصال به Runner فقط از طریق lineage/recovery contract صریح و بدون جعل تاریخچه.

این Gateها مجوز پیاده‌سازی نیستند و هیچ‌یک از milestones اجرایی DB-DES-031 یا تصمیمات DB-DES-029 را خودکار فعال نمی‌کنند.

## 14. وضعیت و مرزبندی

- DB-DES-034 صرفاً قرارداد طراحی است.
- هیچ کد، Runner، Migration، ORM، Trigger، schema، داده، history، approval یا دیتابیس تغییر نکرد.
- هیچ تست، اسکریپت، برنامه یا فرمانی اجرا نشد.
- هیچ دیتابیس عملیاتی باز یا بررسی نشد.
- Stage 7، `reply.md` و `zErrors.md` دست‌نخورده ماندند.
- Task 033 همچنان 6/8 (75%) و شاخص وزنی Database همچنان 65% است؛ DB-DES-034 هیچ‌یک از معیارهای Workbook acceptance را نمی‌بندد.
- Milestone C و هر recovery اجرایی همچنان فاقد مجوز پیاده‌سازی‌اند.

## 15. تأیید GitHub

- Commit ایجاد سند: `049689f7205654d5ff63b4a60e8033e4092636e4`.
- Commit ثبت تأیید و metadata: `a58c8e1497d831e7ae77cabbe52a5cbb0b5f5a31`.
- Blob SHA نهایی تأییدشده: `0cffab1ff3832076aaa5bb61cd7ea7c1a14e85a7`.
