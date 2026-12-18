"""Modal login dialog for the local Analyzer desktop application."""
from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk

from sqlalchemy.exc import SQLAlchemyError

from src.authentication import AuthenticationError, AuthenticatedPrincipal, authenticate
from src.core.database import SessionLocal


class LoginDialog:
    def __init__(self, root: tk.Tk, session_factory=SessionLocal):
        self.root = root
        self.session_factory = session_factory
        self.principal: AuthenticatedPrincipal | None = None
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
        session = self.session_factory()
        try:
            self.principal = authenticate(
                session, username=self.username_var.get(),
                password=self.password_var.get(),
            )
        except AuthenticationError as exc:
            self.password_var.set("")
            messagebox.showerror("ورود ناموفق", str(exc), parent=self.window)
            return
        except SQLAlchemyError:
            messagebox.showerror(
                "خطای پایگاه داده",
                "ورود انجام نشد. ساختار پایگاه داده را بررسی کنید.",
                parent=self.window,
            )
            return
        finally:
            session.close()
        self.window.destroy()

    def _cancel(self) -> None:
        self.principal = None
        self.window.destroy()
