"""Desktop Excel report selection, approved mapping, admission and atomic write.

The UI collects explicit report/version metadata and per-coordinate approved
semantics. A successful admission enables a separate operator-confirmed call
to the existing transactional writer; the writer repeats all source, approval
and company-readiness checks before persisting a report version atomically.
"""
from __future__ import annotations

from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from typing import Any

from openpyxl.utils.cell import coordinate_to_tuple, range_boundaries

from src.api.client import ApiClient, ApiClientError
from src.ui.operation_logging import log_ui_failure


REPORT_TYPES = {
    "گزارش فعالیت ماهانه": "MONTHLY_ACTIVITY",
    "گزارش مالی دوره‌ای": "PERIODIC_FINANCIAL",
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


def register_report_import_menu_action(
    menu: tk.Menu, root: tk.Misc, api_client: ApiClient
) -> None:
    """Add report selection to the shared Reports menu for every signed-in role."""
    menu.add_command(
        label="انتخاب و بررسی فایل گزارش اکسل",
        command=lambda: ReportImportWindow(root, api_client),
    )


class ReportImportWindow:
    """Select a pre-registered BANK company and complete approved Excel intake."""

    def __init__(
        self,
        root: tk.Misc,
        api_client: ApiClient,
    ) -> None:
        self.root = root
        self.api_client = api_client
        self.window = tk.Toplevel(root)
        self.window.title("انتخاب و بررسی گزارش اکسل")
        self.window.geometry("900x980")
        self.window.minsize(760, 700)
        self.company_rows: dict[str, dict[str, Any]] = {}
        self.file_path: str | None = None
        self.draft_id: str | None = None
        self.source_sha256: str | None = None
        self.match_status: str | None = None
        self.selected_company_external_id: str | None = None
        self.selected_report_type_id: str | None = None
        self.scenario_options: dict[str, tuple[str, str]] = {}
        self.extraction_standard_options: dict[str, tuple[str, str, str]] = {}
        self.draft_vars: dict[str, tk.StringVar] = {}
        self.inspection: dict[str, Any] | None = None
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
        try:
            payload = self.api_client.codal_options()
            choices = {}
            for row in payload["companies"]:
                label = f"{row['ticker']} — {row['company_name']}"
                if label in choices:
                    label = f"{label} (شناسه {row['company_id']})"
                choices[label] = row
            self.company_rows = choices
            self.company_box.configure(values=tuple(choices))
            self.scenario_options = {
                item["identity"]: (item["identity"], item["approval_ref"])
                for item in payload["scenarios"]
            }
            self.extraction_standard_options = {}
            for report_type, items in payload["extraction_standards"].items():
                for item in items:
                    label = f"{item['identity']} [{report_type}]"
                    self.extraction_standard_options[label] = (
                        item["identity"], item["approval_ref"], report_type,
                    )
            self.draft_widgets["scenario"].configure(values=tuple(self.scenario_options))
            self.draft_widgets["extraction_standard_id"].configure(
                values=tuple(self.extraction_standard_options)
            )
            self.company_var.set("")
            if not choices:
                self._set_result("شرکت بانکی فعال و آماده ورود گزارش پیدا نشد.")
        except ApiClientError as exc:
            log_ui_failure("report_import.load_company_options", exc)
            self._set_result(f"بارگذاری گزینه‌های ورود گزارش انجام نشد: {exc.code}")

    def _choose_file(self) -> None:
        selected = filedialog.askopenfilename(
            parent=self.window,
            title="انتخاب فایل گزارش اکسل",
            filetypes=(("Excel Workbook", "*.xlsx"),),
        )
        if selected:
            self.file_path = selected
            self.draft_id = None
            self.source_sha256 = None
            self.owned_coordinates = ()
            self.match_status = None
            self.selected_company_external_id = None
            self.selected_report_type_id = None
            self.inspection = None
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
        try:
            response = self.api_client.create_codal_draft(
                Path(self.file_path).name,
                Path(self.file_path).read_bytes(),
                company_id=int(company["company_id"]),
                report_type_id=report_type_id,
            )
        except (OSError, ApiClientError) as exc:
            log_ui_failure("report_import.inspect_file", exc)
            self.draft_id = None
            self.match_status = None
            self._set_result(f"بررسی فایل انجام نشد: {exc}")
            return
        self.inspection = response
        self.draft_id = response["draft_id"]
        self.source_sha256 = response["source_sha256"]
        self.owned_coordinates = tuple(item[0] for item in response["owned_cells"])
        self.match_status = response["match_status"]
        self.selected_company_external_id = company["codal_symbol"]
        self.selected_report_type_id = report_type_id
        lines = [
            "خواندن فایل: موفق",
            f"نام فایل: {response['filename']}",
            f"حجم فایل: {response['source_byte_length']:,} بایت",
            f"SHA-256 محاسبه‌شده در سرور: {self.source_sha256}",
            f"تعداد برگه‌ها: {response['worksheet_count']}",
            f"قالب فعال: {response['template_id']}",
            f"نسخه قالب: {response['template_version']}",
            f"نتیجه تطبیق ساختاری: {response['match_status']}",
            "نتیجه تطبیق ساختاری به‌تنهایی مجوز ثبت محتوا نیست.",
            f"سلول‌های تحت پوشش قالب: {len(response['owned_cells'])}",
        ]
        lines.extend(" | ".join(item) for item in response["owned_cells"])
        self._set_result("\n".join(lines))

    def _validate_draft(self) -> None:
        company = self.company_rows.get(self.company_var.get())
        report_type_id = REPORT_TYPES.get(self.report_type_var.get())
        if (
            self.match_status != "MATCHED"
            or not self.draft_id
            or not self.source_sha256
            or company is None
            or report_type_id != self.selected_report_type_id
            or company["codal_symbol"] != self.selected_company_external_id
        ):
            self._set_result("ابتدا فایل را برای همین شرکت و نوع گزارش فعلی بررسی کنید.")
            return
        values = {key: variable.get() for key, variable in self.draft_vars.items()}
        scenario = self.scenario_options.get(values.get("scenario", ""))
        extraction = self.extraction_standard_options.get(values.get("extraction_standard_id", ""))
        if scenario is None or extraction is None:
            self._set_result("سناریو یا استاندارد استخراجِ دارای تأیید فعال انتخاب نشده است.")
            return
        if extraction[2] != self.selected_report_type_id:
            self._set_result("استاندارد استخراج برای نوع گزارش فعلی تأیید نشده است.")
            return
        values["scenario"], values["scenario_approval_ref"] = scenario
        values["extraction_standard_id"], values["extraction_standard_approval_ref"] = extraction[:2]
        if not self.owned_coordinates:
            self._set_result("در محدوده‌های استخراج تأییدشده هیچ مختصاتی برای نگاشت وجود ندارد.")
            return
        CatalogMappingWindow(
            self.window,
            api_client=self.api_client,
            draft_id=self.draft_id,
            source_sha256=self.source_sha256,
            report_type_id=self.selected_report_type_id,
            metadata_values=values,
            company_name=company["company_name"],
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





class CatalogMappingWindow:
    """Collect approved identities and commit through the authenticated API."""

    def __init__(
        self, parent: tk.Misc, *, api_client: ApiClient, draft_id: str,
        source_sha256: str, report_type_id: str, metadata_values: dict[str, str],
        company_name: str, coordinates: tuple[str, ...],
    ) -> None:
        self.api_client = api_client
        self.draft_id = draft_id
        self.source_sha256 = source_sha256
        self.report_type_id = report_type_id
        self.metadata_values = dict(metadata_values)
        self.coordinates = coordinates
        self._validated_selections: dict[str, dict[str, str]] | None = None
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
        try:
            options = self.api_client.codal_mapping_options(
                self.draft_id,
                temporal_type=self.metadata_values.get("temporal_type", "DURATION"),
                duration_basis=self.metadata_values.get("duration_basis", "YTD"),
            )
        except ApiClientError as exc:
            log_ui_failure("report_import.load_catalog_options", exc)
            self._set_result(f"خواندن گزینه‌های کاتالوگ انجام نشد: {exc.code}")
            options = {"metrics": []}
        self.metric_choices = tuple(options.get("metrics", ()))
        for row_index, coordinate in enumerate(self.coordinates, start=1):
            group: dict[str, object] = {"coordinate": coordinate}
            ttk.Label(body, text=coordinate).grid(row=row_index, column=0, padx=3, pady=3)
            for col, key in enumerate(("metric", "source_unit", "source_currency", "source_scale", "period_mapping", "source_label", "source_header"), start=1):
                variable = tk.StringVar(master=self.window)
                widget = ttk.Combobox(body, textvariable=variable, state="readonly", width=18)
                widget.grid(row=row_index, column=col, padx=3, pady=3, sticky="ew")
                group[key] = variable
                group[f"{key}_widget"] = widget
                widget.bind("<<ComboboxSelected>>", lambda _event: self._invalidate_admission())
            group["metric_widget"].configure(values=self.metric_choices)
            group["source_label_widget"].configure(values=("",))
            group["source_header_widget"].configure(values=("",))
            group["metric_widget"].bind(
                "<<ComboboxSelected>>",
                lambda _event, coord=coordinate: self._refresh_metric_scope(coord),
            )
            self.rows[coordinate] = group
        if not self.metric_choices:
            ttk.Label(body, text="برای صنعت BANK هیچ شاخص مصوب یکتایی در کاتالوگ وجود ندارد.").grid(
                row=len(self.coordinates) + 1, column=0, columnspan=8, sticky="e", pady=8,
            )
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
        self._validated_selections = None
        if hasattr(self, "confirm_button"):
            self.confirm_button.configure(state="disabled")

    def _refresh_metric_scope(self, coordinate: str) -> None:
        self._invalidate_admission()
        row = self.rows[coordinate]
        metric_id = row["metric"].get()
        for key in ("source_unit", "source_currency", "source_scale", "period_mapping", "source_label", "source_header"):
            row[key].set("")
            row[f"{key}_widget"].configure(values=())
        if not metric_id:
            return
        try:
            choices = self.api_client.codal_mapping_options(
                self.draft_id, metric_id=metric_id,
                temporal_type=self.metadata_values.get("temporal_type", "DURATION"),
                duration_basis=self.metadata_values.get("duration_basis", "YTD"),
            )
        except ApiClientError as exc:
            log_ui_failure("report_import.load_metric_options", exc)
            self._set_result(f"خواندن گزینه‌های شاخص انجام نشد: {exc.code}")
            return
        for field, api_key in (
            ("source_unit", "source_units"),
            ("source_currency", "source_currencies"),
            ("source_scale", "source_scales"),
            ("period_mapping", "period_mappings"),
            ("source_label", "source_labels"),
            ("source_header", "source_headers"),
        ):
            row[f"{field}_widget"].configure(values=tuple(choices.get(api_key, ())))

    def _set_result(self, value: str) -> None:
        self.result.configure(state="normal")
        self.result.delete("1.0", "end")
        self.result.insert("1.0", value)
        self.result.configure(state="disabled")

    def _validate(self) -> None:
        self._invalidate_admission()
        selections: dict[str, dict[str, str]] = {}
        for coordinate, row in self.rows.items():
            values = {
                key: row[key].get()
                for key in ("metric", "source_unit", "source_currency", "source_scale", "period_mapping")
            }
            if any(not value for value in values.values()):
                self._set_result(f"نگاشت مختصات {coordinate} ناقص است؛ همه فیلدهای الزامی باید انتخاب شوند.")
                return
            for optional in ("source_label", "source_header"):
                if row[optional].get():
                    values[optional] = row[optional].get()
            selections[coordinate] = values
        try:
            response = self.api_client.validate_codal_draft(
                self.draft_id,
                metadata=self.metadata_values,
                selections_by_coordinate=selections,
            )
        except ApiClientError as exc:
            log_ui_failure("report_import.validate_mapping", exc)
            self._set_result(f"اعتبارسنجی انجام نشد: {exc.code}")
            return
        if not response.get("ready"):
            diagnostics = ", ".join(response.get("diagnostics", ()))
            self._set_result(
                f"Admission کامل نشد. وضعیت: {response.get('status', response.get('code', 'نامشخص'))}\n"
                f"تشخیص‌ها: {diagnostics or 'بدون جزئیات'}\nهیچ داده مالی ثبت نشده است."
            )
            return
        self._validated_selections = selections
        self.confirm_button.configure(state="normal")
        self._set_result(
            "Admission کامل شد؛ هنوز هیچ داده‌ای نوشته نشده است.\n"
            f"SHA-256: {response['source_sha256']}\n"
            f"واقعیت‌های مالی: {response['facts']} | تکراری‌های همسان: {response['duplicates']}\n"
            "برای ثبت، دکمه «تأیید نهایی و ثبت اتمیک گزارش» را بزنید."
        )

    def _persist(self) -> None:
        if self._validated_selections is None:
            self._set_result("ابتدا باید نگاشت‌ها با موفقیت اعتبارسنجی و Admission تکمیل شود.")
            self.confirm_button.configure(state="disabled")
            return
        if not messagebox.askyesno(
            "تأیید نهایی ثبت گزارش",
            f"گزارش «{self.metadata_values.get('title', '')}» با شناسه نسخه "
            f"«{self.metadata_values.get('report_version_id', '')}» و اثرانگشت فایل "
            f"{self.source_sha256} ثبت اتمیک شود؟\n\n"
            "این عملیات داده‌های مالی متعارف را در پایگاه داده ثبت می‌کند.",
            parent=self.window,
        ):
            return
        try:
            result = self.api_client.commit_codal_draft(
                self.draft_id,
                metadata=self.metadata_values,
                selections_by_coordinate=self._validated_selections,
            )
        except ApiClientError as exc:
            log_ui_failure("report_import.commit_import", exc)
            self._validated_selections = None
            self.confirm_button.configure(state="disabled")
            self._set_result(f"ثبت گزارش انجام نشد. کد خطا: {exc.code}")
            return
        self._validated_selections = None
        self.confirm_button.configure(state="disabled")
        self._set_result(
            "ثبت گزارش با موفقیت تکمیل شد.\n"
            f"شناسه اجرای ورود: {result['ingestion_id']}\n"
            f"شناسه نسخه ثبت‌شده: {result['report_version_id']}\n"
            f"تعداد واقعیت‌های جدید: {result['inserted_count']}\n"
            f"تعداد تکراری‌های همسان: {result['duplicate_count']}"
        )
        messagebox.showinfo(
            "ثبت گزارش تکمیل شد",
            f"{result['inserted_count']} واقعیت مالی جدید ثبت شد؛ "
            f"{result['duplicate_count']} مورد تکراری همسان بود.",
            parent=self.window,
        )
