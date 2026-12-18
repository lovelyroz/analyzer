"""Company-scoped manual share-history form (standalone Tkinter component)."""
from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk
from typing import Callable

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from src.core.database import SessionLocal
from src.ingestion.share_history import (
    ShareObservationError, record_share_observation,
    set_company_software_use_start,
)
from src.models.canonical_share import CanonicalShareObservation
from src.models.canonical_share import CompanySoftwareLifecycle
from src.models.entity import Company


def register_share_history_menu_action(menu: tk.Menu, parent: tk.Misc) -> None:
    """Attach this screen to an existing application's Tk menu.

    The repository has no application shell or navigation builder yet. Hosts
    that own a menu can register the feature through this small integration
    point without creating another Tk root or event loop.
    """
    menu.add_command(
        label="تاریخچه تعداد سهام",
        command=lambda: ShareHistoryWindow(parent),
    )


def _parse_jalali(value: str) -> tuple[int, int, int]:
    try:
        parts = tuple(int(part) for part in value.strip().split("-"))
    except (TypeError, ValueError) as exc:
        raise ValueError("تاریخ را با قالب YYYY-MM-DD وارد کنید") from exc
    if len(parts) != 3:
        raise ValueError("تاریخ را با قالب YYYY-MM-DD وارد کنید")
    from src.core.jalali import validate_jalali_date
    try:
        return validate_jalali_date(parts, label="jalali_date")
    except ValueError as exc:
        raise ValueError("تاریخ جلالی معتبر نیست") from exc


class ShareHistoryWindow:
    """Manual editor scoped to one selected Company row at a time."""

    def __init__(self, root: tk.Misc, session_factory: Callable[[], Session] = SessionLocal):
        self.root = root
        self.session_factory = session_factory
        self.companies: dict[str, int] = {}
        self.window = tk.Toplevel(root)
        self.window.title("تاریخچه تعداد کل سهام شرکت")
        self.window.geometry("1100x680")
        self.company_var = tk.StringVar()
        self.start_var = tk.StringVar()
        self.count_var = tk.StringVar()
        self.effective_var = tk.StringVar()
        self.supersedes_var = tk.StringVar()
        self.recorded_by_var = tk.StringVar()
        self.reason_var = tk.StringVar()
        self._build()
        self._load_companies()

    def _build(self) -> None:
        frame = ttk.Frame(self.window, padding=12)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text="شرکت").grid(row=0, column=0, sticky="w")
        self.company_box = ttk.Combobox(frame, textvariable=self.company_var,
                                        state="readonly", width=54)
        self.company_box.grid(row=0, column=1, columnspan=3, sticky="ew", pady=4)
        self.company_box.bind("<<ComboboxSelected>>", lambda _event: self._company_changed())

        ttk.Label(frame, text="شروع استفاده (جلالی YYYY-MM-DD)").grid(row=1, column=0, sticky="w")
        ttk.Entry(frame, textvariable=self.start_var, width=20).grid(row=1, column=1, sticky="w", pady=4)
        ttk.Button(frame, text="ذخیره شروع استفاده", command=self._save_start).grid(row=1, column=2, sticky="w")

        ttk.Label(frame, text="تعداد کل سهام").grid(row=2, column=0, sticky="w")
        ttk.Entry(frame, textvariable=self.count_var, width=24).grid(row=2, column=1, sticky="w", pady=4)
        ttk.Label(frame, text="تاریخ مؤثر (جلالی YYYY-MM-DD)").grid(row=3, column=0, sticky="w")
        ttk.Entry(frame, textvariable=self.effective_var, width=24).grid(row=3, column=1, sticky="w", pady=4)
        ttk.Label(frame, text="شناسه اپراتور (الزامی)").grid(row=4, column=0, sticky="w")
        ttk.Entry(frame, textvariable=self.recorded_by_var, width=54).grid(row=4, column=1, columnspan=3, sticky="ew", pady=4)
        ttk.Label(frame, text="دلیل ثبت / اصلاح (الزامی)").grid(row=5, column=0, sticky="w")
        ttk.Entry(frame, textvariable=self.reason_var, width=54).grid(row=5, column=1, columnspan=3, sticky="ew", pady=4)
        ttk.Label(frame, text="اصلاح رکورد (اختیاری)").grid(row=6, column=0, sticky="w")
        self.correction_box = ttk.Combobox(frame, textvariable=self.supersedes_var,
                                           state="readonly", width=54)
        self.correction_box.grid(row=6, column=1, columnspan=3, sticky="ew", pady=4)
        ttk.Button(frame, text="ثبت مشاهده", command=self._save_observation).grid(row=7, column=1, sticky="w", pady=8)

        self.history = ttk.Treeview(
            frame, columns=("id", "effective", "shares", "recorded", "operator", "reason", "supersedes"),
            show="headings", height=15,
        )
        for key, title, width in (
            ("id", "شناسه", 70), ("effective", "تاریخ مؤثر جلالی", 150),
            ("shares", "تعداد سهام", 150), ("recorded", "ثبت‌شده در UTC", 210),
            ("operator", "شناسه اپراتور", 130), ("reason", "دلیل", 220),
            ("supersedes", "اصلاح رکورد", 90),
        ):
            self.history.heading(key, text=title)
            self.history.column(key, width=width, anchor="center")
        self.history.grid(row=8, column=0, columnspan=4, sticky="nsew", pady=8)
        frame.columnconfigure(1, weight=1)
        frame.rowconfigure(8, weight=1)

    def _selected_company_id(self) -> int | None:
        return self.companies.get(self.company_var.get())

    def _load_companies(self) -> None:
        try:
            with self.session_factory() as session:
                companies = session.scalars(select(Company).where(
                    Company.is_active.is_(True)
                ).order_by(Company.company_name, Company.company_id)).all()
        except SQLAlchemyError:
            messagebox.showerror(
                "خطا", "بارگذاری فهرست شرکت‌ها از پایگاه داده انجام نشد.",
                parent=self.window,
            )
            return
        self.companies = {
            f"{company.company_name} ({company.ticker}) — {company.company_id}": company.company_id
            for company in companies
        }
        values = list(self.companies)
        self.company_box.configure(values=values)
        if values:
            self.company_box.current(0)
            self._company_changed()

    def _company_changed(self) -> None:
        company_id = self._selected_company_id()
        self.history.delete(*self.history.get_children())
        self.correction_box.configure(values=())
        self.supersedes_var.set("")
        if company_id is None:
            return
        try:
            with self.session_factory() as session:
                lifecycle = session.get(CompanySoftwareLifecycle, company_id)
                rows = session.scalars(select(CanonicalShareObservation).where(
                    CanonicalShareObservation.company_id == company_id
                ).order_by(CanonicalShareObservation.effective_jalali_year,
                           CanonicalShareObservation.effective_jalali_month,
                           CanonicalShareObservation.effective_jalali_day,
                           CanonicalShareObservation.recorded_at,
                           CanonicalShareObservation.share_observation_id)).all()
        except SQLAlchemyError:
            messagebox.showerror(
                "خطا", "خواندن تاریخچهٔ سهام از پایگاه داده انجام نشد.",
                parent=self.window,
            )
            return
        if lifecycle:
            self.start_var.set("%04d-%02d-%02d" % (
                lifecycle.software_use_start_jalali_year,
                lifecycle.software_use_start_jalali_month,
                lifecycle.software_use_start_jalali_day,
            ))
        else:
            self.start_var.set("")
        choices = []
        superseded_ids = {row.supersedes_observation_id for row in rows
                          if row.supersedes_observation_id is not None}
        for row in rows:
            effective = (row.effective_jalali_year, row.effective_jalali_month,
                         row.effective_jalali_day)
            self.history.insert("", "end", values=(
                row.share_observation_id, "%04d-%02d-%02d" % effective,
                row.shares_outstanding, row.recorded_at.isoformat() + "Z",
                row.recorded_by or "(legacy)", row.change_reason or "(legacy)",
                row.supersedes_observation_id or "",
            ))
            if row.share_observation_id not in superseded_ids:
                choices.append(f"{row.share_observation_id} — {'%04d-%02d-%02d' % effective} — {row.shares_outstanding}")
        self.correction_box.configure(values=choices)

    def _save_start(self) -> None:
        company_id = self._selected_company_id()
        if company_id is None:
            messagebox.showerror("خطا", "ابتدا شرکت را انتخاب کنید", parent=self.window)
            return
        try:
            start = _parse_jalali(self.start_var.get())
            with self.session_factory() as session:
                result = set_company_software_use_start(
                    session, company_id=company_id, start_jalali_date=start,
                )
                session.commit()
            self.start_var.set("%04d-%02d-%02d" % result)
            messagebox.showinfo("ثبت شد", "تاریخ شروع استفاده ذخیره شد", parent=self.window)
        except (ValueError, ShareObservationError) as exc:
            messagebox.showerror("خطا", str(exc), parent=self.window)
        except SQLAlchemyError:
            messagebox.showerror(
                "خطا", "ذخیرهٔ تاریخ شروع استفاده در پایگاه داده انجام نشد.",
                parent=self.window,
            )

    def _save_observation(self) -> None:
        company_id = self._selected_company_id()
        if company_id is None:
            messagebox.showerror("خطا", "ابتدا شرکت را انتخاب کنید", parent=self.window)
            return
        try:
            count = int(self.count_var.get().strip())
            effective = _parse_jalali(self.effective_var.get())
            choice = self.supersedes_var.get().strip()
            parent_id = int(choice.split(" — ", 1)[0]) if choice else None
            with self.session_factory() as session:
                receipt = record_share_observation(
                    session, company_id=company_id,
                    shares_outstanding=count,
                    effective_jalali_date=effective,
                    recorded_by=self.recorded_by_var.get(),
                    change_reason=self.reason_var.get(),
                    supersedes_observation_id=parent_id,
                )
                session.commit()
            self._company_changed()
            messagebox.showinfo(
                "ثبت شد",
                f"شناسه: {receipt.share_observation_id}\nثبت UTC: {receipt.recorded_at_utc}",
                parent=self.window,
            )
        except (ValueError, ShareObservationError) as exc:
            messagebox.showerror("خطا", str(exc), parent=self.window)
        except SQLAlchemyError:
            messagebox.showerror(
                "خطا", "ثبت مشاهدهٔ سهام در پایگاه داده انجام نشد.",
                parent=self.window,
            )
