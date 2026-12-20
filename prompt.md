# Stage 7 — Package 7: Valuation Result Boundary Completion

Repository: `lovelyroz/analyzer` | Branch: `master` | Date: 2026-12-20  
Official parent Task: **038 · S7-PLAN-004 — Final Valuation Engine Review (PARTIAL)**  
Supporting Task: **021 · S7-TEST-005 — OA1 tests (OPEN; status must not change)**

## مأموریت اجرایی

Package 6 بخشی از قرارداد خروجی را اصلاح کرده است: نوع `ValuationResult.current_price` با رفتار fail-closed همسو شده، helperهای محاسباتی در overflow خروجی non-finite نمی‌دهند، و `metadata.nav_per_share_received` نرمال‌سازی می‌شود. این اصلاحات را حفظ کن و از نوکاری/تکرار آن‌ها پرهیز کن.

اما گزارش Package 6 هنوز ماتریس کامل و قابل ردیابی برای تمام فیلدهای `ScenarioValuation` و `ValuationResult` ارائه نکرده است. Package 7 باید این شکاف را با ممیزی دقیق و در صورت وجود نقص مستقل، اصلاح محدود و regression ببندد. این ادامه Task 038 است؛ Task یا Wave رسمی جدید نساز.

## 1) مراجع و فایل‌های شروع

ابتدا بخوان:
1. `WORKFLOW_RULES.md`
2. `stage7/STAGE7_MASTER_WORKING_PACKET.md`
3. `stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md`
4. `stage7/STAGE7_WAVE_REPORT.md`
5. `07_Stage7_Valuation.md`

فایل‌های اصلی:
- `src/valuation/schema.py`
- `src/valuation/engine.py`
- `src/valuation/models.py`
- `src/valuation/service.py`
- `src/tests/test_stage7_valuation.py`
- `src/tests/test_stage789_service_interface.py`

اگر فایل دیگری لازم شد، قبل از بازکردن مسیر و دلیل را در ابتدای `reply.md` ثبت کن. از بازکردن گسترده و بی‌هدف فایل‌ها خودداری کن.

## 2) Workstream A — ماتریس کامل فیلدها

تمام فیلدهای هر دو dataclass را، بدون حذف حتی یک فیلد، بررسی کن:

- `ScenarioValuation`: `scenario_name`, `target_pe`, `eps_forecast`, `forward_pe`, `fair_value`, `upside_downside_pct`, `probability`, `flags`.
- `ValuationResult`: تمام فیلدهای تعریف‌شده در `schema.py`، از جمله scalarها، timestampها، فیلدهای Optional، collectionها و `metadata`.

برای هر فیلد مشخص کن:
1. نوع اعلام‌شده در schema و نوع واقعی مقدار ساخته‌شده؛
2. تابع/محل construction و منبع داده؛
3. رفتار None و مقادیر نامعتبر، در صورت کاربرد؛
4. امکان نشت NaN، +inf، -inf یا overflow برای فیلدهای عددی؛
5. مالکیت و استقلال collectionها؛ آیا تغییر ورودی یا نتیجهٔ دیگر می‌تواند خروجی را ناخواسته تغییر دهد؟
6. تست موجود دقیق که آن invariant را اثبات می‌کند؛ اگر تستی نیست، دقیقاً چه invariant پوشش داده نشده است.

برای `metadata` علاوه بر خود فیلد، کلیدهای واقعی تولیدشده توسط Engine را inventory کن و برای هر کلید نوع، منبع، قرارداد و آزمون را ثبت کن. کلیدهای شرطی/مسیرهای مختلف را هم پوشش بده.

## 3) Workstream B — مرزهای serialization و mutability

این موارد را با کد و تست موجود بررسی کن:
- `dataclasses.asdict` و تبدیل nested dataclassها؛
- حفظ نوع و مقدار datetimeها بدون ادعای JSON serialization مگر اینکه قرارداد فعلی صریحاً آن را تعریف کرده باشد؛
- رفتار collectionهای تو در تو در برابر mutation بعد از construction؛
- آیا دو نتیجهٔ مستقل، list/dict مشترک یا mutable state مشترک دارند؛
- آیا ورودی mutable مثل forecast assumptions یا option mappings پس از محاسبه می‌تواند metadata خروجی را تغییر دهد؛
- آیا serialization یا copy مسیر خروجی را به‌طور ناخواسته حذف، تغییر نوع یا تبدیل non-finite می‌کند.

تست موجود را دوباره ننویس. ابتدا آن را پیدا کن و فقط شکاف واقعی را هدف بگیر.

## 4) Workstream C — اصلاح محدود

- هر نقص اجرایی را با ورودی بازتولیدکننده مشخص کن.
- فقط اگر نقص مستقل و قابل اثبات است، کمترین اصلاح سازگار با قرارداد موجود را انجام بده و regression اضافه کن.
- نبود تست به‌تنهایی مجوز تغییر production code نیست.
- اگر collection mutable طبق قرارداد فعلی عمداً mutable است، آن را بدون مجوز به frozen/immutable تبدیل نکن؛ فقط aliasing ناخواسته را اصلاح کن.
- اصلاحات Package 6 را حذف یا تضعیف نکن:
  - `ValuationResult.current_price: Optional[float]`
  - overflow guards در helperهای موجود
  - `metadata.nav_per_share_received` از مسیر `_finite_or_none`

## 5) محدودیت‌های مالی و معماری

1. فرمول‌ها، thresholdها، وزن‌ها، precision، rounding، Target P/E، benchmark policy و معنای خروجی را تغییر نده.
2. Industry P/E را وارد مسیر فعال valuation یا relative assessment نکن.
3. ادعای PIT/full PIT یا provenance تاریخی جدید ایجاد نکن.
4. Tasks 022/023/024/027 را پیاده‌سازی نکن؛ EPS mapping، Historical P/E selector یا latest-complete fallback نساز.
5. برای OD-03 دادهٔ vintage، calibration یا تاریخ مؤثر جعلی نساز.
6. برای OD-05 coordinator/UI/Session ownership جدید نساز.
7. Task/AC/dependency/status را تغییر نده؛ Task 038 همچنان PARTIAL و Task 021 همچنان OPEN است.
8. `stage7/STAGE7_MASTER_WORKING_PACKET.md` و `WORKFLOW_RULES.md` را تغییر نده.
9. DB، schema پایگاه‌داده، migration یا operational data را تغییر نده. منظور از schema در این مأموریت فقط dataclassهای valuation است؛ تغییر آن‌ها فقط برای رفع نقص اثبات‌شده و در محدوده قرارداد مجاز است.
10. تست اجرا نکن؛ مالک تست‌ها را اجرا می‌کند.
11. Git command، commit، push، merge یا branch operation اجرا نکن.
12. Mock یا interface test را production E2E معرفی نکن.
13. Refactor ظاهری، تغییر نام غیرضروری یا assertion مالی ضعیف‌تر انجام نده.

## 6) تحویل

- تغییرات code/test را در working tree آماده کن؛ اگر امکان نوشتن نداری، diff کامل و قابل اعمال ارائه بده.
- `reply.md` را به‌روزرسانی کن و تاریخچهٔ قبلی را حفظ کن؛ گزارش جدید را به‌صورت بخش مستقل Package 7 اضافه کن.
- اگر code/test تغییر کرد، خلاصهٔ factual با عنوان **Package 7 — Valuation Result Boundary Completion (Task 038 continuation)** به Completed Work در `stage7/STAGE7_WAVE_REPORT.md` اضافه کن.
- بخش Active Work Package را برای Package 7 نگه دار؛ reset موج یا تغییر Wave Plan لازم نیست.
- هیچ PASS ادعا نکن. فرمان‌های دقیق PowerShell را برای مالک بنویس.

## 7) قالب گزارش الزامی

**A — Scope/status:** وضعیت رسمی Task 038 و 021 از Master Packet، قبل/بعد، و فهرست فایل‌های بررسی‌شده.

**B — Complete field matrix:** یک ردیف برای تک‌تک فیلدهای هر دو dataclass؛ هیچ فیلدی جا نیفتد. ستون‌ها: field، declared type، runtime source/construction، None/non-finite behavior، mutability/aliasing، existing test، finding/action.

**C — Metadata inventory:** تمام کلیدهای metadata که در مسیرهای فعلی تولید می‌شوند؛ منبع، type، شرط تولید، قرارداد و تست.

**D — Serialization/mutability findings:** نتایج واقعی برای asdict، datetime، nested collections، cross-result aliasing و ورودی‌های mutable.

**E — Defects and regression:** ورودی بازتولیدکننده، نقص، fix، تست جدید، و علت عدم تکرار تست‌های موجود.

**F — Owner verification:** فرمان‌های دقیق PowerShell برای تست‌های تغییرکرده و تست‌های مکمل؛ صریحاً بنویس Agent اجرا نکرده است.

**G — Change control/residual blockers:** تأیید عدم تغییر Task/AC/status، Master Packet، WORKFLOW_RULES، سیاست مالی، DB/migration و Git؛ سپس dependencyهای حل‌نشده را بدون پیشنهاد دور زدن gateها ثبت کن.

## معیار موفقیت

تحویل فقط وقتی کامل است که:
- ماتریس تمام فیلدها کامل باشد؛
- metadata inventory با مسیرهای construction تطبیق داشته باشد؛
- تست‌ها به invariantهای واقعی ارجاع دهند؛
- هر defect اصلاح‌شده regression داشته باشد؛
- اصلاحات Package 6 حفظ شده باشند؛
- هیچ policy یا Task رسمی تغییر نکرده باشد.

گزارش کلی یا عبارت «مشکلی پیدا نشد» بدون ماتریس کامل قابل قبول نیست.

---

## کارهای مالک
1. diffهای code/test را بررسی و در صورت تأیید اعمال کن.
2. تست‌های پیشنهادی را خودت اجرا کن.
3. خروجی واقعی تست‌ها و گزارش Package 7 را برای reconciliation بفرست.
