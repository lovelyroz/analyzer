"""Administrator-only Market CSV and FX workbook import actions."""
from __future__ import annotations

import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog

from src.authentication import AuthenticatedPrincipal
from src.core.database import SessionLocal
from src.ingestion.fx.ingestion import ingest_fx_xlsx_for_profile
from src.ingestion.market.ingestion import ingest_ohlc_csv_for_profile


def register_market_fx_import_menu_action(
    menu: tk.Menu, root: tk.Misc, principal: AuthenticatedPrincipal
) -> None:
    """Register import actions; ingestion revalidates the live admin session."""
    if not isinstance(principal, AuthenticatedPrincipal) or principal.role != "ADMIN":
        raise PermissionError("MARKET_FX_INGEST_ADMIN_REQUIRED")

    submenu = tk.Menu(menu, tearoff=False)
    submenu.add_command(
        label="ورود فایل قیمت بازار (CSV)",
        command=lambda: _import_market(root, principal),
    )
    submenu.add_command(
        label="ورود فایل نرخ ارز (Excel)",
        command=lambda: _import_fx(root, principal),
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


def _import_market(root: tk.Misc, principal: AuthenticatedPrincipal) -> None:
    path = filedialog.askopenfilename(
        parent=root, title="انتخاب فایل قیمت بازار",
        filetypes=[("CSV", "*.csv"), ("All files", "*.*")],
    )
    if not path:
        return
    profile = _profile_details(root, "بازار")
    if profile is None:
        return
    session = SessionLocal()
    try:
        result = ingest_ohlc_csv_for_profile(
            session, path, profile_key=profile[0],
            version_number=profile[1], principal=principal,
        )
        messagebox.showinfo(
            "نتیجه ورود اطلاعات بازار",
            f"وضعیت: {result.status}\\n"
            f"ردیف‌های ورودی: {result.records_found}\\n"
            f"ثبت‌شده: {result.records_inserted}\\n"
            f"ناموفق: {result.records_failed}",
            parent=root,
        )
    except Exception as exc:
        messagebox.showerror("خطا در ورود اطلاعات بازار", str(exc), parent=root)
    finally:
        session.close()


def _import_fx(root: tk.Misc, principal: AuthenticatedPrincipal) -> None:
    path = filedialog.askopenfilename(
        parent=root, title="انتخاب فایل نرخ ارز",
        filetypes=[("Excel", "*.xlsx"), ("All files", "*.*")],
    )
    if not path:
        return
    profile = _profile_details(root, "ارز")
    if profile is None:
        return
    session = SessionLocal()
    try:
        result = ingest_fx_xlsx_for_profile(
            session, path, profile_key=profile[0],
            version_number=profile[1], principal=principal,
        )
        messagebox.showinfo(
            "نتیجه ورود اطلاعات ارز",
            f"وضعیت: {result.status}\\n"
            f"ردیف‌های ورودی: {result.records_found}\\n"
            f"ثبت‌شده: {result.records_inserted}\\n"
            f"ناموفق: {result.records_failed}",
            parent=root,
        )
    except Exception as exc:
        messagebox.showerror("خطا در ورود اطلاعات ارز", str(exc), parent=root)
    finally:
        session.close()
