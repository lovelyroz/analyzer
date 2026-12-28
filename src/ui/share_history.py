"""Company-scoped manual share-history form (standalone Tkinter component)."""
from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk
from src.api.client import ApiClient, ApiClientError
from src.ui.operation_logging import log_ui_failure


def register_share_history_menu_action(
    menu: tk.Menu, parent: tk.Misc, api_client: ApiClient
) -> None:
    """Attach this screen to an existing application's Tk menu.

    The application shell registers this screen in its authenticated
    management menu. Other hosts can reuse the same integration point without
    creating another Tk root or event loop.
    """
    menu.add_command(
        label="تاریخچه تعداد سهام",
        command=lambda: ShareHistoryWindow(parent, api_client),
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

    def __init__(self, root: tk.Misc, api_client: ApiClient):
        self.root = root
        self.api_client = api_client
        self.companies: dict[str, int] = {}
        self.window = tk.Toplevel(root)
        self.window.title("تاریخچه تعداد کل سهام شرکت")
        self.window.geometry("1100x680")
        self.company_var = tk.StringVar()
        self.start_var = tk.StringVar()
        self.count_var = tk.StringVar()
        self.effective_var = tk.StringVar()
        self.supersedes_var = tk.StringVar()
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
        ttk.Label(frame, text="دلیل ثبت / اصلاح (الزامی)").grid(row=4, column=0, sticky="w")
        ttk.Entry(frame, textvariable=self.reason_var, width=54).grid(row=4, column=1, columnspan=3, sticky="ew", pady=4)
        ttk.Label(frame, text="اصلاح رکورد (اختیاری)").grid(row=5, column=0, sticky="w")
        self.correction_box = ttk.Combobox(frame, textvariable=self.supersedes_var,
                                           state="readonly", width=54)
        self.correction_box.grid(row=5, column=1, columnspan=3, sticky="ew", pady=4)
        ttk.Button(frame, text="ثبت مشاهده", command=self._save_observation).grid(row=6, column=1, sticky="w", pady=8)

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
        self.history.grid(row=7, column=0, columnspan=4, sticky="nsew", pady=8)
        frame.columnconfigure(1, weight=1)
        frame.rowconfigure(7, weight=1)

    def _selected_company_id(self) -> int | None:
        return self.companies.get(self.company_var.get())

    def _load_companies(self) -> None:
        try:
            companies = self.api_client.list_companies()
        except ApiClientError as exc:
            log_ui_failure("share_history.list_companies", exc)
            messagebox.showerror(
                "خطا", "بارگذاری فهرست شرکت‌ها از پایگاه داده انجام نشد.",
                parent=self.window,
            )
            return
        self.companies = {
            f"{company['company_name']} ({company['ticker']}) — {company['company_id']}": company["company_id"]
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
            lifecycle = self.api_client.get_software_use_start(company_id)
            rows = self.api_client.list_share_history(company_id)
        except ApiClientError as exc:
            log_ui_failure("share_history.load_company_history", exc)
            messagebox.showerror(
                "خطا", "خواندن تاریخچهٔ سهام از پایگاه داده انجام نشد.",
                parent=self.window,
            )
            return
        start = lifecycle.get("start_jalali_date")
        if start:
            self.start_var.set("%04d-%02d-%02d" % tuple(start))
        else:
            self.start_var.set("")
        choices = []
        superseded_ids = {row["supersedes_observation_id"] for row in rows
                          if row["supersedes_observation_id"] is not None}
        for row in rows:
            effective = tuple(row["effective_jalali_date"])
            self.history.insert("", "end", values=(
                row["share_observation_id"], "%04d-%02d-%02d" % effective,
                row["shares_outstanding"], row["recorded_at_utc"],
                row["recorded_by"] or "(legacy)", row["change_reason"] or "(legacy)",
                row["supersedes_observation_id"] or "",
            ))
            if row["share_observation_id"] not in superseded_ids:
                choices.append(f"{row['share_observation_id']} — {'%04d-%02d-%02d' % effective} — {row['shares_outstanding']}")
        self.correction_box.configure(values=choices)

    def _save_start(self) -> None:
        company_id = self._selected_company_id()
        if company_id is None:
            messagebox.showerror("خطا", "ابتدا شرکت را انتخاب کنید", parent=self.window)
            return
        try:
            start = _parse_jalali(self.start_var.get())
            result = self.api_client.set_software_use_start(company_id, start)
            self.start_var.set("%04d-%02d-%02d" % tuple(result["start_jalali_date"]))
            messagebox.showinfo("ثبت شد", "تاریخ شروع استفاده ذخیره شد", parent=self.window)
        except (ValueError, ApiClientError) as exc:
            if isinstance(exc, ApiClientError):
                log_ui_failure("share_history.save_software_use_start", exc)
            messagebox.showerror(
                "خطا", str(exc),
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
            receipt = self.api_client.create_share_observation(company_id, {
                "shares_outstanding": count,
                "effective_jalali_date": list(effective),
                "change_reason": self.reason_var.get(),
                "supersedes_observation_id": parent_id,
            })
            self._company_changed()
            messagebox.showinfo(
                "ثبت شد",
                f"شناسه: {receipt['share_observation_id']}\nثبت UTC: {receipt['recorded_at_utc']}",
                parent=self.window,
            )
        except (ValueError, ApiClientError) as exc:
            if isinstance(exc, ApiClientError):
                log_ui_failure("share_history.save_observation", exc)
            messagebox.showerror("خطا", str(exc), parent=self.window)
