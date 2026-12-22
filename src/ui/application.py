"""Minimal Tkinter application shell hosting the existing UI components.

This shell deliberately does not initialize, migrate, or seed the database.
Database lifecycle remains an explicit operational responsibility.
"""
from __future__ import annotations

import json
import tkinter as tk
from tkinter import ttk, messagebox

from src.ui.company_fiscal_calendar import register_company_fiscal_calendar_menu_action
from src.ui.company_registration import register_company_menu_action
from src.ui.share_history import register_share_history_menu_action
from src.ui.report_import import register_report_import_menu_action
from src.authentication import AuthenticatedPrincipal, revoke_session, validate_principal
from src.core.database import SessionLocal, get_runtime_database_identity
from src.ui.login import LoginDialog
from src.ui.user_management import register_user_management_menu_action
from src.ui.market_fx_import import register_market_fx_import_menu_action


class AnalyzerApplication:
    """Host the currently implemented desktop screens in one Tk root."""

    def __init__(self, root: tk.Tk, principal: AuthenticatedPrincipal) -> None:
        if not isinstance(principal, AuthenticatedPrincipal):
            raise TypeError("AUTHENTICATED_PRINCIPAL_REQUIRED")
        self.root = root
        self.principal = principal
        self.root.title("سامانه تحلیل مالی")
        self.root.geometry("900x600")
        self.root.minsize(760, 480)
        self._report_runtime_database_identity()
        self._build_menu()
        self._build_home()
        if hasattr(self.root, "after"):
            self.root.after(60_000, self._check_session)

    @staticmethod
    def _report_runtime_database_identity() -> None:
        """Emit the actual SQLite connection identity from the desktop process."""
        identity = get_runtime_database_identity()
        print(
            "ANALYZER_DB_RUNTIME_IDENTITY "
            + json.dumps(identity, ensure_ascii=False, sort_keys=True),
            flush=True,
        )

    def _build_menu(self) -> None:
        menu_bar = tk.Menu(self.root)

        reports_menu = tk.Menu(menu_bar, tearoff=False)
        register_report_import_menu_action(reports_menu, self.root)
        menu_bar.add_cascade(label="گزارش‌ها", menu=reports_menu)

        if self.principal.role == "ADMIN":
            management_menu = tk.Menu(menu_bar, tearoff=False)
            register_company_menu_action(management_menu, self.root)
            register_company_fiscal_calendar_menu_action(management_menu, self.root)
            register_share_history_menu_action(management_menu, self.root)
            register_user_management_menu_action(management_menu, self.root, self.principal)
            register_market_fx_import_menu_action(management_menu, self.root, self.principal)
            menu_bar.add_cascade(label="مدیریت", menu=management_menu)

        application_menu = tk.Menu(menu_bar, tearoff=False)
        application_menu.add_command(
            label=f"کاربر: {self.principal.display_name} ({self.principal.role})",
            state="disabled",
        )
        application_menu.add_command(label="خروج", command=self._logout)
        menu_bar.add_cascade(label="برنامه", menu=application_menu)

        self.root.configure(menu=menu_bar)

    def _check_session(self) -> None:
        session = SessionLocal()
        try:
            validate_principal(session, self.principal)
        except Exception:
            messagebox.showwarning("پایان نشست", "نشست معتبر نیست یا پایگاه داده در دسترس نیست؛ برنامه بسته می‌شود.", parent=self.root)
            self.root.destroy()
            return
        finally:
            session.close()
        self.root.after(60_000, self._check_session)

    def _logout(self) -> None:
        session = SessionLocal()
        try:
            revoke_session(session, self.principal)
        finally:
            session.close()
            self.root.destroy()

    def _build_home(self) -> None:
        frame = ttk.Frame(self.root, padding=28)
        frame.pack(fill="both", expand=True)

        ttk.Label(
            frame,
            text="سامانه تحلیل مالی",
            font=("TkDefaultFont", 18, "bold"),
        ).pack(pady=(36, 12))

        ttk.Label(
            frame,
            text=(
                "از منوی «گزارش‌ها» برای انتخاب فایل اکسل و بررسی انطباق آن با قالب تأییدشده استفاده کنید. "
                "ثبت اطلاعات مالی فقط پس از تکمیل نگاشت‌ها و تأییدهای لازم انجام خواهد شد. "
                "امکانات ثبت شرکت و تنظیمات پایه در منوی «مدیریت» قرار دارند."
            ),
            wraplength=680,
            justify="center",
        ).pack(pady=8)


def main() -> None:
    """Start the desktop event loop exactly once."""
    root = tk.Tk()
    root.withdraw()
    login = LoginDialog(root)
    if login.principal is None:
        root.destroy()
        return
    root.deiconify()
    AnalyzerApplication(root, login.principal)
    root.mainloop()


if __name__ == "__main__":
    main()
