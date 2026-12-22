# Stage 7 — Package 8 Final Evidence Audit & Report Reconciliation

Repository: `lovelyroz/analyzer`  
Branch: `master`  
Package: 8 — Valuation Metadata, Test Traceability & Aliasing Evidence Closure  
Parent Task: 038 — PARTIAL  
Supporting Task: 021 — OPEN

## 1. مأموریت

این مأموریت ادامهٔ مستقیم Package 8 است.

گزارش قبلی در `reply.md` پیشرفت کرده است، اما هنوز inventory کامل و بازگشتی metadata و reconciliation نهایی Wave Report اثبات نشده‌اند.

هدف:
- تکمیل inventory واقعی تمام metadata pathها.
- رفع گروه‌بندی‌های مبهم در گزارش.
- تکمیل آمار دقیق Container و Leaf.
- بازبینی ادعاهای DIRECT / INDIRECT / UNCOVERED.
- اصلاح تناقض‌های موجود در Wave Report.
- حفظ نتایج تستی که مالک اجرا کرده است.

هیچ Package جدیدی ایجاد نکن.

## 2. شواهد جدید مالک

مالک اجرای تست‌های زیر را گزارش کرده است:

```text
python -m pytest src/tests/test_stage7_valuation.py -q

153 passed in 4.48s

python -m pytest src/tests/test_stage789_service_interface.py -q

5 passed in 1.83s
```

این نتایج را به‌عنوان Owner Verification برای Package 8 ثبت کن.

مجموع دو اجرا 158 تست موفق است، اما دو مجموعهٔ مستقل هستند و باید جداگانه نیز نمایش داده شوند.

این نتایج را با نتایج Package 5 و Package 6 ادغام نکن.

نتایج تاریخی:

Package 5:
- valuation: 148 passed in 2.25s
- service-interface: 5 passed in 1.99s

Package 6:
- valuation: 152 passed in 5.74s
- service-interface: 5 passed in 1.93s

Agent هیچ تستی اجرا نکند و نتیجهٔ دیگری ادعا نکند.

## 3. Task A — Metadata Inventory Completion

گزارش فعلی `reply.md` را مبنا قرار بده، اما صرفاً آن را تکرار نکن.

موارد خلاصه‌شدهٔ زیر باید به مسیرهای مستقل و قابل شمارش تبدیل شوند:

- `parameter_selection.*`
- `forecast_input_provenance.*`
- `benchmark_input_provenance.*`
- `benchmark_input_provenance.series.*`
- `market_price_observation.*`
- `parameter_snapshot.*`
- `probability_evidence.*`
- `scenario_multiple_policy.*`
- `scenario_dependency.*`
- `parameter_consumption.*`

برای هر مسیر واقعی:
- Full dot-path
- Container یا Leaf
- Runtime type
- Optional / nullable behavior
- Construction function
- Conditional branch
- Mutable / immutable
- Source of value
- Exact test function
- DIRECT / INDIRECT / UNCOVERED

### قواعد مهم

1. هیچ wildcard مثل `parameter_selection.*` به‌عنوان جایگزین مسیرهای واقعی استفاده نکن.
2. مسیرهای dynamic مانند scenario name و family name را با notation مشخص و نمونه‌های واقعی موجود در کد نشان بده.
3. containerها را با leafها اشتباه نگیر.
4. مسیرهای صرفاً تستی را runtime metadata حساب نکن.
5. اگر مسیر runtime قابل تعیین قطعی نیست، UNCOVERED ثبت کن.
6. هیچ path یا کلیدی را از روی حدس اضافه نکن.

### آمار اجباری

در پایان inventory این اعداد را ارائه کن:

- Total top-level keys
- Total nested containers
- Total leaf paths
- Total conditional paths
- Total dynamic path patterns
- DIRECT count
- INDIRECT count
- UNCOVERED count

روش شمارش را دقیق تعریف کن.

هر path فقط یک بار در آمار اصلی شمرده شود.

## 4. Task B — Parameter Snapshot

فهرست 59 کلید Snapshot قبلی را دوباره از implementation واقعی کنترل کن.

بررسی:
- `ConsumedParameters.snapshot`
- `thaw_parameter_value`
- nested mappingها
- tuple/list/set handling
- detached copies
- registry isolation
- consumed-state isolation

برای تمام 59 کلید، مسیر کامل و مستقل ثبت شود.

اگر کلید nested است، container و leaf آن جداگانه شمارش شوند.

تست‌های واقعی:
- `test_p33_genesis_snapshot_matches_live_constants`
- `test_t4_2_snapshot_is_plain_serializable_and_independent_of_consumed_state`
- `test_t4_2_parameter_record_nested_values_are_deeply_immutable_and_detached`
- `test_t4_2_engine_snapshot_with_nested_value_is_plain_independent_and_calculation_unchanged`
- `test_p35_isolation_from_global_mutation_and_snapshot_aliasing`

هیچ ادعای serialization کامل JSON مطرح نکن.

## 5. Task C — Test Traceability Quality

ماتریس 39 فیلد موجود را حفظ کن.

اما موارد زیر را بازبینی کن:

- آیا هر تست واقعاً assertion مستقیم برای همان فیلد دارد؟
- آیا نام تست فقط به‌طور غیرمستقیم مرتبط است؟
- آیا assertion فقط رفتار کلی خروجی را پوشش می‌دهد؟
- آیا تست صرفاً وجود یک مقدار را بررسی می‌کند یا رفتار None/non-finite/mutation را نیز اثبات می‌کند؟

اگر تست فقط به‌طور غیرمستقیم مرتبط است، DIRECT را به INDIRECT اصلاح کن.

هرگز صرفاً برای پرکردن جدول، تمام ردیف‌ها را DIRECT اعلام نکن.

آمار نهایی را برای دو dataclass جداگانه بده:
- ScenarioValuation
- ValuationResult

## 6. Task D — Aliasing Audit

ماتریس فعلی را حفظ کن، اما هر نتیجه VERIFIED را دوباره با assertion واقعی تطبیق بده.

موارد زیر به‌صورت مستقل بررسی شوند:

- Outer metadata
- Nested metadata
- Scenario flags
- Scenario mappings
- Alerts
- Risk flags
- Driver collections
- Probability evidence
- Scenario adjustment/rationale
- Parameter snapshot
- Caller-owned inputs
- Service enrichment
- datetime و dataclasses.asdict

نتایج مجاز:
- VERIFIED
- PARTIALLY VERIFIED
- NOT VERIFIED

نبود تست مستقل را با تست مرتبط اما غیرمستقیم پنهان نکن.

## 7. Task E — Defect Assessment

فقط در صورت اثبات نقص مستقل runtime مجاز به اصلاح production code هستی.

نبود تست به‌تنهایی defect نیست.

اگر نقصی پیدا نشد:

`NO PROVEN DEFECT`

هیچ فرمول مالی، threshold، weight، precision، rounding، policy یا خروجی مالی تغییر نکند.

## 8. Task F — Wave Report Reconciliation

فقط فایل موجود زیر را اصلاح کن:

`stage7/STAGE7_WAVE_REPORT.md`

موارد زیر در نسخهٔ فعلی نیازمند اصلاح‌اند:

1. خط مربوط به خالی‌بودن `reply.md` دیگر درست نیست.
2. ادعای نبود Owner Test Results برای Package 8 دیگر درست نیست.
3. Package 8 در بخش Active قرار دارد، درحالی‌که شواهد نهایی باید دوباره ارزیابی شوند.
4. گزارش اولیهٔ Package 8 باید به‌عنوان سابقهٔ اولیه حفظ شود؛ آن را حذف نکن.
5. نتایج Package 5 و 6 باید تاریخی و مستقل باقی بمانند.

اگر inventory کامل و معیارهای Package 8 تأیید شدند:
- Package 8 را در بخش Completed ثبت کن.
- بخش Active را برای مرحلهٔ بعد آماده کن.
- هیچ Package جدیدی اختراع نکن.

اگر هنوز بخشی ناقص است:
- Package 8 را Completed اعلام نکن.
- دقیقاً معیارهای باقی‌مانده را ثبت کن.

## 9. محدودیت فایل‌ها

فقط این دو فایل مجاز به تغییر هستند:

1. `reply.md`
2. `stage7/STAGE7_WAVE_REPORT.md`

هیچ فایل جدیدی نساز.

این فایل‌ها read-only هستند:
- `prompt.md`
- `stage7/STAGE7_MASTER_WORKING_PACKET.md`
- `stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md`
- `WORKFLOW_RULES.md`
- archiveهای موجود

هیچ archive یا Work Log جدیدی ایجاد نکن.

## 10. محدودیت اجرایی

- هیچ Task، AC، dependency یا status رسمی را تغییر نده.
- هیچ تستی اجرا نکن.
- هیچ Git command اجرا نکن.
- commit، push، merge، branch یا checkout انجام نده.
- دیتابیس، Migration، seed یا دادهٔ عملیاتی را تغییر نده.
- Taskهای 022/023/024/027 را اجرا یا پیاده‌سازی نکن.
- Package 9 را شروع نکن.

## 11. خروجی نهایی

فقط دو فایل موجود را به‌روزرسانی کن.

در گزارش پایانی اعلام کن:

1. تعداد Container و Leaf دقیق.
2. تعداد metadata pathهای واقعی.
3. آمار DIRECT / INDIRECT / UNCOVERED.
4. تعداد snapshot keyها و مسیرهای nested.
5. تعداد فیلدهای هر dataclass.
6. نتایج بازبینی aliasing.
7. Defect assessment.
8. Owner Verification دقیق:
   - 153 passed / 4.48s
   - 5 passed / 1.83s
9. فایل‌های تغییرکرده و فایل‌های read-only.
10. معیارهای تکمیل‌شده و باقی‌مانده.

Agent نباید ادعا کند تستی اجرا کرده است.

Package 8 فقط در صورت تکمیل واقعی تمام معیارهای شواهدی بسته شود.