"""Market import and explicitly-triggered industry extraction actions."""
from __future__ import annotations

import queue
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
from pathlib import Path

from src.api.client import ApiClient, ApiClientError, ApiPrincipal
from src.ui.operation_logging import log_ui_failure


def register_market_fx_import_menu_action(
    menu: tk.Menu, root: tk.Misc, principal: ApiPrincipal, api_client: ApiClient
) -> None:
    """Register role-appropriate actions; the API rechecks live server permission."""
    if principal.role not in {"ADMIN", "MARKET_APPROVER"}:
        raise PermissionError("MARKET_EXTRACTION_PERMISSION_REQUIRED")

    if principal.role == "ADMIN":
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

    extraction_menu = tk.Menu(menu, tearoff=False)
    extraction_menu.add_command(
        label="استخراج خودکار قیمت یک صنعت",
        command=lambda: _run_market_extraction(root, api_client),
    )
    extraction_menu.add_command(
        label="دانلود قیمت روزانه یک سهم به CSV",
        command=lambda: _download_single_stock_csv(root),
    )
    extraction_menu.add_command(
        label="مشاهده صف بازبینی استخراج",
        command=lambda: _show_market_extraction_review_queue(root, api_client),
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
        log_ui_failure("market_import.upload_csv", exc)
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
        log_ui_failure("fx_import.upload_xlsx", exc)
        messagebox.showerror("خطا در ورود اطلاعات ارز", str(exc), parent=root)


def _run_market_extraction(root: tk.Misc, api_client: ApiClient) -> None:
    try:
        industries = api_client.list_industries()
    except ApiClientError as exc:
        log_ui_failure("market_extraction.list_industries", exc)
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
        "نام یا کد صنعت را دقیقاً از فهرست زیر وارد کنید:\n\n"
        + "\n".join(choices.keys()),
        parent=root,
    )
    if selected is None:
        return
    matches = [
        row for label, row in choices.items()
        if selected.strip() in {label, row["industry_code"], row["industry_name"]}
    ]
    if len(matches) != 1:
        messagebox.showerror(
            "صنعت نامعتبر",
            "باید کد یا نام دقیق یکی از صنایع فهرست‌شده را وارد کنید.",
            parent=root,
        )
        return

    start_date = simpledialog.askstring(
        "تاریخ شروع اولیه",
        "تاریخ شروع شمسی را به شکل YYYY-MM-DD وارد کنید.\n"
        "در اجراهای بعدی watermark صنعت و پیشرفت نمادها مبنای شروع خواهند بود:",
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
    if not messagebox.askyesno(
        "تأیید استخراج خودکار",
        f"استخراج تاریخچهٔ قیمت برای تمام نمادهای فعال صنعت «{industry['industry_name']}» آغاز شود؟\n\n"
        "این عملیات به سرویس عمومی TSETMC درخواست شبکه می‌فرستد و نتایج/وضعیت‌ها را در پایگاه داده ثبت می‌کند.\n"
        "دریافت قیمت مستقل از تقویم است؛ تاریخ‌هایی که منبع برای آن‌ها رکوردی برنگرداند، بدون ساخت رکورد مصنوعی باقی می‌مانند.",
        parent=root,
    ):
        return

    progress_window = tk.Toplevel(root)
    progress_window.title("استخراج خودکار قیمت بازار")
    progress_window.transient(root)
    progress_window.resizable(False, False)
    tk.Label(
        progress_window,
        text="در حال دریافت اطلاعات از TSETMC و ثبت نتیجه...\n"
             "این عملیات ممکن است برای صنایع بزرگ چند دقیقه طول بکشد.",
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
            log_ui_failure("market_extraction.execute", exc)
            completed.put(("error", str(exc)))
        except Exception as exc:
            log_ui_failure("market_extraction.execute_unexpected", exc)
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

        result = payload
        symbol_lines = []
        for row in result.get("symbols", []):
            line = f"{row['ticker']}: {row['classification']} / {row['persistence_status']}"
            no_trade = row.get("zero_trade_observations", [])
            if no_trade:
                dates = ", ".join(f"{year:04}-{month:02}-{day:02}" for year, month, day in no_trade)
                line += f" | بدون معامله: {dates}"
            symbol_lines.append(line)
        message = (
            f"وضعیت استخراج: {result['extraction_status']}\n"
            f"وضعیت ذخیره‌سازی: {result['persistence_status']}\n"
            f"بازه: {result['start_date']} تا {result['end_date']}\n"
            f"نمادهای تعیین‌تکلیف‌شده: {result['symbols_resolved']} از {result['symbols_expected']}\n"
            f"ردیف دریافتی: {result['rows_downloaded']}\n"
            f"ردیف ثبت‌شده: {result['rows_inserted']}\n"
            f"ردیف تکراری: {result['rows_duplicated']}\n"
            f"پیشروی نشانگر صنعت: {'بله' if result['industry_watermark_advanced'] else 'خیر'}\n"
            f"شناسه اجرا: {result['run_id']}"
        )
        if result.get("detail"):
            message += f"\nجزئیات: {result['detail']}"
        if symbol_lines:
            message += "\n\nنتیجه نمادها:\n" + "\n".join(symbol_lines[:30])
            if len(symbol_lines) > 30:
                message += f"\n... و {len(symbol_lines) - 30} نماد دیگر"
        messagebox.showinfo("نتیجه استخراج قیمت بازار", message, parent=root)

    threading.Thread(target=perform_request, daemon=True).start()
    root.after(250, poll_result)


def _show_market_extraction_review_queue(root: tk.Misc, api_client: ApiClient) -> None:
    try:
        items = api_client.list_market_extraction_review_queue(status="OPEN", limit=200)
    except ApiClientError as exc:
        log_ui_failure("market_extraction.load_review_queue", exc)
        messagebox.showerror("خطا در دریافت صف بازبینی", str(exc), parent=root)
        return
    if not items:
        messagebox.showinfo("صف بازبینی استخراج", "مورد بازبینی بازی وجود ندارد.", parent=root)
        return
    lines = [
        f"#{item['review_id']} | شرکت {item['company_id']} | "
        f"{item['start_date']} تا {item['end_date']}\n"
        f"{item['classification']}: {item['reason']}"
        for item in items
    ]
    messagebox.showinfo(
        "صف بازبینی استخراج",
        "\n\n".join(lines[:40]) + (
            f"\n\n... و {len(lines) - 40} مورد دیگر" if len(lines) > 40 else ""
        ),
        parent=root,
    )


def _parse_jalali_date_text(value: str) -> tuple[int, int, int]:
    """Parse and validate a YYYY-MM-DD Jalali date using the shared calendar contract."""
    from src.core.jalali import validate_jalali_date

    parts = value.strip().split("-")
    if len(parts) != 3 or any(
        len(part) != width or not part.isascii() or not part.isdigit()
        for part, width in zip(parts, (4, 2, 2))
    ):
        raise ValueError("قالب تاریخ باید YYYY-MM-DD باشد.")
    try:
        return validate_jalali_date(tuple(int(part) for part in parts), label="تاریخ")
    except ValueError as exc:
        raise ValueError("تاریخ شمسی واردشده معتبر نیست.") from exc


def _download_single_stock_csv(root: tk.Misc) -> None:
    """Download one symbol's daily history directly to a user-selected CSV; no DB writes."""
    ticker = simpledialog.askstring(
        "دانلود قیمت روزانه سهم",
        "نماد سهم را وارد کنید:",
        parent=root,
    )
    if ticker is None:
        return
    ticker = ticker.strip()
    if not ticker:
        messagebox.showerror("نماد نامعتبر", "نماد سهم نباید خالی باشد.", parent=root)
        return

    start_date = simpledialog.askstring(
        "تاریخ شروع",
        "تاریخ شروع شمسی را به شکل YYYY-MM-DD وارد کنید:",
        initialvalue="1404-01-01",
        parent=root,
    )
    if start_date is None:
        return
    end_date = simpledialog.askstring(
        "تاریخ پایان",
        "تاریخ پایان شمسی را به شکل YYYY-MM-DD وارد کنید:",
        initialvalue="1405-09-27",
        parent=root,
    )
    if end_date is None:
        return

    start_date, end_date = start_date.strip(), end_date.strip()
    try:
        start_components = _parse_jalali_date_text(start_date)
        end_components = _parse_jalali_date_text(end_date)
    except ValueError as exc:
        messagebox.showerror("تاریخ نامعتبر", str(exc), parent=root)
        return
    if start_components > end_components:
        messagebox.showerror(
            "بازه نامعتبر", "تاریخ شروع نباید بعد از تاریخ پایان باشد.", parent=root
        )
        return

    output_path = filedialog.asksaveasfilename(
        parent=root,
        title="محل ذخیره فایل قیمت سهم",
        initialfile=f"{ticker}_price_history.csv",
        defaultextension=".csv",
        filetypes=[("CSV", "*.csv")],
    )
    if not output_path:
        return

    if not messagebox.askyesno(
        "تأیید دانلود",
        f"قیمت روزانه نماد «{ticker}» از {start_date} تا {end_date} دریافت و در مسیر زیر ذخیره شود؟\n\n"
        f"{output_path}\n\nاین عملیات فقط فایل CSV تولید می‌کند و هیچ تغییری در دیتابیس نمی‌دهد.",
        parent=root,
    ):
        return

    progress = tk.Toplevel(root)
    progress.title("دانلود قیمت روزانه سهم")
    progress.transient(root)
    progress.resizable(False, False)
    tk.Label(
        progress,
        text=f"در حال دریافت تاریخچه قیمت نماد «{ticker}»...",
        padx=24,
        pady=20,
    ).pack()
    progress.protocol("WM_DELETE_WINDOW", lambda: None)
    progress.grab_set()

    completed: queue.Queue = queue.Queue()

    def perform_download() -> None:
        try:
            import finpy_tse as fpy

            frame = fpy.Get_Price_History(
                stock=ticker,
                start_date=start_date,
                end_date=end_date,
                ignore_date=False,
                adjust_price=False,
                show_weekday=False,
                double_date=False,
            )
            if frame is None or not hasattr(frame, "empty"):
                raise ValueError("پاسخ Provider معتبر نیست.")
            if frame.empty:
                raise ValueError("Provider برای این نماد و بازه زمانی داده‌ای برنگرداند.")
            output = frame.reset_index()
            output.to_csv(output_path, index=False, encoding="utf-8-sig")
            completed.put(("success", len(output)))
        except Exception as exc:
            completed.put(("error", f"{type(exc).__name__}: {exc}"))

    def poll_download() -> None:
        try:
            status, result = completed.get_nowait()
        except queue.Empty:
            if progress.winfo_exists():
                root.after(200, poll_download)
            return
        if progress.winfo_exists():
            progress.grab_release()
            progress.destroy()
        if status == "success":
            messagebox.showinfo(
                "دانلود کامل شد",
                f"نماد: {ticker}\nبازه: {start_date} تا {end_date}\n"
                f"تعداد ردیف: {result}\nفایل: {output_path}",
                parent=root,
            )
        else:
            messagebox.showerror(
                "خطا در دانلود قیمت سهم",
                f"فایل خروجی تولید نشد.\n{result}",
                parent=root,
            )

    threading.Thread(target=perform_download, daemon=True).start()
    root.after(200, poll_download)
