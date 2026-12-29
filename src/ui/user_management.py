"""Administrator-only local user management screen."""
from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk

from src.api.client import ApiClient, ApiClientError, ApiPrincipal
from src.ui.operation_logging import log_ui_failure


class UserManagementWindow:
    def __init__(self, root: tk.Misc, principal: ApiPrincipal, api_client: ApiClient):
        if principal.role != "ADMIN":
            raise PermissionError("USERS_MANAGE_PERMISSION_DENIED")
        self.root = root
        self.principal = principal
        self.api_client = api_client
        self.users: list[dict] = []
        self.selected_user_id: int | None = None
        self.window = tk.Toplevel(root)
        self.window.title("مدیریت کاربران")
        self.window.geometry("850x570")
        self.username = tk.StringVar()
        self.display_name = tk.StringVar()
        self.password = tk.StringVar()
        self.role = tk.StringVar(value="VIEWER")
        self._build()
        self._refresh()

    def _build(self) -> None:
        frame = ttk.Frame(self.window, padding=14)
        frame.pack(fill="both", expand=True)
        columns = ("username", "display_name", "role", "active")
        self.tree = ttk.Treeview(frame, columns=columns, show="headings", height=11)
        headings = {
            "username": "نام کاربری",
            "display_name": "نام نمایشی",
            "role": "نقش",
            "active": "وضعیت",
        }
        widths = {"username": 150, "display_name": 190, "role": 140, "active": 90}
        for key in columns:
            self.tree.heading(key, text=headings[key])
            self.tree.column(key, width=widths[key], anchor="center")
        self.tree.grid(row=0, column=0, columnspan=3, sticky="nsew", pady=(0, 12))
        self.tree.bind("<<TreeviewSelect>>", self._select_user)

        fields = (
            ("نام کاربری", self.username, False),
            ("نام نمایشی", self.display_name, False),
            ("گذرواژه جدید (اختیاری برای بازنشانی)", self.password, True),
        )
        for index, (label, variable, secret) in enumerate(fields, start=1):
            ttk.Label(frame, text=label).grid(row=index, column=0, sticky="w", pady=6)
            ttk.Entry(frame, textvariable=variable, show="*" if secret else "").grid(
                row=index, column=1, columnspan=2, sticky="ew", pady=6
            )
        ttk.Label(frame, text="نقش").grid(row=4, column=0, sticky="w", pady=6)
        ttk.Combobox(
            frame, textvariable=self.role, state="readonly",
            values=("ADMIN", "MARKET_APPROVER", "VIEWER"),
        ).grid(row=4, column=1, columnspan=2, sticky="ew", pady=6)

        ttk.Label(
            frame,
            text="برای ویرایش، کاربر را از فهرست انتخاب کنید. گذرواژه خالی بماند تا تغییر نکند. "
                 "حذف به‌صورت غیرفعال‌سازی انجام می‌شود و سوابق حفظ می‌شوند.",
            wraplength=760,
        ).grid(row=5, column=0, columnspan=3, sticky="w", pady=10)

        actions = ttk.Frame(frame)
        actions.grid(row=6, column=0, columnspan=3, sticky="ew", pady=8)
        ttk.Button(actions, text="کاربر جدید", command=self._create).pack(side="left", padx=4)
        ttk.Button(actions, text="ذخیره ویرایش", command=self._update).pack(side="left", padx=4)
        ttk.Button(actions, text="غیرفعال‌سازی کاربر", command=self._deactivate).pack(side="left", padx=4)
        ttk.Button(actions, text="پاک‌کردن فرم", command=self._clear).pack(side="left", padx=4)
        ttk.Button(actions, text="تازه‌سازی فهرست", command=self._refresh).pack(side="right", padx=4)

        frame.columnconfigure(1, weight=1)
        frame.rowconfigure(0, weight=1)

    def _refresh(self) -> None:
        try:
            self.users = self.api_client.list_users()
        except ApiClientError as exc:
            log_ui_failure("user_management.list_users", exc)
            messagebox.showerror("دریافت کاربران ناموفق", exc.code, parent=self.window)
            return
        self.tree.delete(*self.tree.get_children())
        for user in self.users:
            self.tree.insert(
                "", "end", iid=str(user["user_id"]),
                values=(
                    user["username"], user["display_name"], user["role"],
                    "فعال" if user["is_active"] else "غیرفعال",
                ),
            )

    def _select_user(self, _event=None) -> None:
        selected = self.tree.selection()
        if not selected:
            return
        user_id = int(selected[0])
        user = next((item for item in self.users if item["user_id"] == user_id), None)
        if user is None:
            return
        self.selected_user_id = user_id
        self.username.set(user["username"])
        self.display_name.set(user["display_name"])
        self.role.set(user["role"])
        self.password.set("")

    def _clear(self) -> None:
        self.selected_user_id = None
        self.tree.selection_remove(self.tree.selection())
        self.username.set("")
        self.display_name.set("")
        self.password.set("")
        self.role.set("VIEWER")

    def _create(self) -> None:
        try:
            self.api_client.create_user({
                "username": self.username.get(),
                "display_name": self.display_name.get(),
                "password": self.password.get(),
                "role": self.role.get(),
            })
        except ApiClientError as exc:
            log_ui_failure("user_management.create_user", exc)
            messagebox.showerror("ثبت کاربر ناموفق", exc.code, parent=self.window)
            return
        self._clear()
        self._refresh()
        messagebox.showinfo("ثبت شد", "کاربر جدید ایجاد شد.", parent=self.window)

    def _update(self) -> None:
        if self.selected_user_id is None:
            messagebox.showwarning("انتخاب کاربر", "ابتدا یک کاربر را از فهرست انتخاب کنید.", parent=self.window)
            return
        payload = {
            "username": self.username.get(),
            "display_name": self.display_name.get(),
            "role": self.role.get(),
            "new_password": self.password.get() or None,
        }
        if not messagebox.askyesno("تأیید ویرایش", "اطلاعات این کاربر به‌روزرسانی شود؟ نشست‌های فعال او باطل خواهند شد.", parent=self.window):
            return
        try:
            self.api_client.update_user(self.selected_user_id, payload)
        except ApiClientError as exc:
            log_ui_failure("user_management.update_user", exc)
            messagebox.showerror("ویرایش کاربر ناموفق", exc.code, parent=self.window)
            return
        self._clear()
        self._refresh()
        messagebox.showinfo("ویرایش شد", "اطلاعات کاربر به‌روزرسانی شد.", parent=self.window)

    def _deactivate(self) -> None:
        if self.selected_user_id is None:
            messagebox.showwarning("انتخاب کاربر", "ابتدا یک کاربر را از فهرست انتخاب کنید.", parent=self.window)
            return
        if not messagebox.askyesno(
            "تأیید غیرفعال‌سازی",
            "این کاربر دیگر نمی‌تواند وارد سامانه شود. سوابق او حذف نخواهد شد. ادامه می‌دهید؟",
            parent=self.window,
        ):
            return
        try:
            self.api_client.deactivate_user(self.selected_user_id)
        except ApiClientError as exc:
            log_ui_failure("user_management.deactivate_user", exc)
            messagebox.showerror("غیرفعال‌سازی ناموفق", exc.code, parent=self.window)
            return
        self._clear()
        self._refresh()
        messagebox.showinfo("انجام شد", "حساب کاربر غیرفعال شد و سوابق آن حفظ شد.", parent=self.window)


def register_user_management_menu_action(
    menu: tk.Menu, parent: tk.Misc, principal: ApiPrincipal, api_client: ApiClient
) -> None:
    menu.add_command(
        label="مدیریت کاربران",
        command=lambda: UserManagementWindow(parent, principal, api_client),
    )
