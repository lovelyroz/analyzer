"""Desktop report-file selection and read-only structural preflight.

This first UI milestone never writes financial data. It proves that the selected
company is pre-registered and that the chosen XLSX matches its approved BANK
template. Semantic mapping, report metadata approval, and canonical admission
remain separate explicit steps before persistence can be enabled.
"""
from __future__ import annotations

from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from typing import Callable

from openpyxl.utils.cell import coordinate_to_tuple, range_boundaries

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from src.companies.service import (
    CompanyConfigurationError,
    require_company_report_readiness,
)
from src.core.database import SessionLocal
from src.ingestion.excel.deterministic_matcher import match_template
from src.ingestion.excel.reader import (
    ExcelSourceContractError,
    ExcelSourceReadError,
    read_excel_source,
)
from src.ingestion.excel.report_types import MONTHLY_ACTIVITY, PERIODIC_FINANCIAL
from src.ingestion.excel.template_catalog import TemplateResolutionError
from src.ingestion.excel.template_repository import TemplateCatalogRepository
from src.models.entity import Company, Industry


REPORT_TYPES = {
    "گزارش فعالیت ماهانه": MONTHLY_ACTIVITY,
    "گزارش مالی دوره‌ای": PERIODIC_FINANCIAL,
}


def _coordinate_in_range(coordinate: str, bounds: str) -> bool:
    row, column = coordinate_to_tuple(coordinate)
    left, top, right, bottom = range_boundaries(bounds)
    return left <= column <= right and top <= row <= bottom


def build_owned_cell_preview(observation: object, match: object) -> tuple[tuple[str, str, str, str], ...]:
    """Return exact template-owned literal cells; never infer metric semantics."""
    if getattr(match, "status", None) != "MATCHED":
        return ()
    worksheet_ordinal = match.worksheet_ordinal
    rows = []
    for cell in observation.cells:
        if cell.cell_ref.worksheet_ordinal != worksheet_ordinal:
            continue
        owners = tuple(
            owner for owner, bounds in match.owned_coordinate_map
            if _coordinate_in_range(cell.cell_ref.coordinate, bounds)
        )
        if len(owners) != 1:
            continue
        if cell.value_kind.value == "PRESENT_TEXT":
            literal = cell.text_value or ""
        elif cell.value_kind.value == "PRESENT_NUMBER":
            literal = cell.numeric_lexical
            if literal is None:
                literal = str(cell.numeric_value) if type(cell.numeric_value) is int else "[عدد با دقت لفظی ناموجود]"
        elif cell.value_kind.value == "BLANK":
            literal = "[خالی]"
        else:
            literal = "[مقدار غیرمجاز]"
        rows.append((cell.cell_ref.coordinate, owners[0], cell.value_kind.value, literal))
    return tuple(sorted(rows, key=lambda item: (coordinate_to_tuple(item[0]), item[0])))


def register_report_import_menu_action(menu: tk.Menu, root: tk.Misc) -> None:
    """Add report selection to the shared Reports menu for every signed-in role."""
    menu.add_command(
        label="انتخاب و بررسی فایل گزارش اکسل",
        command=lambda: ReportImportWindow(root),
    )


class ReportImportWindow:
    """Select a pre-registered BANK company and inspect an XLSX without writing."""

    def __init__(
        self,
        root: tk.Misc,
        session_factory: Callable[[], Session] = SessionLocal,
    ) -> None:
        self.root = root
        self.session_factory = session_factory
        self.window = tk.Toplevel(root)
        self.window.title("انتخاب و بررسی گزارش اکسل")
        self.window.geometry("760x620")
        self.window.minsize(650, 500)
        self.company_rows: dict[str, Company] = {}
        self.file_path: str | None = None
        self.company_var = tk.StringVar(master=self.window)
        self.report_type_var = tk.StringVar(master=self.window)
        self.file_var = tk.StringVar(master=self.window)
        self._build()
        self._load_companies()

    def _build(self) -> None:
        frame = ttk.Frame(self.window, padding=18)
        frame.pack(fill="both", expand=True)
        frame.columnconfigure(1, weight=1)

        ttk.Label(frame, text="شرکت").grid(row=0, column=0, sticky="w", pady=7)
        self.company_box = ttk.Combobox(
            frame, textvariable=self.company_var, state="readonly", width=48,
        )
        self.company_box.grid(row=0, column=1, sticky="ew", pady=7)

        ttk.Label(frame, text="نوع گزارش").grid(row=1, column=0, sticky="w", pady=7)
        self.report_type_box = ttk.Combobox(
            frame, textvariable=self.report_type_var, state="readonly",
            values=tuple(REPORT_TYPES), width=48,
        )
        self.report_type_box.grid(row=1, column=1, sticky="ew", pady=7)
        self.report_type_var.set("")

        ttk.Label(frame, text="فایل اکسل").grid(row=2, column=0, sticky="w", pady=7)
        ttk.Entry(frame, textvariable=self.file_var, state="readonly").grid(
            row=2, column=1, sticky="ew", pady=7,
        )
        ttk.Button(frame, text="انتخاب فایل…", command=self._choose_file).grid(
            row=2, column=2, padx=(8, 0), pady=7,
        )
        ttk.Button(
            frame, text="بررسی فایل و قالب", command=self._inspect,
        ).grid(row=3, column=1, sticky="e", pady=(12, 8))

        ttk.Label(frame, text="نتیجه بررسی").grid(
            row=4, column=0, columnspan=3, sticky="w", pady=(8, 4),
        )
        self.result = tk.Text(frame, height=18, wrap="word", state="disabled")
        self.result.grid(row=5, column=0, columnspan=3, sticky="nsew")
        frame.rowconfigure(5, weight=1)

        ttk.Label(
            frame,
            text=(
                "این مرحله فقط فایل را می‌خواند و ساختار آن را با قالب تأییدشده مقایسه می‌کند؛ "
                "هیچ داده مالی ثبت یا تغییر داده نمی‌شود. ورود نهایی پس از تکمیل نگاشت‌های "
                "معنایی، تعیین دوره و نسخه گزارش و تأییدهای لازم فعال خواهد شد."
            ),
            wraplength=700,
            justify="right",
        ).grid(row=6, column=0, columnspan=3, sticky="ew", pady=(12, 0))

    def _set_result(self, value: str) -> None:
        self.result.configure(state="normal")
        self.result.delete("1.0", "end")
        self.result.insert("1.0", value)
        self.result.configure(state="disabled")

    def _load_companies(self) -> None:
        session = self.session_factory()
        try:
            rows = session.scalars(
                select(Company).where(Company.is_active.is_(True)).order_by(
                    Company.company_name, Company.ticker, Company.company_id,
                )
            ).all()
            choices: dict[str, Company] = {}
            for row in rows:
                industry = session.get(Industry, row.industry_id)
                if industry is None or industry.industry_code != "BANK":
                    continue
                try:
                    require_company_report_readiness(session, row.company_id)
                except CompanyConfigurationError:
                    continue
                label = f"{row.ticker} — {row.company_name}"
                if label in choices:
                    label = f"{label} (شناسه {row.company_id})"
                choices[label] = row
            self.company_rows = choices
            self.company_box.configure(values=tuple(choices))
            self.company_var.set("")
            if not choices:
                self._set_result(
                    "شرکت بانکیِ فعال و دارای پیش‌ثبت‌نام کامل پیدا نشد. "
                    "ابتدا از منوی «مدیریت»، ثبت شرکت و اطلاعات اولیه الزامی را تکمیل کنید."
                )
        except SQLAlchemyError:
            self._set_result("بارگذاری فهرست شرکت‌ها انجام نشد؛ اتصال پایگاه داده را بررسی کنید.")
        finally:
            session.close()

    def _choose_file(self) -> None:
        selected = filedialog.askopenfilename(
            parent=self.window,
            title="انتخاب فایل گزارش اکسل",
            filetypes=(("Excel Workbook", "*.xlsx"),),
        )
        if selected:
            self.file_path = selected
            self.file_var.set(selected)
            self._set_result("فایل انتخاب شد. برای بررسی ساختار، «بررسی فایل و قالب» را بزنید.")

    def _inspect(self) -> None:
        company = self.company_rows.get(self.company_var.get())
        report_type_id = REPORT_TYPES.get(self.report_type_var.get())
        if company is None:
            messagebox.showwarning("انتخاب شرکت", "ابتدا یک شرکت را انتخاب کنید.", parent=self.window)
            return
        if report_type_id is None:
            messagebox.showwarning("نوع گزارش", "نوع گزارش را انتخاب کنید.", parent=self.window)
            return
        if not self.file_path:
            messagebox.showwarning("فایل گزارش", "ابتدا فایل XLSX را انتخاب کنید.", parent=self.window)
            return

        session = self.session_factory()
        try:
            require_company_report_readiness(session, company.company_id)
            repository = TemplateCatalogRepository(session)
            template_record, template = repository.resolve(
                company_external_id=company.codal_symbol,
                report_type_id=report_type_id,
            )
            try:
                observation = read_excel_source(Path(self.file_path))
            except ExcelSourceContractError as exc:
                observation = exc.observation
                codes = sorted({item.code for item in observation.diagnostics})
                self._set_result(
                    self._source_summary(observation.source.file_name, observation.source.byte_length,
                                         observation.source.sha256)
                    + "\n\nفایل به علت نقض قرارداد مقادیر literal رد شد.\n"
                    + "کدهای تشخیصی: " + (", ".join(codes) or "نامشخص")
                )
                return
            match = match_template(template, observation)
            lines = [
                "خواندن فایل: موفق",
                f"نام فایل: {observation.source.file_name or Path(self.file_path).name}",
                f"حجم فایل: {observation.source.byte_length:,} بایت",
                f"SHA-256: {observation.source.sha256}",
                f"تعداد برگه‌ها: {len(observation.worksheets)}",
                f"قالب فعال: {template.template_id}",
                f"نسخه قالب: {template_record.version_label}",
                f"نتیجه تطبیق ساختاری: {match.status}",
            ]
            if match.status == "MATCHED":
                lines.append("نتیجه: ساختار فایل با قالب تأییدشده منطبق است.")
                lines.append("این نتیجه به‌تنهایی به معنی تأیید محتوای مالی یا مجوز ثبت نیست.")
                owned_cells = build_owned_cell_preview(observation, match)
                lines.append(f"تعداد سلول‌های دارای مالکیت استخراج تأییدشده: {len(owned_cells)}")
                lines.append("")
                lines.append("پیش‌نمایش سلول‌های تحت پوشش قالب (مختصات | بخش | نوع | مقدار لفظی):")
                lines.extend(" | ".join(item) for item in owned_cells)
                if not owned_cells:
                    lines.append("هیچ سلول مشاهده‌شده‌ای در محدوده‌های استخراج قالب پیدا نشد.")
            else:
                codes = [item.code for item in match.diagnostics]
                lines.append("نتیجه: فایل برای ورود گزارش پذیرفته نشد.")
                lines.append("کدهای تشخیصی: " + (", ".join(codes) or "نامشخص"))
            self._set_result("\n".join(lines))
        except CompanyConfigurationError as exc:
            self._set_result(f"شرکت مجاز به ورود گزارش نیست. کد: {exc.code}")
        except TemplateResolutionError as exc:
            self._set_result(f"قالب تأییدشده برای این شرکت و نوع گزارش قابل استفاده نیست. کد: {exc.code}")
        except ExcelSourceReadError as exc:
            self._set_result(f"خواندن فایل انجام نشد. کد: {exc.code}")
        except SQLAlchemyError:
            self._set_result("بررسی قالب به علت خطای پایگاه داده انجام نشد.")
        finally:
            session.close()

    @staticmethod
    def _source_summary(file_name: str | None, byte_length: int, sha256: str) -> str:
        return (
            "فایل خوانده شد اما قرارداد منبع را رعایت نمی‌کند.\n"
            f"نام فایل: {file_name or 'نامشخص'}\n"
            f"حجم فایل: {byte_length:,} بایت\n"
            f"SHA-256: {sha256}"
        )
