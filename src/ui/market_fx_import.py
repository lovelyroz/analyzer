"""Market import and explicitly-triggered industry extraction actions."""
from __future__ import annotations

import csv
import io
import os
import queue
import re
import tempfile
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


_MARKET_CSV_HEADER = ["jdate", "ticker", "name", "open", "high", "low", "close", "volume", "no", "value"]


def _combine_market_csv_files(paths: tuple[str, ...] | list[str]) -> tuple[bytes, int]:
    """Validate selected staging CSVs and combine them into one import transaction."""
    combined = io.StringIO(newline="")
    writer = csv.writer(combined, lineterminator="\n")
    writer.writerow(_MARKET_CSV_HEADER)
    total_rows = 0
    for path in paths:
        with Path(path).open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.reader(handle)
            if next(reader, None) != _MARKET_CSV_HEADER:
                raise ValueError(f"INVALID_MARKET_CSV_HEADER:{Path(path).name}")
            for row in reader:
                if len(row) != len(_MARKET_CSV_HEADER):
                    raise ValueError(f"INVALID_MARKET_CSV_ROW_WIDTH:{Path(path).name}")
                writer.writerow(row)
                total_rows += 1
    if total_rows == 0:
        raise ValueError("MARKET_CSV_BATCH_EMPTY")
    return combined.getvalue().encode("utf-8-sig"), total_rows


def _save_csv_atomically(
    output_dir: str | Path, filename: str, content: str, *, overwrite: bool = False
) -> Path | None:
    """Write a staging CSV atomically; never replace an existing file without consent."""
    final_path = Path(output_dir) / filename
    if final_path.exists() and not overwrite:
        return None
    temporary_path: str | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8-sig", newline="", delete=False,
            dir=output_dir, prefix=f".{filename}.", suffix=".tmp",
        ) as handle:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
            temporary_path = handle.name
        if overwrite:
            os.replace(temporary_path, final_path)
        else:
            # Creating a hard link is atomic and fails if another process has
            # created the destination since the initial existence check.
            os.link(temporary_path, final_path)
            Path(temporary_path).unlink()
        temporary_path = None
        return final_path
    finally:
        if temporary_path:
            Path(temporary_path).unlink(missing_ok=True)


def _import_market(root: tk.Misc, principal: ApiPrincipal, api_client: ApiClient) -> None:
    paths = filedialog.askopenfilenames(parent=root, title="انتخاب یک یا چند فایل قیمت بازار",
        filetypes=[("CSV", "*.csv"), ("All files", "*.*")])
    if not paths:
        return
    invalid = [Path(path).name for path in paths if not Path(path).stem.lower().endswith("_price_history")]
    if invalid:
        messagebox.showerror("نام فایل نامعتبر",
            "نام همه فایل‌ها باید به _price_history ختم شود:\n" + "\n".join(invalid), parent=root)
        return

    try:
        payload, total_rows = _combine_market_csv_files(paths)
        result = api_client.upload_market_csv("batch_price_history.csv", payload)
        messagebox.showinfo(
            "نتیجه ورود گروهی فایل‌های قیمت بازار",
            f"تعداد فایل‌ها: {len(paths)}\nردیف‌های ورودی: {result['records_found']}\n"
            f"ثبت‌شده: {result['records_inserted']}\nناموفق: {result['records_failed']}\n"
            f"وضعیت: {result['status']}\nSHA-256 فایل ترکیبی: {result['source_sha256']}",
            parent=root,
        )
    except (OSError, UnicodeError, csv.Error, ValueError, ApiClientError) as exc:
        log_ui_failure("market_import.upload_csv_batch", exc)
        messagebox.showerror("خطا در ورود گروهی فایل‌های قیمت بازار", str(exc), parent=root)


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

    output_dir = filedialog.askdirectory(parent=root, title="انتخاب پوشه ذخیره CSV خروجی صنعت")
    if not output_dir:
        return

    start_date = simpledialog.askstring(
        "تاریخ شروع اولیه",
        "تاریخ شروع شمسی را به شکل YYYY-MM-DD وارد کنید.\n"
        "برای هر نماد، ادامه از آخرین تاریخ موجود در دیتابیس محاسبه می‌شود:",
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
        "این عملیات به سرویس عمومی TSETMC درخواست شبکه می‌فرستد و فقط گزارش استخراج را ثبت می‌کند؛ قیمت‌ها در دیتابیس ذخیره نمی‌شوند.\n"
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
        text="در حال دریافت اطلاعات از TSETMC و آماده‌سازی CSV...\n"
             "هیچ قیمت بازاری در دیتابیس ذخیره نخواهد شد.",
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
        safe_name = re.sub(r'[<>:"/\\\\|?*]', "_", result.get("industry_name") or "").strip(" .")
        if not safe_name:
            safe_name = f"industry_{industry['industry_id']}"
        filename = f"{safe_name}_price_history.csv"
        file_saved = False
        final_path = Path(output_dir) / filename
        try:
            overwrite = False
            if final_path.exists():
                overwrite = messagebox.askyesno(
                    "تأیید جایگزینی فایل",
                    f"فایل زیر از قبل وجود دارد:\n{final_path}\n\nآیا با جایگزینی آن موافق هستید؟",
                    parent=root,
                )
                if not overwrite:
                    api_client.finalize_market_extraction_csv_save(int(result["run_id"]), saved=False)
                    return
            saved_path = _save_csv_atomically(
                output_dir, filename, result.get("csv_content") or "", overwrite=overwrite,
            )
            if saved_path is None:
                raise OSError("CSV_DESTINATION_ALREADY_EXISTS")
            final_path = saved_path
            file_saved = True
            finalized = api_client.finalize_market_extraction_csv_save(int(result["run_id"]), saved=True)
            result["persistence_status"] = finalized["persistence_status"]
        except (OSError, ApiClientError) as exc:
            if not file_saved:
                try:
                    api_client.finalize_market_extraction_csv_save(int(result["run_id"]), saved=False)
                except ApiClientError as finalize_exc:
                    log_ui_failure("market_extraction.finalize_csv_save", finalize_exc)
            log_ui_failure("market_extraction.save_csv", exc)
            if file_saved:
                messagebox.showerror(
                    "فایل ذخیره شد؛ ثبت وضعیت ناموفق بود",
                    f"فایل در مسیر زیر ذخیره شده است، اما تأیید وضعیت در دیتابیس انجام نشد:\n{final_path}\n\n{exc}",
                    parent=root,
                )
            else:
                messagebox.showerror("خطا در ذخیره CSV", str(exc), parent=root)
            return

        message = (
            f"وضعیت استخراج: {result['extraction_status']}\n"
            f"وضعیت خروجی: {result['persistence_status']}\n"
            f"بازه: {result['start_date']} تا {result['end_date']}\n"
            f"نمادهای تعیین‌تکلیف‌شده: {result['symbols_resolved']} از {result['symbols_expected']}\n"
            f"ردیف دریافت‌شده: {result['rows_downloaded']}\n"
            f"ردیف ثبت‌شده در دیتابیس: 0\n"
            f"فایل CSV ذخیره شد: {final_path}\n"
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
