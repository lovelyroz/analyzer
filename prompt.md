ادامهٔ کار مقایسهٔ ساختار دیتابیس نسخه‌های ۱ تا ۸.

مشکل دسترسی به منبع تاریخی را با درخواست فایل از کاربر حل نکن. منبع تاریخی در تاریخچهٔ Git مخزن موجود است.

**Commit مرجع:**
`5c0608e5e06dd6934c4fdb2196160ccfc39faa87`

### روش دسترسی

استفاده از Git فقط برای خواندن مجاز است. هیچ دستور تغییردهندهٔ وضعیت Git اجرا نکن.

ابتدا بررسی کن commit در مخزن محلی موجود است:

```powershell
git cat-file -e 5c0608e5e06dd6934c4fdb2196160ccfc39faa87^{commit}
```

سپس فایل‌های تاریخی را با `git show` از همان commit بخوان؛ به‌خصوص:

- `src/migrations/runner.py`
- `src/core/database.py`
- تمام فایل‌های `src/models/` که runner تاریخی import می‌کند.

فایل‌های اصلی موردنیاز در این commit عبارت‌اند از:

- `src/models/audit.py`
- `src/models/entity.py`
- `src/models/forecast.py`
- `src/models/fx.py`
- `src/models/market.py`
- `src/models/normalized.py`
- `src/models/normalized_provenance.py`
- `src/models/period.py`
- `src/models/report.py`
- `src/models/share_action.py`

اگر commit در مخزن محلی موجود نبود، متوقف شو و گزارش بده؛ از مدل‌های فعلی baseline نساز و چیزی را حدس نزن.

### وظیفه

1. comparator فعلی را اصلاح کن تا baseline کاملاً مستقل و منجمد از commit تاریخی بالا ساخته شود.
2. هیچ import یا وابستگی‌ای به ORM مدل‌های فعلی یا migration runner فعلی در مسیر ساخت baseline باقی نماند.
3. migrationهای ۱ تا ۸ را دقیقاً مطابق کد تاریخی بازسازی کن.
4. migrationهای ۹ تا ۱۱ مطلقاً نباید وارد baseline شوند.
5. مقایسهٔ ساختار دیتابیس واقعی با baseline باید فقط خواندنی باشد؛ دیتابیس واقعی با `mode=ro` و `PRAGMA query_only=ON` باز شود و baseline فقط در حافظه ساخته شود.
6. مقایسه شامل جدول‌ها، ستون‌ها، نوع داده، nullability، کلیدهای اصلی و خارجی، indexها، unique و partial indexها، triggerها و viewها باشد.
7. هیچ مقدار مالی یا محتوای رکوردهای مالی را چاپ یا گزارش نکن.

### محدودیت‌ها

- هیچ migration روی دیتابیس واقعی اجرا نکن.
- هیچ فایل دیتابیس یا backup را تغییر نده.
- فایل‌های فعلی ORM و `src/migrations/runner.py` را تغییر نده.
- `WORKFLOW_RULES.md`، `reply.md`، `temp.md` و `zErrors.md` را تغییر نده.
- تست اجرا نکن.
- dependency نصب نکن.
- هیچ commit، push، checkout، reset، fetch یا تغییر وضعیت Git انجام نده.
- هیچ فایلی به GitHub ارسال نکن.

### خروجی

فقط این فایل‌ها را تغییر بده یا ایجاد کن:

- `src/scripts/compare_database_schema_v1_v8.py`
- یک reference مستقل و منجمد در مسیر مناسب زیر `src/migrations/`
- یک گزارش کوتاه در `database/reports/`

در گزارش دقیقاً مشخص کن:
- baseline از کدام commit ساخته شده است.
- چه فایل‌های تاریخی مبنای آن بوده‌اند.
- چطور مستقل بودن baseline از مدل‌ها و migrationهای فعلی تضمین شده است.
- تأیید کن دیتابیس واقعی فقط read-only باز شده است.
- دستور اجرای مالک پروژه را اعلام کن.

**نکته:** موفقیت مقایسه را ادعا نکن. فقط ابزار را آماده کن تا مالک پروژه آن را اجرا کند.