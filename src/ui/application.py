"""Minimal Tkinter application shell hosting the existing UI components.

This shell deliberately does not initialize, migrate, or seed the database.
Database lifecycle remains an explicit operational responsibility.
"""
from __future__ import annotations

import logging
import os
import tkinter as tk
from tkinter import ttk, messagebox

from src.core.logging_config import configure_logging, install_exception_hooks
from src.ui.operation_logging import log_ui_failure
from src.api.client import ApiClient, ApiClientError, ApiPrincipal
from src.api.lifecycle import ApiStartupError, ManagedApiProcess
from src.ui.company_fiscal_calendar import register_company_fiscal_calendar_menu_action
from src.ui.company_registration import register_company_menu_action
from src.ui.company_management import CompanyManagementWindow
from src.ui.share_history import register_share_history_menu_action
from src.ui.report_import import register_report_import_menu_action
from src.ui.login import LoginDialog
from src.ui.account_settings import AccountSettingsDialog
from src.ui.user_management import register_user_management_menu_action
from src.ui.market_fx_import import register_market_fx_import_menu_action
from src.ui.log_diagnostics import register_log_diagnostics_menu_action


logger = logging.getLogger("analyzer.ui")


class AnalyzerApplication:
    """Host the currently implemented desktop screens in one Tk root."""

    def __init__(
        self, root: tk.Tk, principal: ApiPrincipal, api_client: ApiClient
    ) -> None:
        self.root = root
        self.principal = principal
        self.api_client = api_client
        self._company_management_window: CompanyManagementWindow | None = None
        self._company_refresh_pending = False
        self.root.title("سامانه تحلیل مالی")
        self.root.geometry("900x600")
        self.root.minsize(760, 480)
        self._build_menu()
        self._build_home()
        if hasattr(self.root, "after"):
            self.root.after(60_000, self._check_session)

    def _build_menu(self) -> None:
        menu_bar = tk.Menu(self.root)

        reports_menu = tk.Menu(menu_bar, tearoff=False)
        register_report_import_menu_action(reports_menu, self.root, self.api_client)
        menu_bar.add_cascade(label="گزارش‌ها", menu=reports_menu)

        if self.principal.role == "ADMIN":
            management_menu = tk.Menu(menu_bar, tearoff=False)
            management_menu.add_command(
                label="مدیریت شرکت‌ها", command=self._open_company_management
            )
            register_company_menu_action(
                management_menu, self.root, self.api_client,
                on_registered=self._company_registered,
            )
            register_company_fiscal_calendar_menu_action(
                management_menu, self.root, self.api_client
            )
            register_share_history_menu_action(
                management_menu, self.root, self.api_client
            )
            register_user_management_menu_action(
                management_menu, self.root, self.principal, self.api_client
            )
            register_log_diagnostics_menu_action(
                management_menu, self.root, self.principal, self.api_client
            )
            register_market_fx_import_menu_action(
                management_menu, self.root, self.principal, self.api_client
            )
            management_menu.add_separator()
            management_menu.add_command(
                label="تهیه نسخه پشتیبان",
                command=self._create_database_backup,
            )
            menu_bar.add_cascade(label="مدیریت", menu=management_menu)

        elif self.principal.role == "MARKET_APPROVER":
            market_menu = tk.Menu(menu_bar, tearoff=False)
            register_market_fx_import_menu_action(
                market_menu, self.root, self.principal, self.api_client
            )
            menu_bar.add_cascade(label="ورود اطلاعات بازار و ارز", menu=market_menu)

        application_menu = tk.Menu(menu_bar, tearoff=False)
        application_menu.add_command(
            label=f"کاربر: {self.principal.display_name} ({self.principal.role})",
            state="disabled",
        )
        application_menu.add_command(label="تغییر نام کاربری و گذرواژه", command=self._open_account_settings)
        application_menu.add_separator()
        application_menu.add_command(label="خروج", command=self._logout)
        menu_bar.add_cascade(label="برنامه", menu=application_menu)

        self.root.configure(menu=menu_bar)

    def _create_database_backup(self) -> None:
        confirmed = messagebox.askyesno(
            "تهیه نسخه پشتیبان",
            (
                "یک نسخه پشتیبان سازگار از پایگاه داده تهیه شود؟\n"
                "فایل پشتیبان در پوشه backups یا مسیر تنظیم‌شده ذخیره می‌شود."
            ),
            parent=self.root,
        )
        if not confirmed:
            return
        try:
            result = self.api_client.create_database_backup()
        except ApiClientError as exc:
            log_ui_failure("database_backup.create", exc)
            messagebox.showerror(
                "پشتیبان‌گیری ناموفق",
                f"نسخه پشتیبان ایجاد نشد: {exc.code}",
                parent=self.root,
            )
            return
        size_mb = int(result["size_bytes"]) / (1024 * 1024)
        messagebox.showinfo(
            "پشتیبان‌گیری موفق",
            (
                f"نسخه پشتیبان ایجاد و اعتبارسنجی شد.\n\n"
                f"مسیر: {result['path']}\n"
                f"حجم: {size_mb:.2f} MB\n"
                f"بررسی سلامت: {result['integrity']}"
            ),
            parent=self.root,
        )

    def _open_company_management(self) -> None:
        window = self._company_management_window
        if window is not None and window.window.winfo_exists():
            window.window.lift()
            window.refresh()
            return
        self._company_management_window = CompanyManagementWindow(
            self.root, self.api_client, on_close=self._company_management_closed
        )

    def _company_management_closed(self) -> None:
        self._company_management_window = None

    def _company_registered(self, _company_id: int) -> None:
        window = self._company_management_window
        if (
            window is not None
            and window.window.winfo_exists()
            and not self._company_refresh_pending
        ):
            # CSV import can notify once per company; coalesce those notifications
            # into one list request after the registration callback batch.
            self._company_refresh_pending = True
            self.root.after_idle(self._refresh_company_management)

    def _refresh_company_management(self) -> None:
        self._company_refresh_pending = False
        window = self._company_management_window
        if window is not None and window.window.winfo_exists():
            window.refresh()

    def _check_session(self) -> None:
        try:
            current = self.api_client.current_principal()
            if current.user_id != self.principal.user_id:
                raise ApiClientError(401, "APPLICATION_SESSION_INVALID_OR_EXPIRED")
        except ApiClientError as exc:
            log_ui_failure("authentication.check_session", exc)
            messagebox.showwarning(
                "پایان نشست",
                "نشست معتبر نیست یا سرویس برنامه در دسترس نیست؛ برنامه بسته می‌شود.",
                parent=self.root,
            )
            self.root.destroy()
            return
        self.root.after(60_000, self._check_session)

    def _open_account_settings(self) -> None:
        AccountSettingsDialog(self.root, self.principal, self.api_client)

    def _logout(self) -> None:
        logger.info("user_logout_requested")
        try:
            self.api_client.logout()
        except Exception as exc:
            log_ui_failure("authentication.logout", exc, exc.__traceback__)
            raise
        finally:
            self.root.destroy()

    def _build_home(self) -> None:
        frame = ttk.Frame(self.root, padding=28)
        frame.pack(fill="both", expand=True)

        ttk.Label(
            frame,
            text="سامانه تحلیل مالی",
            font=("TkDefaultFont", 18, "bold"),
        ).pack(pady=(36, 12))

        # The UI reads launch configuration without importing database infrastructure.
        # The managed API validates the environment before the desktop UI is shown.
        database_environment = os.environ.get("ANALYZER_ENV", "development").strip().lower()
        environment_label = {
            "development": "محیط آزمایشی / توسعه",
            "test": "محیط آزمون",
            "production": "محیط اصلی",
        }.get(database_environment, "محیط نامعتبر")
        ttk.Label(
            frame,
            text=f"پایگاه داده فعال: {environment_label}",
        ).pack(pady=(0, 12))

        ttk.Label(
            frame,
            text=(
                "از منوی «گزارش‌ها» برای انتخاب فایل اکسل و بررسی انطباق آن با قالب تأییدشده استفاده کنید. "
                "ثبت اطلاعات مالی فقط پس از تکمیل نگاشت‌ها و تأییدهای لازم انجام خواهد شد. "
                "امکانات ثبت و مدیریت شرکت‌ها و تنظیمات پایه در منوی «مدیریت» قرار دارند."
            ),
            wraplength=680,
            justify="center",
        ).pack(pady=8)


def main() -> None:
    """Start the desktop event loop exactly once."""
    configure_logging("desktop")
    install_exception_hooks("desktop")
    logger.info("desktop_starting")
    api_process = ManagedApiProcess()
    try:
        base_url = api_process.start()
    except ApiStartupError as exc:
        log_ui_failure("api_process.startup", exc)
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror(
            "راه‌اندازی ناموفق",
            f"سرویس داخلی برنامه راه‌اندازی نشد: {exc}",
            parent=root,
        )
        root.destroy()
        return

    api_client = ApiClient(base_url)
    root = tk.Tk()
    try:
        root.withdraw()
        login = LoginDialog(root, api_client)
        if login.principal is None:
            root.destroy()
            return
        root.deiconify()
        AnalyzerApplication(root, login.principal, api_client)
        def report_callback_exception(exc_type, exc_value, exc_traceback):
            log_ui_failure("desktop.tk_callback", exc_value, exc_traceback)
        root.report_callback_exception = report_callback_exception
        logger.info("desktop_event_loop_started")
        root.mainloop()
    except Exception as exc:
        log_ui_failure("desktop.runtime", exc, exc.__traceback__)
        raise
    finally:
        api_client.close()
        api_process.stop()
        logger.info("desktop_stopped")


if __name__ == "__main__":
    main()
