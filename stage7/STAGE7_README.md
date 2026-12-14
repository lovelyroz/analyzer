# Stage 7 Documentation Hub

این پوشه مرکز اسناد کنترلی و اجرایی Stage 7 است. تمام فایل‌های این مجموعه با پیشوند `STAGE7_` نام‌گذاری شده‌اند تا کنار هم دیده شوند.

## نقطهٔ شروع
1. [وضعیت فعلی](STAGE7_CURRENT_STATE.md) — خلاصهٔ وضعیت، موانع و ترتیب ادامه.
2. [قرارداد Valuation](../07_Stage7_Valuation.md) — مرجع قرارداد و معماری Stage 7.
3. [Master Working Packet](../STAGE7_MASTER_WORKING_PACKET.md) — تنها مرجع رسمی Task ID، Outcome، Acceptance Criteria، وابستگی و وضعیت.
4. [طرح موج‌ها](STAGE7_WAVE_EXECUTION_PLAN_V1.md) — تخصیص Taskهای موجود به موج‌های اجرایی.
5. [ثبت‌نام Taskها](STAGE7_TASK_CHECKLIST_REGISTER.md) — نمای ردیابی ACها؛ بدون اختیار تغییر وضعیت رسمی.
6. [قرارداد تصمیم‌های S0](STAGE7_S0_OWNER_DECISION_CONTRACT_V1.md) — بستهٔ آماده‌سازی تصمیم‌های OD-01 تا OD-06.
7. [پروتکل کنترل اجرا](STAGE7_EXECUTION_CONTROL_PROTOCOL_V1.md) — قواعد مشترک کشف، اجرا، آزمون و تطبیق.

## مرجعیت
- قرارداد معماری مصوب: `07_Stage7_Valuation.md` و تصمیم‌های معتبر مالک.
- وضعیت و معیار رسمی Taskها: فقط `STAGE7_MASTER_WORKING_PACKET.md`.
- این پوشه اسناد برنامه‌ریزی و کنترل را نگه می‌دارد و Task جدید یا وضعیت رسمی ایجاد نمی‌کند.
- گزارش کار و گزارش‌های ممیزی، شواهد تاریخی‌اند؛ مرجع مستقل وضعیت نیستند.
- هیچ سند این پوشه اجازهٔ ادعای full PIT، وجود vintage یا calibration، یا تکمیل E2E بدون شاهد را نمی‌دهد.

## نگهداری
هر Wave پیش از اجرا باید Contract اختصاصی داشته باشد که Outcome و ACهای موجود را بدون تغییر معنایی نقل کند. تغییر وضعیت رسمی فقط پس از تطبیق شواهد در Master Packet مجاز است.
