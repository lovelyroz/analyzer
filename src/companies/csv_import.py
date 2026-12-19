"""Strict CSV contract and transactional bulk company pre-registration."""
from __future__ import annotations

import csv
import io
from dataclasses import dataclass
from typing import Iterable

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.companies.service import CompanyConfigurationError, register_company
from src.core.jalali import validate_jalali_date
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


def _date(value: str, line: int, field: str) -> tuple[int, int, int]:
    parts = value.strip().replace("-", "/").split("/")
    if len(parts) != 3 or any(not part.isdigit() for part in parts):
        raise ValueError(f"{field}_INVALID")
    result = tuple(int(part) for part in parts)
    validate_jalali_date(result, label=field)
    return result


def preview_company_csv(session: Session, source: str) -> CompanyCsvPreview:
    """Parse exact headers and fail closed on malformed, duplicate or conflicting rows."""
    if not isinstance(source, str) or not source.strip():
        return CompanyCsvPreview((), (CompanyCsvIssue(1, "CSV_EMPTY", "فایل خالی است."),))
    try:
        reader = csv.DictReader(io.StringIO(source.lstrip("\ufeff"), newline=""))
    except csv.Error as exc:
        return CompanyCsvPreview((), (CompanyCsvIssue(1, "CSV_PARSE_ERROR", str(exc)),))
    if tuple(reader.fieldnames or ()) != CSV_COLUMNS:
        return CompanyCsvPreview((), (CompanyCsvIssue(
            1, "CSV_HEADER_MISMATCH",
            "سرستون‌ها باید دقیقاً مطابق قرارداد ثبت شرکت و با همان ترتیب باشند.",
        ),))

    industry_codes = {
        row.industry_code for row in session.scalars(select(Industry)).all()
    }
    rows: list[CompanyCsvRow] = []
    issues: list[CompanyCsvIssue] = []
    seen: dict[str, set[str]] = {"ticker": set(), "codal_symbol": set(), "national_id": set()}
    for line, raw in enumerate(reader, start=2):
        try:
            values = {key: (raw.get(key) or "").strip() for key in CSV_COLUMNS}
            if None in raw:
                raise ValueError("CSV_EXTRA_COLUMNS")
            for required in (
                "ticker", "company_name", "codal_symbol", "industry_code",
                "fiscal_year_start_month", "initial_shares_outstanding",
                "initial_share_effective_jalali_date", "software_use_start_jalali_date",
                "recorded_by",
            ):
                if not values[required]:
                    raise ValueError(f"{required.upper()}_REQUIRED")
            if values["industry_code"] not in industry_codes:
                raise ValueError("INDUSTRY_CODE_UNKNOWN")
            month = int(values["fiscal_year_start_month"])
            shares = int(values["initial_shares_outstanding"])
            if not 1 <= month <= 12 or shares < 0:
                raise ValueError("FISCAL_MONTH_OR_SHARE_COUNT_INVALID")
            share_date = _date(values["initial_share_effective_jalali_date"], line, "INITIAL_SHARE_DATE")
            software_date = _date(values["software_use_start_jalali_date"], line, "SOFTWARE_START_DATE")
            if share_date < software_date:
                raise ValueError("INITIAL_SHARE_DATE_BEFORE_SOFTWARE_START")
            candidate = CompanyCsvRow(
                line, values["ticker"], values["company_name"], values["codal_symbol"],
                values["national_id"] or None, values["industry_code"], month, shares,
                share_date, software_date, values["recorded_by"],
            )
            for field in seen:
                value = getattr(candidate, field)
                if value and value.casefold() in seen[field]:
                    raise ValueError(f"CSV_DUPLICATE_{field.upper()}")
            for field in seen:
                value = getattr(candidate, field)
                if value:
                    seen[field].add(value.casefold())
            rows.append(candidate)
        except (ValueError, TypeError) as exc:
            code = str(exc) or "CSV_ROW_INVALID"
            issues.append(CompanyCsvIssue(line, code, "ردیف به دلیل مقدار نامعتبر یا تکراری پذیرفته نشد."))

    # Check all database collisions without attempting an insert or overwrite.
    for row in rows:
        conflicts = []
        if session.scalar(select(Company.company_id).where(Company.ticker == row.ticker)):
            conflicts.append("TICKER")
        if session.scalar(select(Company.company_id).where(Company.codal_symbol == row.codal_symbol)):
            conflicts.append("CODAL_SYMBOL")
        if row.national_id and session.scalar(select(Company.company_id).where(Company.national_id == row.national_id)):
            conflicts.append("NATIONAL_ID")
        if conflicts:
            issues.append(CompanyCsvIssue(
                row.line_number, "EXISTING_COMPANY_CONFLICT_" + "_".join(conflicts),
                "با شرکت ثبت‌شده تعارض دارد؛ ادغام یا بازنویسی خودکار انجام نمی‌شود.",
            ))
    if issues:
        # No partial batch is importable; operator must correct the source and preview again.
        return CompanyCsvPreview((), tuple(issues))
    return CompanyCsvPreview(tuple(rows), ())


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
