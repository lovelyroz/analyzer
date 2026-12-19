"""Strict CSV contract and transactional bulk company pre-registration."""
from __future__ import annotations

import csv
import io
import re
from dataclasses import dataclass

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.companies.service import CompanyConfigurationError, register_company
from src.core.jalali import validate_jalali_date
from src.ingestion.codal.numbers import normalize_digits
from src.models.entity import Company, Industry


CSV_COLUMNS = (
    "ticker",
    "company_name",
    "codal_symbol",
    "national_id",
    "industry_code",
    "fiscal_year_start_month",
    "initial_shares_outstanding",
    "initial_share_effective_jalali_date",
    "software_use_start_jalali_date",
    "recorded_by",
)

_PLACEHOLDERS = {
    "-", "--", "n/a", "na", "n.a.", "none", "null", "unknown", "unverified",
    "not available", "not verified", "tbd", "pending", "نامشخص", "نامعلوم",
    "تعیین نشده", "تأیید نشده", "تایید نشده", "در انتظار", "فاقد اطلاعات",
}


@dataclass(frozen=True)
class CompanyCsvRow:
    line_number: int
    ticker: str
    company_name: str
    codal_symbol: str
    national_id: str | None
    industry_code: str
    fiscal_year_start_month: int
    initial_shares_outstanding: int
    initial_share_effective_jalali_date: tuple[int, int, int]
    software_use_start_jalali_date: tuple[int, int, int]
    recorded_by: str


@dataclass(frozen=True)
class CompanyCsvIssue:
    line_number: int
    code: str
    detail: str


@dataclass(frozen=True)
class CompanyCsvPreview:
    rows: tuple[CompanyCsvRow, ...]
    issues: tuple[CompanyCsvIssue, ...]

    @property
    def can_import(self) -> bool:
        return bool(self.rows) and not self.issues


def _is_placeholder(value: str) -> bool:
    normalized = " ".join(value.strip().casefold().split())
    return normalized in _PLACEHOLDERS


def _date(value: str, field: str) -> tuple[int, int, int]:
    normalized = normalize_digits(value.strip()).replace("-", "/").replace(".", "/")
    parts = normalized.split("/")
    if len(parts) != 3 or any(not part.isdigit() for part in parts):
        raise ValueError(f"{field}_INVALID")
    result = tuple(int(part) for part in parts)
    validate_jalali_date(result, label=field)
    return result


def _integer(value: str, field: str) -> int:
    normalized = normalize_digits(value.strip()).replace("٬", ",").replace(" ", "")
    # Accept plain digits or correctly grouped thousands; reject decimals,
    # signs, scientific notation and malformed separators.
    if not re.fullmatch(r"(?:\d+|\d{1,3}(?:,\d{3})+)", normalized):
        raise ValueError(f"{field}_INVALID")
    return int(normalized.replace(",", ""))


def _issue_detail(code: str) -> str:
    details = {
        "CSV_EMPTY": "فایل خالی است.",
        "CSV_PARSE_ERROR": "ساختار CSV یا کوتیشن‌گذاری فایل معتبر نیست.",
        "CSV_HEADER_MISMATCH": "سرستون‌ها باید دقیقاً مطابق قرارداد ثبت شرکت و با همان ترتیب باشند.",
        "CSV_NO_DATA_ROWS": "فایل فقط سرستون دارد و هیچ شرکتی در آن ثبت نشده است.",
        "CSV_EXTRA_COLUMNS": "تعداد مقادیر این ردیف از تعداد سرستون‌ها بیشتر است؛ جداکننده یا نقل‌قول‌ها را بررسی کن.",
        "CSV_MISSING_COLUMNS": "تعداد مقادیر این ردیف از تعداد سرستون‌ها کمتر است.",
        "CSV_PLACEHOLDER_VALUE": "یک مقدار جایگزین مانند نامشخص، N/A یا UNVERIFIED وارد شده است؛ مقدار واقعی و تأییدشده لازم است.",
        "CSV_FORMULA_VALUE": "مقدار فرمول‌مانند پذیرفته نیست؛ مقدار نهایی واقعی را وارد کن.",
        "INDUSTRY_CODE_UNKNOWN": "کد صنعت در فهرست صنایع برنامه وجود ندارد.",
        "FISCAL_YEAR_START_MONTH_INVALID": "ماه شروع سال مالی باید عدد صحیح بین ۱ تا ۱۲ باشد.",
        "INITIAL_SHARES_OUTSTANDING_INVALID": "تعداد سهام باید عدد صحیح نامنفی باشد؛ اعشار و قالب علمی مجاز نیست.",
        "INITIAL_SHARE_DATE_INVALID": "تاریخ مؤثر سهام باید تاریخ شمسی معتبر با قالب YYYY/MM/DD باشد.",
        "SOFTWARE_START_DATE_INVALID": "تاریخ شروع استفاده باید تاریخ شمسی معتبر با قالب YYYY/MM/DD باشد.",
        "INITIAL_SHARE_DATE_BEFORE_SOFTWARE_START": "تاریخ مؤثر سهام نمی‌تواند قبل از تاریخ شروع استفاده از نرم‌افزار باشد.",
    }
    if code.startswith("CSV_DUPLICATE_"):
        return "این شناسه در ردیف دیگری از همین فایل تکرار شده است."
    if code.startswith("EXISTING_COMPANY_CONFLICT_"):
        return "این شناسه با شرکت موجود در پایگاه داده تعارض دارد؛ ادغام یا بازنویسی انجام نمی‌شود."
    return details.get(code, "ردیف به دلیل مقدار نامعتبر پذیرفته نشد.")


def _make_issue(line_number: int, code: str) -> CompanyCsvIssue:
    return CompanyCsvIssue(line_number, code, _issue_detail(code))


def preview_company_csv(session: Session, source: str) -> CompanyCsvPreview:
    """Parse exact headers and fail closed on malformed, placeholder or conflicting rows."""
    if not isinstance(source, str) or not source.strip():
        return CompanyCsvPreview((), (_make_issue(1, "CSV_EMPTY"),))
    try:
        reader = csv.DictReader(io.StringIO(source.lstrip("\ufeff"), newline=""), strict=True)
        if tuple(reader.fieldnames or ()) != CSV_COLUMNS:
            return CompanyCsvPreview((), (_make_issue(1, "CSV_HEADER_MISMATCH"),))
        industry_codes = {
            row.industry_code for row in session.scalars(select(Industry)).all()
        }
        rows: list[CompanyCsvRow] = []
        issues: list[CompanyCsvIssue] = []
        seen: dict[str, set[str]] = {
            "ticker": set(), "codal_symbol": set(), "national_id": set(),
        }
        try:
            for raw in reader:
                line = reader.line_num
                if None in raw:
                    issues.append(_make_issue(line, "CSV_EXTRA_COLUMNS"))
                    continue
                if any(value is None for value in raw.values()):
                    issues.append(_make_issue(line, "CSV_MISSING_COLUMNS"))
                    continue
                values = {key: (raw.get(key) or "").strip() for key in CSV_COLUMNS}
                required = (
                    "ticker", "company_name", "codal_symbol", "industry_code",
                    "fiscal_year_start_month", "initial_shares_outstanding",
                    "initial_share_effective_jalali_date", "software_use_start_jalali_date",
                    "recorded_by",
                )
                missing = [field for field in required if not values[field]]
                if missing:
                    issues.append(_make_issue(line, f"{missing[0].upper()}_REQUIRED"))
                    continue
                checked_fields = required + (("national_id",) if values["national_id"] else ())
                if any(_is_placeholder(values[field]) for field in checked_fields):
                    issues.append(_make_issue(line, "CSV_PLACEHOLDER_VALUE"))
                    continue
                if any(values[field].startswith(("=", "+", "@")) for field in checked_fields):
                    issues.append(_make_issue(line, "CSV_FORMULA_VALUE"))
                    continue
                if values["industry_code"] not in industry_codes:
                    issues.append(_make_issue(line, "INDUSTRY_CODE_UNKNOWN"))
                    continue
                try:
                    month = _integer(values["fiscal_year_start_month"], "FISCAL_YEAR_START_MONTH")
                    shares = _integer(values["initial_shares_outstanding"], "INITIAL_SHARES_OUTSTANDING")
                    if not 1 <= month <= 12:
                        raise ValueError("FISCAL_YEAR_START_MONTH_INVALID")
                    if shares < 0:
                        raise ValueError("INITIAL_SHARES_OUTSTANDING_INVALID")
                    share_date = _date(values["initial_share_effective_jalali_date"], "INITIAL_SHARE_DATE")
                    software_date = _date(values["software_use_start_jalali_date"], "SOFTWARE_START_DATE")
                    if share_date < software_date:
                        raise ValueError("INITIAL_SHARE_DATE_BEFORE_SOFTWARE_START")
                except ValueError as exc:
                    code = str(exc) or "CSV_ROW_INVALID"
                    issues.append(_make_issue(line, code))
                    continue

                candidate = CompanyCsvRow(
                    line, values["ticker"], values["company_name"], values["codal_symbol"],
                    values["national_id"] or None, values["industry_code"], month, shares,
                    share_date, software_date, values["recorded_by"],
                )
                duplicate_code = None
                for field in seen:
                    value = getattr(candidate, field)
                    if value and value.casefold() in seen[field]:
                        duplicate_code = f"CSV_DUPLICATE_{field.upper()}"
                        break
                if duplicate_code:
                    issues.append(_make_issue(line, duplicate_code))
                    continue
                for field in seen:
                    value = getattr(candidate, field)
                    if value:
                        seen[field].add(value.casefold())
                rows.append(candidate)
        except csv.Error:
            issues.append(_make_issue(max(reader.line_num, 2), "CSV_PARSE_ERROR"))

        if not rows and not issues:
            issues.append(_make_issue(2, "CSV_NO_DATA_ROWS"))

        # Compare case-insensitively so case-only variations cannot bypass the
        # preview and later collide with an existing company identity.
        existing = session.scalars(select(Company)).all()
        existing_values = {
            "ticker": {row.ticker.strip().casefold() for row in existing if row.ticker},
            "codal_symbol": {row.codal_symbol.strip().casefold() for row in existing if row.codal_symbol},
            "national_id": {row.national_id.strip().casefold() for row in existing if row.national_id},
        }
        for row in rows:
            conflicts = []
            if row.ticker.casefold() in existing_values["ticker"]:
                conflicts.append("TICKER")
            if row.codal_symbol.casefold() in existing_values["codal_symbol"]:
                conflicts.append("CODAL_SYMBOL")
            if row.national_id and row.national_id.casefold() in existing_values["national_id"]:
                conflicts.append("NATIONAL_ID")
            if conflicts:
                issues.append(_make_issue(
                    row.line_number, "EXISTING_COMPANY_CONFLICT_" + "_".join(conflicts),
                ))
        if issues:
            return CompanyCsvPreview((), tuple(issues))
        return CompanyCsvPreview(tuple(rows), ())
    except csv.Error:
        return CompanyCsvPreview((), (_make_issue(1, "CSV_PARSE_ERROR"),))


def register_company_csv_batch(session: Session, preview: CompanyCsvPreview) -> tuple[int, ...]:
    """Register every validated row; caller must commit or rollback the whole batch."""
    if not isinstance(preview, CompanyCsvPreview) or not preview.can_import:
        raise CompanyConfigurationError("COMPANY_CSV_PREVIEW_NOT_IMPORTABLE")
    industry_rows = session.scalars(select(Industry)).all()
    industry_ids = {row.industry_code: row.industry_id for row in industry_rows}
    created: list[int] = []
    try:
        for row in preview.rows:
            company = register_company(
                session,
                ticker=row.ticker,
                company_name=row.company_name,
                industry_id=industry_ids[row.industry_code],
                codal_symbol=row.codal_symbol,
                national_id=row.national_id,
                fiscal_year_start_month=row.fiscal_year_start_month,
                initial_shares_outstanding=row.initial_shares_outstanding,
                initial_share_effective_jalali_date=row.initial_share_effective_jalali_date,
                software_use_start_jalali_date=row.software_use_start_jalali_date,
                recorded_by=row.recorded_by,
            )
            created.append(company.company_id)
        session.flush()
    except Exception:
        session.rollback()
        raise
    return tuple(created)
