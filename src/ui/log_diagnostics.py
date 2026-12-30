"""Administrator-only viewer for sanitized operational log events."""
from __future__ import annotations

from datetime import datetime
from zoneinfo import ZoneInfo
import tkinter as tk
from tkinter import messagebox, ttk

from src.api.client import ApiClient, ApiClientError, ApiPrincipal
from src.ui.operation_logging import log_ui_failure


_TEHRAN = ZoneInfo("Asia/Tehran")


def _format_tehran_timestamp(value: object) -> str:
    """Convert an ISO-8601 UTC log timestamp to Tehran local time."""
    if not isinstance(value, str) or not value:
        return ""
    try:
        normalized = value[:-1] + "+00:00" if value.endswith("Z") else value
        parsed = datetime.fromisoformat(normalized)
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=ZoneInfo("UTC"))
        return parsed.astimezone(_TEHRAN).strftime("%Y-%m-%d %H:%M:%S")
    except (ValueError, OverflowError):
        return value


class LogDiagnosticsWindow:
    """Display only the allowlisted metadata returned by the diagnostics API."""

    def __init__(self, root: tk.Misc, principal: ApiPrincipal, api_client: ApiClient):
        if principal.role != "ADMIN":
            raise PermissionError("LOGS_VIEW_PERMISSION_DENIED")
        self.root = root
        self.api_client = api_client
        self.window = tk.Toplevel(root)
        self.window.title("گزارش رخدادهای سامانه")
        self.window.geometry("1120x620")
        self.component = tk.StringVar(value="api")
        self.severity = tk.StringVar(value="همه")
        self.pid = tk.StringVar()
        self.operation_id = tk.StringVar()
        self.request_id = tk.StringVar()
        self.status = tk.StringVar(value="برای دریافت رخدادها، دکمهٔ تازه‌سازی را بزنید.")
        self._build()
        self.refresh()

    def _build(self) -> None:
        frame = ttk.Frame(self.window, padding=12)
        frame.pack(fill="both", expand=True)
        filters = ttk.Frame(frame)
        filters.pack(fill="x", pady=(0, 10))

        ttk.Label(filters, text="مؤلفه").pack(side="right", padx=(4, 2))
        ttk.Combobox(
            filters, textvariable=self.component, state="readonly",
            values=("api", "desktop"), width=10,
        ).pack(side="right", padx=4)
        ttk.Label(filters, text="سطح").pack(side="right", padx=(8, 2))
        ttk.Combobox(
            filters, textvariable=self.severity, state="readonly",
            values=("همه", "DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"), width=12,
        ).pack(side="right", padx=4)
        ttk.Label(filters, text="PID").pack(side="right", padx=(8, 2))
        ttk.Entry(filters, textvariable=self.pid, width=10).pack(side="right", padx=4)
        ttk.Label(filters, text="شناسه عملیات").pack(side="right", padx=(8, 2))
        ttk.Entry(filters, textvariable=self.operation_id, width=22).pack(side="right", padx=4)
        ttk.Label(filters, text="شناسه درخواست").pack(side="right", padx=(8, 2))
        ttk.Entry(filters, textvariable=self.request_id, width=34).pack(side="right", padx=4)
        ttk.Button(filters, text="تازه‌سازی", command=self.refresh).pack(side="left", padx=4)

        columns = (
            "timestamp", "severity", "event", "operation_id", "request_id", "pid",
            "source_component", "logger", "status", "error_code",
        )
        table_frame = ttk.Frame(frame)
        table_frame.pack(fill="both", expand=True)
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings")
        headings = {
            "timestamp": "زمان (تهران)", "severity": "سطح", "event": "رخداد",
            "operation_id": "شناسه عملیات", "request_id": "شناسه درخواست", "pid": "PID",
            "source_component": "مؤلفه", "logger": "ثبت‌کننده",
            "status": "وضعیت", "error_code": "کد خطا",
        }
        widths = {
            "timestamp": 170, "severity": 85, "event": 190,
            "operation_id": 150, "request_id": 270, "pid": 75, "source_component": 90,
            "logger": 170, "status": 75, "error_code": 190,
        }
        for column in columns:
            self.tree.heading(column, text=headings[column])
            self.tree.column(column, width=widths[column], anchor="center")
        y_scroll = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        x_scroll = ttk.Scrollbar(table_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set)
        self.tree.grid(row=0, column=0, sticky="nsew")
        y_scroll.grid(row=0, column=1, sticky="ns")
        x_scroll.grid(row=1, column=0, sticky="ew")
        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)
        ttk.Label(frame, textvariable=self.status).pack(anchor="w", pady=(8, 0))

    def refresh(self) -> None:
        raw_pid = self.pid.get().strip()
        if raw_pid and (not raw_pid.isascii() or not raw_pid.isdigit() or int(raw_pid) <= 0):
            messagebox.showwarning("فیلتر نامعتبر", "PID باید یک عدد صحیح مثبت باشد.", parent=self.window)
            return
        operation_id = self.operation_id.get().strip() or None
        if operation_id and (
            len(operation_id) > 80
            or not all(ch.isascii() and (ch.isalnum() or ch in "_.:-") for ch in operation_id)
        ):
            messagebox.showwarning("فیلتر نامعتبر", "شناسه عملیات فقط می‌تواند شامل حروف انگلیسی، عدد و . _ : - باشد.", parent=self.window)
            return
        request_id = self.request_id.get().strip() or None
        if request_id and (
            len(request_id) != 32
            or not all(ch in "0123456789abcdef" for ch in request_id)
        ):
            messagebox.showwarning("فیلتر نامعتبر", "شناسه درخواست باید ۳۲ رقم هگزادسیمال باشد.", parent=self.window)
            return
        try:
            payload = self.api_client.get_log_events(
                component=self.component.get(),
                severity=None if self.severity.get() == "همه" else self.severity.get(),
                pid=int(raw_pid) if raw_pid else None,
                operation_id=operation_id,
                request_id=request_id,
                limit=500,
            )
        except ApiClientError as exc:
            log_ui_failure("diagnostics.refresh", exc, exc.__traceback__)
            messagebox.showerror("دریافت گزارش ناموفق", exc.code, parent=self.window)
            return

        self.tree.delete(*self.tree.get_children())
        fields = (
            "timestamp", "severity", "event", "operation_id", "request_id", "pid",
            "source_component", "logger", "status", "error_code",
        )
        for index, event in enumerate(payload.get("events", [])):
            values = tuple(
                _format_tehran_timestamp(event.get(field, "")) if field == "timestamp"
                else event.get(field, "")
                for field in fields
            )
            self.tree.insert("", "end", iid=str(index), values=values)
        self.status.set(f"تعداد رخدادهای نمایش‌داده‌شده: {payload.get('count', 0)}")


def register_log_diagnostics_menu_action(
    menu: tk.Menu, parent: tk.Misc, principal: ApiPrincipal, api_client: ApiClient
) -> None:
    if principal.role == "ADMIN":
        menu.add_command(
            label="گزارش رخدادهای سامانه",
            command=lambda: LogDiagnosticsWindow(parent, principal, api_client),
        )
