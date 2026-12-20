# DB-DES-057 — Existing Read-only Audit Script Applicability Review

تاریخ: 2026-12-21  
وضعیت: SOURCE-REVIEWED — EXISTING SCRIPT NOT APPLICABLE TO CURRENT OWNER SNAPSHOT  
دامنه: بررسی ایمنی و تناسب `src/scripts/audit_historical_v9_recovery_candidate.py` برای گام schema/invariant preflight  
مراجع: DB-DES-034، DB-DES-036، DB-DES-037، DB-DES-053، DB-DES-056

## 1. نتیجه اجرایی

اسکریپت موجود `audit_historical_v9_recovery_candidate.py` را نباید برای فایل فعلی `tehran_stock_backup.db` اجرا کرد. این اسکریپت یک audit محدود و قدیمی برای candidate مشخصی در مسیر staging و ledger تا historical-v9 v13 است؛ نه یک schema-only inventory عمومی برای backup فعلی مالک.

اجرای آن روی snapshot فعلی احتمالاً به دلیل مسیرها، fingerprintها یا ledger متفاوت متوقف می‌شود. تغییر hashهای ثابت یا pathها برای وادار کردن آن به اجرا مجاز نیست؛ چنین تغییری scope و اعتبار audit را عوض می‌کند.

## 2. Source facts that make it inapplicable

اسکریپت فعلی در master:
- hashهای ثابت برای working DB، main DB، backup قدیمی و candidate قدیمی دارد.
- مسیرهای ثابت staging روی D: و نام backup قدیمی hard-code شده‌اند.
- candidate را به ledger مشخص تاریخی-v9 فقط تا version 13 محدود می‌کند.
- فهرست ثابت REQUIRED_TABLES / REQUIRED_INDEXES / REQUIRED_TRIGGERS دارد که متعلق به همان candidate قدیمی است.
- محتوای داده را در snapshot مقایسه می‌کند و انتظارهای ثابت خاصی مانند 505 raw facts و metadata count دارد.
- مسیرهای ورودی آن با backup فعلی مالک و ledger تأییدشده تا v28 منطبق نیست.

بنابراین این script:
- ابزار generic inventory نیست؛
- فقط schema/catalog را گزارش نمی‌کند؛
- برای DB backup فعلی v28 طراحی/اعتبارسنجی نشده؛
- نباید با جایگزینی دستی hash/path/ledger به‌عنوان verifier فعلی معرفی شود.

## 3. Safety review

نکتهٔ مثبت: اتصال SQLite در `connect_ro` از URI `mode=ro` و `PRAGMA query_only=ON` استفاده می‌کند و اسکریپت هیچ DDL/DML یا migration اجرا نمی‌کند.

اما این به معنی مجاز بودن اجرای آن روی snapshot فعلی نیست:
- DB-DES-037 تصریح می‌کند `mode=ro` به‌تنهایی نبود sidecar در WAL را تضمین نمی‌کند.
- اسکریپت روی چهار فایل مختلف اتصال باز می‌کند و snapshot/WAL provenance و isolated directory contract مخصوص backup فعلی را اثبات نمی‌کند.
- hash checks، مسیرها و expected ledger آن به artifact قدیمی وابسته‌اند.
- `snapshot()` همهٔ ردیف‌های تمام جدول‌ها را می‌خواند؛ این یک inventory سبک schema-only نیست و ممکن است حجم/هزینه نامتناسب داشته باشد.

## 4. Decision

**DO NOT RUN** این اسکریپت روی:
- `D:\winprojects\analyzer\tehran_stock.db`
- `D:\winprojects\analyzer\tehran_stock_backup.db`
- یا هر candidate جدیدی که hash/ledger آن با constants فعلی یکی نیست.

**DO NOT**:
- hashها یا مسیرها را برای عبور از precondition عوض کنید؛
- ledger مورد انتظار را به v28 تغییر دهید؛
- فهرست trigger/index را از روی حدس تکمیل کنید؛
- این اسکریپت را به‌عنوان قبولی G2 یا Phase B تفسیر کنید.

## 5. Safe next implementation boundary

برای snapshot فعلی، مسیر درست یک ابزار مستقل و versioned برای Phase B است که فقط در صورت مجوز مستقل پیاده‌سازی می‌شود و باید قرارداد DB-DES-034/036/037 را رعایت کند:
1. ورودی فقط snapshot مستقل و provenance-confirmed باشد، نه live operational DB.
2. WAL/SHM state و سازگاری snapshot مشخص باشد؛ کپی ساده فایل اصلی به‌تنهایی کافی نیست.
3. محیط اجرا کنار source artifact امکان نوشتن نداشته باشد؛ sidecar/metadata mutation باعث BLOCKED شود.
4. capability preflight نسخه SQLite و PRAGMAهای پشتیبانی‌شده را ثبت کند.
5. فقط queryهای ثابت catalog و PRAGMAهای allowlist شده اجرا شوند.
6. raw SQL از `sqlite_schema`، index metadata، table/column/FK metadata و trigger/view dependencies capture شود.
7. `integrity_check` و `foreign_key_check` مستقل گزارش شوند.
8. schema inventory با source expectations مربوط به historical-v9 lineage و v28 مقایسه شود.
9. هیچ data repair، DDL/DML، migration، journal-mode change، checkpoint یا extension load مجاز نباشد.

این مرحله نیازمند Task/authorization مستقل برای Milestone B است؛ DB-DES-047 همچنان Phase B را NOT READY اعلام می‌کند. این سند به‌تنهایی مجوز پیاده‌سازی یا اجرای ابزار نیست.

## 6. Gate disposition and work performed

- Existing script applicability: REJECTED for current owner snapshot.
- G2: OPEN; migration map موجود است اما live schema evidence ندارد.
- Phase B: NOT READY; no implementation authorization inferred.
- Existing historical-v9 v28 forward-upgrade hold: unchanged.
- هیچ دیتابیس/backup باز یا بررسی نشد؛ هیچ command یا script اجرا نشد.
- هیچ code, migration, ORM, trigger, schema یا data تغییر نکرد.
- فقط source files از GitHub master خوانده شدند.
