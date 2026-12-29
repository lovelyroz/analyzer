"""Modal login dialog for the local Analyzer desktop application."""
from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk

from src.api.client import ApiClient, ApiClientError, ApiPrincipal
from src.ui.operation_logging import log_ui_failure


class LoginDialog:
    def __init__(self, root: tk.Tk, api_client: ApiClient):
        self.root = root
        self.api_client = api_client
        self.principal: ApiPrincipal | None = None
        self.window = tk.Toplevel(root)
        self.window.title("ورود به سامانه")
        self.window.geometry("390x240")
        self.window.resizable(False, False)
        # The application root is intentionally withdrawn while login is shown.
        # Making this Toplevel transient to a withdrawn root hides it on Windows.
        self.window.protocol("WM_DELETE_WINDOW", self._cancel)
        self.username_var = tk.StringVar()
        self.password_var = tk.StringVar()
        self._build()
        self.window.deiconify()
        self.window.lift()
        self.window.grab_set()
        self.username_entry.focus_set()
        root.wait_window(self.window)

    def _build(self) -> None:
        frame = ttk.Frame(self.window, padding=18)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text="نام کاربری").grid(row=0, column=0, sticky="w", pady=7)
        self.username_entry = ttk.Entry(frame, textvariable=self.username_var, width=30)
        self.username_entry.grid(row=0, column=1, sticky="ew", pady=7)
        ttk.Label(frame, text="گذرواژه").grid(row=1, column=0, sticky="w", pady=7)
        password = ttk.Entry(frame, textvariable=self.password_var, show="*", width=30)
        password.grid(row=1, column=1, sticky="ew", pady=7)
        password.bind("<Return>", lambda _event: self._submit())
        ttk.Button(frame, text="ورود", command=self._submit).grid(
            row=2, column=1, sticky="e", pady=(16, 4)
        )
        frame.columnconfigure(1, weight=1)

    def _submit(self) -> None:
        try:
            self.principal = self.api_client.login(
                self.username_var.get(), self.password_var.get()
            )
        except ApiClientError as exc:
            log_ui_failure("authentication.login", exc)
            self.password_var.set("")
            title = "خطای اتصال" if exc.status_code == 0 else "ورود ناموفق"
            messagebox.showerror(
                title,
                "سرویس برنامه در دسترس نیست." if exc.status_code == 0 else exc.code,
                parent=self.window,
            )
            return
        self.window.destroy()

    def _cancel(self) -> None:
        self.principal = None
        self.window.destroy()
