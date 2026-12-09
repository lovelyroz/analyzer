# Stage 7 — Prompt S7-REMED-003
## اجرای Task 059 · S7-REMED-002 — حذف پنهان‌سازی نبود openpyxl در تست XLSX

### نقش و محدوده
در مخزن `lovelyroz/analyzer` فقط روی Task زیر کار کن:

**059 · S7-REMED-002 — تبدیل openpyxl به dependency اجباری قابل‌تشخیص**

Task 058 قبلاً DONE شده است. آن را دوباره اجرا یا بازبینی تکراری نکن، مگر اینکه هنگام بررسی Task 059 یک وابستگی مستقیم و مستند به آن پیدا کنی.

مرجع وضعیت و معیار پذیرش:
- `STAGE7_MASTER_WORKING_PACKET.md`
- `WORKFLOW_RULES.md`

### هدف
در `src/tests/test_ingestion_fx.py`، تست واقعی XLSX نباید نبود کتابخانهٔ اجباری `openpyxl` را با `pytest.importorskip` پنهان کند.

رفتار مطلوب:
1. اگر `openpyxl` نصب است، تست XLSX واقعاً اجرا شود.
2. اگر `openpyxl` نصب نیست، تست باید با خطای روشن و قابل‌تشخیص دربارهٔ dependency اجباری شکست بخورد؛ نه اینکه Skip شود.
3. خود تست XLSX باید حفظ شود؛ حذف تست، تبدیل آن به تست بی‌اثر یا کاهش پوشش پذیرفته نیست.

### مرحلهٔ اول — بررسی محدود و مستند
ابتدا این فایل‌ها را بخوان:
- `WORKFLOW_RULES.md`
- بخش مربوط به Task 059 و قواعد اجرای Agent در `STAGE7_MASTER_WORKING_PACKET.md`
- `src/tests/test_ingestion_fx.py`
- `requirements.txt`
- `.github/workflows/tests.yml`

دو فایل آخر فقط مرجع read-only هستند؛ تغییرشان مجاز نیست.

در بررسی مشخص کن:
- `openpyxl` اکنون چگونه import می‌شود.
- `pytest.importorskip` دقیقاً کجا و چه رفتاری ایجاد می‌کند.
- تست XLSX کدام مسیر واقعی ingestion یا parsing را پوشش می‌دهد.
- آیا `openpyxl` در dependencyهای اجباری پروژه و CI ثبت شده است؟
- آیا روش فعلی تست در صورت نبود dependency واقعاً Skip می‌شود یا رفتار دیگری دارد؟

از بررسی گستردهٔ فایل‌های نامرتبط خودداری کن. اگر برای فهم مسیر تست به فایل دیگری نیاز داری، فقط همان فایل مستقیم را بخوان و علت را در گزارش بنویس.

### مرحلهٔ دوم — پیاده‌سازی
در صورت تأیید یافته‌ها، حداقل تغییر لازم را در `src/tests/test_ingestion_fx.py` انجام بده.

الزامات:
- `pytest.importorskip("openpyxl")` یا هر سازوکار معادل Skip کردن نبود dependency را حذف کن.
- نبود dependency باید پیام خطای صریح و راهنمای تشخیص داشته باشد؛ پیام باید مشخص کند `openpyxl` dependency اجباری تست XLSX است.
- در صورت نصب dependency، همان تست واقعی XLSX و assertions اصلی آن اجرا شوند.
- تست را حذف، xfail، skip، mock بی‌دلیل یا کم‌دامنه نکن.
- مسیر واقعی XLSX را با یک تست مصنوعی بی‌ارتباط جایگزین نکن.
- رفتار production را صرفاً برای سبزکردن تست تغییر نده.
- dependency را نصب نکن و فایل‌های dependency را تغییر نده.
- اگر برای رسیدن به رفتار صحیح تغییر production ضروری به نظر رسید، ابتدا دلیل فنی و کوچک‌ترین تغییر لازم را مشخص کن؛ refactor گسترده انجام نده.

**نکتهٔ فنی:** روش پیاده‌سازی باید با ساختار واقعی همین تست سازگار باشد. صرفاً جایگزینی مکانیکی `importorskip` با `import` کافی نیست، مگر اینکه ثابت کنی نتیجه در محیط فاقد dependency همان خطای واضح موردنیاز است. خطا نباید به شکل Skip یا خطای مبهم و نامرتبط ظاهر شود.

### مرحلهٔ سوم — کنترل رگرسیون و معیارهای پذیرش
بدون اجرای تست، کد نهایی را بررسی کن و برای هر معیار شاهد مشخص ارائه بده:

| معیار | شرط پذیرش |
|---|---|
| Dependency نصب‌شده | تست واقعی XLSX قابل اجرا باقی بماند |
| Dependency غایب | تست به‌جای Skip، خطای صریح و قابل‌تشخیص بدهد |
| پوشش XLSX | تست و assertions اصلی حذف یا تضعیف نشده باشند |
| Scope | تغییرات به Task 059 محدود باشند |
| Dependency metadata | `requirements.txt` و `.github/workflows/tests.yml` بدون تغییر بمانند |
| Test integrity | هیچ تستی حذف، skip، xfail یا بی‌اثر نشده باشد |

فرمان پیشنهادی برای اجرای بعدی توسط مالک را دقیقاً از روی ساختار واقعی پروژه تعیین کن. تست را خودت اجرا نکن.

### محدوده‌های ممنوع
- هیچ فایل Database یا `DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md` را تغییر نده.
- به هیچ Migration، ORM، دیتابیس عملیاتی یا فایل‌های Excel دادهٔ واقعی دست نزن.
- Taskهای 055 تا 057، Taskهای OA1، Forecast، PIT و E2E را تغییر نده.
- Task 058 را دوباره باز نکن.
- Task 060 لغوشده است؛ PDF را احیا نکن و هیچ مسیر یا تست PDF نساز.
- `requirements.txt` و `.github/workflows/tests.yml` فقط read-only هستند.
- `index.md`، `temp.md` و سایر اسناد خارج از محدوده را تغییر نده.
- هیچ تست، اسکریپت، برنامه، migration، نصب dependency، lint، benchmark یا فرمان Git اجرا نکن.
- هیچ تستی را برای سبزشدن ظاهری ضعیف نکن.

### ثبت نتیجه
پس از اتمام:
1. `STAGE7_MASTER_WORKING_PACKET.md` را فقط در بخش Task 059 به‌روزرسانی کن.
2. اگر تمام معیارهای خود Task با بررسی سورس و شواهد قابل اثبات برآورده شده‌اند، وضعیت را DONE کن؛ در غیر این صورت PARTIAL یا BLOCKED باقی بگذار و دقیقاً بگو چه چیزی مانده است.
3. `reply.md` را با گزارشی کوتاه و دقیق به‌روز کن.
4. نتیجهٔ تست را موفق اعلام نکن؛ تست اجرا نشده است.
5. فرمان دقیق تست برای اجرای مالک را ارائه بده.
6. فهرست فایل‌های بررسی‌شده و تغییرکرده، دلیل هر تغییر و معیارهای پذیرش را ثبت کن.
7. اگر موردی خارج از محدوده لازم به نظر می‌رسد، آن را به‌عنوان پیشنهاد جداگانه گزارش کن و بدون مجوز اجرا نکن.

### قالب گزارش نهایی در reply.md
- Prompt ID: `S7-REMED-003`
- Task: `059 · S7-REMED-002`
- Status: `DONE / PARTIAL / NOT DONE / BLOCKED`
- Files inspected
- Files changed
- Exact implementation
- Evidence for each acceptance criterion
- Test execution: صریحاً اعلام کن که توسط Agent اجرا نشده است.
- Exact test command for owner
- Remaining blockers
- Confirmation that Database tasks and all out-of-scope tasks remained untouched

**اصل نهایی:** هدف صرفاً حذف یک `importorskip` نیست؛ هدف این است که نبود یک dependency اجباری دیگر به‌عنوان موفقیت یا Skip بی‌صدا گزارش نشود، در حالی که تست واقعی XLSX حفظ شده باشد.