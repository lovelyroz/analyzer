# DB-DES-031 — قرارداد حداقلی مرز تراکنش Runner و ماتریس Fixtureهای آزمون

تاریخ: 2026-12-09  
وضعیت: DESIGN ONLY — بدون مجوز پیاده‌سازی  
محدوده: MigrationRunner، transaction boundary، lineage validation و آزمون‌های SQLite موقت  
مراجع: DB-DES-024 تا DB-DES-030

## 1. هدف و دامنه

این سند کوچک‌ترین گام مستقل و قابل‌آزمون برای تبدیل قرارداد DB-DES-029/030 به طراحی اجرایی را تعریف می‌کند. هدف، اثبات یک transaction boundary واحد میان DDL/DML یک Migration و درج ردیف `schema_migrations` است؛ بدون آنکه در این مرحله Migrationهای موجود، ORM، Triggerها یا دیتابیس عملیاتی تغییر کنند.

این سند فقط قرارداد و طرح آزمون است. ایجاد فایل آزمون، تغییر Runner، اجرای تست یا Migration و تغییر دیتابیس نیازمند مجوز اجرایی جداگانه است.

## 2. شواهد موجود در سورس

بررسی نسخهٔ فعلی `src/migrations/runner.py` با blob SHA برابر `d131ab913d2e88dfed4eae95479ed54715d0c9d2`:

1. `Migration.apply` فعلی از نوع `Callable[[Engine], None]` است.
2. `MigrationRunner.upgrade` هر Migration را با Engine اجرا می‌کند و سپس درج history را در یک `engine.begin()` جداگانه انجام می‌دهد.
3. `_add_column_if_missing` خودش `engine.begin()` باز می‌کند؛ در نتیجه حتی یک Migration واحد ممکن است چند commit مستقل داشته باشد.
4. `_apply_canonical_value_conversion_policy` افزودن ستون را از مسیر helper و ساخت Triggerها را در transaction دیگری انجام می‌دهد.
5. `_apply_baseline` از `Base.metadata.create_all(bind=engine)` استفاده می‌کند و اتصال را از Runner دریافت نمی‌کند.
6. `_apply_shared_bank_template_scope` از raw DBAPI connection استفاده می‌کند، transaction را خودش مدیریت می‌کند و در مسیر خطا شکست restoration مربوط به PRAGMA را نادیده می‌گیرد.
7. Runner تاریخچهٔ کامل مرتب‌شده را اعتبارسنجی نمی‌کند: تکیه بر `MAX(version)` و کنترل نام‌های ثبت‌شدهٔ v10 به بعد برای کشف همهٔ gapها، prefix نامعتبر یا نسخهٔ گم‌شده کافی نیست.
8. آزمون‌های موجود مرتبط عبارت‌اند از `test_stage1_database_integrity.py` و `test_migration_12_constraints.py`. اولی clean install تا v17 و چند مسیر legacy را پوشش می‌دهد؛ دومی رفتار Migration 12 را روی SQLite موقت بررسی می‌کند. آزمون مستقل Runner transaction/history و هویت اتصال در فهرست فعلی دیده نشد.

## 3. کوچک‌ترین قرارداد API پیشنهادی

### 3.1 جداسازی API جدید از Migrationهای قدیمی

- API جدید Migration باید یک SQLAlchemy `Connection` و یک context تغییرناپذیر دریافت کند.
- context حداقل شامل `logical_migration_id`، `lineage_id`، `physical_version`، `migration_name` و اطلاعات نسخهٔ schema/runner موردنیاز باشد.
- Migration جدید مجاز به `Engine.connect()`، `Engine.begin()`، گرفتن raw connection مستقل یا commit/rollback نیست.
- امضای فعلی Engine-based تا زمانی که تمام Migrationهای موجود مرحله‌ای منتقل نشده‌اند، باید به‌عنوان مسیر legacy صریح و قابل‌شناسایی باقی بماند؛ wrapper ظاهری که Engine را به Migration جدید بدهد، این قرارداد را برقرار نمی‌کند.
- هر Migration باید دقیقاً یک نوع اجرا داشته باشد: Connection-native یا Legacy Engine-bound. نوع اجرا باید در manifest صریح باشد و بر اساس introspection تابع حدس زده نشود.
- در مرحلهٔ نخست، مسیر Connection-native فقط برای یک migration آزمایشی/آینده قابل استفاده است؛ Runner نباید Migration قدیمی را به‌اشتباه atomic اعلام کند.

### 3.2 مرز واحد تراکنش

برای هر Migration جدید، ترتیب منطقی چنین است:

1. انتخاب lineage و اعتبارسنجی کامل history پیش از هر تغییر schema.
2. گرفتن یک اتصال از Engine.
3. تنظیم transaction mode و PRAGMAهای لازم روی همان DBAPI connection، پیش از آغاز transaction.
4. آغاز transaction واحد توسط Runner.
5. اجرای تمام inspectهای وابسته به همان snapshot، DDL، DML، backfill، index/trigger، postcondition و کنترل FK از همان Connection.
6. درج ردیف `schema_migrations` روی همان Connection و پیش از commit.
7. commit واحد توسط Runner.
8. بازیابی و تأیید PRAGMAهای موقت، در صورت استفاده؛ شکست restoration باید به‌عنوان خطای جدی گزارش و Connection invalidate/discard شود.

هیچ Migration حق ندارد transaction را commit کند یا transaction تو در تو/مستقل باز کند. درج history بیرون از transaction Migration ممنوع است.

### 3.3 آغاز تراکنش SQLite

- استفاده از manual `BEGIN` پراکنده در بدنهٔ Migration ممنوع است.
- روش دقیق transaction control هنوز باید با نسخه‌های پشتیبانی‌شدهٔ Python/sqlite3/SQLAlchemy در fixtureهای disposable اثبات شود.
- گزینهٔ بررسی‌شونده در DB-DES-030، کنترل صریح sqlite3 transaction mode به‌همراه SQLAlchemy `begin` event برای اجرای `BEGIN IMMEDIATE` است؛ این سند آن را بدون آزمون نسخه‌محور، تصمیم نهایی یا پیاده‌سازی‌شده تلقی نمی‌کند.
- این سازوکار باید migration-scoped باشد و نباید بدون بررسی اثر جانبی روی Engine مشترک برنامه به‌صورت global نصب شود.
- آزمون باید اثبات کند BEGIN دقیقاً یک‌بار اجرا شده، هیچ implicit BEGIN متعارضی رخ نداده و transaction واقعی پیش از اولین DDL/DML فعال بوده است.

### 3.4 PRAGMA foreign_keys

- تغییر `PRAGMA foreign_keys` تنها در صورت نیاز مستند و روی DBAPI connection متعلق به همان Migration مجاز است.
- تغییر باید پیش از شروع transaction انجام شود؛ تغییر آن در transaction فعال قابل اتکا نیست.
- مقدار اولیه، مقدار موقت، مرحلهٔ restore و نتیجهٔ read-back باید ثبت/قابل‌آزمون باشد.
- مسیر موفق و مسیر exception هر دو باید restore را اجرا کنند.
- اگر restore یا read-back شکست خورد، خطا نباید swallow شود؛ Connection باید invalidate/discard شود و Runner نباید آن را به pool سالم بازگرداند.
- fixture باید ثابت کند اتصال بعدی از pool، PRAGMA مورد انتظار را دارد و اتصال خراب reuse نشده است.

## 4. قرارداد lineage و history

### 4.1 دو lineage موجود

- Clean lineage: نسخه‌های 1 تا 17؛ continuation فیزیکی بعدی v18.
- Legacy-v9 lineage: تاریخچهٔ v1 تا v9 متعلق به شاخهٔ قدیمی؛ ادامهٔ شناخته‌شدهٔ فعلی تا v18؛ continuation فیزیکی بعدی v19.
- شناسهٔ منطقی Migration از شمارهٔ فیزیکی مستقل است.
- تاریخچهٔ legacy-v9 نباید با تاریخچهٔ clean ادغام یا بازشماری شود.

### 4.2 اعتبارسنجی کامل

پیش از اعمال هر Migration، Runner باید تمام ردیف‌های history را به‌ترتیب بخواند و با manifest همان lineage تطبیق دهد:

- نسخه‌ها باید prefix کامل و بدون gap از مسیر مورد انتظار باشند؛
- هر زوج `(version, name)` باید دقیقاً با manifest همان lineage تطبیق کند؛
- نسخهٔ تکراری، نسخهٔ اضافه، نام اشتباه، gap، ترتیب غیرمجاز یا ترکیب دو lineage باید fail-closed شود؛
- انتخاب lineage باید بر پایهٔ شواهد معتبر history باشد، نه فقط `MAX(version)`؛
- تاریخچهٔ خالی و baseline legacy باید مسیرهای مجزا و صریح داشته باشند؛
- هیچ ردیف history برای نسخه‌ای که عملیاتش انجام نشده است نباید درج شود.

### 4.3 وضعیت نامعلوم پس از قطع ارتباط

اگر نتیجهٔ commit برای Runner نامعلوم باشد، اجرای مجدد کور ممنوع است. Runner باید در اتصال تازه، history و postconditionهای همان migration را بررسی کند:

- history و postcondition هر دو حاضر و منطبق: migration اعمال‌شده تلقی می‌شود.
- هر دو غایب و schema در حالت قبل: retry فقط پس از اثبات وضعیت قبل مجاز است.
- یکی حاضر و دیگری غایب، یا schema مبهم/نیمه‌کاره: hard stop و نیازمند recovery مستند.
- درج دستی history، حذف shadow ناشناخته یا تکرار خودکار Migration ممنوع است.

## 5. معماری حداقلی پیاده‌سازی مرحله‌ای

### Milestone A — transaction harness مستقل

یک helper محدود و مستقل برای گرفتن Connection، آغاز transaction واحد، اجرای callback و commit/rollback طراحی شود. این milestone هنوز هیچ Migration production را تغییر نمی‌دهد. هدف آن اثبات API transaction روی نسخه‌های واقعی وابستگی‌هاست.

### Milestone B — Connection-native synthetic migration

در آزمون‌ها یک Migration مصنوعی و فقط برای fixture تعریف شود که:
- یک جدول یا ستون آزمایشی ایجاد کند؛
- یک ردیف داده درج کند؛
- postcondition را بررسی کند؛
- history row را در همان Connection درج کند.

این مسیر فقط برای اثبات رفتار harness و Runner آزمایشی است و نباید به‌عنوان اثبات atomicity Migrationهای فعلی گزارش شود.

### Milestone C — lineage validator مستقل

Validator باید ورودی history rows و manifest را بگیرد و بدون اتصال به دیتابیس، prefix کامل و خطاهای lineage را تشخیص دهد. تست‌های pure unit برای آن کافی‌اند؛ سپس همان validator روی fixtureهای SQLite اجرا می‌شود.

### Milestone D — اتصال Validator و harness به Runner

فقط پس از عبور A تا C، Runner می‌تواند مسیر اجرای Connection-native را برای migrationهای جدید فعال کند. اجرای Migrationهای legacy همچنان باید با وضعیت non-atomic مشخص باشد تا زمان انتقال واقعی.

### Milestone E — انتقال دسته‌ای Migrationهای قدیمی

هر Migration قدیمی به‌صورت جداگانه Connection-native شود؛ helperهای Engine-bound، metadata عملیات، raw DBAPI و transactionهای داخلی حذف/بازطراحی شوند. هر دسته باید آزمون regression و شکست‌میانی مخصوص داشته باشد. Migration بعدی تا بسته‌شدن قبلی منتقل نشود.

### Milestone F — فعال‌سازی ادعای atomicity و rebuild

فقط وقتی تمام Migrationهای مسیر منتخب Connection-native شده‌اند، Runner می‌تواند atomicity کامل را برای آن lineage اعلام کند. سپس rebuild executor طبق DB-DES-029 و manifestهای DB-DES-028 مجاز به اتصال خواهد بود.

## 6. ماتریس دقیق Fixtureهای آزمون

تمام fixtureها باید دیتابیس SQLite موقت و مستقل بسازند؛ هیچ fixture یا تستی نباید به `tehran_stock.db` یا مسیر عملیاتی برنامه متصل شود. برای آزمون pool/connection lifecycle از فایل SQLite موقت استفاده شود؛ برای آزمون‌های صرفاً منطقی می‌توان از in-memory استفاده کرد.

| شناسه | Fixture / حالت | تزریق رفتار | انتظار الزامی |
|---|---|---|---|
| F01 | empty clean DB | اجرای دو Migration مصنوعی متوالی | history prefix و schema/data هر دو کامل؛ نسخه نهایی دقیق |
| F02 | clean history prefix | history معتبر تا v17 | انتخاب clean lineage؛ continuation فقط از v18 |
| F03 | legacy-v9 prefix | history معتبر legacy تا v18 | انتخاب legacy lineage؛ continuation فقط از v19 |
| F04 | missing version | حذف یک نسخهٔ میانی از history | fail-closed پیش از هر DDL؛ schema بدون تغییر |
| F05 | wrong name | نام نادرست برای نسخهٔ موجود | fail-closed؛ بدون درج history یا تغییر schema |
| F06 | extra/future version | نسخهٔ خارج از manifest | fail-closed؛ بدون تفسیر مجدد lineage |
| F07 | mixed lineage | ترکیب نام‌های clean و legacy | fail-closed؛ عدم اجرای Migration بعدی |
| F08 | duplicate/out-of-order history | تزریق تاریخچهٔ ناسازگار در fixture | تشخیص conflict؛ هیچ عملیات schema |
| F09 | failure after DDL | exception پس از CREATE/ALTER و قبل از history | rollback هم‌زمان schema، data و history |
| F10 | failure after data copy | exception پس از درج/کپی داده و پیش از history | rollback کامل داده و schema |
| F11 | failure after history insert | exception پیش از commit پس از INSERT history | history و تغییر schema/data همگی rollback |
| F12 | commit success | Migration کامل | دقیقاً یک ردیف history با همان Connection و commit واحد |
| F13 | connection identity | ثبت DBAPI connection identity در callback، postcondition و history insert | تمام مراحل یک DBAPI connection واحد |
| F14 | BEGIN behavior | instrument کردن شروع تراکنش | یک BEGIN مورد انتظار؛ بدون BEGIN دوم/implicit متعارض |
| F15 | FK pragma success | خاموش/روشن‌کردن مجاز در fixture کنترل‌شده | تغییر پیش از transaction، restore و read-back موفق |
| F16 | FK pragma exception | exception داخل Migration | rollback و restore در مسیر خطا؛ خطای اصلی حفظ شود |
| F17 | FK restore failure | شبیه‌سازی شکست restore/read-back | خطا propagate شود؛ Connection invalidate/discard؛ reuse نشود |
| F18 | pool reuse | گرفتن اتصال بعد از F15/F16/F17 | هیچ PRAGMA تغییرکرده یا state transaction باقی نماند |
| F19 | FK postcondition | درج دادهٔ دارای FK نامعتبر در callback | failure قبل commit؛ هیچ history ثبت نشود |
| F20 | idempotent completed history | اجرای دوباره پس از موفقیت | هیچ اجرای تکراری؛ version unchanged |
| F21 | ambiguous restart state | شبیه‌سازی history/schema ناسازگار پس از قطع ارتباط | hard stop؛ نه retry خودکار و نه history patch |
| F22 | legacy migration boundary | اجرای مسیر Engine-bound قدیمی در harness | مسیر با برچسب legacy/non-atomic؛ عدم ادعای atomicity |
| F23 | metadata binding | create_all/inspect در مسیر جدید | همه عملیات به Connection داده‌شده bind شوند؛ Engine جدید ساخته نشود |
| F24 | SQLite version behavior | اجرای آزمون transaction contract روی نسخهٔ SQLite واقعی پشتیبانی‌شده | رفتار transaction/DDL ثبت و با نسخهٔ اعلام‌شده منطبق باشد |

## 7. سناریوهای خاص که نباید با یکدیگر خلط شوند

1. موفقیت synthetic migration در F01/F12 فقط harness را اثبات می‌کند؛ atomicity Migrationهای موجود را اثبات نمی‌کند.
2. آزمون failure پس از DDL در SQLite باید روی نسخهٔ واقعی اجرا شود؛ فرض transactional بودن همهٔ DDLها بدون fixture ممنوع است.
3. تست PRAGMA با in-memory connection جایگزین تست pool lifecycle روی فایل موقت نیست.
4. تست lineage validator به‌تنهایی جایگزین اجرای آن روی history واقعی هر دو lineage نیست.
5. آزمون مسیر clean نباید fixture legacy را با patch کردن صرفاً `MAX(version)` شبیه‌سازی کند؛ تمام ردیف‌های prefix و نام‌های واقعی باید در fixture حضور داشته باشند.
6. هیچ تستی حق ندارد با دستکاری تاریخچهٔ دیتابیس عملیاتی اجرا شود.

## 8. معیارهای پذیرش اجرایی

- M31-01: امضای Connection-native و immutable context دقیق و بدون ابهام تعریف شده باشد.
- M31-02: مرز transaction فقط یک مالک (Runner) داشته باشد.
- M31-03: یک DBAPI connection برای Migration، postcondition و history insert اثبات شود.
- M31-04: DDL، DML و history insert در failure injection واحد rollback شوند.
- M31-05: transaction begin روی نسخه‌های پشتیبانی‌شدهٔ Python/sqlite3/SQLAlchemy اثبات شود.
- M31-06: PRAGMA lifecycle در success و exception و pool reuse ایمن باشد.
- M31-07: validator همهٔ prefixهای clean و legacy را با زوج‌های مرتب version/name بررسی کند.
- M31-08: تمام حالت‌های gap، wrong name، mixed lineage، extra version و duplicate fail-closed شوند.
- M31-09: وضعیت commit نامعلوم بدون retry یا history patch کور مدیریت شود.
- M31-10: migrationهای Engine-bound صریحاً legacy/non-atomic باقی بمانند تا انتقال واقعی هرکدام تکمیل شود.
- M31-11: آزمون‌های production path فقط روی SQLite موقت اجرا شوند.
- M31-12: هیچ ادعای atomicity برای کل lineage تا انتقال همهٔ Migrationهای آن صادر نشود.

## 9. موارد خارج از دامنه

- هیچ تغییر در `src/migrations/runner.py` یا Migrationهای موجود.
- هیچ ORM، Trigger، DDL production یا migration version جدید.
- هیچ rebuild مربوط به TemplateHeaderBinding/TemplateColumnSlot.
- هیچ seed، approval، data backfill یا تغییر دیتابیس عملیاتی.
- هیچ تغییر در Stage 7، `reply.md` یا `zErrors.md`.
- هیچ اجرای تست، اسکریپت یا فرمان برنامه‌ای در این مرحله.

## 10. نتیجه و قدم بعدی

این سند کوچک‌ترین قرارداد آزمون‌پذیر برای Runner را مشخص می‌کند و وابستگی‌ها را به شش milestone جدا می‌کند. گام اجرایی بعدی، در صورت صدور مجوز، فقط Milestone A و B است: ساخت transaction harness و synthetic migration روی SQLite موقت، همراه با fixtureهای F09 تا F18. این کار نباید Migrationهای production یا دیتابیس عملیاتی را تغییر دهد.

تا پیش از مجوز، وضعیت همچنان DESIGN ONLY است و هیچ Task اجرایی یا درصد پیشرفت Workbook/Database بر اساس این سند بسته نمی‌شود.
