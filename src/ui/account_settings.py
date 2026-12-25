"""Self-service account credential settings dialog."""
from __future__ import annotations

import os
import tkinter as tk
from tkinter import messagebox, ttk

from src.api.client import ApiClient, ApiClientError, ApiPrincipal


class AccountSettingsDialog:
    def __init__(self, root: tk.Misc, principal: ApiPrincipal, api_client: ApiClient):
        self.root = root
        self.principal = principal
        self.api_client = api_client
        self.window = tk.Toplevel(root)
        self.window.title("تنظیمات حساب کاربری")
        self.window.geometry("470x310")
        self.window.resizable(False, False)
        self.username = tk.StringVar(value=principal.username)
        self.current_password = tk.StringVar()
        self.new_password = tk.StringVar()
        self.confirm_password = tk.StringVar()
        self._build()

    def _build(self) -> None:
        development = os.environ.get("ANALYZER_ENV", "development").strip().lower() in {"development", "test"}
        minimum = "حداقل ۱ نویسه (فقط محیط آزمایشی)" if development else "حداقل ۱۲ نویسه"
        frame = ttk.Frame(self.window, padding=18)
        frame.pack(fill="both", expand=True)
        fields = (
            ("نام کاربری جدید", self.username, False),
            ("گذرواژه فعلی", self.current_password, True),
            (f"گذرواژه جدید ({minimum})", self.new_password, True),
            ("تکرار گذرواژه جدید", self.confirm_password, True),
        )
        for row, (label, variable, secret) in enumerate(fields):
            ttk.Label(frame, text=label).grid(row=row, column=0, sticky="w", pady=8)
            ttk.Entry(frame, textvariable=variable, show="*" if secret else "").grid(
                row=row, column=1, sticky="ew", pady=8
            )
        ttk.Label(
            frame,
            text="پس از ذخیره، نشست فعلی و نشست‌های دیگر باطل می‌شوند و باید دوباره وارد شوید.",
            wraplength=420,
        ).grid(row=4, column=0, columnspan=2, sticky="w", pady=(8, 12))
        ttk.Button(frame, text="ذخیره تغییرات", command=self._save).grid(
            row=5, column=1, sticky="e"
        )
        frame.columnconfigure(1, weight=1)

    def _save(self) -> None:
        if self.new_password.get() != self.confirm_password.get():
            messagebox.showerror("خطا", "تکرار گذرواژه با گذرواژه جدید یکسان نیست.", parent=self.window)
            return
        if not self.username.get().strip() or not self.current_password.get() or not self.new_password.get():
            messagebox.showerror("خطا", "همه فیلدها الزامی هستند.", parent=self.window)
            return
        if not messagebox.askyesno(
            "تأیید تغییر حساب",
            "اطلاعات ورود تغییر می‌کند و باید دوباره وارد شوید. ادامه می‌دهید؟",
            parent=self.window,
        ):
            return
        try:
            self.api_client.update_own_credentials(
                self.current_password.get(),
                self.username.get(),
                self.new_password.get(),
            )
        except ApiClientError as exc:
            messagebox.showerror("تغییر حساب ناموفق", exc.code, parent=self.window)
            return
        self.current_password.set("")
        self.new_password.set("")
        self.confirm_password.set("")
        messagebox.showinfo(
            "تغییر انجام شد",
            "نام کاربری و گذرواژه تغییر کرد. برنامه بسته می‌شود؛ با اطلاعات جدید وارد شوید.",
            parent=self.window,
        )
        self.root.destroy()
