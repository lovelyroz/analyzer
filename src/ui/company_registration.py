"""Tkinter company-registration screen using the canonical onboarding service."""
from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk
from typing import Callable

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from src.companies.service import (
    CompanyConfigurationError,
    JALALI_MONTH_NAMES,
    register_company,
)
from src.core.database import SessionLocal
from src.models.entity import Industry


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
        self.window.geometry("620x430")
        self.industry_ids: dict[str, int] = {}
        self.ticker_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.codal_var = tk.StringVar()
        self.national_id_var = tk.StringVar()
        self.industry_var = tk.StringVar()
        self.month_var = tk.StringVar()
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
        ttk.Label(
            frame,
            text="شناسه CODAL توسط کاربر وارد می‌شود و صحت آن از CODAL استعلام نمی‌شود.",
            wraplength=500,
        ).grid(row=6, column=0, columnspan=2, sticky="w", pady=(12, 4))
        ttk.Button(
            frame, text="ثبت شرکت", command=self._save,
        ).grid(row=7, column=1, sticky="e", pady=14)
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

    def _save(self) -> None:
        industry_id = self.industry_ids.get(self.industry_var.get())
        month_name = self.month_var.get()
        try:
            if industry_id is None:
                raise CompanyConfigurationError("COMPANY_INDUSTRY_REQUIRED")
            if month_name not in JALALI_MONTH_NAMES:
                raise CompanyConfigurationError("FISCAL_YEAR_START_MONTH_REQUIRED")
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
