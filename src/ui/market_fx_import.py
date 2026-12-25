"""Administrator-only Market CSV and FX workbook import actions."""
from __future__ import annotations

import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
from pathlib import Path

from src.api.client import ApiClient, ApiClientError, ApiPrincipal


def register_market_fx_import_menu_action(
    menu: tk.Menu, root: tk.Misc, principal: ApiPrincipal, api_client: ApiClient
) -> None:
    """Register import actions; the API rechecks the live server-side permission."""
    if principal.role != "ADMIN":
        raise PermissionError("MARKET_FX_INGEST_ADMIN_REQUIRED")

    submenu = tk.Menu(menu, tearoff=False)
    submenu.add_command(
        label="ورود فایل قیمت بازار (CSV)",
        command=lambda: _import_market(root, principal, api_client),
    )
    submenu.add_command(
        label="ورود فایل نرخ ارز (Excel)",
        command=lambda: _import_fx(root, principal, api_client),
    )
    menu.add_cascade(label="ورود اطلاعات بازار و ارز", menu=submenu)


def _profile_details(root: tk.Misc, domain_label: str) -> tuple[str, int] | None:
    profile_key = simpledialog.askstring(
        "پروفایل تأییدشده",
        f"کلید پروفایل تأییدشده {domain_label} را وارد کنید:",
        parent=root,
    )
    if profile_key is None:
        return None
    version_text = simpledialog.askstring(
        "نسخه پروفایل",
        "شماره نسخه تأییدشده را وارد کنید:",
        parent=root,
    )
    if version_text is None:
        return None
    try:
        version_number = int(version_text.strip())
        if version_number < 1:
            raise ValueError
    except ValueError:
        messagebox.showerror("نسخه نامعتبر", "شماره نسخه باید عدد صحیح مثبت باشد.", parent=root)
        return None
    return profile_key.strip(), version_number


def _import_market(root: tk.Misc, principal: ApiPrincipal, api_client: ApiClient) -> None:
    path = filedialog.askopenfilename(
        parent=root, title="انتخاب فایل قیمت بازار",
        filetypes=[("CSV", "*.csv"), ("All files", "*.*")],
    )
    if not path:
        return
    if not Path(path).stem.lower().endswith("_price_history"):
        messagebox.showerror(
            "نام فایل نامعتبر",
            "نام فایل قیمت سهام باید به _price_history ختم شود؛ مانند saman_price_history.csv",
            parent=root,
        )
        return
    try:
        result = api_client.upload_market_csv(
            Path(path).name,
            Path(path).read_bytes(),
        )
        messagebox.showinfo(
            "نتیجه ورود اطلاعات بازار",
            f"وضعیت: {result['status']}\n"
            f"ردیف‌های ورودی: {result['records_found']}\n"
            f"ثبت‌شده: {result['records_inserted']}\n"
            f"ناموفق: {result['records_failed']}\n"
            f"SHA-256: {result['source_sha256']}",
            parent=root,
        )
    except (OSError, ApiClientError) as exc:
        messagebox.showerror("خطا در ورود اطلاعات بازار", str(exc), parent=root)


def _import_fx(root: tk.Misc, principal: ApiPrincipal, api_client: ApiClient) -> None:
    path = filedialog.askopenfilename(
        parent=root, title="انتخاب فایل نرخ ارز",
        filetypes=[("Excel", "*.xlsx"), ("All files", "*.*")],
    )
    if not path:
        return
    profile = _profile_details(root, "ارز")
    if profile is None:
        return
    try:
        result = api_client.upload_fx_xlsx(
            Path(path).name,
            Path(path).read_bytes(),
            profile_key=profile[0],
            version_number=profile[1],
        )
        messagebox.showinfo(
            "نتیجه ورود اطلاعات ارز",
            f"وضعیت: {result['status']}\n"
            f"ردیف‌های ورودی: {result['records_found']}\n"
            f"ثبت‌شده: {result['records_inserted']}\n"
            f"ناموفق: {result['records_failed']}\n"
            f"SHA-256: {result['source_sha256']}",
            parent=root,
        )
    except (OSError, ApiClientError) as exc:
        messagebox.showerror("خطا در ورود اطلاعات ارز", str(exc), parent=root)
