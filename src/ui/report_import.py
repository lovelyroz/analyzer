"""Desktop report-file selection and read-only structural preflight.

This first UI milestone never writes financial data. It proves that the selected
company is pre-registered and that the chosen XLSX matches its approved BANK
template. Semantic mapping, report metadata approval, and canonical admission
remain separate explicit steps before persistence can be enabled.
"""
from __future__ import annotations

from pathlib import Path
from datetime import datetime
import json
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
from src.core.jalali import validate_jalali_date
from src.ingestion.canonical_admission import RevisionContext
from src.ingestion.canonical_writer import ReportWriteMetadata
from src.ingestion.excel.canonical_input import DurationBasis, JalaliPeriod, TemporalType
from src.ingestion.common.sha256 import is_sha256
from src.ingestion.excel.deterministic_matcher import match_template
from src.ingestion.excel.reader import (
    ExcelSourceContractError,
    ExcelSourceReadError,
    read_excel_source,
)
from src.ingestion.excel.report_types import MONTHLY_ACTIVITY, PERIODIC_FINANCIAL
from src.ingestion.excel.template_catalog import TemplateResolutionError
from src.ingestion.excel.template_repository import TemplateCatalogRepository
from src.models.canonical import CanonicalApproval
from src.models.entity import Company, Industry


REPORT_TYPES = {
    "گزارش فعالیت ماهانه": MONTHLY_ACTIVITY,
    "گزارش مالی دوره‌ای": PERIODIC_FINANCIAL,
}

class ReportDraftValidationError(ValueError):
    """Stable, user-safe validation failure for the non-persisting report draft."""

    def __init__(self, code: str) -> None:
        self.code = code
        super().__init__(code)


def _required_text(values: dict[str, str], key: str) -> str:
    value = values.get(key, "")
    if not isinstance(value, str) or not value.strip():
        raise ReportDraftValidationError(f"{key.upper()}_MISSING")
    return value.strip()


def _jalali_input(value: str, label: str) -> tuple[int, int, int]:
    try:
        parts = tuple(int(part) for part in value.strip().replace("-", "/").split("/"))
        return validate_jalali_date(parts, label=label)
    except (TypeError, ValueError) as exc:
        raise ReportDraftValidationError("JALALI_DATE_INVALID") from exc


def build_report_import_draft(
    *, company_id: str, report_type_id: str, source_sha256: str,
    values: dict[str, str],
) -> tuple[RevisionContext, ReportWriteMetadata, JalaliPeriod]:
    """Validate explicit report identity, version metadata and period; never persist."""
    if report_type_id not in {MONTHLY_ACTIVITY, PERIODIC_FINANCIAL}:
        raise ReportDraftValidationError("REPORT_TYPE_INVALID")
    if not is_sha256(source_sha256):
        raise ReportDraftValidationError("SOURCE_FINGERPRINT_INVALID")
    report_id = _required_text(values, "report_id")
    report_version_id = _required_text(values, "report_version_id")
    source_identity = _required_text(values, "source_identity")
    revision_identity = _required_text(values, "revision_identity")
    extraction_standard_id = _required_text(values, "extraction_standard_id")
    extraction_standard_approval_ref = _required_text(values, "extraction_standard_approval_ref")
    title = _required_text(values, "title")
    scenario = _required_text(values, "scenario")
    if scenario not in {"ACTUAL", "FORECAST", "PLAN"}:
        raise ReportDraftValidationError("SCENARIO_INVALID")
    scenario_approval_ref = _required_text(values, "scenario_approval_ref")
    try:
        version_number = int(_required_text(values, "version_number"))
    except ValueError as exc:
        raise ReportDraftValidationError("VERSION_NUMBER_INVALID") from exc
    if version_number < 1:
        raise ReportDraftValidationError("VERSION_NUMBER_INVALID")
    try:
        publication_datetime = datetime.fromisoformat(_required_text(values, "publication_datetime"))
    except ValueError as exc:
        raise ReportDraftValidationError("PUBLICATION_DATETIME_INVALID") from exc
    if publication_datetime.tzinfo is None or publication_datetime.utcoffset() is None:
        raise ReportDraftValidationError("PUBLICATION_TIMEZONE_REQUIRED")
    flags = {}
    for key in ("is_audited", "is_restated"):
        raw = values.get(key)
        if raw not in {"بله", "خیر"}:
            raise ReportDraftValidationError(f"{key.upper()}_INVALID")
        flags[key] = raw == "بله"
    temporal_raw = _required_text(values, "temporal_type")
    try:
        temporal = TemporalType(temporal_raw)
    except ValueError as exc:
        raise ReportDraftValidationError("TEMPORAL_TYPE_INVALID") from exc
    start = _jalali_input(_required_text(values, "period_start"), "period_start")
    end = _jalali_input(_required_text(values, "period_end"), "period_end")
    basis_raw = values.get("duration_basis", "")
    if temporal is TemporalType.INSTANT:
        if start != end or basis_raw:
            raise ReportDraftValidationError("INSTANT_PERIOD_INVALID")
        basis = None
    else:
        if start >= end:
            raise ReportDraftValidationError("DURATION_PERIOD_INVALID")
        try:
            basis = DurationBasis(basis_raw)
        except ValueError as exc:
            raise ReportDraftValidationError("DURATION_BASIS_REQUIRED") from exc
        if report_type_id == PERIODIC_FINANCIAL and basis is not DurationBasis.YTD:
            raise ReportDraftValidationError("BANK_PERIODIC_DURATION_MUST_BE_YTD")
    revision = RevisionContext(
        report_id=report_id, report_version_id=report_version_id, company_id=company_id,
        source_identity=source_identity, revision_identity=revision_identity,
        source_artifact_sha256=source_sha256,
        extraction_standard_id=extraction_standard_id,
        extraction_standard_approval_ref=extraction_standard_approval_ref,
    )
    metadata = ReportWriteMetadata(
        title=title, version_number=version_number,
        publication_datetime=publication_datetime,
        is_audited=flags["is_audited"], is_restated=flags["is_restated"],
        scenario_approval_ref=scenario_approval_ref, scenario=scenario,
    )
    period = JalaliPeriod(temporal, start, end, basis)
    return revision, metadata, period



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
        self.window.geometry("900x980")
        self.window.minsize(760, 700)
        self.company_rows: dict[str, Company] = {}
        self.file_path: str | None = None
        self.source_sha256: str | None = None
        self.match_status: str | None = None
        self.selected_company_external_id: str | None = None
        self.selected_report_type_id: str | None = None
        self.scenario_options: dict[str, tuple[str, str]] = {}
        self.extraction_standard_options: dict[str, tuple[str, str, str]] = {}
        self.draft_vars: dict[str, tk.StringVar] = {}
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
                "هیچ داده مالی ثبت یا تغییر داده نمی‌شود."
            ),
            wraplength=840,
            justify="right",
        ).grid(row=6, column=0, columnspan=3, sticky="ew", pady=(12, 0))

        metadata = ttk.LabelFrame(frame, text="فراداده گزارش و دوره مالی — ورود صریح اپراتور", padding=10)
        metadata.grid(row=7, column=0, columnspan=3, sticky="ew", pady=(12, 0))
        metadata.columnconfigure(1, weight=1)
        metadata.columnconfigure(3, weight=1)
        fields = (
            ("title", "عنوان گزارش", ""),
            ("report_id", "شناسه پایدار گزارش", ""),
            ("report_version_id", "شناسه پایدار نسخه", ""),
            ("version_number", "شماره نسخه", "1"),
            ("publication_datetime", "زمان انتشار (ISO با منطقه زمانی)", ""),
            ("source_identity", "شناسه منبع", ""),
            ("revision_identity", "شناسه بازنگری منبع", ""),
            ("is_audited", "حسابرسی‌شده؟", "خیر"),
            ("is_restated", "تجدیدنظرشده؟", "خیر"),
            ("scenario", "سناریو مصوب", ""),
            ("extraction_standard_id", "استاندارد استخراج", ""),
            ("temporal_type", "نوع دوره", "DURATION"),
            ("period_start", "شروع دوره شمسی (YYYY/MM/DD)", ""),
            ("period_end", "پایان دوره شمسی (YYYY/MM/DD)", ""),
            ("duration_basis", "مبنای دوره", "YTD"),
        )
        self.draft_widgets: dict[str, ttk.Widget] = {}
        for index, (key, label, default) in enumerate(fields):
            row, side = divmod(index, 2)
            col = side * 2
            ttk.Label(metadata, text=label).grid(row=row, column=col, sticky="w", padx=5, pady=4)
            variable = tk.StringVar(master=self.window, value=default)
            self.draft_vars[key] = variable
            if key in {"is_audited", "is_restated"}:
                widget = ttk.Combobox(metadata, textvariable=variable, state="readonly",
                                      values=("خیر", "بله"), width=28)
            elif key == "scenario":
                widget = ttk.Combobox(metadata, textvariable=variable, state="readonly", width=28)
            elif key == "extraction_standard_id":
                widget = ttk.Combobox(metadata, textvariable=variable, state="readonly", width=28)
            elif key == "temporal_type":
                widget = ttk.Combobox(metadata, textvariable=variable, state="readonly",
                                      values=("DURATION", "INSTANT"), width=28)
            elif key == "duration_basis":
                widget = ttk.Combobox(metadata, textvariable=variable, state="readonly",
                                      values=("YTD", "STANDALONE", ""), width=28)
            else:
                widget = ttk.Entry(metadata, textvariable=variable, width=31)
            widget.grid(row=row, column=col + 1, sticky="ew", padx=5, pady=4)
            self.draft_widgets[key] = widget
        ttk.Button(metadata, text="اعتبارسنجی فراداده و دوره", command=self._validate_draft).grid(
            row=8, column=0, columnspan=4, sticky="e", padx=5, pady=(10, 4)
        )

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
            approvals = session.scalars(select(CanonicalApproval).where(
                CanonicalApproval.is_active.is_(True)
            ).order_by(CanonicalApproval.approval_kind, CanonicalApproval.external_identity)).all()
            scenario_groups: dict[str, list[CanonicalApproval]] = {}
            extraction_groups: dict[tuple[str, str], list[CanonicalApproval]] = {}
            for approval in approvals:
                try:
                    scope = json.loads(approval.scope_json or "{}")
                except (TypeError, ValueError):
                    continue
                if (approval.approval_kind == "scenario" and scope == {}
                        and approval.external_identity in {"ACTUAL", "FORECAST", "PLAN"}):
                    scenario_groups.setdefault(approval.external_identity, []).append(approval)
                elif (approval.approval_kind == "extraction_standard"
                      and scope.get("industry_code") == "BANK"
                      and scope.get("report_type_id") in {MONTHLY_ACTIVITY, PERIODIC_FINANCIAL}
                      and set(scope) == {"industry_code", "report_type_id"}):
                    key = (approval.external_identity, scope["report_type_id"])
                    extraction_groups.setdefault(key, []).append(approval)
            self.scenario_options = {
                identity: (identity, rows[0].approval_ref)
                for identity, rows in scenario_groups.items() if len(rows) == 1
            }
            self.extraction_standard_options = {
                f"{identity} [{report_type}]": (identity, rows[0].approval_ref, report_type)
                for (identity, report_type), rows in extraction_groups.items() if len(rows) == 1
            }
            self.draft_widgets["scenario"].configure(values=tuple(self.scenario_options))
            self.draft_widgets["extraction_standard_id"].configure(values=tuple(self.extraction_standard_options))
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
            self.source_sha256 = None
            self.match_status = None
            self.selected_company_external_id = None
            self.selected_report_type_id = None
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

        self.source_sha256 = None
        self.match_status = None
        self.selected_company_external_id = None
        self.selected_report_type_id = None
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
            self.source_sha256 = observation.source.sha256
            self.match_status = match.status
            self.selected_company_external_id = company.codal_symbol
            self.selected_report_type_id = report_type_id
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


    def _validate_draft(self) -> None:
        if (self.match_status != "MATCHED" or not self.source_sha256
                or not self.selected_company_external_id or not self.selected_report_type_id):
            self._set_result("ابتدا باید فایل با قالب فعال و تأییدشده تطبیق موفق داشته باشد.")
            return
        values = {key: variable.get() for key, variable in self.draft_vars.items()}
        scenario = self.scenario_options.get(values.get("scenario", ""))
        extraction = self.extraction_standard_options.get(values.get("extraction_standard_id", ""))
        if scenario is None or extraction is None:
            self._set_result("سناریو یا استاندارد استخراجِ دارای تأیید فعال برای این دامنه انتخاب نشده است.")
            return
        values["scenario"], values["scenario_approval_ref"] = scenario
        if extraction[2] != self.selected_report_type_id:
            self._set_result("استاندارد استخراج انتخاب‌شده برای نوع گزارش فعلی تأیید نشده است.")
            return
        values["extraction_standard_id"], values["extraction_standard_approval_ref"] = extraction[:2]
        try:
            revision, metadata, period = build_report_import_draft(
                company_id=self.selected_company_external_id,
                report_type_id=self.selected_report_type_id,
                source_sha256=self.source_sha256,
                values=values,
            )
        except ReportDraftValidationError as exc:
            self._set_result(f"فراداده یا دوره ناقص/نامعتبر است. کد: {exc.code}")
            return
        self._set_result(
            "فراداده و دوره مالی از نظر ساختاری معتبرند؛ هنوز هیچ داده‌ای ثبت نشده است.\n"
            f"شناسه گزارش: {revision.report_id}\n"
            f"شناسه نسخه: {revision.report_version_id}\n"
            f"نسخه: {metadata.version_number}\n"
            f"زمان انتشار: {metadata.publication_datetime.isoformat()}\n"
            f"وضعیت: {'حسابرسی‌شده' if metadata.is_audited else 'حسابرسی‌نشده'} / "
            f"{'تجدیدنظرشده' if metadata.is_restated else 'اولیه'}\n"
            f"دوره شمسی: {period.start} تا {period.end} / {period.temporal_type.value}"
            + (f" / {period.duration_basis.value}" if period.duration_basis else "")
            + "\nگام‌های بعدی: نگاشت هر مختصات به شاخص و واحد/ارز/مقیاس و تأییدهای دقیق کاتالوگ؛ "
              "سپس اجرای مسیر admission و کنترل تأییدها، بدون ثبت تا تأیید نهایی اپراتور."
        )

    @staticmethod
    def _source_summary(file_name: str | None, byte_length: int, sha256: str) -> str:
        return (
            "فایل خوانده شد اما قرارداد منبع را رعایت نمی‌کند.\n"
            f"نام فایل: {file_name or 'نامشخص'}\n"
            f"حجم فایل: {byte_length:,} بایت\n"
            f"SHA-256: {sha256}"
        )
