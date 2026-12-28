"""Active-company browser grouped by industry."""
from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk
from typing import Callable

from src.api.client import ApiClient, ApiClientError
from src.ui.operation_logging import log_ui_failure


class CompanyManagementWindow:
    """Browse active companies by industry and search identifying fields."""

    def __init__(
        self,
        root: tk.Misc,
        api_client: ApiClient,
        on_close: Callable[[], None] | None = None,
    ) -> None:
        self.api_client = api_client
        self.on_close = on_close
        self.window = tk.Toplevel(root)
        self.window.title("مدیریت شرکت‌ها")
        self.window.geometry("920x600")
        self.window.minsize(720, 420)
        self.search_var = tk.StringVar()
        self.status_var = tk.StringVar(value="در حال بارگذاری فهرست شرکت‌ها...")
        self._companies: list[dict] = []
        self._show_inactive = False
        self._build()
        self.search_var.trace_add("write", self._search_changed)
        self.window.protocol("WM_DELETE_WINDOW", self._close)
        self.refresh()

    def _build(self) -> None:
        frame = ttk.Frame(self.window, padding=12)
        frame.pack(fill="both", expand=True)

        toolbar = ttk.Frame(frame)
        toolbar.pack(fill="x", pady=(0, 10))
        ttk.Label(toolbar, text="جست‌وجو (نام شرکت یا نماد)").pack(
            side="right", padx=(0, 8)
        )
        ttk.Entry(toolbar, textvariable=self.search_var, width=36).pack(
            side="right", padx=4
        )
        ttk.Button(toolbar, text="تازه‌سازی", command=self.refresh).pack(
            side="left", padx=4
        )
        ttk.Button(
            toolbar, text="ویرایش نام و نماد", command=self._edit_selected
        ).pack(side="left", padx=4)
        self.inactive_button = ttk.Button(
            toolbar, text="نمایش شرکت‌های غیرفعال",
            command=self._toggle_inactive,
        )
        self.inactive_button.pack(side="left", padx=4)
        self.deactivate_button = ttk.Button(
            toolbar, text="غیرفعال‌سازی شرکت", command=self._deactivate_selected
        )
        self.deactivate_button.pack(side="left", padx=4)
        self.activate_button = ttk.Button(
            toolbar, text="فعال‌سازی مجدد شرکت", command=self._activate_selected,
            state="disabled",
        )
        self.activate_button.pack(side="left", padx=4)

        columns = ("ticker", "company_name", "codal_symbol", "national_id")
        self.tree = ttk.Treeview(
            frame, columns=columns, show="tree headings", selectmode="browse"
        )
        self.tree.heading("#0", text="صنعت")
        self.tree.column("#0", width=190, minwidth=140)
        for key, title, width in (
            ("ticker", "نماد", 110),
            ("company_name", "نام شرکت", 300),
            ("codal_symbol", "نماد CODAL", 130),
            ("national_id", "شناسه ملی", 150),
        ):
            self.tree.heading(key, text=title)
            self.tree.column(key, width=width, anchor="center")
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<Double-1>", self._show_selected)

        ttk.Label(frame, textvariable=self.status_var, anchor="w").pack(
            fill="x", pady=(8, 0)
        )

    def refresh(self) -> None:
        try:
            self._companies = (
                self.api_client.list_inactive_companies()
                if self._show_inactive else self.api_client.list_companies()
            )
        except ApiClientError as exc:
            log_ui_failure("company_management.list_companies", exc)
            self.status_var.set(f"بارگذاری فهرست شرکت‌ها ناموفق بود: {exc.code}")
            messagebox.showerror(
                "خطا", f"فهرست شرکت‌ها بارگذاری نشد: {exc.code}",
                parent=self.window,
            )
            return
        self._render()

    def _toggle_inactive(self) -> None:
        self._show_inactive = not self._show_inactive
        self.inactive_button.configure(
            text=(
                "نمایش شرکت‌های فعال"
                if self._show_inactive else "نمایش شرکت‌های غیرفعال"
            )
        )
        self.deactivate_button.configure(
            state="disabled" if self._show_inactive else "normal"
        )
        self.activate_button.configure(
            state="normal" if self._show_inactive else "disabled"
        )
        self.refresh()

    def _deactivate_selected(self) -> None:
        if self._show_inactive:
            return
        selection = self.tree.selection()
        if not selection or not selection[0].startswith("company:"):
            messagebox.showwarning(
                "انتخاب شرکت", "ابتدا یک شرکت فعال را انتخاب کنید.",
                parent=self.window,
            )
            return
        company_id = int(selection[0].split(":", 1)[1])
        company = next(
            (row for row in self._companies
             if int(row["company_id"]) == company_id),
            None,
        )
        if company is None:
            self.refresh()
            return
        confirmed = messagebox.askyesno(
            "تأیید غیرفعال‌سازی",
            (
                f"شرکت «{company.get('company_name') or company_id}» غیرفعال شود؟\n\n"
                "سوابق و گزارش‌های قبلی حذف نمی‌شوند؛ اما شرکت از فهرست "
                "شرکت‌های فعال و گردش‌کارهای جدید خارج خواهد شد."
            ),
            parent=self.window,
        )
        if not confirmed:
            return
        try:
            self.api_client.deactivate_company(company_id)
        except ApiClientError as exc:
            log_ui_failure("company_management.deactivate_company", exc)
            messagebox.showerror(
                "غیرفعال‌سازی ناموفق",
                f"عملیات انجام نشد: {exc.code}",
                parent=self.window,
            )
            return
        self.refresh()
        messagebox.showinfo(
            "انجام شد", "شرکت غیرفعال شد و سوابق آن حفظ شدند.",
            parent=self.window,
        )

    def _activate_selected(self) -> None:
        if not self._show_inactive:
            return
        selection = self.tree.selection()
        if not selection or not selection[0].startswith("company:"):
            messagebox.showwarning(
                "انتخاب شرکت", "ابتدا یک شرکت غیرفعال را انتخاب کنید.",
                parent=self.window,
            )
            return
        company_id = int(selection[0].split(":", 1)[1])
        company = next(
            (row for row in self._companies
             if int(row["company_id"]) == company_id),
            None,
        )
        if company is None:
            self.refresh()
            return
        confirmed = messagebox.askyesno(
            "تأیید فعال‌سازی مجدد",
            (
                f"شرکت «{company.get('company_name') or company_id}» دوباره فعال شود؟\n\n"
                "شرکت به فهرست فعال بازمی‌گردد؛ سوابق تاریخی و گزارش‌های قبلی "
                "بدون تغییر حفظ می‌شوند."
            ),
            parent=self.window,
        )
        if not confirmed:
            return
        try:
            self.api_client.activate_company(company_id)
        except ApiClientError as exc:
            log_ui_failure("company_management.activate_company", exc)
            messagebox.showerror(
                "فعال‌سازی ناموفق",
                f"عملیات انجام نشد: {exc.code}",
                parent=self.window,
            )
            return
        self.refresh()
        messagebox.showinfo(
            "انجام شد", "شرکت دوباره فعال شد و به فهرست شرکت‌های فعال بازگشت.",
            parent=self.window,
        )

    def _search_changed(self, *_args: object) -> None:
        self._render()

    def _render(self) -> None:
        self.tree.delete(*self.tree.get_children())
        query = self.search_var.get().strip().casefold()
        grouped: dict[tuple[int, str, str], list[dict]] = {}
        for company in self._companies:
            industry_key = (
                int(company["industry_id"]),
                str(company["industry_name"]),
                str(company["industry_code"]),
            )
            searchable = " ".join(
                str(company.get(key) or "")
                for key in ("company_name", "ticker", "codal_symbol")
            ).casefold()
            if query and query not in searchable:
                continue
            grouped.setdefault(industry_key, []).append(company)

        visible_count = 0
        for (industry_id, industry_name, industry_code), companies in sorted(
            grouped.items(), key=lambda item: (item[0][1], item[0][2])
        ):
            parent_id = f"industry:{industry_id}"
            self.tree.insert(
                "", "end", iid=parent_id,
                text=f"{industry_name} ({industry_code})",
                values=("", "", "", ""), open=True,
            )
            for company in sorted(
                companies,
                key=lambda row: (
                    str(row["company_name"]).casefold(),
                    str(row["ticker"]).casefold(),
                ),
            ):
                self.tree.insert(
                    parent_id, "end", iid=f"company:{company['company_id']}",
                    text="",
                    values=(
                        company.get("ticker") or "",
                        company.get("company_name") or "",
                        company.get("codal_symbol") or "",
                        company.get("national_id") or "",
                    ),
                )
                visible_count += 1

        total = len(self._companies)
        if visible_count:
            category = "غیرفعال" if self._show_inactive else "فعال"
            self.status_var.set(
                f"{visible_count} شرکت از {total} شرکت {category} نمایش داده می‌شود."
            )
        elif query:
            self.status_var.set("شرکتی با این مشخصات پیدا نشد.")
        elif self._show_inactive:
            self.status_var.set("شرکت غیرفعالی ثبت نشده است.")
        else:
            self.status_var.set("هنوز شرکت فعالی ثبت نشده است.")

    def _edit_selected(self) -> None:
        selection = self.tree.selection()
        if not selection or not selection[0].startswith("company:"):
            messagebox.showwarning(
                "انتخاب شرکت", "ابتدا یک شرکت را از فهرست انتخاب کنید.",
                parent=self.window,
            )
            return
        company_id = int(selection[0].split(":", 1)[1])
        company = next(
            (row for row in self._companies
             if int(row["company_id"]) == company_id),
            None,
        )
        if company is None:
            self.refresh()
            return

        editor = tk.Toplevel(self.window)
        editor.title("ویرایش مشخصات شرکت")
        editor.geometry("520x300")
        editor.transient(self.window)
        editor.grab_set()

        ticker_var = tk.StringVar(value=str(company.get("ticker") or ""))
        name_var = tk.StringVar(value=str(company.get("company_name") or ""))
        frame = ttk.Frame(editor, padding=16)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="نماد معاملاتی").grid(
            row=0, column=0, sticky="w", pady=8
        )
        ttk.Entry(frame, textvariable=ticker_var, width=42).grid(
            row=0, column=1, sticky="ew", pady=8
        )
        ttk.Label(frame, text="نام شرکت").grid(
            row=1, column=0, sticky="w", pady=8
        )
        ttk.Entry(frame, textvariable=name_var, width=42).grid(
            row=1, column=1, sticky="ew", pady=8
        )
        ttk.Label(
            frame,
            text=(
                "برای حفظ اتصال سوابق تاریخی، صنعت، شناسه ملی و نماد CODAL "
                "در این ویرایش تغییر نمی‌کنند."
            ),
            wraplength=460,
        ).grid(row=2, column=0, columnspan=2, sticky="w", pady=(12, 8))

        def save() -> None:
            try:
                self.api_client.update_company_profile(
                    company_id,
                    ticker=ticker_var.get(),
                    company_name=name_var.get(),
                )
            except ApiClientError as exc:
                log_ui_failure("company_management.update_company", exc)
                messagebox.showerror(
                    "ذخیره ناموفق",
                    f"تغییرات ذخیره نشد: {exc.code}",
                    parent=editor,
                )
                return
            except (TypeError, ValueError) as exc:
                log_ui_failure("company_management.validate_company_update", exc)
                messagebox.showerror(
                    "اطلاعات نامعتبر", str(exc), parent=editor
                )
                return
            editor.destroy()
            self.refresh()
            messagebox.showinfo(
                "ذخیره شد", "نام و نماد شرکت به‌روزرسانی شد.",
                parent=self.window,
            )

        buttons = ttk.Frame(frame)
        buttons.grid(row=3, column=1, sticky="e", pady=12)
        ttk.Button(buttons, text="ذخیره", command=save).pack(side="right", padx=4)
        ttk.Button(buttons, text="انصراف", command=editor.destroy).pack(
            side="right", padx=4
        )
        frame.columnconfigure(1, weight=1)

    def _show_selected(self, _event: tk.Event) -> None:
        selection = self.tree.selection()
        if not selection or not selection[0].startswith("company:"):
            return
        company_id = int(selection[0].split(":", 1)[1])
        company = next(
            (row for row in self._companies
             if int(row["company_id"]) == company_id),
            None,
        )
        if company is None:
            return
        messagebox.showinfo(
            "مشخصات شرکت",
            "\n".join((
                f"نام: {company.get('company_name') or '—'}",
                f"نماد: {company.get('ticker') or '—'}",
                f"صنعت: {company.get('industry_name') or '—'}",
                f"نماد CODAL: {company.get('codal_symbol') or '—'}",
                f"شناسه ملی: {company.get('national_id') or '—'}",
                f"شناسه داخلی: {company_id}",
            )),
            parent=self.window,
        )

    def _close(self) -> None:
        self.window.destroy()
        if self.on_close is not None:
            self.on_close()
