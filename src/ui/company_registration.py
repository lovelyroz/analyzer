"""Tkinter company-registration screen using the canonical onboarding service."""
from __future__ import annotations

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from typing import Callable

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from src.companies.csv_import import preview_company_csv, register_company_csv_batch
from src.companies.service import (
    CompanyConfigurationError,
    JALALI_MONTH_NAMES,
    register_company,
)
from src.core.database import SessionLocal
from src.models.entity import Industry
from src.ingestion.codal.numbers import normalize_digits


class CompanyRegistrationWindow:
    """Register a company and its fiscal calendar in one caller-owned transaction."""

    def __init__(
        self,
        root: tk.Misc,
        session_factory: Callable[[], Session] = SessionLocal,
        on_registered: Callable[[int], None] | None = None,
    ):
        self.root = root
        self.session_factory = session_factory
        self.on_registered = on_registered
        self.window = tk.Toplevel(root)
        self.window.title("ثبت شرکت جدید")
        self.window.geometry("700x690")
        self.industry_ids: dict[str, int] = {}
        self.ticker_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.codal_var = tk.StringVar()
        self.national_id_var = tk.StringVar()
        self.industry_var = tk.StringVar()
        self.month_var = tk.StringVar()
        self.initial_shares_var = tk.StringVar()
        self.share_effective_date_var = tk.StringVar()
        self.software_start_date_var = tk.StringVar()
        self.recorded_by_var = tk.StringVar()
        self._build()
        self._load_industries()

    def _build(self) -> None:
        frame = ttk.Frame(self.window, padding=16)
        frame.pack(fill="both", expand=True)
        fields = (
            ("نماد معاملاتی", self.ticker_var),
            ("نام شرکت", self.name_var),
            ("شناسه CODAL (ورود توسط کاربر)", self.codal_var),
            ("شناسه ملی (اختیاری)", self.national_id_var),
        )
        for row, (label, variable) in enumerate(fields):
            ttk.Label(frame, text=label).grid(row=row, column=0, sticky="w", pady=6)
            ttk.Entry(frame, textvariable=variable, width=42).grid(
                row=row, column=1, sticky="ew", pady=6,
            )
        ttk.Label(frame, text="صنعت").grid(row=4, column=0, sticky="w", pady=6)
        self.industry_box = ttk.Combobox(
            frame, textvariable=self.industry_var, state="readonly", width=39,
        )
        self.industry_box.grid(row=4, column=1, sticky="ew", pady=6)
        ttk.Label(frame, text="ماه شروع سال مالی").grid(
            row=5, column=0, sticky="w", pady=6,
        )
        self.month_box = ttk.Combobox(
            frame, textvariable=self.month_var, state="readonly",
            values=JALALI_MONTH_NAMES, width=39,
        )
        self.month_box.grid(row=5, column=1, sticky="ew", pady=6)
        required_fields = (
            ("تعداد اولیه کل سهام", self.initial_shares_var),
            ("تاریخ مؤثر تعداد اولیه سهام (شمسی: 1404/01/01)", self.share_effective_date_var),
            ("تاریخ شروع ثبت اطلاعات شرکت در Analyzer (شمسی)", self.software_start_date_var),
            ("نام/شناسه ثبت‌کننده اطلاعات", self.recorded_by_var),
        )
        for offset, (label, variable) in enumerate(required_fields, start=6):
            ttk.Label(frame, text=label).grid(row=offset, column=0, sticky="w", pady=6)
            ttk.Entry(frame, textvariable=variable, width=42).grid(
                row=offset, column=1, sticky="ew", pady=6,
            )
        ttk.Label(
            frame,
            text="تمام موارد پایه الزامی‌اند. تاریخ شروع ثبت در Analyzer فقط مرز زمانی نگهداری اطلاعات توسط نرم‌افزار است و می‌تواند بعد از تاریخ مؤثر تاریخی سهام باشد. تا تکمیل ثبت شرکت و اطلاعات اولیه سهام، ورود گزارش مجاز نیست. شناسه CODAL توسط کاربر وارد می‌شود و صحت آن از CODAL استعلام نمی‌شود.",
            wraplength=620,
        ).grid(row=10, column=0, columnspan=2, sticky="w", pady=(12, 4))
        ttk.Button(
            frame, text="تکمیل پیش‌ثبت‌نام و فعال‌سازی شرکت", command=self._save,
        ).grid(row=11, column=1, sticky="e", pady=14)
        ttk.Button(
            frame, text="ورود گروهی شرکت‌ها از CSV", command=self._import_csv,
        ).grid(row=12, column=1, sticky="e", pady=6)
        frame.columnconfigure(1, weight=1)

    def _load_industries(self) -> None:
        session = self.session_factory()
        try:
            rows = session.scalars(
                select(Industry).order_by(Industry.industry_name, Industry.industry_id)
            ).all()
            self.industry_ids = {
                f"{row.industry_name} ({row.industry_code})": row.industry_id
                for row in rows
            }
            values = list(self.industry_ids)
            self.industry_box.configure(values=values)
            # Industry is an owner decision; never silently select the first catalog row.
            self.industry_var.set("")
        except SQLAlchemyError:
            messagebox.showerror(
                "خطا", "بارگذاری فهرست صنایع انجام نشد.", parent=self.window,
            )
        finally:
            session.close()

    def _import_csv(self) -> None:
        path = filedialog.askopenfilename(
            parent=self.window,
            title="انتخاب فایل CSV شرکت‌ها",
            filetypes=(("CSV", "*.csv"),),
        )
        if not path:
            return
        try:
            with open(path, "r", encoding="utf-8-sig", newline="") as handle:
                source = handle.read()
        except (OSError, UnicodeError) as exc:
            messagebox.showerror(
                "خطای فایل CSV", f"خواندن فایل ممکن نشد: {exc}", parent=self.window,
            )
            return

        session = self.session_factory()
        try:
            preview = preview_company_csv(session, source)
            if not preview.can_import:
                details = "\n".join(
                    f"ردیف {issue.line_number}: {issue.code} — {issue.detail}"
                    for issue in preview.issues[:30]
                )
                if len(preview.issues) > 30:
                    details += f"\n... و {len(preview.issues) - 30} خطای دیگر"
                messagebox.showerror(
                    "اعتبارسنجی CSV ناموفق",
                    f"هیچ شرکتی ثبت نمی‌شود.\n{details}",
                    parent=self.window,
                )
                return
            names = "\n".join(
                f"• {row.ticker} — {row.company_name} | صنعت: {row.industry_code} | "
                f"شروع سال مالی: {row.fiscal_year_start_month} | سهام: "
                f"{row.initial_shares_outstanding} | تاریخ سهام: "
                f"{row.initial_share_effective_jalali_date[0]:04d}/"
                f"{row.initial_share_effective_jalali_date[1]:02d}/"
                f"{row.initial_share_effective_jalali_date[2]:02d}"
                for row in preview.rows[:20]
            )
            if len(preview.rows) > 20:
                names += f"\n... و {len(preview.rows) - 20} شرکت دیگر"
            approved = messagebox.askyesno(
                "تأیید ثبت گروهی",
                f"{len(preview.rows)} شرکت اعتبارسنجی شدند.\n\n{names}\n\n"
                "با تأیید شما تمام شرکت‌ها در یک تراکنش ثبت می‌شوند. ادامه می‌دهید؟",
                parent=self.window,
            )
            if not approved:
                return
            company_ids = register_company_csv_batch(session, preview)
            session.commit()
        except Exception as exc:
            session.rollback()
            messagebox.showerror(
                "ثبت گروهی ناموفق",
                f"تراکنش کامل بازگردانی شد.\n{getattr(exc, 'code', type(exc).__name__)}",
                parent=self.window,
            )
            return
        finally:
            session.close()

        messagebox.showinfo(
            "ثبت گروهی انجام شد",
            f"{len(company_ids)} شرکت با موفقیت ثبت شدند.",
            parent=self.window,
        )
        if self.on_registered is not None:
            for company_id in company_ids:
                self.on_registered(company_id)

    def _save(self) -> None:
        industry_id = self.industry_ids.get(self.industry_var.get())
        month_name = self.month_var.get()
        try:
            if industry_id is None:
                raise CompanyConfigurationError("COMPANY_INDUSTRY_REQUIRED")
            if month_name not in JALALI_MONTH_NAMES:
                raise CompanyConfigurationError("FISCAL_YEAR_START_MONTH_REQUIRED")
            shares_text = normalize_digits(self.initial_shares_var.get()).strip().replace(",", "").replace("٬", "")
            if not shares_text.isdigit():
                raise CompanyConfigurationError("COMPANY_INITIAL_SHARE_COUNT_INVALID")
            def parse_jalali_date(raw: str, code: str) -> tuple[int, int, int]:
                normalized = normalize_digits(raw).strip().replace("-", "/").replace(".", "/")
                parts = normalized.split("/")
                if len(parts) != 3 or any(not part.isdigit() for part in parts):
                    raise CompanyConfigurationError(code)
                return tuple(int(part) for part in parts)
            share_effective_date = parse_jalali_date(
                self.share_effective_date_var.get(), "COMPANY_INITIAL_SHARE_DATE_INVALID",
            )
            software_start_date = parse_jalali_date(
                self.software_start_date_var.get(), "COMPANY_SOFTWARE_START_DATE_INVALID",
            )
            if not self.recorded_by_var.get().strip():
                raise CompanyConfigurationError("COMPANY_INITIAL_SHARE_RECORDED_BY_REQUIRED")
            session = self.session_factory()
            try:
                company = register_company(
                    session,
                    ticker=self.ticker_var.get(),
                    company_name=self.name_var.get(),
                    industry_id=industry_id,
                    codal_symbol=self.codal_var.get(),
                    national_id=self.national_id_var.get().strip() or None,
                    fiscal_year_start_month=JALALI_MONTH_NAMES.index(month_name) + 1,
                    initial_shares_outstanding=int(shares_text),
                    initial_share_effective_jalali_date=share_effective_date,
                    software_use_start_jalali_date=software_start_date,
                    recorded_by=self.recorded_by_var.get().strip(),
                )
                session.commit()
                company_id = company.company_id
            except Exception:
                session.rollback()
                raise
            finally:
                session.close()
        except CompanyConfigurationError as exc:
            messagebox.showerror(
                "خطای ثبت شرکت", str(exc), parent=self.window,
            )
            return
        except SQLAlchemyError:
            messagebox.showerror(
                "خطا", "ثبت شرکت انجام نشد؛ تراکنش بازگردانی شد.",
                parent=self.window,
            )
            return

        messagebox.showinfo(
            "ثبت شد", f"شرکت با شناسهٔ {company_id} ثبت شد.",
            parent=self.window,
        )
        if self.on_registered is not None:
            self.on_registered(company_id)
        self.window.destroy()


def register_company_menu_action(
    menu: tk.Menu,
    parent: tk.Misc,
    on_registered: Callable[[int], None] | None = None,
) -> None:
    """Attach company registration to an existing host menu without new Tk roots."""
    menu.add_command(
        label="ثبت شرکت جدید",
        command=lambda: CompanyRegistrationWindow(
            parent, on_registered=on_registered,
        ),
    )
