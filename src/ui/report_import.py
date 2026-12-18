"""Desktop Excel report selection, approved mapping, admission and atomic write.

The UI collects explicit report/version metadata and per-coordinate approved
semantics. A successful admission enables a separate operator-confirmed call
to the existing transactional writer; the writer repeats all source, approval
and company-readiness checks before persisting a report version atomically.
"""
from __future__ import annotations

from pathlib import Path
from datetime import datetime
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
from src.ingestion.approval_catalog import list_unambiguous_approvals
from src.ingestion.canonical_admission import RevisionContext
from src.ingestion.canonical_writer import CanonicalWriteError, ReportWriteMetadata, ingest_excel_source
from src.ingestion.excel.adapter import CANONICAL_PLAN_READY, adapt_excel_source
from src.ingestion.excel.approval_gate import build_approval_gate
from src.ingestion.excel.catalog_mapping import CatalogMappingError, build_catalog_backed_specs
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
        self.last_observation = None
        self.last_match = None
        self.last_template_record = None
        self.last_company = None
        self.owned_coordinates: tuple[str, ...] = ()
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
            scenarios = list_unambiguous_approvals(
                session, approval_kind="scenario", expected_scope={},
            )
            self.scenario_options = {
                choice.external_identity: (choice.external_identity, choice.approval_ref)
                for choice in scenarios.choices
                if choice.external_identity in {"ACTUAL", "FORECAST", "PLAN"}
            }
            self.extraction_standard_options = {}
            for scoped_report_type in (MONTHLY_ACTIVITY, PERIODIC_FINANCIAL):
                standards = list_unambiguous_approvals(
                    session,
                    approval_kind="extraction_standard",
                    expected_scope={
                        "industry_code": "BANK",
                        "report_type_id": scoped_report_type,
                    },
                )
                for choice in standards.choices:
                    label = f"{choice.external_identity} [{scoped_report_type}]"
                    self.extraction_standard_options[label] = (
                        choice.external_identity, choice.approval_ref, scoped_report_type,
                    )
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
            self.last_observation = None
            self.last_match = None
            self.last_template_record = None
            self.last_company = None
            self.owned_coordinates = ()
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
            self.last_observation = observation
            self.last_match = match
            self.last_template_record = template_record
            self.last_company = company
            self.owned_coordinates = tuple(item[0] for item in build_owned_cell_preview(observation, match))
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
        current_company = self.company_rows.get(self.company_var.get())
        current_report_type = REPORT_TYPES.get(self.report_type_var.get())
        if (self.match_status != "MATCHED" or not self.source_sha256
                or current_company is None or current_report_type is None
                or current_company.codal_symbol != self.selected_company_external_id
                or current_report_type != self.selected_report_type_id):
            self._set_result(
                "ابتدا فایل را برای همین شرکت و نوع گزارش فعلی دوباره بررسی کنید؛ "
                "تطبیق قبلی برای انتخاب دیگری معتبر نیست."
            )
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
            "فراداده و دوره مالی معتبر است. مرحله بعد، نگاشت صریح هر سلول به کاتالوگ تأییدشده است.\n"
            f"شناسه گزارش: {revision.report_id} | شناسه نسخه: {revision.report_version_id}\n"
            f"دوره شمسی: {period.start} تا {period.end} / {period.temporal_type.value}"
            + (f" / {period.duration_basis.value}" if period.duration_basis else "")
            + f"\nتعداد مختصات نیازمند نگاشت: {len(self.owned_coordinates)}"
            + "\nپنجره نگاشت کاتالوگی باز می‌شود؛ هیچ داده‌ای در این مرحله ثبت نخواهد شد."
        )
        if self.last_observation is None or self.last_match is None or self.last_company is None:
            self._set_result("پیش‌نمایش فایل در دسترس نیست؛ فایل را دوباره بررسی کنید.")
            return
        if not self.owned_coordinates:
            self._set_result("در محدوده‌های استخراج تأییدشده هیچ مختصاتی برای نگاشت وجود ندارد.")
            return
        CatalogMappingWindow(
            self.window,
            session_factory=self.session_factory,
            source_path=self.file_path,
            company_id=self.selected_company_external_id,
            report_type_id=self.selected_report_type_id,
            revision=revision,
            metadata=metadata,
            period=period,
            match=self.last_match,
            company_name=self.last_company.company_name,
            coordinates=self.owned_coordinates,
        )

    @staticmethod
    def _source_summary(file_name: str | None, byte_length: int, sha256: str) -> str:
        return (
            "فایل خوانده شد اما قرارداد منبع را رعایت نمی‌کند.\n"
            f"نام فایل: {file_name or 'نامشخص'}\n"
            f"حجم فایل: {byte_length:,} بایت\n"
            f"SHA-256: {sha256}"
        )



def build_admission_review_summary(plan: object, *, source_sha256: str) -> str:
    """Render a deterministic operator review from an admitted, non-persisted plan."""
    if not is_sha256(source_sha256):
        raise ReportDraftValidationError("SOURCE_FINGERPRINT_INVALID")
    facts = getattr(plan, "facts", None)
    if not isinstance(facts, tuple) or not facts:
        raise ReportDraftValidationError("ADMISSION_PLAN_EMPTY")
    report_id = getattr(plan, "report_id", None)
    version_id = getattr(plan, "report_version_id", None)
    if not isinstance(report_id, str) or not report_id or not isinstance(version_id, str) or not version_id:
        raise ReportDraftValidationError("ADMISSION_PLAN_IDENTITY_INVALID")
    lines = [
        "بازبینی نهایی برنامه ورود — فقط پیش‌نمایش، بدون ثبت",
        f"شناسه گزارش: {report_id}",
        f"شناسه نسخه: {version_id}",
        f"SHA-256 فایل: {source_sha256}",
        f"تعداد واقعیت‌های مالی: {len(facts)}",
        f"تکراری‌های همسان: {getattr(plan, 'duplicate_count', 0)}",
        "",
        "جزئیات (مختصات | شاخص | دوره | مقدار منبع | واحد | ارز | مقیاس | منشأ):",
    ]
    for fact in sorted(facts, key=lambda item: (item.worksheet_ordinal, item.source_coordinate, item.metric_id)):
        period_kind, start, end = fact.period_identity
        period = f"{period_kind}:{start[0]:04d}/{start[1]:02d}/{start[2]:02d}-{end[0]:04d}/{end[1]:02d}/{end[2]:02d}"
        if fact.duration_basis:
            period += f"/{fact.duration_basis}"
        dimensions = ",".join(f"{key}={value}" for key, value in fact.dimensions) or "بدون‌بُعد"
        lines.append(
            f"{fact.worksheet_name}!{fact.source_coordinate} | {fact.metric_id} | {period} | "
            f"{fact.source_value_decimal} | {fact.source_unit} | {fact.source_currency} | "
            f"{fact.source_scale} | {fact.value_origin.value} | {dimensions}"
        )
    lines.extend((
        "",
        "وضعیت: CANONICAL_PLAN_READY و تأیید کاتالوگ موفق.",
        "هیچ گزارش، نسخه یا واقعیت مالی در پایگاه داده ثبت نشده است.",
        "اتصال Writer و تأیید نهایی اپراتور هنوز مرحله‌ای جداگانه است.",
    ))
    return "\n".join(lines)


def persist_admitted_excel_import(
    *,
    source_path: str,
    company_id: str,
    report_type_id: str,
    selections_by_coordinate: dict[str, object],
    revision: RevisionContext,
    metadata: ReportWriteMetadata,
    session_factory: Callable[[], Session],
):
    """Call the transactional writer with the exact source fingerprint reviewed."""
    if not isinstance(selections_by_coordinate, dict) or not selections_by_coordinate:
        raise ReportDraftValidationError("SEMANTIC_SELECTIONS_MISSING")
    if revision.company_id != company_id or not is_sha256(revision.source_artifact_sha256):
        raise ReportDraftValidationError("IMPORT_CONTEXT_INVALID")
    return ingest_excel_source(
        Path(source_path),
        company_id=company_id,
        report_type_id=report_type_id,
        selections_by_coordinate=selections_by_coordinate,
        revision=revision,
        metadata=metadata,
        session_factory=session_factory,
        expected_source_sha256=revision.source_artifact_sha256,
    )


class CatalogMappingWindow:
    """Collect per-coordinate approved identities and run real admission without writing."""

    def __init__(
        self, parent: tk.Misc, *, session_factory: Callable[[], Session],
        source_path: str, company_id: str, report_type_id: str,
        revision: RevisionContext, metadata: ReportWriteMetadata,
        period: JalaliPeriod, match: object, company_name: str,
        coordinates: tuple[str, ...],
    ) -> None:
        self.session_factory = session_factory
        self.source_path = source_path
        self.company_id = company_id
        self.report_type_id = report_type_id
        self.revision = revision
        self.metadata = metadata
        self.period = period
        self.match = match
        self.coordinates = coordinates
        self._validated_specs = None
        self.window = tk.Toplevel(parent)
        self.window.title("نگاشت معنایی سلول‌های گزارش")
        self.window.geometry("1120x760")
        self.window.minsize(850, 560)
        self.rows: dict[str, dict[str, object]] = {}
        self.metric_choices: tuple[str, ...] = ()
        self._build(company_name)

    def _build(self, company_name: str) -> None:
        outer = ttk.Frame(self.window, padding=12)
        outer.pack(fill="both", expand=True)
        ttk.Label(
            outer,
            text=f"{company_name} | {self.report_type_id} | تعداد مختصات: {len(self.coordinates)}",
        ).pack(anchor="e", pady=(0, 8))
        canvas_frame = ttk.Frame(outer)
        canvas_frame.pack(fill="both", expand=True)
        canvas = tk.Canvas(canvas_frame, highlightthickness=0)
        scrollbar = ttk.Scrollbar(canvas_frame, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)
        body = ttk.Frame(canvas)
        body_window = canvas.create_window((0, 0), window=body, anchor="nw")
        body.bind("<Configure>", lambda _event: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.bind("<Configure>", lambda event: canvas.itemconfigure(body_window, width=event.width))
        headers = ("مختصات", "شاخص مالی", "واحد", "ارز", "مقیاس", "نگاشت دوره", "برچسب (اختیاری)", "سربرگ (اختیاری)")
        for col, header in enumerate(headers):
            ttk.Label(body, text=header).grid(row=0, column=col, padx=3, pady=4, sticky="ew")
        session = self.session_factory()
        try:
            metrics = list_unambiguous_approvals(
                session, approval_kind="metric", expected_scope={"industry_code": "BANK"},
            )
            self.metric_choices = tuple(item.external_identity for item in metrics.choices)
            for row_index, coordinate in enumerate(self.coordinates, start=1):
                group = {"coordinate": coordinate}
                ttk.Label(body, text=coordinate).grid(row=row_index, column=0, padx=3, pady=3)
                for col, key in enumerate(("metric", "source_unit", "source_currency", "source_scale", "period_mapping", "source_label", "source_header"), start=1):
                    variable = tk.StringVar(master=self.window)
                    widget = ttk.Combobox(body, textvariable=variable, state="readonly", width=18)
                    widget.grid(row=row_index, column=col, padx=3, pady=3, sticky="ew")
                    group[key] = variable
                    group[f"{key}_widget"] = widget
                group["metric_widget"].configure(values=self.metric_choices)
                group["source_label_widget"].configure(values=("",))
                group["source_header_widget"].configure(values=("",))
                group["metric_widget"].bind(
                    "<<ComboboxSelected>>",
                    lambda _event, coord=coordinate: self._refresh_metric_scope(coord),
                )
                for field in ("source_unit", "source_currency", "source_scale", "period_mapping", "source_label", "source_header"):
                    group[f"{field}_widget"].bind(
                        "<<ComboboxSelected>>",
                        lambda _event: self._invalidate_admission(),
                    )
                self.rows[coordinate] = group
            if not self.metric_choices:
                ttk.Label(body, text="برای صنعت BANK هیچ شاخص مصوب یکتایی در کاتالوگ وجود ندارد.").grid(
                    row=len(self.coordinates) + 1, column=0, columnspan=8, sticky="e", pady=8,
                )
        finally:
            session.close()
        actions = ttk.Frame(outer)
        actions.pack(fill="x", pady=(10, 0))
        ttk.Button(actions, text="اعتبارسنجی نگاشت‌ها و اجرای Admission", command=self._validate).pack(side="right")
        self.confirm_button = ttk.Button(
            actions, text="تأیید نهایی و ثبت اتمیک گزارش",
            command=self._persist, state="disabled",
        )
        self.confirm_button.pack(side="right", padx=(0, 8))
        self.result = tk.Text(outer, height=8, wrap="word", state="disabled")
        self.result.pack(fill="x", pady=(8, 0))

    def _invalidate_admission(self) -> None:
        self._validated_specs = None
        self.confirm_button.configure(state="disabled")

    def _refresh_metric_scope(self, coordinate: str) -> None:
        self._invalidate_admission()
        row = self.rows[coordinate]
        metric_id = row["metric"].get()
        for key in ("source_unit", "source_currency", "source_scale", "period_mapping"):
            row[key].set("")
            row[f"{key}_widget"].configure(values=())
        row["source_label"].set("")
        row["source_header"].set("")
        if not metric_id:
            return
        session = self.session_factory()
        try:
            for field, kind in (
                ("source_unit", "source_unit"),
                ("source_currency", "source_currency"),
                ("source_scale", "source_scale"),
            ):
                choices = list_unambiguous_approvals(
                    session, approval_kind=kind, expected_scope={"metric_id": metric_id},
                )
                row[f"{field}_widget"].configure(values=tuple(item.external_identity for item in choices.choices))
            period_scope = {
                "report_type_id": self.report_type_id,
                "temporal_type": self.period.temporal_type.value,
                "duration_basis": (
                    self.period.duration_basis.value
                    if self.period.temporal_type is TemporalType.DURATION and self.period.duration_basis
                    else "INSTANT"
                ),
            }
            period_choices = list_unambiguous_approvals(
                session, approval_kind="period_mapping", expected_scope=period_scope,
            )
            row["period_mapping_widget"].configure(values=tuple(item.external_identity for item in period_choices.choices))
            template_scope = {
                "report_type_id": self.report_type_id,
                "template_id": self.match.template_id,
                "template_version": self.match.template_version,
                "template_sha256": self.match.template_sha256.lower(),
            }
            for field, kind in (("source_label", "source_label"), ("source_header", "source_header")):
                choices = list_unambiguous_approvals(
                    session, approval_kind=kind, expected_scope=template_scope,
                )
                row[f"{field}_widget"].configure(values=("",) + tuple(item.external_identity for item in choices.choices))
        finally:
            session.close()

    def _set_result(self, value: str) -> None:
        self.result.configure(state="normal")
        self.result.delete("1.0", "end")
        self.result.insert("1.0", value)
        self.result.configure(state="disabled")

    def _validate(self) -> None:
        self._invalidate_admission()
        selections = {}
        for coordinate, row in self.rows.items():
            values = {
                key: row[key].get()
                for key in ("metric", "source_unit", "source_currency", "source_scale", "period_mapping")
            }
            if any(not value for value in values.values()):
                self._set_result(f"نگاشت مختصات {coordinate} ناقص است؛ همه فیلدهای الزامی باید انتخاب شوند.")
                return
            for optional in ("source_label", "source_header"):
                value = row[optional].get()
                if value:
                    values[optional] = value
            selections[coordinate] = values
        session = self.session_factory()
        try:
            specs = build_catalog_backed_specs(
                session,
                company_id=self.company_id,
                report_type_id=self.report_type_id,
                report_version_id=self.revision.report_version_id,
                industry_code="BANK",
                template_id=self.match.template_id,
                template_version=self.match.template_version,
                template_sha256=self.match.template_sha256,
                period=self.period,
                selections_by_coordinate=selections,
            )
            repository = TemplateCatalogRepository(session)
            gate = build_approval_gate(self.session_factory, self.metadata)
            adapted = adapt_excel_source(
                Path(self.source_path),
                template_repository=repository,
                template_session=session,
                company_id=self.company_id,
                report_type_id=self.report_type_id,
                selections_by_coordinate=specs,
                expected_source_sha256=self.revision.source_artifact_sha256,
                admit=True,
                revision=self.revision,
                approval_validator=gate,
            )
        except CatalogMappingError as exc:
            self._set_result(f"نگاشت به علت نبود/ابهام تأییدیه رد شد. کد: {exc.code} | مختصات: {exc.coordinate or 'عمومی'}")
            return
        except (SQLAlchemyError, TemplateResolutionError) as exc:
            code = getattr(exc, "code", "CATALOG_RESOLUTION_FAILED")
            self._set_result(f"خواندن کاتالوگ یا قالب انجام نشد. کد: {code}")
            return
        finally:
            session.close()
        if adapted.status != CANONICAL_PLAN_READY or adapted.admission_plan is None:
            diagnostics = ", ".join(
                f"{item.code}{'@' + item.coordinate if item.coordinate else ''}"
                for item in adapted.diagnostics
            )
            self._set_result(
                f"Admission کامل نشد. وضعیت: {adapted.status}\n"
                f"تشخیص‌ها: {diagnostics or 'بدون جزئیات'}\n"
                "هیچ داده مالی ثبت نشده است."
            )
            return
        plan = adapted.admission_plan
        summary = build_admission_review_summary(
            plan, source_sha256=self.revision.source_artifact_sha256,
        )
        self._validated_specs = specs
        self.confirm_button.configure(state="normal")
        self._set_result(
            summary
            + "\n\nوضعیت: آماده ثبت؛ هنوز هیچ داده‌ای نوشته نشده است."
            + "\nبرای ثبت، دکمه «تأیید نهایی و ثبت اتمیک گزارش» را بزنید."
        )

    def _persist(self) -> None:
        if not self._validated_specs:
            self._set_result("ابتدا باید نگاشت‌ها با موفقیت اعتبارسنجی و Admission تکمیل شود.")
            self.confirm_button.configure(state="disabled")
            return
        if not messagebox.askyesno(
            "تأیید نهایی ثبت گزارش",
            f"گزارش «{self.metadata.title}» با شناسه نسخه «{self.revision.report_version_id}» "
            f"و اثرانگشت فایل {self.revision.source_artifact_sha256} ثبت اتمیک شود؟\n\n"
            "این عملیات داده‌های مالی متعارف را در پایگاه داده ثبت می‌کند.",
            parent=self.window,
        ):
            return
        try:
            _adapted, result = persist_admitted_excel_import(
                source_path=self.source_path,
                company_id=self.company_id,
                report_type_id=self.report_type_id,
                selections_by_coordinate=self._validated_specs,
                revision=self.revision,
                metadata=self.metadata,
                session_factory=self.session_factory,
            )
        except CanonicalWriteError as exc:
            self._set_result(
                f"ثبت گزارش انجام نشد. کد خطا: {exc.code}\n"
                "تراکنش حقایق مالی به‌صورت اتمیک رد شد؛ برای جزئیات فنی، گزارش ممیزی ورود بررسی شود."
            )
            return
        self._validated_specs = None
        self.confirm_button.configure(state="disabled")
        self._set_result(
            "ثبت گزارش با موفقیت تکمیل شد.\n"
            f"شناسه اجرای ورود: {result.ingestion_id}\n"
            f"شناسه نسخه ثبت‌شده: {result.report_version_id}\n"
            f"تعداد واقعیت‌های جدید: {result.inserted_count}\n"
            f"تعداد تکراری‌های همسان: {result.duplicate_count}"
        )
        messagebox.showinfo(
            "ثبت گزارش تکمیل شد",
            f"{result.inserted_count} واقعیت مالی جدید ثبت شد؛ "
            f"{result.duplicate_count} مورد تکراری همسان بود.",
            parent=self.window,
        )
