`PROMPT.md` را اجرا کردم. تغییرات مربوط به اصلاح fixtureها و جداکردن آزمون مستقیم SQL از آزمون تأیید و زنجیرهٔ نسخه‌ها در فایل آزمون موجود است. همچنین انتظار خطای آزمون lineage را با رفتار فعلی اعتبارسنجی هماهنگ کردم: بازهٔ فرزند بیرون از BODY آن است، پس باید `TEMPLATE_SPAN_BODY_INVALID` دریافت شود؛ آزمون مجاور همچنان هم‌پوشانی بین گره‌ها را بررسی می‌کند.

فقط این فایل تغییر کرده است: [test_template_catalog_repository.py](/D:/winprojects/analyzer/src/tests/test_template_catalog_repository.py:797)

در چهار fixture مالکیت والد و فرزند بدون هم‌پوشانی تنظیم شده و وراثت هدر حفظ شده است. آزمون مستقیم SQL هم در حالت DRAFT می‌ماند و بررسی‌های trigger/constraint را انجام می‌دهد؛ آزمون جداگانهٔ round-trip، تعریف کامل را تأیید می‌کند و زنجیرهٔ supersession را بررسی می‌کند، بنابراین اعتبارسنجی fingerprint دور زده یا تضعیف نشده است.

`zErrors.md` هنوز نتیجهٔ قبلیِ ۱ شکست و ۲۴ موفق را دارد؛ معلوم نیست پس از این اصلاح نتیجه چه شده باشد. آزمون یا migration اجرا نکردم و تا اجرای دوبارهٔ آزمون توسط شما نمی‌توانم تأیید کنم که regression برطرف شده است. دستور اجرا:

```powershell
.\.venv\Scripts\python.exe -m pytest -q src\tests\test_template_catalog_repository.py
```


(analyzer) PS D:\winprojects\analyzer> .\.venv\Scripts\python.exe -m pytest -q src\tests\test_template_catalog_repository.py
.........................                                                                                     [100%]
25 passed in 8.74s