"""Administrator-only Market CSV and FX workbook import actions."""
from __future__ import annotations

import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog

from src.authentication import AuthenticatedPrincipal
from src.core.database import SessionLocal
from src.ingestion.fx.ingestion import ingest_fx_xlsx
from src.ingestion.service import ingest_ohlc_csv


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


def _import_market(root: tk.Misc, principal: AuthenticatedPrincipal) -> None:
    path = filedialog.askopenfilename(
        parent=root, title="انتخاب فایل قیمت بازار",
        filetypes=[("CSV", "*.csv"), ("All files", "*.*")],
    )
    if not path:
        return
    session = SessionLocal()
    try:
        result = ingest_ohlc_csv(session, path, principal=principal)
        messagebox.showinfo(
            "نتیجه ورود اطلاعات بازار",
            f"وضعیت: {result.status}\n"
            f"ردیف‌های ورودی: {result.records_found}\n"
            f"ثبت‌شده: {result.records_inserted}\n"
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
    rate_type = simpledialog.askstring(
        "نوع نرخ ارز",
        "نوع نرخ را وارد کنید: FREE_MARKET یا EXCHANGE_CENTER",
        parent=root,
    )
    if rate_type is None:
        return
    rate_type = rate_type.strip().upper()
    if rate_type not in {"FREE_MARKET", "EXCHANGE_CENTER"}:
        messagebox.showerror("نوع نرخ نامعتبر", "نوع نرخ باید FREE_MARKET یا EXCHANGE_CENTER باشد.", parent=root)
        return
    session = SessionLocal()
    try:
        result = ingest_fx_xlsx(
            session, path, rate_type=rate_type, principal=principal,
        )
        messagebox.showinfo(
            "نتیجه ورود اطلاعات ارز",
            f"وضعیت: {result.status}\n"
            f"ردیف‌های ورودی: {result.records_found}\n"
            f"ثبت‌شده: {result.records_inserted}\n"
            f"ناموفق: {result.records_failed}",
            parent=root,
        )
    except Exception as exc:
        messagebox.showerror("خطا در ورود اطلاعات ارز", str(exc), parent=root)
    finally:
        session.close()
