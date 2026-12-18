from src.ui import report_import


class _Menu:
    def __init__(self):
        self.commands = []

    def add_command(self, **kwargs):
        self.commands.append(kwargs)


def test_report_menu_exposes_excel_selection_for_signed_in_users(monkeypatch):
    root = object()
    opened = []
    monkeypatch.setattr(report_import, "ReportImportWindow", lambda parent: opened.append(parent))
    menu = _Menu()

    report_import.register_report_import_menu_action(menu, root)

    assert len(menu.commands) == 1
    assert menu.commands[0]["label"] == "انتخاب و بررسی فایل گزارش اکسل"
    menu.commands[0]["command"]()
    assert opened == [root]


def test_only_controlled_report_types_are_exposed():
    assert report_import.REPORT_TYPES == {
        "گزارش فعالیت ماهانه": "MONTHLY_ACTIVITY",
        "گزارش مالی دوره‌ای": "PERIODIC_FINANCIAL",
    }


def test_rejected_source_summary_contains_fingerprint_but_no_financial_values():
    summary = report_import.ReportImportWindow._source_summary(
        "report.xlsx", 4096, "a" * 64,
    )

    assert "report.xlsx" in summary
    assert "4,096 بایت" in summary
    assert "a" * 64 in summary
    assert "فایل خوانده شد اما قرارداد منبع را رعایت نمی‌کند." in summary

def test_owned_cell_preview_shows_only_cells_inside_approved_owned_ranges():
    from enum import StrEnum
    from types import SimpleNamespace

    class Kind(StrEnum):
        PRESENT_TEXT = "PRESENT_TEXT"
        PRESENT_NUMBER = "PRESENT_NUMBER"
        BLANK = "BLANK"

    def cell(coordinate, kind, **values):
        return SimpleNamespace(
            cell_ref=SimpleNamespace(worksheet_ordinal=1, coordinate=coordinate),
            value_kind=kind,
            text_value=values.get("text_value"),
            numeric_lexical=values.get("numeric_lexical"),
            numeric_value=values.get("numeric_value"),
        )

    observation = SimpleNamespace(cells=(
        cell("B3", Kind.PRESENT_TEXT, text_value="123"),
        cell("B2", Kind.PRESENT_NUMBER, numeric_lexical="4500", numeric_value=4500),
        cell("C3", Kind.BLANK),
        cell("D3", Kind.PRESENT_TEXT, text_value="not owned"),
    ))
    match = SimpleNamespace(
        status="MATCHED",
        worksheet_ordinal=1,
        owned_coordinate_map=(("table-a", "B2:C3"),),
    )

    preview = report_import.build_owned_cell_preview(observation, match)

    assert preview == (
        ("B2", "table-a", "PRESENT_NUMBER", "4500"),
        ("B3", "table-a", "PRESENT_TEXT", "123"),
        ("C3", "table-a", "BLANK", "[خالی]"),
    )


def test_owned_cell_preview_fails_closed_for_non_matching_template():
    observation = type("Observation", (), {"cells": ()})()
    match = type("Match", (), {"status": "TEMPLATE_AMBIGUOUS"})()

    assert report_import.build_owned_cell_preview(observation, match) == ()
