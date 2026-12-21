# Stage 7 — Package 8 Evidence Completion & Reconciliation

Repository: `lovelyroz/analyzer`  
Branch: `master`  
Parent Task: `038 · S7-PLAN-004 — PARTIAL`  
Supporting Task: `021 · S7-TEST-005 — OPEN`  
Mission: ادامه و تکمیل Package 8؛ بدون ایجاد Task، AC یا Wave جدید.

## 1. هدف مأموریت

Package 8 گزارش بررسی metadata، test traceability و aliasing را ارائه کرده و یک regression test نیز اضافه کرده است:

`test_p8_result_collections_and_caller_inputs_do_not_alias`

اما گزارش فعلی هنوز تمام معیارهای پذیرش Package 8 را به‌صورت قابل راستی‌آزمایی پوشش نمی‌دهد.

این مأموریت باید:
1. inventory کامل و بازگشتی metadata را تکمیل کند.
2. ماتریس فیلدهای dataclassها را به‌صورت تک‌فیلدی تکمیل کند.
3. ماتریس دقیق test-to-invariant را با نام واقعی توابع تست ارائه کند.
4. ادعاهای aliasing و serialization را مجدداً از روی کد و تست اثبات کند.
5. تناقض وضعیت Package 8 در اسناد اجرایی را رفع کند.
6. فقط در صورت اثبات نقص واقعی، اصلاح محدود کد یا تست انجام دهد.

## 2. فایل‌های مرجع

ابتدا این فایل‌ها را بخوان:

- `WORKFLOW_RULES.md`
- `stage7/STAGE7_MASTER_WORKING_PACKET.md`
- `stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md`
- `stage7/STAGE7_WAVE_REPORT.md`
- `07_Stage7_Valuation.md`
- `prompt.md`
- `reply.md`

فایل‌های فنی مجاز برای شروع:

- `src/valuation/schema.py`
- `src/valuation/engine.py`
- `src/valuation/models.py`
- `src/valuation/service.py`
- `src/valuation/parameters.py`
- `src/tests/test_stage7_valuation.py`
- `src/tests/test_stage789_service_interface.py`

اگر فایل دیگری لازم شد، مسیر دقیق و دلیل فنی آن را پیش از بازکردن در ابتدای گزارش ثبت کن.

از جست‌وجوی سراسری و بازکردن نامحدود فایل‌ها خودداری کن.

## 3. Task A — وضعیت و اصلاحات قبلی

وضعیت Task 038 و Task 021 را مستقیماً از Master Packet استخراج کن.

وضعیت رسمی را تغییر نده.

وجود این اصلاحات را در کد جاری بررسی کن و حفظ کن:

- `ValuationResult.current_price: Optional[float]`
- finite guard در `calculate_forward_pe`
- finite guard در `calculate_forward_pe_fair_value`
- finite guard در `calculate_margin_of_safety`
- نرمال‌سازی `metadata["nav_per_share_received"]` با `_finite_or_none`
- اصلاح Package 5 برای `current_price=_finite_or_none(current_price)`

نتایج تاریخی مالک را فقط با انتساب درست ثبت کن:

Package 5:
- valuation: 148 passed in 2.25s
- service-interface: 5 passed in 1.99s

Package 6:
- valuation: 152 passed in 5.74s
- service-interface: 5 passed in 1.93s

Package 8:
- یک regression test جدید گزارش شده است.
- هیچ نتیجهٔ تست موفقی برای Package 8 از طرف مالک ارائه نشده است.
- اجرای تست توسط Agent ممنوع است.

نتایج Package 5، Package 6 و Package 8 را با هم ادغام نکن.

## 4. Task B — Complete Runtime Metadata Inventory

تمام مسیرهای تولید `ValuationResult.metadata` را در Engine و Service از ابتدا تا انتها بررسی کن.

برای هر container و leaf path یک ردیف مستقل ثبت کن.

حداقل موارد زیر را بررسی کن:

- `parameter_selection`
- `parameter_consumption`
- `scenario_dependency`
- `benchmark_input_provenance`
- `benchmark_input_provenance.historical_pe`
- `benchmark_input_provenance.industry_forward_pe`
- `benchmark_input_provenance.industry_ttm_pe`
- تمام nested keyهای `series`
- `forecast_input_provenance`
- `probability_evidence`
- `scenario_multiple_policy`
- `probability_adjustments_applied`
- `parameter_snapshot`
- `market_price_observation`
- سایر کلیدهایی که در runtime واقعاً تولید می‌شوند.

برای هر مسیر موارد زیر را ثبت کن:

1. Full dot-path
2. Container یا leaf
3. Runtime type
4. امکان None
5. منبع مقدار
6. فایل و تابع سازنده
7. شاخه یا شرط ساخت
8. scalar یا mutable collection
9. احتمال NaN، infinity یا overflow
10. رفتار copy یا aliasing
11. نام دقیق تست
12. DIRECT / INDIRECT / UNCOVERED

### پارامتر snapshot

این بخش باید از implementation واقعی استخراج شود:

- مسیر `params.snapshot()`
- تابع `thaw_parameter_value`
- تمام کلیدهای snapshot
- تمام nested mappingها و collectionها
- نحوهٔ انتقال snapshot به metadata
- detached بودن یا نبودن آن
- تست‌های واقعی استقلال snapshot

صرفاً نوشتن `parameter_snapshot` به‌عنوان یک مسیر کافی نیست.

### قاعده شمارش

تعداد containerها و leaf pathها را جداگانه اعلام کن.

روش شمارش باید روشن باشد. مسیرهای شرطی را با variantهای واقعی ثبت کن؛ مسیرهای صرفاً ساخته‌شده در تست را جزو metadata تولیدی runtime حساب نکن.

اگر کلید dynamic وجود دارد، آن را صریحاً مشخص کن و همهٔ نمونه‌های قابل مشاهده در scope را گزارش بده.

## 5. Task C — Field-to-Test Matrix

برای تمام فیلدهای `ScenarioValuation` و `ValuationResult` یک جدول کامل بساز.

هر فیلد باید ردیف مستقل داشته باشد.

برای هر ردیف:

- نام فیلد
- نوع اعلام‌شده
- نوع runtime
- محل construction
- رفتار None
- رفتار non-finite
- رفتار mutable/immutable
- نام دقیق تابع تست
- assertion واقعی تست
- DIRECT / INDIRECT / UNCOVERED

هیچ دو فیلدی را در یک ردیف ادغام نکن.

اگر تستی وجود ندارد، UNCOVERED ثبت کن؛ تست فرضی نساز.

## 6. Task D — Aliasing & Serialization Audit

تمام موارد زیر را دوباره از روی کد و تست بررسی کن:

1. استقلال outer metadata mapping بین دو محاسبه.
2. استقلال nested metadata collections.
3. استقلال `ScenarioValuation.flags` بین سناریوها.
4. استقلال `ValuationResult.scenarios` بین دو محاسبه.
5. استقلال alerts و valuation_risk_flags.
6. استقلال valuation_driver_ranking، driver_impact، driver_uncertainty و review_priority.
7. رفتار Service هنگام افزودن market_price_observation.
8. رفتار Service هنگام افزودن هشدار تاریخ.
9. اثر mutation ورودی‌های caller-owned بر نتیجهٔ قبلی.
10. استقلال probability mappings.
11. استقلال scenario adjustment و rationale mappings.
12. استقلال parameter snapshot از registry و consumed state.
13. رفتار `dataclasses.asdict` برای nested containers و datetime.

برای هر مورد:

- مسیر دقیق کد
- نوع object
- نام دقیق تست
- assertion واقعی
- نتیجه VERIFIED / PARTIALLY VERIFIED / NOT VERIFIED

هیچ ادعای JSON serialization کامل مطرح نکن، مگر serializer یا قرارداد صریح آن در کد وجود داشته باشد.

اگر collection عمداً mutable است، بدون قرارداد آن را immutable نکن.

## 7. Task E — Defect Assessment

فقط نقص runtime مستقل و قابل بازتولید مجوز اصلاح production code است.

نبود تست به‌تنهایی مجوز تغییر production code نیست.

اگر نقصی وجود داشت:

- ورودی بازتولید
- رفتار قبل از اصلاح
- علت اصلی
- اصلاح حداقلی
- regression test
- اثر بر قرارداد و خروجی

اگر نقصی وجود نداشت، صریحاً بنویس:

`NO PROVEN DEFECT`

هیچ فرمول مالی، threshold، weight، precision، rounding، Target P/E، benchmark policy یا معنای خروجی را تغییر نده.

اصلاحات Package 5 و 6 نباید حذف یا تضعیف شوند.

## 8. Task F — Reconcile Package 8 Documentation

بدون ساختن فایل گزارش جدید، اسناد موجود را هماهنگ کن.

### reply.md

این فایل باید فقط گزارش کامل و جاری همین Package را نگه دارد.

گزارش قبلی را دوباره کپی نکن.

گزارش را با تمام جدول‌های Task B تا Task E کامل کن.

### stage7/STAGE7_WAVE_REPORT.md

گزارش موجود Package 8 را اصلاح و تکمیل کن.

تناقض زیر را برطرف کن:

- Package 8 در بخش Completed ثبت شده است.
- همان Package هنوز در بخش Active Work Package معرفی شده است.

اگر معیارهای پذیرش Package 8 تکمیل شده‌اند، آن را در بخش Completed نگه دار و Active Work Package را به وضعیت آماده‌سازی مرحلهٔ بعد منتقل کن.

اگر معیارها هنوز ناقص‌اند، Package 8 را Completed معرفی نکن؛ وضعیت واقعی را روشن ثبت کن.

تاریخچه Package 7 را حذف نکن.

### prompt.md

این فایل را تغییر نده؛ prompt جاری مرجع مأموریت است.

### Master Packet

این فایل read-only است. آن را تغییر نده.

### Wave Execution Plan

این فایل read-only است. آن را تغییر نده.

### Archive

فایل `stage7/archive/STAGE7_REPLY_ARCHIVE_2026-12-20.md` را تغییر نده.

فایل جدید، archive جدید، work log جدید یا گزارش موازی نساز.

## 9. محدودیت‌های اجرایی

- هیچ Task، AC، dependency یا status رسمی را تغییر نده.
- Master Packet و WORKFLOW_RULES را تغییر نده.
- Wave Plan را تغییر نده.
- DB، schema، migration، seed یا operational data را تغییر نده.
- هیچ فرمان Git اجرا نکن.
- commit، push، merge، branch یا checkout انجام نده.
- تست اجرا نکن.
- نتیجهٔ PASS یا شکست تست پیش‌بینی نکن.
- production E2E را از تست mock/interface نتیجه‌گیری نکن.
- Taskهای 022/023/024/027 را پیاده‌سازی نکن.
- Industry P/E را وارد مسیر فعال valuation نکن.
- PIT یا full PIT ادعا نکن.
- هیچ داده، قرارداد، vintage، calibration یا evidence جعلی نساز.

## 10. خروجی مورد انتظار

در پایان فقط این دو فایل موجود باید به‌روزرسانی شده باشند:

1. `reply.md`
2. `stage7/STAGE7_WAVE_REPORT.md`

در گزارش نهایی حتماً مشخص کن:

- تعداد container و leaf pathهای واقعی
- تعداد فیلدهای بررسی‌شده در هر dataclass
- تعداد DIRECT / INDIRECT / UNCOVERED
- وضعیت هر بخش aliasing
- defectهای اثبات‌شده یا NO PROVEN DEFECT
- فایل‌های تغییرکرده
- فایل‌های بررسی‌شده
- فایل‌هایی که عمداً تغییر نکرده‌اند
- فرمان دقیق PowerShell برای تست‌هایی که مالک باید اجرا کند
- تصریح اینکه Agent هیچ تستی اجرا نکرده است

اگر در تکمیل inventory یا traceability محدودیت واقعی وجود دارد، آن را پنهان نکن؛ دقیقاً بگو کدام بخش UNCOVERED مانده است.

## 11. معیار پذیرش نهایی

این مأموریت فقط وقتی تکمیل است که:

- تمام nested metadata containerها و leafها inventory شده باشند.
- تمام snapshot keyها از implementation واقعی استخراج شده باشند.
- هر فیلد هر dataclass ردیف مستقل داشته باشد.
- هر metadata path به تست واقعی یا UNCOVERED متصل باشد.
- ادعاهای aliasing و serialization شواهد دقیق داشته باشند.
- هیچ تست فرضی یا ادعای اجرا نشده وجود نداشته باشد.
- تناقض وضعیت Package 8 در Wave Report رفع شده باشد.
- هیچ Task، AC یا status رسمی تغییر نکرده باشد.
- هیچ فایل گزارش اضافی ساخته نشده باشد.

اگر این معیارها برآورده نشدند، Package 8 را ناقص گزارش کن؛ آن را صرفاً برای پیشبرد شمارهٔ Package بعدی نبند.