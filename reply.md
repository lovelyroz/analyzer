بله، بررسی و اصلاحات مجاز پرامپت انجام شد. وضعیت DB-IMPL-002 همچنان **PARTIAL** است.

تغییرات این نوبت:

- [canonical_adapter.py](D:\winprojects\analyzer\src\forecast\canonical_adapter.py): کنترل ناسازگاری شروع دوره‌های YTD را پیش از خطای تقویم شرکت انجام می‌دهد تا خطای اختلاف بین Factها جداگانه و دقیق گزارش شود؛ اعتبارسنجی تقویم همچنان برقرار است.
- [test_canonical_stage5_adapter.py](D:\winprojects\analyzer\src\tests\test_canonical_stage5_adapter.py): تست `test_stage5_rejects_cross_fact_period_mismatch_for_valid_ytd_spans` اضافه شد؛ دو بازهٔ YTD معتبر از نظر طول و تاریخ پایان، با تاریخ شروع متفاوت، باید رد شوند.
- [گزارش DB-IMPL-002](D:\winprojects\analyzer\database\reports\DB_IMPL_002_CANONICAL_STAGE5_STAGE6_READ_BRIDGE.md): نتیجهٔ بازبینی، محدودیت پنج ورودی مجاز Stage 6، تست جدید و فرمان اجرای مالک ثبت شد.
- [Master Packet](D:\winprojects\analyzer\database\DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md): بخش DB-IMPL-002 به‌روز شد. داشبورد تغییری نکرد، چون تست‌های مالک و نگاشت‌های واقعی هنوز باز هستند.

بازبینی تأیید کرد Stage 6 فقط `nii`, `nim`, `loan_growth`, `deposit_growth`, `npl` را می‌پذیرد و کلیدهای دیگر را رد می‌کند. همچنین پوشش legacy در `test_stage5_forecast.py` و `test_stage2_kpis.py` بررسی شد؛ تغییری در فرمول‌های KPI یا مسیر پیش‌فرض legacy لازم نبود.

**تست اجرا نکردم**؛ پرامپت آن را منع کرده است. نتیجهٔ قبلی مالک، ۴۵ تست موفق، مربوط به پیش از این تغییر است و تأیید اجرای تست جدید نیست. بررسی ایستای نحو دو فایل و `git diff --check` موفق بود.

فرمان اجرای مالک:

```powershell
pytest src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_stage6_adapter.py src/tests/test_canonical_queries.py src/tests/test_canonical_writer.py src/tests/test_stage5_forecast.py src/tests/test_stage2_kpis.py
```

موارد باز: اجرای همین مجموعه توسط مالک، بازبینی نگاشت‌ها و تأییدهای واقعی BANK، و نبود پل canonical برای تاریخچهٔ تعداد سهام.


(analyzer) PS D:\Winprojects\analyzer> pytest src/tests/test_canonical_stage5_adapter.py src/tests/test_canonical_stage6_adapter.py src/tests/test_canonical_queries.py src/tests/test_canonical_writer.py src/tests/test_stage5_forecast.py src/tests/test_stage2_kpis.py
================================================= test session starts =================================================
platform win32 -- Python 3.12.9, pytest-9.1.1, pluggy-1.6.0
rootdir: D:\Winprojects\analyzer
collected 370 items

src\tests\test_canonical_stage5_adapter.py ............                                                          [  3%]
src\tests\test_canonical_stage6_adapter.py ........                                                              [  5%]
src\tests\test_canonical_queries.py ...                                                                          [  6%]
src\tests\test_canonical_writer.py .......................                                                       [ 12%]
src\tests\test_stage5_forecast.py .............................................................................. [ 33%]
................................................................................................................ [ 63%]
................................................................................................................ [ 94%]
....                                                                                                             [ 95%]
src\tests\test_stage2_kpis.py ..................                                                                 [100%]

================================================= 370 passed in 7.58s