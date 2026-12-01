در مخزن `analyzer`، نتایج اجرای کامل pytest در تاریخ 2026-12-01 بررسی شده است:

`1858 passed, 156 failed in 2100.70s`

هدف: اصلاح تمام 156 شکست شناسایی‌شده، بدون تغییر قراردادهای فنی تأییدشده و بدون تضعیف محدودیت‌های دیتابیس.

### گروه A — Stage 6: تعداد 149 شکست

خطای غالب:
`ForecastRecord.__init__() got an unexpected keyword argument 'forecast_id'`

فایل مرجع قرارداد فعلی:
`src/forecast/schema.py`

در این قرارداد، `ForecastRecord` یک رکورد runtime است و `forecast_id` و `forecast_version` ندارد.

اقدامات:
1. تمام تست‌ها و helperهای ساخت `ForecastRecord` را بررسی کن.
2. fixtureها را با فیلدهای واقعی کلاس فعلی هماهنگ کن.
3. شناسهٔ دیتابیسی را وارد مدل runtime نکن.
4. هرجا تست قصد بررسی تفاوت نسخهٔ مدل را دارد، از `model_version` استفاده کن.
5. تست‌های duplicate و identity را بر اساس هویت واقعی رکورد بازبینی کن؛ صرف تفاوت شناسهٔ ساختگی نباید دو رکورد را متمایز کند.
6. منطق مورد آزمون، معیارهای ارزیابی، PIT، cutoff، سناریوها، quarantine و baseline pairing را تغییر نده.
7. تمام تست‌های Stage 6 مرتبط را بررسی کن، نه فقط تست‌هایی که در خروجی شکست خورده‌اند.

### گروه B — Market: تعداد 5 شکست

فایل‌های درگیر:
- `src/tests/test_ingestion_ohlc.py`
- `src/tests/test_market_history_query.py`
- `src/tests/test_stage8_market_service.py`

مشکل: محدودیت‌های فعلی `MarketDaily` درج تاریخ ناقص و رکورد تکراری شرکت/تاریخ جلالی را پیش از رسیدن به Query رد می‌کنند؛ اما بعضی تست‌های قدیمی انتظار دارند چنین داده‌هایی وارد شوند تا Query آن‌ها را تشخیص دهد.

اقدامات:
1. محدودیت‌های مدل و دیتابیس را حذف یا تضعیف نکن.
2. تست‌های مربوط به رکورد تکراری و دادهٔ قدیمی را با fixture مناسب و مستقل از schema جدید بازطراحی کن.
3. رفتار دفاعی Query در مواجهه با دادهٔ قدیمی/تکراری حفظ و قابل آزمون باقی بماند.
4. تست‌های عادی درج داده همچنان باید محدودیت‌های جدید را رعایت کنند.
5. هیچ تغییر غیرضروری در منطق تولیدی بازار انجام نده.

### گروه C — Migration: تعداد 2 شکست

فایل:
`src/tests/test_stage1_rules.py`

اقدامات:
1. تست ارتقای دیتابیس خالی را با زنجیرهٔ فعلی Migrationهای 1 تا 12 هماهنگ کن؛ انتظار نسخهٔ 7 دیگر معتبر نیست.
2. تست دیتابیس قدیمی ناقص را با پیش‌نیازهای واقعی Migration 9 و 10 تطبیق بده.
3. رفتار fail-closed در Migration 10 را حفظ کن؛ ساختار ناقص نباید به‌عنوان schema کامل پذیرفته شود.
4. ترتیب و نام Migrationها را تغییر نده.
5. هیچ Migration جدیدی اضافه نکن و Migrationهای موجود را بازنویسی نکن.

### محدودیت‌های اجرایی

- فقط تست‌ها و fixtureهای لازم را اصلاح کن؛ تغییر کد تولیدی فقط در صورت اثبات یک ایراد واقعی و ضروری مجاز است.
- `src/migrations/runner.py` را برای سبز کردن تست‌های قدیمی تضعیف نکن.
- هیچ تستی اجرا نکن؛ اجرای تست با من است.
- هیچ Migration یا تغییری روی دیتابیس واقعی، staging یا backup اجرا نکن.
- به دیتابیس‌ها و فایل‌های backup دست نزن.
- هیچ commit، push یا upload به GitHub انجام نده.
- `reply.md`، `zErrors.md` و `temp.md` را تغییر نده.
- `WORKFLOW_RULES.md` را تغییر نده.

### گزارش نهایی

در گزارش فقط این موارد را ارائه کن:
1. فایل‌های تغییرکرده و دلیل هر تغییر.
2. تعداد تست‌هایی که اصلاح شدند، تفکیک‌شده بر اساس سه گروه.
3. تست‌هایی که هنوز نیاز به تصمیم فنی دارند و علت آن.
4. هر تغییر احتمالی در کد تولیدی، همراه با دلیل و دامنهٔ اثر.
5. فرمان واحد pytest برای اجرای مجدد کل مجموعه.

هیچ تستی را صرفاً برای سبز شدن حذف یا skip نکن. هدف، سازگار کردن تست‌ها با قرارداد واقعی فعلی است، نه پنهان کردن ایرادها.


@
import sqlite3
from pathlib import Path

files = [
    Path("tehran_stock.db"),
    Path("tehran_stock_before_migration9_cleanup_20261118_152253.db"),
]

tables_to_count = [
    "schema_migrations",
    "companies",
    "financial_periods",
    "reports",
    "report_versions",
    "raw_financial_facts",
]

for path in files:
    print("\n" + "=" * 75)
    print("DATABASE:", path.name)
    print("=" * 75)

    uri = path.resolve().as_uri() + "?mode=ro"
    conn = sqlite3.connect(uri, uri=True)
    conn.execute("PRAGMA query_only=ON")

    print("INTEGRITY:", conn.execute("PRAGMA integrity_check").fetchone()[0])
    print("PAGE_COUNT:", conn.execute("PRAGMA page_count").fetchone()[0])
    print("FREELIST_COUNT:", conn.execute("PRAGMA freelist_count").fetchone()[0])

    tables = {
        row[0] for row in conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        )
    }

    print("\nMIGRATION LEDGER:")
    if "schema_migrations" in tables:
        for row in conn.execute(
            "SELECT version, name FROM schema_migrations ORDER BY version"
        ):
            print(row)
    else:
        print("NOT FOUND")

    print("\nROW COUNTS:")
    for table in tables_to_count:
        if table in tables:
            count = conn.execute(
                f'SELECT COUNT(*) FROM "{table}"'
            ).fetchone()[0]
            print(f"{table}: {count}")
        else:
            print(f"{table}: NOT FOUND")

    print("\nDATABASE TABLES:")
    print(", ".join(sorted(tables)))

    conn.close()
@ | & .\.venv\Scripts\python.exe -