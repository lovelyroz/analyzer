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
