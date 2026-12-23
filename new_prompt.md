# پرامپت اجرای واقعی Stage 7 — Package 9
## Legacy Historical P/E Boundary Hardening

### Prompt ID

```text
S7-P9-LEGACY-PE-BOUNDARY-2026-12-23
```

---

## بلوک عامل اجرایی

### 1. هدف این pass

این pass باید یک کار فنی واقعی، مستقل و dependency-free انجام دهد؛ صرفاً audit یا گزارش‌نویسی نیست.

هدف: **بستن مرز ورودی legacy برای `historical_pe_values` در Valuation Engine طبق OA1.2/OA1.3**.

Stage 7 هنوز کامل نیست و این package نباید historical P/E را از raw EPS/market observations پیاده‌سازی کند. چون source-backed EPS contract، temporal pairing و availability evidence هنوز وجود ندارد، راه‌حل درست فعلی این است که یک آرایهٔ precomputed تاریخی بدون provenance اصلاً به‌عنوان ورودی معتبر پذیرفته نشود.

این package:

- ورودی غیرخالی `historical_pe_values` را در مرز عمومی Valuation رد می‌کند؛
- call siteها و تست‌های موجود را از ارسال این ورودی unsupported پاک‌سازی یا به تست rejection تبدیل می‌کند؛
- هیچ source-backed historical P/E، EPS query، TTM formula، fallback selector یا PIT claim اضافه نمی‌کند؛
- وضعیت رسمی Taskها و Stage 7 را تغییر نمی‌دهد؛
- تست اجرا نمی‌کند، اما regression test دقیق اضافه/اصلاح می‌کند تا مالک بعداً آن را اجرا کند.

این کار باید واقعاً به تغییر کد و تست منجر شود. اگر هنگام بررسی، کد فعلی از قبل همین مرز را به‌طور کامل و قابل‌اثبات enforce می‌کرد، به‌جای تغییر مصنوعی، شواهد دقیق ارائه کن و فقط شکاف تستی واقعی را اصلاح کن. اما ادعای تاریخی موجود در Wave Report را به‌جای رفتار واقعی revision فعلی نپذیر؛ کد فعلی را ملاک قرار بده.

### 2. مراجع الزام‌آور

ابتدا این فایل‌ها را بخوان:

```text
WORKFLOW_RULES.md
stage7/STAGE7_MASTER_WORKING_PACKET.md
stage7/STAGE7_WAVE_EXECUTION_PLAN_V1.md
stage7/STAGE7_WAVE_REPORT.md
07_Stage7_Valuation.md
src/valuation/engine.py
src/valuation/service.py
src/valuation/__init__.py
src/tests/test_stage7_valuation.py
src/tests/test_stage789_service_interface.py
```

`WORKFLOW_RULES.md` و `stage7/STAGE7_MASTER_WORKING_PACKET.md` کاملاً خارج از scope تغییر هستند و نباید ویرایش شوند.

### 3. baseline و دلیل تصمیم

قرارداد فعال OA1.2/OA1.3 می‌گوید Historical P/E باید از underlying financial/market observations در runtime مشتق شود و precomputed numeric P/E بدون underlying data و provenance نباید پذیرفته شود.

در revision فعلی باید رفتار واقعی را بررسی کنی. baseline گزارش‌شدهٔ قبلی می‌گوید numeric benchmarkها در خروجی authoritative اثر ندارند، اما این با «رد شدن در public input boundary» یکی نیست. اگر `ValuationEngine.calculate_valuation` هنوز آرایهٔ non-empty `historical_pe_values` را قبول می‌کند و فقط آن را audit-only می‌کند، این gap مستقل و قابل‌اصلاح است.

تصمیم فنی این package از قبل گرفته شده و به مالک واگذار نمی‌شود:

- `historical_pe_values` ورودی تولیدی معتبر نیست.
- هر sequence غیرخالی از این ورودی باید fail-closed و با خطای پایدار رد شود؛ حتی اگر شامل `None` یا مقدار malformed باشد، چون caller هنوز دارد مسیر unsupported legacy را استفاده می‌کند.
- `None` یا sequence خالی به‌معنای «این ورودی ارائه نشده» است و نباید به‌خاطر آن خطا داده شود.
- `industry_forward_pe_values` و `industry_ttm_pe_values` در این package حذف نمی‌شوند؛ طبق OA1.4 می‌توانند برای legacy/informational compatibility باقی بمانند، اما نباید target P/E، relative assessment یا authoritative valuation را تغییر دهند. رفتار fail-closed موجود آن‌ها را حفظ کن.
- این package source-backed historical P/E را پیاده‌سازی نمی‌کند و Task 027 را به‌طور رسمی DONE نمی‌کند.

### 4. scope دقیق فایل‌ها

فایل‌های مجاز برای تغییر:

```text
src/valuation/engine.py
src/valuation/__init__.py              # فقط اگر export exception با convention فعلی لازم باشد
src/tests/test_stage7_valuation.py
src/tests/test_stage789_service_interface.py
```

اگر برای پیدا کردن call siteهای همین قرارداد، فایل test دیگری لازم شد، قبل از بازکردن آن در گزارش execution notice ثبت کن و فقط در صورت ضرورت آن را بررسی کن. فایل‌های management، migration، schema، database model، API route، UI و source data خارج از scope این package هستند.

### 5. پیاده‌سازی مورد انتظار

#### 5.1 مرز production

در `ValuationEngine.calculate_valuation` یک guard عمومی و زودهنگام اضافه یا تکمیل کن که پیش از parameter selection و پیش از تولید هر financial output، ورودی non-empty `historical_pe_values` را رد کند.

رفتار مورد انتظار:

```python
historical_pe_values=None   -> مجاز، رفتار فعلی بدون benchmark
historical_pe_values=[]      -> مجاز به‌عنوان نبود ورودی
historical_pe_values=[7.0]   -> رد با خطای پایدار
historical_pe_values=[None]  -> رد، چون sequence legacy ارائه شده است
historical_pe_values=[7.0, None] -> رد
historical_pe_values=["bad"] -> رد با همان خطای boundary، نه خطای تصادفی داخلی
```

ترجیح فنی:

- یک exception subclass از `ValueError` با نام روشن مثل `UnsupportedHistoricalPEInputError` تعریف کن، مگر اینکه convention موجود دلیل بهتری برای استفاده از `ValueError` ساده داشته باشد.
- پیام خطا باید stable و actionable باشد و بگوید `historical_pe_values` در Stage 7 V1 بدون source-backed EPS و market observations/provenance پشتیبانی نمی‌شود.
- guard باید قبل از parameter selection، target selection و محاسبه اجرا شود.
- ورودی `historical_pe_values` را normalize یا در metadata ثبت نکن، چون پس از این اصلاح دیگر input معتبر یا audit-only production path نیست.
- هیچ فرمول مالی، threshold، parameter، rounding، output field، contract version یا target selection policy را تغییر نده.
- اگر exception را از package export می‌کنی، فقط مطابق convention فعلی `src/valuation/__init__.py` عمل کن؛ public API جدید غیرضروری نساز.

نمونهٔ پیام مورد انتظار، با آزادی در wording اما با همین معنا:

```text
historical_pe_values is unsupported in Stage 7 V1: provide source-backed EPS and market observations with provenance; precomputed numeric P/E is not accepted.
```

#### 5.2 migration call siteهای تستی

تمام call siteهای تستی `historical_pe_values` را با search ایستا پیدا کن و برای هرکدام تصمیم صریح بگیر:

- اگر تست فقط به benchmark برای رسیدن به calculation عادی نیاز داشته، آرایه را حذف کن؛
- اگر تست behavior محاسبات downstream را بررسی می‌کند، از test-only target seam موجود استفاده کن، نه از numeric historical P/E؛
- اگر تست دقیقاً باید unsupported input را بررسی کند، آن را به `pytest.raises` برای exception پایدار تبدیل کن؛
- اگر تست benchmark provenance/disclosure را برای numeric historical array بررسی می‌کند، آن تست را با boundary جدید سازگار کن و ادعای قبلی را حفظ نکن؛
- assertionها را حذف یا تضعیف نکن. هر تغییر تست باید در گزارش توضیح دهد که چرا assertion قدیمی با OA1.3 ناسازگار بود و assertion جدید چه invariantی را ثابت می‌کند.

به‌طور ویژه این helperها و الگوها را بررسی کن:

- `src/tests/test_stage7_valuation.py::_p32_kwargs`
- `src/tests/test_stage7_valuation.py::_p35_call`
- تمام فراخوانی‌های مستقیم `ValuationEngine().calculate_valuation(... historical_pe_values=...)`
- `src/tests/test_stage789_service_interface.py::_run`

در `test_stage789_service_interface.py` default orchestration options نباید به‌صورت پنهان `historical_pe_values=[7.0]` ارسال کند. تست Stage 7→9 باید با نبود benchmark unsupported همچنان fail-closed و قابل‌اثبات بماند.

#### 5.3 regressionهای اجباری

حداقل این regressionها را در `src/tests/test_stage7_valuation.py` داشته باش:

1. sequence غیرخالی numeric با `UnsupportedHistoricalPEInputError` یا exception انتخاب‌شده رد می‌شود.
2. sequence دارای `None`/malformed نیز در همان public boundary و با همان نوع خطا رد می‌شود، نه با `TypeError` یا خطای داخلی نامرتبط.
3. `None` و `[]` همچنان به‌عنوان نبود benchmark پذیرفته می‌شوند و خروجی authoritative در وضعیت insufficient data/fail-closed باقی می‌ماند.
4. عبور `historical_pe_values` از `calculate_valuation_as_of_jalali` نیز به همان guard می‌رسد؛ اگر تست موجود برای service این مرز را پوشش می‌دهد، آن را حفظ/اصلاح کن.
5. Industry Forward/TTM arrays، در صورت باقی‌ماندن برای compatibility، همچنان نمی‌توانند target P/E یا relative assessment را تغییر دهند. تست موجود را حفظ کن؛ از آن نتیجهٔ source-backed provenance نگیر.
6. خطای جدید نباید پیش از identity validation رفتار unrelated را خراب کند. اگر current contract identity باید اول بررسی شود، ترتیب guard را با شواهد کد و تست‌های موجود هماهنگ کن و دلیل را در گزارش بنویس. اصل اجباری این است که هر call معتبر با non-empty unsupported historical input قبل از financial output رد شود.

### 6. مواردی که صریحاً نباید انجام شوند

در این package انجام نده:

- پیاده‌سازی historical EPS، TTM EPS یا Historical P/E از raw data؛
- اضافه‌کردن metric mapping برای EPS؛
- تغییر `CanonicalFinancialFact`، `CanonicalReportVersion` یا `MarketDaily`؛
- اضافه‌کردن publication/availability schema؛
- ساخت coordinator/API route/UI screen؛
- تغییر OD-03 یا OD-05؛
- استفاده از test-only target selector به‌عنوان production implementation؛
- تبدیل `industry_forward_pe_values` یا `industry_ttm_pe_values` به target؛
- اضافه‌کردن fixture مصنوعی که وانمود کند source-backed historical P/E وجود دارد؛
- تغییر Master Packet، Wave Plan، Wave Report یا WORKFLOW_RULES؛
- تغییر Task status یا dashboard؛
- اجرای pytest، script، application، migration، DB operation یا Git command.

### 7. تست و verification

مطابق `WORKFLOW_RULES.md`، تست اجرا نکن. بعد از تغییر کد و تست، فقط فرمان‌های دقیق owner را ارائه کن:

```powershell
python -m pytest src/tests/test_stage7_valuation.py -q
python -m pytest src/tests/test_stage789_service_interface.py -q
```

اگر به دلیل تغییر call siteها تست دیگری واقعاً تحت تأثیر قرار گرفته، فرمان آن را نیز دقیق و محدود اضافه کن. هیچ نتیجه‌ای را PASS اعلام نکن؛ بنویس `not run by agent`.

### 8. معیار پذیرش این package

Package 9 فقط زمانی از نظر گزارش اجرا `IMPLEMENTED / READY FOR OWNER VERIFICATION` است که:

- production boundary برای هر non-empty `historical_pe_values` fail-closed و deterministic باشد؛
- `None` و `[]` رفتار تعریف‌شده و غیرمخرب داشته باشند؛
- خطا قبل از financial output و قبل از target selection رخ دهد؛
- تمام test call siteهای قدیمی که numeric P/E را برای محاسبهٔ عادی می‌فرستادند، با قرارداد جدید سازگار شده باشند؛
- regressionهای rejection و absence اضافه شده باشند؛
- تست‌های Industry compatibility تضعیف نشده باشند؛
- هیچ source-backed historical P/E یا PIT claim به‌صورت جعلی اضافه نشده باشد؛
- هیچ فایل خارج از scope تغییر نکرده باشد؛
- تست‌ها اجرا نشده و این موضوع صریح گزارش شده باشد.

این package Taskهای زیر را به‌طور رسمی DONE نمی‌کند:

- `027 · S7-T018` تا زمانی که source-backed raw calculation contract و evidence وجود نداشته باشد؛
- `022 · S7-T013`، `023 · S7-T014`، `024 · S7-T015` یا `052 · S7-T024`؛
- `029 · S7-T007`؛
- `021 · S7-TEST-005` به‌صورت کلی؛
- `030 · S7-T008` یا `038 · S7-PLAN-004`؛
- Stage 7 exit criteria.

### 9. گزارش نهایی اجباری

در پاسخ نهایی execution، این بخش‌ها را دقیقاً ارائه کن:

1. `Prompt ID / Package`
2. `Files reviewed`
3. `Files changed`
4. `Production boundary change`
5. `Exception/error contract`
6. `Test call sites migrated`
7. `Regression tests added or changed`
8. `Behavior intentionally not implemented`
9. `Task disposition`
   - `027`: narrow rejection boundary implemented یا NOT DONE، اما رسمی همچنان BLOCKED
   - `022/023/024/052`: BLOCKED unchanged
   - `029/030/038/021`: unchanged
10. `Owner test commands`
11. صریحاً بنویس: `No tests, scripts, migrations, database operations, or Git commands were run by the agent.`
12. صریحاً بنویس: `Stage 7 remains OPEN.`

---

## بلوک کاربر

1. ابتدا فایل‌های مرجع و فایل‌های scope را بخوان.
2. رفتار واقعی `historical_pe_values` را در Engine و تمام test call siteها بررسی کن.
3. مرز public ورودی unsupported را با exception پایدار و fail-closed پیاده کن.
4. call siteهای تستی قدیمی را بدون تضعیف assertionها با قرارداد جدید سازگار کن.
5. regressionهای rejection، absent input و Industry non-authoritative behavior را اضافه یا اصلاح کن.
6. هیچ historical P/E، EPS/TTM query، source mapping، availability schema، coordinator، migration، DB یا Git تغییری انجام نده.
7. هیچ تستی اجرا نکن؛ فقط فرمان دقیق owner را ارائه کن.
8. هیچ status رسمی را تغییر نده و Stage 7 را کامل اعلام نکن.

**خروجی مورد انتظار:** یک تغییر واقعی و محدود در مرز ورودی legacy Historical P/E، همراه با تست‌های regression آمادهٔ اجرای مالک و گزارش شفاف از اینکه source-backed historical valuation هنوز جداگانه blocked است.