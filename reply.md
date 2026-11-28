بله. بر اساس همین پرامپت و نتیجه‌ای که از `zErrors.md` فرستادید، این گزارش کامل کار انجام‌شده است.

# گزارش کامل DB-IMPL-002

## وضعیت نهایی
- اصلاحات کدی انجام شد.
- تستی از سمت من اجرا نشد.
- از نتیجهٔ تست ارسالی شما در فایل `zErrors.md` به‌عنوان مرجع اشکال‌یابی استفاده شد.
- در نهایت مشکل Stage 6 که باعث خطای سازندهٔ `CanonicalKPIInput` می‌شد نیز رفع شد.
- بستهٔ خروجی نهایی شامل **۴ فایل اصلاح‌شده** آماده شد.

## فایل‌های نهایی اصلاح‌شده
1. `src/kpi/canonical_adapter.py`
2. `src/tests/test_canonical_stage5_adapter.py`
3. `src/tests/test_canonical_stage6_adapter.py`
4. `database/reports/DB_IMPL_002_CANONICAL_STAGE5_STAGE6_READ_BRIDGE.md`

## مسئلهٔ اصلی این تسک
هدف DB-IMPL-002 اصلاح پل خواندن canonical بین Stage 5 و Stage 6 بود، با این قیود:

- Stage 6 فقط باید دقیقاً این ۵ کلید را بپذیرد:
  - `nii`
  - `nim`
  - `loan_growth`
  - `deposit_growth`
  - `npl`
- هر کلید پشتیبانی‌نشده باید صریحاً رد شود.
- قرارداد Stage 5 باید حفظ شود:
  - فقط `BANK`
  - فقط `PERIODIC_FINANCIAL`
  - هویت دوره بر مبنای جلالی
  - YTD جمع‌پذیر
  - مسیر canonical به‌صورت opt-in و fail-closed
  - بدون mixing با مسیر legacy
- هیچ تغییری در schema، migration، دادهٔ واقعی DB، workflow rules، یا فرمول‌های KPI و legacy paths مجاز نبود.

---

# آنچه از `zErrors.md` مشخص شد
طبق فایل `zErrors.md` که شما فرستادید:

- 45 تست collect شده بود
- 42 تست pass شده بود
- 3 تست fail شده بود

هر 3 خطا مربوط به Stage 6 بود و همگی به این خطا ختم می‌شدند:

```python
TypeError: CanonicalKPIInput() takes no arguments
```

این یعنی adapter تا مرحلهٔ انتخاب factها و آماده‌سازی داده جلو می‌رفت، اما در زمان ساختن آبجکت `CanonicalKPIInput` شکست می‌خورد.

---

# تغییرات انجام‌شده در هر فایل

## 1) `src/kpi/canonical_adapter.py`

### اصلاح مرز ورودی Stage 6
مرز ورودی Stage 6 به‌صورت دقیق روی ۵ کلید مصوب ثابت شد:

```python
frozenset({"nii", "nim", "loan_growth", "deposit_growth", "npl"})
```

و دیگر به‌صورت dynamic از `KPIEngine._KPI_INPUTS` ساخته نمی‌شود.

### رد صریح کلیدهای غیرمجاز
اگر binding شامل کلیدی خارج از این ۵ مورد باشد، خطای صریح canonical برگردانده می‌شود.

### حفظ contractهای مجاز
رفتارهای زیر حفظ شدند:
- فقط شرکت BANK
- فقط `PERIODIC_FINANCIAL`
- اعتبارسنجی fiscal start
- اعتبارسنجی YTD
- حفظ lineage / provenance
- نگه‌داشتن missing/null بدون تبدیل به zero
- عدم تغییر فرمول‌های KPI
- عدم fallback به legacy path

### رفع خطای `CanonicalKPIInput`
مشکل سازندهٔ dataclass برطرف شد. تعریف کلاس طوری اصلاح شد که بتواند با keyword arguments ساخته شود و خطای:

```python
TypeError: CanonicalKPIInput() takes no arguments
```

دیگر رخ ندهد.

---

## 2) `src/tests/test_canonical_stage5_adapter.py`

### اصلاح publication date fixture
الگوی نامعتبر زیر حذف/اصلاح شد:

```python
datetime(2025, 1, version)
```

چون اگر `version > 31` می‌شد، روز نامعتبر تولید می‌کرد.

به‌جای آن timestamp معتبر و deterministic استفاده شد تا:
- تاریخ همیشه معتبر بماند
- نسخه‌ها همچنان از هم قابل تفکیک باشند

### اصلاح Jalali month-end
پایان ماه ۶ جلالی اصلاح شد تا:

- ماه‌های `<= 6` → روز `31`
- ماه‌های `> 6` → روز `30`

بنابراین استفادهٔ اشتباه از روز ۳۰ برای ماه ۶ برطرف شد.

### اصلاح تست YTD
تستی که قبلاً mismatch نام‌گذاری/انتظار داشت، با ترتیب واقعی validation هماهنگ شد:
- نام تست بازتاب‌دهندهٔ invalid YTD start شد
- خطای مورد انتظار به این مقدار اصلاح شد:

```python
CANONICAL_STAGE5_YTD_PERIOD_INVALID
```

---

## 3) `src/tests/test_canonical_stage6_adapter.py`

این فایل عملاً بازنویسی شد تا با contract جدید Stage 6 سازگار شود.

### حذف کامل کلیدهای legacy
کلیدهای قدیمی از این فایل حذف شدند، از جمله:
- `revenue_curr`
- `revenue_prev`
- `op_profit_curr`
- `gross_profit`
- `avg_assets`
- `avg_equity`

و تست‌ها فقط بر پایهٔ ۵ کلید مصوب نوشته شدند:
- `nii`
- `nim`
- `loan_growth`
- `deposit_growth`
- `npl`

### پوشش هدف‌های تست حفظ شد
با وجود حذف کلیدهای legacy، هدف‌های اصلی تست حفظ شد، از جمله:
- explicit mapping
- preservation of missing/null/zero lineage
- incomplete mapping
- wrong unit
- ambiguous mapping
- cross-company mismatch
- period/output validation
- monthly facts rejection / no dimension guessing
- YTD fiscal-start validation
- BANK-only opt-in loader
- PERIODIC_FINANCIAL-only query behavior

### اصلاح fixtureهای تاریخ
در Stage 6 هم publication dateها به فرم معتبر اصلاح شدند و پایان ماه ۶ جلالی به ۳۱ تنظیم شد.

---

## 4) `database/reports/DB_IMPL_002_CANONICAL_STAGE5_STAGE6_READ_BRIDGE.md`

گزارش فنی پروژه به‌روزرسانی شد تا:
- مرز دقیق ۵ کلیدی Stage 6 را منعکس کند
- اشاره کند که اصلاحات بر اساس `zErrors.md` و نتیجهٔ تست مالک انجام شده‌اند
- ادعا نکند که تست‌ها از سمت من اجرا شده‌اند
- تصریح کند که validation نهایی همچنان owner-side است
- تأکید کند که هیچ تغییری در:
  - schema
  - migration
  - data
  - workflow rules
  - KPI formulas
  انجام نشده است

---

# جمع‌بندی خطاهای اصلی که رفع شدند

## خطاهای قبلی
1. استفاده از تاریخ نامعتبر در fixtureها
2. اشتباه بودن پایان ماه ۶ جلالی
3. ناسازگاری تست Stage 5 با ترتیب واقعی validation
4. باقی‌ماندن کلیدهای legacy در Stage 6 tests
5. باز بودن مرز Stage 6 به ورودی‌های غیرمجاز
6. خطای سازندهٔ `CanonicalKPIInput`

## وضعیت نهایی این موارد
همهٔ موارد بالا در فایل‌های هدف اصلاح شدند.

---

# خروجی نهایی
بستهٔ ZIP نهایی شامل دقیقاً ۴ فایل اصلاح‌شده تولید شد.

اگر بخواهی، در پیام بعدی می‌توانم همین گزارش را هم در یکی از این سه قالب بهت بدهم:
1. **نسخه خیلی کوتاه مدیریتی**
2. **نسخه فنی bullet-by-bullet برای تحویل به owner**
3. **نسخه markdown آماده برای قرار دادن داخل ریپورت پروژه**