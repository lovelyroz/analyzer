گزارش کامل Task 058، مطابق `PROMPT.md`:

1. **فایل‌های تغییرکرده**
   - `src/tests/test_stage2_kpis.py`: آزمون ساعت ثابت را گسترش دادم تا هر ۲۱ خروجی timestampدار KPI را پوشش دهد.
   - `src/tests/test_stage4_trend.py`: آزمون freeze-clock را با assertionهای تغییرات ۳، ۶ و ۱۲ماهه تکمیل کردم.
   - `STAGE7_MASTER_WORKING_PACKET.md`: وضعیت Task را به‌دلیل ناقص‌بودن regression واقعی ingestion، از DONE به **PARTIAL** اصلاح کردم.

2. **تعداد محل‌های `utcnow()` اصلاح‌شده در این نوبت: صفر.** ۲۴ محل تاریخی گزارش‌شده پیش از این نوبت اصلاح شده بودند؛ بررسی فایل‌های هدف، از جمله facade مربوط به ingestion، نشان نداد موردی از `utcnow()` باقی مانده باشد.

3. **روش و قرارداد زمان:** timestampهای موجود با `datetime.now(timezone.utc).replace(tzinfo=None)` ساخته می‌شوند. ابتدا زمان با UTC صریح گرفته می‌شود و سپس timezone حذف می‌شود تا مقدار خروجی همچنان naive UTC باشد. فرمول‌های KPI و Trend را تغییر ندادم و warningها را filter یا مخفی نکردم.

4. **Regressionها:** پوشش ساعت ثابت و naive UTC برای ۲۱ خروجی KPI گسترش یافت؛ آزمون Trend زمان ثابت و مقادیر محاسباتی سه افق را بررسی می‌کند. آزمون Stage 1 موجود فقط قرارداد مدل را می‌سنجد؛ regression ساعت ثابت برای مسیر واقعی ingestion اضافه نشده است.

5. **فرمان پیشنهادی برای اجرای مالک** (تست‌ها را اجرا نکردم):

   ```powershell
   python -m pytest D:\winprojects\analyzer\src\tests\test_stage1_rules.py D:\winprojects\analyzer\src\tests\test_stage2_kpis.py D:\winprojects\analyzer\src\tests\test_stage4_trend.py
   ```

   شما نتیجهٔ **۱۳۳ passed in 1.95s** را گزارش کردید. چون فرمان دقیق اجراشده را نفرستادید، نمی‌توانم تأیید کنم که همین سه فایل اجرا شده‌اند.

6. **وضعیت نهایی: PARTIAL.** مانع DONE شدن، نبود regression ساعت ثابت برای مسیر واقعی ingestion است. فایل سرویس واقعی خارج از محدودهٔ تغییرات مجاز بود و فقط با اجازهٔ خواندن بررسی شد؛ بنابراین آن مسیر را تغییر ندادم.