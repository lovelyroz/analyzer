پروتکل سراسری در [PROJECT_EXECUTION_CONTROL_PROTOCOL_V1.md](</D:/winprojects/analyzer/database/PROJECT_EXECUTION_CONTROL_PROTOCOL_V1.md>) از حالت پیش‌نویس به **استاندارد لازم‌الاجرا** تغییر کرد. گیت طراحی پیش از اجرا، ماتریس ردیابی معیارها، فرمان واحد آزمون مالک، حداکثر یک دور اصلاحی پس از دریافت نتیجه و قواعد روشن بستن موج به آن افزوده شد.

**موج بعدی برای بررسی W3 است، اما اکنون prompt اجرایی تازه‌ای برای آن آماده نکردم.** گزارش W3 تحویل ایجنت را کامل می‌داند و فقط منتظر تأیید مالک است؛ ضمن اینکه مخرج کامل معیارهای پذیرش آن هنوز ثبت نشده است. طبق پروتکل تازه، صدور prompt جدید در این شرایط تکرار تحویل یا شروع اجرا با معیارهای ناقص می‌شود. W2 و آزمون‌های در حال اجرای آن دست‌نخورده ماندند. پس از دریافت نتیجهٔ مالک، فقط شکست‌های قابل‌اقدام می‌توانند مبنای یک prompt اصلاحی تجمیعی باشند.

فایل‌های مستنداتی به‌روزشده:

- [DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md](</D:/winprojects/analyzer/database/DATABASE_CONFIGURATION_MASTER_WORKING_PACKET.md>) — ثبت مرجع و قواعد اصلی پروتکل.
- [WAVE_EXECUTION_PLAN_V1.md](</D:/winprojects/analyzer/database/WAVE_EXECUTION_PLAN_V1.md>) — افزودن گیت اجباری پیش از صدور prompt تحویل.
- [TASK_CHECKLIST_REGISTER.md](</D:/winprojects/analyzer/database/TASK_CHECKLIST_REGISTER.md>) — افزودن کنترل‌های طراحی و verification به چک‌لیست مشترک.
- [DATABASE_CURRENT_STATE.md](</D:/winprojects/analyzer/database/DATABASE_CURRENT_STATE.md>) — ثبت پروتکل و وضعیت انتظار W2/W3.
- [WAVE_W3_REPORT.md](</D:/winprojects/analyzer/database/reports/waves/WAVE_W3_REPORT.md>) — ثبت دلیل آماده‌نبودن prompt تازه و حفظ وضعیت موج.
- [DB_WORK_LOG.md](</D:/winprojects/analyzer/database/reports/DB_WORK_LOG.md>) — ثبت این کار به‌عنوان DB-WL-085.

فرمان تجمیعی W3 از قبل در گزارش موج ثبت شده است؛ پس از پایان اجرای جاری W2، مالک می‌تواند همان فرمان را برای W3 اجرا کند:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w3 src\tests\test_period_assignment.py src\tests\test_canonical_writer.py src\tests\test_canonical_queries.py src\tests\test_excel_canonical_input.py src\tests\test_excel_adapter.py src\tests\test_canonical_ingestion_admission.py src\tests\test_codal_extraction.py src\tests\test_stage6_p25_selection.py src\tests\test_stage6_p25_adversarial.py src\tests\test_stage6_evaluation_foundation.py src\tests\test_market_fx_atomic_ingestion.py src\tests\test_ingestion_fx.py src\tests\test_ingestion_ohlc.py src\tests/test_share_history_ui.py src\tests/test_canonical_share_history.py src\tests/test_canonical_stage5_adapter.py src\tests/test_stage5_forecast.py src\tests\test_report_type_contract.py
```

مانع طراحیِ حل‌نشده این است که برای همهٔ Taskهای W3 مجموعهٔ کامل و رسمی معیارها/مخرج پذیرش در Master Packet موجود نیست. تا تعیین آن، W3 روی `NOT BASELINED` می‌ماند و prompt اجرایی جدید صادر نمی‌شود. بررسی `git diff --check` خطای قالب‌بندی نداد؛ هیچ آزمونی، migration یا عملیات پایگاه‌داده اجرا نشد. فایل `prompt.md` که پیش از این کار تغییر داشت، دست‌نخورده ماند.


(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w3_1 src\tests\test_period_assignment.py src\tests\test_canonical_writer.py src\tests\test_canonical_queries.py src\tests\test_excel_canonical_input.py src\tests\test_excel_adapter.py src\tests\test_canonical_ingestion_admission.py
>>
........................................................................................................      [100%]
104 passed in 1257.15s (0:20:57)
(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w3_2 src\tests\test_codal_extraction.py src\tests\test_stage6_p25_selection.py src\tests\test_stage6_p25_adversarial.py src\tests\test_stage6_evaluation_foundation.py src\tests\test_market_fx_atomic_ingestion.py src\tests\test_ingestion_fx.py
>>
.............................................................................................                    [100%]
93 passed in 409.71s (0:06:49)
(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_wave_w3_3 src\tests\test_ingestion_ohlc.py src\tests\test_share_history_ui.py src\tests\test_canonical_share_history.py src\tests\test_canonical_stage5_adapter.py src\tests\test_stage5_forecast.py src\tests\test_report_type_contract.py
>>
................................................................................................................ [ 29%]
................................................................................................................ [ 58%]
................................................................................................................ [ 87%]
.................................................                                                                [100%]
385 passed in 6.55s