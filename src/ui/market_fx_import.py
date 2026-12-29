"""Market import and explicitly-triggered industry extraction actions."""
from __future__ import annotations

import base64
import io
import json
import queue
import threading
import tkinter as tk
import zipfile
from tkinter import filedialog, messagebox, simpledialog
from pathlib import Path

from src.api.client import ApiClient, ApiClientError, ApiPrincipal


def register_market_fx_import_menu_action(
    menu: tk.Menu, root: tk.Misc, principal: ApiPrincipal, api_client: ApiClient
) -> None:
    """Register role-appropriate actions; the API rechecks live server permission."""
    if principal.role not in {"ADMIN", "MARKET_APPROVER"}:
        raise PermissionError("MARKET_EXTRACTION_PERMISSION_REQUIRED")

    if principal.role == "ADMIN":
        submenu = tk.Menu(menu, tearoff=False)
        submenu.add_command(
            label="ورود گروهی فایل قیمت بازار (CSV)",
            command=lambda: _import_market(root, api_client),
        )
        submenu.add_command(
            label="ورود فایل نرخ ارز (Excel)",
            command=lambda: _import_fx(root, principal, api_client),
        )
        menu.add_cascade(label="ورود اطلاعات بازار و ارز", menu=submenu)

    extraction_menu = tk.Menu(menu, tearoff=False)
    extraction_menu.add_command(
        label="استخراج خودکار قیمت یک صنعت",
        command=lambda: _run_market_extraction(root, api_client),
    )
    menu.add_cascade(label="استخراج خودکار قیمت بازار", menu=extraction_menu)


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


def _import_market(root: tk.Misc, api_client: ApiClient) -> None:
    paths = filedialog.askopenfilenames(
        parent=root, title="انتخاب یک یا چند فایل قیمت بازار",
        filetypes=[("CSV", "*.csv"), ("All files", "*.*")],
    )
    if not paths:
        return
    selected = [Path(path) for path in paths]
    invalid = [
        path.name for path in selected
        if path.suffix.lower() != ".csv" or not path.stem.lower().endswith("_price_history")
    ]
    if invalid:
        messagebox.showerror(
            "نام فایل نامعتبر",
            "همه فایل‌ها باید به _price_history.csv ختم شوند.\n\n"
            + "\n".join(invalid[:20]),
            parent=root,
        )
        return
    names = [path.name for path in selected]
    if len(set(names)) != len(names):
        messagebox.showerror(
            "نام فایل تکراری",
            "نام فایل‌های انتخاب‌شده باید یکتا باشد؛ فایل‌های هم‌نام را تغییر نام دهید.",
            parent=root,
        )
        return
    total_bytes = sum(path.stat().st_size for path in selected)
    if not messagebox.askyesno(
        "تأیید ورود گروهی قیمت بازار",
        f"{len(selected)} فایل CSV با حجم مجموع {total_bytes:,} بایت انتخاب شده است.\n\n"
        "تمام فایل‌ها با هم اعتبارسنجی می‌شوند. اگر حتی یک فایل نامعتبر یا یک رکورد تکراری "
        "در فایل‌ها یا دیتابیس وجود داشته باشد، کل مجموعه رد می‌شود و هیچ قیمت جدیدی ثبت نخواهد شد.\n"
        "در صورت موفقیت همه بررسی‌ها، تمام ردیف‌ها در یک تراکنش ثبت می‌شوند. ادامه می‌دهید؟",
        parent=root,
    ):
        return
    try:
        archive_buffer = io.BytesIO()
        with zipfile.ZipFile(archive_buffer, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for path in selected:
                archive.write(path, arcname=path.name)
        result = api_client.upload_market_csv_batch(
            "market_price_history_batch.zip", archive_buffer.getvalue()
        )
        messagebox.showinfo(
            "نتیجه ورود گروهی اطلاعات بازار",
            f"وضعیت: {result['status']}\n"
            f"تعداد فایل‌ها: {len(selected)}\n"
            f"ردیف‌های ورودی: {result['records_found']}\n"
            f"ثبت‌شده: {result['records_inserted']}\n"
            f"تکراری: {result.get('records_duplicated', 0)}\n"
            f"نامعتبر: {result.get('records_invalid', 0)}\n"
            f"ناموفق: {result['records_failed']}\n"
            f"SHA-256 بسته ورودی: {result['source_sha256']}",
            parent=root,
        )
    except (OSError, ApiClientError, zipfile.BadZipFile) as exc:
        messagebox.showerror("خطا در ورود گروهی اطلاعات بازار", str(exc), parent=root)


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


def _run_market_extraction(root: tk.Misc, api_client: ApiClient) -> None:
    try:
        industries = api_client.list_industries()
    except ApiClientError as exc:
        messagebox.showerror("خطا در دریافت صنایع", str(exc), parent=root)
        return
    if not industries:
        messagebox.showinfo("استخراج قیمت بازار", "هیچ صنعتی در سامانه ثبت نشده است.", parent=root)
        return

    choices = {
        f"{row['industry_code']} — {row['industry_name']} (شناسه {row['industry_id']})": row
        for row in industries
    }
    selected = simpledialog.askstring(
        "انتخاب صنعت",
        "نام، کد یا شماره شناسه صنعت را از فهرست زیر وارد کنید. اعداد فارسی و انگلیسی پذیرفته می‌شوند:\n\n"
        + "\n".join(choices.keys()),
        parent=root,
    )
    if selected is None:
        return

    def normalize_selection(value: object) -> str:
        text = str(value).strip()
        return text.translate(str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789"))

    normalized_selected = normalize_selection(selected)
    matches = [
        row for label, row in choices.items()
        if normalized_selected in {
            normalize_selection(label),
            normalize_selection(row["industry_code"]),
            normalize_selection(row["industry_name"]),
            normalize_selection(row["industry_id"]),
        }
    ]
    if len(matches) != 1:
        messagebox.showerror(
            "صنعت نامعتبر",
            "باید نام، کد یا شماره شناسه دقیق یکی از صنایع فهرست‌شده را وارد کنید.",
            parent=root,
        )
        return

    start_date = simpledialog.askstring(
        "تاریخ شروع اولیه",
        "تاریخ شروع شمسی را به شکل YYYY-MM-DD وارد کنید.\n"
        "برای هر نماد دارای قیمت واردشده، برنامه از روز بعد از آخرین تاریخ ثبت‌شده شروع می‌کند؛ "
        "این تاریخ فقط برای نمادهای بدون سابقه استفاده می‌شود:",
        initialvalue="1404-01-01",
        parent=root,
    )
    if start_date is None:
        return
    start_date = start_date.strip()
    import re
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", start_date):
        messagebox.showerror("تاریخ نامعتبر", "قالب تاریخ باید YYYY-MM-DD باشد.", parent=root)
        return

    industry = matches[0]
    output_path = filedialog.asksaveasfilename(
        parent=root,
        title="ذخیره فایل قیمت صنعت",
        initialfile=f"industry_{industry['industry_id']}_price_history.csv",
        defaultextension=".csv",
        filetypes=[("CSV", "*.csv")],
    )
    if not output_path:
        return
    if not Path(output_path).stem.lower().endswith("_price_history"):
        messagebox.showerror(
            "نام فایل نامعتبر",
            "نام فایل خروجی باید به _price_history ختم شود.",
            parent=root,
        )
        return

    if not messagebox.askyesno(
        "تأیید استخراج خودکار",
        f"دریافت تاریخچه قیمت تمام نمادهای فعال صنعت «{industry['industry_name']}» آغاز شود؟\n\n"
        "دانلود با finpy_tse.Get_Price_History انجام می‌شود. خروجی فقط در فایل CSV انتخاب‌شده ذخیره می‌شود.\n"
        "این مرحله هیچ داده، گزارش، نشانگر یا سابقه‌ای در دیتابیس ثبت یا تغییر نمی‌دهد.",
        parent=root,
    ):
        return

    progress_window = tk.Toplevel(root)
    progress_window.title("استخراج خودکار قیمت بازار")
    progress_window.transient(root)
    progress_window.resizable(False, False)
    tk.Label(
        progress_window,
        text="در حال دریافت قیمت نمادهای صنعت...\n"
             "در این مرحله فقط فایل CSV ساخته می‌شود و دیتابیس تغییر نمی‌کند.",
        padx=24, pady=20,
    ).pack()
    progress_window.protocol("WM_DELETE_WINDOW", lambda: None)
    progress_window.grab_set()

    completed: queue.Queue = queue.Queue()

    def perform_request() -> None:
        try:
            completed.put(("success", api_client.run_market_extraction(
                int(industry["industry_id"]), start_date
            )))
        except ApiClientError as exc:
            completed.put(("error", str(exc)))
        except Exception as exc:
            completed.put(("error", f"UNEXPECTED_EXTRACTION_ERROR:{type(exc).__name__}"))

    def poll_result() -> None:
        try:
            outcome, payload = completed.get_nowait()
        except queue.Empty:
            if progress_window.winfo_exists():
                root.after(250, poll_result)
            return
        if progress_window.winfo_exists():
            progress_window.grab_release()
            progress_window.destroy()
        if outcome == "error":
            messagebox.showerror("خطا در استخراج قیمت بازار", payload, parent=root)
            return

        content, headers = payload
        try:
            Path(output_path).write_bytes(content)
        except OSError as exc:
            messagebox.showerror("خطا در ذخیره CSV", str(exc), parent=root)
            return

        status = headers.get("x-extraction-status", "UNKNOWN")
        expected = headers.get("x-symbols-expected", "0")
        resolved = headers.get("x-symbols-resolved", "0")
        rows = headers.get("x-rows-downloaded", "0")
        try:
            failed_count = int(headers.get("x-failed-symbols-count", str(len(failed))))
        except ValueError:
            failed_count = len(failed)
        date_range = (
            f"{headers.get('x-extraction-start-date', '?')} تا "
            f"{headers.get('x-extraction-end-date', '?')}"
        )
        try:
            failed = json.loads(base64.urlsafe_b64decode(
                headers.get("x-failed-symbols", "W10=").encode("ascii")
            ).decode("utf-8"))
        except Exception:
            failed = []
        try:
            failed_count = int(headers.get("x-failed-symbols-count", str(len(failed))))
        except ValueError:
            failed_count = len(failed)
        message = (
            f"وضعیت استخراج: {status}\n"
            f"بازه: {date_range}\n"
            f"نمادهای تعیین‌تکلیف‌شده: {resolved} از {expected}\n"
            f"ردیف‌های دانلودشده: {rows}\n"
            f"نمادهای ناموفق/نیازمند بررسی: {failed_count}\n"
            f"فایل ذخیره‌شده: {output_path}\n\n"
            "هیچ تغییری در دیتابیس انجام نشد."
        )
        if failed:
            message += "\n\nنمادهای ناموفق:\n" + "\n".join(str(item) for item in failed[:30])
            if failed_count > min(len(failed), 30):
                message += f"\n... و {failed_count - min(len(failed), 30)} نماد دیگر"
        messagebox.showinfo("نتیجه استخراج قیمت بازار", message, parent=root)

    threading.Thread(target=perform_request, daemon=True).start()
    root.after(250, poll_result)

