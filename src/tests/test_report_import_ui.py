from src.ui import report_import


class Menu:
    def __init__(self): self.commands=[]
    def add_command(self,**kwargs): self.commands.append(kwargs)


def test_report_menu_passes_authenticated_api_client(monkeypatch):
    opened=[]
    class Window:
        def __init__(self,parent,api_client): opened.append((parent,api_client))
    monkeypatch.setattr(report_import,"ReportImportWindow",Window)
    menu=Menu(); parent=object(); client=object()
    report_import.register_report_import_menu_action(menu,parent,client)
    menu.commands[0]["command"]()
    assert opened==[(parent,client)]


def test_only_controlled_report_types_are_exposed():
    assert report_import.REPORT_TYPES=={"گزارش فعالیت ماهانه":"MONTHLY_ACTIVITY","گزارش مالی دوره‌ای":"PERIODIC_FINANCIAL"}


def test_owned_cell_preview_shows_only_cells_inside_approved_owned_ranges():
    from enum import StrEnum
    from types import SimpleNamespace
    class Kind(StrEnum):
        PRESENT_TEXT="PRESENT_TEXT"; PRESENT_NUMBER="PRESENT_NUMBER"; BLANK="BLANK"
    def cell(coord,kind,**values):
        return SimpleNamespace(cell_ref=SimpleNamespace(worksheet_ordinal=1,coordinate=coord),value_kind=kind,
                               text_value=values.get("text_value"),numeric_lexical=values.get("numeric_lexical"),
                               numeric_value=values.get("numeric_value"))
    observation=SimpleNamespace(cells=(cell("B3",Kind.PRESENT_TEXT,text_value="123"),cell("B2",Kind.PRESENT_NUMBER,numeric_lexical="4500",numeric_value=4500),cell("C3",Kind.BLANK)))
    match=SimpleNamespace(status="MATCHED",worksheet_ordinal=1,owned_coordinate_map=(("table-a","B2:C3"),))
    assert report_import.build_owned_cell_preview(observation,match)==(("B2","table-a","PRESENT_NUMBER","4500"),("B3","table-a","PRESENT_TEXT","123"),("C3","table-a","BLANK","[خالی]"))


def test_owned_cell_preview_fails_closed_for_nonmatching_template():
    assert report_import.build_owned_cell_preview(type("O",(),{"cells":()})(),type("M",(),{"status":"NO_MATCH"})())==()


def test_ui_modules_do_not_import_database_or_domain_services():
    import ast
    from pathlib import Path
    forbidden=("sqlalchemy","src.core.database","src.models","src.authentication","src.companies","src.ingestion")
    for path in Path(__file__).parents[1].joinpath("ui").glob("*.py"):
        tree=ast.parse(path.read_text(encoding="utf-8"))
        imports=[]
        for node in ast.walk(tree):
            if isinstance(node,ast.Import): imports.extend(alias.name for alias in node.names)
            elif isinstance(node,ast.ImportFrom): imports.append(node.module or "")
        assert not [name for name in imports if any(name==prefix or name.startswith(prefix+".") for prefix in forbidden)], path.name
