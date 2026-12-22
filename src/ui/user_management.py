"""Administrator-only local user management screen."""
from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk

from src.api.client import ApiClient, ApiClientError, ApiPrincipal


class UserManagementWindow:
    def __init__(self, root: tk.Misc, principal: ApiPrincipal, api_client: ApiClient):
        if principal.role != "ADMIN":
            raise PermissionError("USERS_MANAGE_PERMISSION_DENIED")
        self.root = root
        self.principal = principal
        self.api_client = api_client
        self.window = tk.Toplevel(root)
        self.window.title("مدیریت کاربران")
        self.window.geometry("520x370")
        self.username = tk.StringVar()
        self.display_name = tk.StringVar()
        self.password = tk.StringVar()
        self.role = tk.StringVar(value="VIEWER")
        self._build()

    def _build(self) -> None:
        frame = ttk.Frame(self.window, padding=18)
        frame.pack(fill="both", expand=True)
        fields = (
            ("نام کاربری", self.username, False),
            ("نام نمایشی", self.display_name, False),
            ("گذرواژه (حداقل ۱۲ نویسه)", self.password, True),
        )
        for index, (label, variable, secret) in enumerate(fields):
            ttk.Label(frame, text=label).grid(row=index, column=0, sticky="w", pady=7)
            ttk.Entry(frame, textvariable=variable, show="*" if secret else "").grid(
                row=index, column=1, sticky="ew", pady=7
            )
        ttk.Label(frame, text="نقش").grid(row=3, column=0, sticky="w", pady=7)
        ttk.Combobox(
            frame, textvariable=self.role, state="readonly",
            values=("ADMIN", "MARKET_APPROVER", "VIEWER"),
        ).grid(row=3, column=1, sticky="ew", pady=7)
        ttk.Label(
            frame,
            text="ADMIN: مدیریت برنامه و اصلاح بازار | MARKET_APPROVER: مجوز اصلاح بازار | VIEWER: فقط مشاهده",
            wraplength=450,
        ).grid(row=4, column=0, columnspan=2, sticky="w", pady=12)
        ttk.Button(frame, text="ایجاد کاربر", command=self._save).grid(
            row=5, column=1, sticky="e", pady=10
        )
        frame.columnconfigure(1, weight=1)

    def _save(self) -> None:
        try:
            self.api_client.create_user({
                "username": self.username.get(),
                "display_name": self.display_name.get(),
                "password": self.password.get(),
                "role": self.role.get(),
            })
        except ApiClientError as exc:
            messagebox.showerror("ثبت کاربر ناموفق", exc.code, parent=self.window)
            return
        self.password.set("")
        messagebox.showinfo("ثبت شد", "کاربر جدید ایجاد شد.", parent=self.window)
        self.window.destroy()


def register_user_management_menu_action(
    menu: tk.Menu, parent: tk.Misc, principal: ApiPrincipal, api_client: ApiClient
) -> None:
    menu.add_command(
        label="مدیریت کاربران",
        command=lambda: UserManagementWindow(parent, principal, api_client),
    )
