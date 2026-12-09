# DB-DES-037 — بازبینی سازگاری فنی SQLite برای Read-only Verifier

**Status:** DESIGN REVIEW ONLY  
**Date:** 2026-12-09  
**Depends on:** DB-DES-034، DB-DES-035 و DB-DES-036  
**Scope:** بازبینی قرارداد read-only inventory و snapshot با اتکا به مستندات رسمی SQLite؛ بدون پیاده‌سازی یا دسترسی به دیتابیس پروژه.  
**Out of scope:** کدنویسی Verifier، ساخت fixture، بازکردن هر DB واقعی، Migration، Recovery و تغییر schema/data.

## 1. نتیجهٔ اجرایی

DB-DES-036 از نظر جهت‌گیری fail-closed درست است، اما پیش از تبدیل به قرارداد اجرایی باید پنج نکته را صریح‌تر کند:

1. `mode=ro` به‌تنهایی تضمین عدم ایجاد فایل جانبی در WAL نیست.
2. `immutable=1` یک ادعای قوی دربارهٔ تغییرناپذیری فایل است، نه یک گزینهٔ عمومی برای «read-only امن»؛ استفادهٔ نادرست می‌تواند نتیجهٔ نادرست یا SQLITE_CORRUPT بدهد.
3. `index_xinfo` به‌تنهایی expression و predicate یک partial index را بازسازی نمی‌کند؛ SQL خام `sqlite_schema` باید evidence اصلی این بخش بماند.
4. `table_list`، `table_xinfo` و برخی PRAGMAها به نسخهٔ SQLite وابسته‌اند؛ نبود قابلیت باید صریحاً به INDETERMINATE/BLOCKED منجر شود، نه inventory ناقصِ ظاهراً کامل.
5. virtual table و shadow table باید به‌عنوان یک مجموعهٔ ساختاری ویژه شناسایی شوند؛ صرف فهرست‌کردن نام جدول‌ها برای fingerprint کافی نیست.

هیچ‌یک از این موارد مجوز تغییر دامنهٔ Recovery یا ورود به Milestone E نیست.

## 2. WAL، read-only و snapshot identity

مستند رسمی SQLite می‌گوید از نسخهٔ 3.22.0 به بعد، WAL database در حالت read-only فقط در شرایط مشخص قابل بازشدن است: فایل‌های `-wal` و `-shm` موجود و خواندنی باشند، یا دایرکتوری اجازهٔ ساخت آن‌ها بدهد، یا اتصال با `immutable` باز شود. بنابراین `mode=ro` الزاماً به معنی «هیچ sidecar ساخته نمی‌شود» نیست.

**تصمیم پیشنهادی برای Verifier:**

- ورودی Phase B فقط یک snapshot مستقل و تثبیت‌شده باشد؛ فایل live برنامه ورودی مجاز نیست.
- مسیر ترجیحی، backup سازگار SQLite (مانند SQLite Online Backup API یا artifact معادلِ اثبات‌شده) است؛ کپی فایل اصلی به‌تنهایی در حضور WAL کافی نیست.
- اگر snapshot در WAL mode باقی مانده، Manifest باید دقیقاً تعیین کند که `-wal` و `-shm` جزو snapshot هستند یا backup به‌صورت سازگار materialize شده است. ترکیب فایل‌های متعلق به زمان‌های متفاوت ممنوع است.
- اجرای Verifier باید در محیط/دایرکتوری ایزوله‌ای باشد که امکان نوشتن کنار source را ندارد؛ وجود فایل جانبی تازه، تغییر metadata یا هر تغییر در source باید BLOCKED تلقی شود.
- `immutable=1` فقط وقتی مجاز است که provenance مستقل، تثبیت کامل snapshot و عدم تغییر هم‌زمان را ثابت کند. این گزینه نباید برای دور زدن خطای read-only یا WAL استفاده شود.
- hash ابتدا/انتها همچنان کنترل لازم است، اما جایگزین اثبات سازگاری snapshot و provenance فایل‌های WAL/SHM نیست.

منابع رسمی: SQLite WAL، بخش Read-Only Databases؛ SQLite URI، پارامترهای `mode=ro` و `immutable=1`.

## 3. نسخه و قابلیت‌های introspection

قرارداد باید قبل از جمع‌آوری inventory، نسخهٔ runtime SQLite و قابلیت‌های موردنیاز را ثبت کند. دست‌کم:

| قابلیت | ملاحظهٔ سازگاری | رفتار لازم در نبود قابلیت |
|---|---|---|
| `PRAGMA table_xinfo` | برای hidden/generated columns لازم است؛ جایگزین `table_info` ساده نیست | INDETERMINATE؛ کاهش خاموش به table_info ممنوع |
| `PRAGMA table_list` | از SQLite 3.37.0 در دسترس است؛ نوع‌های table/view/shadow/virtual و STRICT را گزارش می‌کند | اگر قرارداد به آن متکی است، INDETERMINATE |
| `PRAGMA index_list` | partial flag و origin را گزارش می‌کند | خروجی ناقص/ستون غیرمنتظره باید ثبت و طبق capability profile ارزیابی شود |
| `PRAGMA index_xinfo` | key و auxiliary columns، ترتیب، collation و expression marker را گزارش می‌کند | بدون آن، fingerprint کامل index صادر نشود |
| `PRAGMA foreign_key_list` | اجزای FK را گزارش می‌کند؛ enforcement state را به‌تنهایی ثابت نمی‌کند | inventory و وضعیت enforcement جدا ثبت شوند |

**قاعدهٔ نسخه‌بندی:** Verifier باید یک capability profile نسخه‌دار داشته باشد. هر PRAGMA با خروجی خالی یا نبودن ستون مورد انتظار نباید خودکار «بدون object» تفسیر شود. نسخهٔ SQLite، source ID/build fingerprint در صورت دسترس، compile options مرتبط و خروجی خام capability probes در Report ثبت شوند. خروجی PRAGMAها به‌عنوان قرارداد پایدار بین همهٔ نسخه‌ها فرض نشود.

## 4. Indexها: expression و partial

SQLite مستند می‌کند که `index_xinfo` برای expression index مقدار `cid=-2` و نام ستون NULL می‌دهد؛ `index_list` نیز partial بودن index را گزارش می‌کند. این metadata برای تشخیص وجود این ویژگی‌ها مفید است، اما متن expression یا شرط WHERE را کامل بازسازی نمی‌کند.

**الزام اصلاحی:**

- SQL اصلی هر index از `sqlite_schema.sql` حفظ شود.
- `index_list` و `index_xinfo` فقط metadata مکمل باشند.
- برای expression/partial index، canonicalizer فقط وقتی مجاز به fingerprint معنایی است که parser دقیق و versioned تمام expression/predicate را parse کند؛ در غیر این صورت raw SQL نگهداری و نتیجه INDETERMINATE باشد.
- regex normalization، حذف پرانتز/فاصله بدون parser، یا حدس معادل‌بودن expressionها ممنوع است.
- ترتیب key columns، DESC، collation و key-vs-auxiliary بودن حفظ شود.

## 5. Virtual tables و shadow tables

Virtual tableها با moduleهای ثبت‌شده در connection کار می‌کنند و عملیات SQL روی آن‌ها می‌تواند callbackهای module را اجرا کند. Shadow tables نیز ممکن است به پیاده‌سازی module وابسته باشند. در نتیجه، حتی query ظاهراً read-only روی virtual table ناشناخته نباید بدون ارزیابی module و اثرات جانبی مجاز فرض شود.

**سیاست محافظه‌کارانه:**

- وجود `CREATE VIRTUAL TABLE` در `sqlite_schema` باید به‌عنوان capability/extension dependency مستقل ثبت شود.
- نام module و SQL کامل virtual table ثبت شود؛ module ناشناخته یا loadable extension غیرقابل اثبات باعث INDETERMINATE/BLOCKED شود.
- `table_list` اگر در دسترس است، نوع `virtual` و `shadow` را ثبت کند؛ shadow tableها نباید به‌عنوان جدول business عادی fingerprint شوند.
- هیچ extension/module جدیدی برای «کامل کردن inventory» بارگذاری نشود.
- تا وقتی safe-read contract یک module مشخص تعریف نشده، هیچ query داده‌ای روی virtual table اجرا نشود؛ catalog capture خام به‌تنهایی می‌تواند ادامه یابد، اما EXACT_MATCH ممنوع است.

## 6. PRAGMA و مرز read-only

مستند SQLite تصریح می‌کند PRAGMAها extension اختصاصی SQLite هستند، برخی PRAGMAها side effect دارند و PRAGMA ناشناخته ممکن است بدون خطا نادیده گرفته شود. پس عبارت کلی «فقط PRAGMAهای read-only» کافی نیست.

- فهرست دقیق PRAGMAهای مجاز باید در کد Verifier ثابت و versioned باشد.
- نام PRAGMA و خروجی مورد انتظار باید از قبل شناخته شده باشد؛ موفقیت بی‌خطا به‌تنهایی اثبات اجرای PRAGMA موردنظر نیست.
- هیچ PRAGMA با assignment، هیچ `journal_mode` setter، `wal_checkpoint`، `optimize`، `incremental_vacuum` یا تغییر تنظیم connection/database در inventory مجاز نیست.
- فقط queryهای catalog/PRAGMAهای introspection صریحاً allowlist‌شده اجرا شوند.
- `foreign_key_check` و `integrity_check` به‌عنوان checks مجزا ثبت شوند؛ نبود خطا یا نبود ردیف باید طبق خروجی/نسخهٔ مورد انتظار تفسیر شود، نه از روی سکوت.

## 7. تغییرات پیشنهادی مشخص برای DB-DES-036

| بخش DB-DES-036 | تکمیل لازم |
|---|---|
| §2.2 | افزودن محدودیت WAL/SHM و خطر sidecar در mode=ro؛ تعریف immutable به‌عنوان حالت مشروط |
| §3.2 | افزودن capability preflight پیش از inventory؛ ثبت SQLite version/source/build |
| §4.1 | الزام SQL خام index/virtual table و ثبت table_list در صورت پشتیبانی |
| §4.2 | جلوگیری از canonical fingerprint برای expression/partial/virtual constructs بدون parser/module پشتیبانی‌شده |
| §4.3 | تعریف allowlist ثابت PRAGMA/query و رد unknown PRAGMA به‌عنوان قابلیت اثبات‌نشده |
| §8 | افزودن fixtureهای مستقل برای WAL sidecar، immutable روی منبع تغییرپذیر، SQLite قدیمی فاقد table_list، expression/partial index با predicate متفاوت، virtual table ناشناخته و shadow table |

این موارد باید در نسخهٔ بعدی قرارداد/fixture matrix لحاظ شوند؛ این بازبینی به‌تنهایی DB-DES-036 را تغییر نمی‌دهد.

## 8. مواردی که همچنان حل‌نشده می‌مانند

- روش استاندارد و قابل‌ممیزی ساخت snapshot برای فایل DB برنامه در Windows و در حضور WAL/SHM هنوز باید به یک پروتکل اجرایی مشخص تبدیل شود.
- محدودهٔ دقیق پشتیبانی SQLite runtime باید در policy پروژه تعیین شود؛ مستندات این بازبینی minimum version عمومی برای کل Verifier تعیین نمی‌کنند.
- parser قابل‌اعتماد برای تمام grammarهای SQLite یا همهٔ extensionها مفروض نیست؛ در نبود parser، fail-closed همان رفتار درست است.
- این سند هیچ ادعایی دربارهٔ وضعیت واقعی فایل عملیاتی `tehran_stock.db` ندارد؛ آن فایل باز یا بررسی نشده است.

## 9. مرزبندی و شواهد

- این سند فقط بازبینی طراحی مبتنی بر مستندات رسمی SQLite است.
- هیچ کد، تست، fixture، JSON Schema، Runner، Migration، ORM، Trigger، schema، history، داده یا دیتابیس تغییر نکرد.
- هیچ تست، اسکریپت، برنامه یا فرمانی اجرا نشد؛ هیچ دیتابیس عملیاتی باز یا بررسی نشد.
- Stage 7، `reply.md` و `zErrors.md` دست‌نخورده ماندند.
- Task 033 همچنان 6/8 (75%) و شاخص وزنی Database همچنان 65% است. هیچ معیار Workbook acceptance با این سند بسته نمی‌شود.
- Milestone A تا D و هر Recovery اجرایی همچنان نیازمند مجوز مستقل‌اند؛ Milestone E خارج از دامنه باقی می‌ماند.

## منابع رسمی

- SQLite Write-Ahead Logging: https://www.sqlite.org/wal.html
- SQLite URI Parameters: https://www.sqlite.org/uri.html
- SQLite PRAGMA documentation: https://www.sqlite.org/pragma.html
- SQLite Virtual Table Mechanism: https://www.sqlite.org/vtab.html
- SQLite Partial Indexes: https://www.sqlite.org/partialindex.html
