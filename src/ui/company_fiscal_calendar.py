"""Explicit editor for a company's canonical Jalali fiscal calendar."""
from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk
from src.api.client import ApiClient, ApiClientError
from src.ui.operation_logging import log_ui_failure

JALALI_MONTH_NAMES = (
    "فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور",
    "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند",
)


class CompanyFiscalCalendarWindow:
    """View and explicitly update the saved fiscal-year start month per company."""

    def __init__(
        self,
        root: tk.Misc,
        api_client: ApiClient,
    ) -> None:
        self.root = root
        self.api_client = api_client
        self.companies: dict[str, int] = {}
        self.window = tk.Toplevel(root)
        self.window.title("تنظیم تقویم مالی شرکت")
        self.window.geometry("620x260")
        self.company_var = tk.StringVar()
        self.month_var = tk.StringVar()
        self.status_var = tk.StringVar()
        self._build()
        self._load_companies()

    def _build(self) -> None:
        frame = ttk.Frame(self.window, padding=16)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text="شرکت").grid(row=0, column=0, sticky="w", pady=8)
        self.company_box = ttk.Combobox(
            frame, textvariable=self.company_var, state="readonly", width=48,
        )
        self.company_box.grid(row=0, column=1, sticky="ew", pady=8)
        self.company_box.bind(
            "<<ComboboxSelected>>", lambda _event: self._company_changed(),
        )
        ttk.Label(frame, text="ماه شروع سال مالی").grid(
            row=1, column=0, sticky="w", pady=8,
        )
        self.month_box = ttk.Combobox(
            frame, textvariable=self.month_var, state="readonly",
            values=JALALI_MONTH_NAMES, width=45,
        )
        self.month_box.grid(row=1, column=1, sticky="ew", pady=8)
        ttk.Label(
            frame, textvariable=self.status_var, wraplength=520,
        ).grid(row=2, column=0, columnspan=2, sticky="w", pady=(8, 12))
        ttk.Button(
            frame, text="ذخیره تغییر صریح", command=self._save,
        ).grid(row=3, column=1, sticky="e", pady=8)
        frame.columnconfigure(1, weight=1)

    def _load_companies(self) -> None:
        try:
            rows = self.api_client.list_companies()
        except ApiClientError as exc:
            log_ui_failure("fiscal_calendar.list_companies", exc)
            messagebox.showerror(
                "خطا", "بارگذاری فهرست شرکت‌ها انجام نشد.", parent=self.window,
            )
            return
        self.companies = {
            f"{row['company_name']} ({row['ticker']}) — {row['company_id']}": row["company_id"]
            for row in rows
        }
        values = list(self.companies)
        self.company_box.configure(values=values)
        # Company selection is an owner decision; never target the first row implicitly.
        self.company_var.set("")
        self.month_var.set("")
        if values:
            self.status_var.set("شرکت موردنظر را صریحاً انتخاب کنید.")
        else:
            self.status_var.set("هنوز شرکت فعالی برای تنظیم تقویم مالی ثبت نشده است.")

    def _selected_company_id(self) -> int | None:
        return self.companies.get(self.company_var.get())

    def _company_changed(self) -> None:
        company_id = self._selected_company_id()
        if company_id is None:
            self.month_var.set("")
            self.status_var.set("ابتدا شرکت را انتخاب کنید.")
            return
        try:
            calendar = self.api_client.get_fiscal_calendar(company_id)
        except ApiClientError as exc:
            log_ui_failure("fiscal_calendar.get_company_calendar", exc)
            messagebox.showerror(
                "خطا", "خواندن تنظیم تقویم مالی شرکت انجام نشد.",
                parent=self.window,
            )
            return
        if calendar.get("fiscal_year_start_month") is None:
            self.month_var.set("")
            self.status_var.set(
                "برای این شرکت ماه شروع سال مالی ثبت نشده است؛ مقدار را صریحاً انتخاب کنید."
            )
            return
        month = calendar["fiscal_year_start_month"]
        if type(month) is not int or not 1 <= month <= 12:
            self.month_var.set("")
            self.status_var.set(
                "تنظیم ذخیره‌شده معتبر نیست؛ تا بررسی، از آن استفاده نکنید."
            )
            return
        self.month_var.set(JALALI_MONTH_NAMES[month - 1])
        self.status_var.set(
            f"تنظیم فعلی: {JALALI_MONTH_NAMES[month - 1]}؛ تغییر فقط با انتخاب و ذخیره صریح شما انجام می‌شود."
        )

    def _save(self) -> None:
        company_id = self._selected_company_id()
        month_name = self.month_var.get()
        if company_id is None:
            messagebox.showerror(
                "خطا", "ابتدا شرکت را انتخاب کنید.", parent=self.window,
            )
            return
        if month_name not in JALALI_MONTH_NAMES:
            messagebox.showerror(
                "خطا", "ماه شروع سال مالی را صریحاً انتخاب کنید.",
                parent=self.window,
            )
            return
        month = JALALI_MONTH_NAMES.index(month_name) + 1
        try:
            self.api_client.update_fiscal_calendar(company_id, month)
        except ApiClientError as exc:
            log_ui_failure("fiscal_calendar.update_company_calendar", exc)
            messagebox.showerror(
                "خطا", f"ذخیره تنظیم تقویم مالی انجام نشد: {exc.code}",
                parent=self.window,
            )
            return
        self._company_changed()
        messagebox.showinfo(
            "ثبت شد", "تنظیم تقویم مالی شرکت ذخیره شد.",
            parent=self.window,
        )


def register_company_fiscal_calendar_menu_action(
    menu: tk.Menu, parent: tk.Misc, api_client: ApiClient
) -> None:
    """Attach the company fiscal-calendar editor to an existing host menu."""
    menu.add_command(
        label="تنظیم تقویم مالی شرکت",
        command=lambda: CompanyFiscalCalendarWindow(parent, api_client),
    )
