# Stage 7 — Package 6: Valuation Result Contract Audit

Repository: `lovelyroz/analyzer` | Branch: `master` | Date: 2026-12-20  
Official parent Task: **038 · S7-PLAN-004 — Final Valuation Engine Review (PARTIAL)**  
Supporting Task: **021 · S7-TEST-005 — OA1 tests (OPEN; status must not change)**

## بلوک Agent — مأموریت اجرایی

Package 5 نقص نشت مقدار نامعتبر `current_price` به `ValuationResult` را اصلاح کرد؛ مالک تغییرات را اعمال و دو مجموعه تست متمرکز را اجرا کرد. اکنون یک ممیزی field-by-field از قرارداد خروجی Valuation انجام بده. هدف، اثبات صحت type، finite بودن فیلدهای عددی، رفتار None، عدم alias شدن داده mutable و سازگاری representation با schema موجود است. این کار ادامهٔ Task 038 است، نه Task یا Wave جدید.

### 1) مراجع الزامی
ابتدا بخوان:
1. `WORKFLOW_RULES.md`
2. `stage7/STAGE7_MASTER_WORKING_PACKET.md`
3. `stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md`
4. `stage7/STAGE7_WAVE_REPORT.md`
5. `07_Stage7_Valuation.md`

Master Packet و Rule Register مقدم‌اند. در تعارض، از scope خارج نشو و تعارض را گزارش کن.

### 2) فایل‌های اولیهٔ مجاز
**Core**
- `src/valuation/schema.py` — schema فیلدهای `ValuationResult` و `ScenarioValuation`.
- `src/valuation/engine.py` — مسیرهای construction و assignment خروجی.
- `src/valuation/models.py` — helperهای تولید/normalize مقادیر خروجی.

**Regression**
- `src/tests/test_stage7_valuation.py` — finite-output، serialization، deterministic result، nested collection و aliasing.
- `src/tests/test_stage789_service_interface.py` — سازگاری handoff موجود.

اگر فایل دیگری لازم شد، پیش از بازکردن، مسیر و دلیل فنی را در ابتدای `reply.md` ثبت کن. این مجوز فقط برای خواندن است؛ تغییر خارج از scope مجاز نیست.

### 3) Workstream A — بررسی همهٔ فیلدهای خروجی
تمام فیلدهای `ValuationResult` و `ScenarioValuation` را از schema تا محل construction بررسی کن. برای هر فیلد ثبت کن:
- source و تابع سازنده؛
- نوع واقعی و سازگاری با schema؛
- رفتار None، NaN، ±inf، overflow و malformed input، در صورت کاربرد؛
- امکان نشت non-finite به هر فیلد عددی؛
- استقلال list/dict/metadata از ورودی mutable یا state داخلی؛
- سازگاری با representation پایدار موجود، با رعایت قرارداد datetime.

`current_price` و اصلاح Package 5 را به‌طور خاص در تمام مسیرها بررسی کن؛ fix قبلی نباید حذف یا تضعیف شود.

### 4) Workstream B — کیفیت regression
- helper فعلی `_assert_all_p5_outputs_finite_or_none` را بررسی کن. آیا همهٔ فیلدهای عددی عمومی، از جمله `current_price`، فیلدهای عددی nested و mapping values را پوشش می‌دهد؟
- تست‌های موجود dataclasses.asdict، serialization، determinism و aliasing را بررسی کن؛ تست تکراری نساز.
- اگر invariant مهمی پوشش ندارد، regression deterministic و هدفمند اضافه کن.
- اگر نقص اجرایی قطعی و قابل بازتولید است، کمترین fix سازگار با قرارداد موجود را انجام بده و تستی اضافه کن که پیش از fix شکست می‌خورد.
- نبود تست به‌تنهایی مجوز تغییر production code نیست.
- اگر نقصی نیست، کد تولیدی را تغییر نده و ماتریس کامل را تحویل بده.

### 5) تغییرات مجاز
فقط اصلاح نقص قطعی در این موارد:
- خروجی عددی non-finite یا نوع ناسازگار با schema؛
- mutable aliasing قابل بازتولید؛
- serialization/representation در صورت نقض قرارداد موجود؛
- regression test مربوط به موارد فوق.

### 6) محدودیت‌های سخت
1. فرمول، threshold، وزن، precision، rounding، Target P/E، benchmark policy یا معنای خروجی را تغییر نده.
2. Industry P/E را وارد مسیر فعال valuation/relative assessment نکن.
3. ادعای PIT/full PIT یا provenance تاریخی جدید ایجاد نکن.
4. Tasks 022/023/024/027 را پیاده‌سازی نکن؛ EPS mapping، historical P/E، candidate selector یا latest-complete fallback نساز.
5. برای OD-03 evidence/vintage/calibration یا تاریخ مؤثر جعلی نساز.
6. برای OD-05 coordinator/UI/Session ownership جدید نساز.
7. Task/AC/dependency/status را تغییر نده؛ 038 همچنان PARTIAL و 021 همچنان OPEN است.
8. `stage7/STAGE7_MASTER_WORKING_PACKET.md` و `WORKFLOW_RULES.md` را تغییر نده.
9. DB، schema، migration یا operational data را تغییر نده.
10. تست اجرا نکن؛ مالک تست‌ها را اجرا می‌کند.
11. Git command، commit، push، merge یا branch operation اجرا نکن.
12. Mock را production E2E معرفی نکن.
13. Refactor ظاهری انجام نده و assertionهای مالی را تضعیف نکن.

### 7) تحویل و مستندسازی
- تغییرات کد/تست را در working tree آماده کن؛ اگر امکان نوشتن نداری، diff کامل و قابل اعمال بده. مالک تغییرات را اعمال می‌کند.
- `reply.md` را با گزارش کامل Package 6 به‌روز کن و history قبلی را حفظ کن.
- اگر کد یا تست تغییر کرد، خلاصه factual با عنوان **Package 6 / continuation of Task 038** به Completed Waves در `stage7/STAGE7_WAVE_REPORT.md` اضافه کن.
- Wave Plan را تغییر نده مگر gate رسمی واقعاً تغییر کرده باشد؛ این بسته مجوز تغییر gate نیست.
- هیچ PASS ادعا نکن. فرمان‌های دقیق PowerShell را برای مالک بنویس.

### 8) قالب گزارش الزامی
**Task 1 — Scope and status:** وضعیت قبل/بعد Task 038 و 021 (بدون تغییر)، فایل‌های بررسی‌شده و دلیل فایل اضافی.

**Task 2 — Output field matrix:** برای تک‌تک فیلدهای schema، field، source/function، expected type، finite/None behavior، aliasing، existing test و finding/action.

**Task 3 — Defects and code changes:** ورودی بازتولیدکننده، نقص، fix، سازگاری با قرارداد، فایل/تابع.

**Task 4 — Regression and owner commands:** نام تست‌ها، invariant، تست‌های موجود مکمل و فرمان دقیق PowerShell.

**Task 5 — Residual blockers:** فقط اثر واقعی dependencyهای حل‌نشده؛ بدون ساختن راه‌حل یا داده.

**Task 6 — Change control:** تأیید کن Task/AC/status، Master Packet، WORKFLOW_RULES، formula/policy، DB/schema/migration و Git تغییر نکرده و Agent تست اجرا نکرده است.

### معیار موفقیت
یا نقص واقعی با fix و regression برطرف شود، یا ماتریس کامل نشان دهد تمام فیلدها به construction path و تست/قرارداد مشخص وصل‌اند و هیچ اصلاح مستقلی باقی نمانده است. گزارش کلی بدون ماتریس کامل پذیرفته نیست.

---

## بلوک User — کارهای مالک
1. تغییرات پیشنهادی Agent را بررسی و در صورت تأیید اعمال کن.
2. تست‌های پیشنهادی Agent را خودت اجرا کن.
3. خروجی تست‌ها و `reply.md` نهایی را برای reconciliation بفرست.

**خروجی مورد انتظار:** ممیزی اجرایی و کامل قرارداد خروجی Valuation، با اصلاح محدود و regression در صورت اثبات نقص؛ بدون تغییر سیاست مالی یا وضعیت رسمی Taskها.
