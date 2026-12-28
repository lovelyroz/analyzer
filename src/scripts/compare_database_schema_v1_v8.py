"""Compare configured SQLite schema with the frozen historical v1-v8 schema."""
from __future__ import annotations
import ast
import logging
from pathlib import Path
import sqlite3
import sys
from typing import Any
from sqlalchemy.engine import make_url

from src.core.logging_config import configure_logging, install_exception_hooks
from src.core.service_operation_logging import service_operation

_logger = logging.getLogger("analyzer.cli")

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.migrations.historical_v1_v8_schema import HISTORICAL_COMMIT, SCHEMA_DDL

CONFIG = ROOT / "src" / "core" / "database.py"

def configured_url() -> str:
    tree = ast.parse(CONFIG.read_text(encoding="utf-8-sig"))
    nodes = [n.value for n in ast.walk(tree) if
        (isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "DATABASE_URL" for t in n.targets)) or
        (isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name) and n.target.id == "DATABASE_URL")]
    if len(nodes) != 1: raise RuntimeError("Expected one static DATABASE_URL assignment.")
    try: value = ast.literal_eval(nodes[0])
    except (TypeError, ValueError) as exc: raise RuntimeError("DATABASE_URL must be a literal.") from exc
    if not isinstance(value, str): raise RuntimeError("DATABASE_URL is not a string.")
    return value

def resolve_target(value: str, cwd: Path) -> Path:
    url = make_url(value)
    if url.get_backend_name() != "sqlite" or not url.database or url.database == ":memory:":
        raise RuntimeError("DATABASE_URL must name a SQLite file.")
    path = Path(url.database).expanduser()
    return (path if path.is_absolute() else cwd / path).resolve(strict=False)

def q(name: str) -> str: return '"' + name.replace('"', '""') + '"'

def schema_objects(db: Any) -> dict[tuple[str,str],dict[str,Any]]:
    found = {}
    rows = db.execute("SELECT type,name,tbl_name,sql FROM sqlite_master WHERE type IN ('table','index','trigger','view') AND substr(name,1,7)!='sqlite_' ORDER BY type,name").fetchall()
    for kind,name,table,ddl in rows:
        item = {"table":table,"ddl":ddl}
        if kind == "table":
            item["columns"] = [tuple(r) for r in db.execute(f"PRAGMA table_xinfo({q(name)})")]
            item["foreign_keys"] = sorted(tuple(r) for r in db.execute(f"PRAGMA foreign_key_list({q(name)})"))
            indexes = []
            for ix in db.execute(f"PRAGMA index_list({q(name)})"):
                _seq,idx_name,unique,origin,partial = ix
                xinfo = [tuple(r) for r in db.execute(f"PRAGMA index_xinfo({q(idx_name)})")]
                row = db.execute("SELECT sql FROM sqlite_master WHERE type='index' AND name=?",(idx_name,)).fetchone()
                indexes.append({"name":None if idx_name.startswith("sqlite_autoindex_") else idx_name,"unique":int(unique),"origin":origin,"partial":int(partial),"columns":xinfo,"ddl":row[0] if row else None})
            item["indexes"] = sorted(indexes,key=repr)
        found[(kind,name)] = item
    return found

def compare(expected: dict, actual: dict) -> list[str]:
    lines=[]; ek,ak=set(expected),set(actual)
    lines.extend(f"MISSING {k} {n}" for k,n in sorted(ek-ak)); lines.extend(f"EXTRA {k} {n}" for k,n in sorted(ak-ek))
    for key in sorted(ek & ak):
        kind,name=key; left,right=expected[key],actual[key]
        for field in (("columns","foreign_keys","indexes") if kind=="table" else ()):
            if left[field] != right[field]: lines.append(f"CHANGED {kind} {name}: {field}\n expected: {left[field]!r}\n actual: {right[field]!r}")
        if left["ddl"] != right["ddl"]: lines.append(f"DDL REVIEW {kind} {name}: raw definitions differ; manual semantic review required\n expected: {left['ddl']!r}\n actual: {right['ddl']!r}")
    return lines

def build_expected() -> sqlite3.Connection:
    db=sqlite3.connect(":memory:"); db.execute("PRAGMA foreign_keys=ON")
    try:
        for ddl in SCHEMA_DDL: db.execute(ddl)
        db.execute("PRAGMA foreign_keys=ON")
        return db
    except Exception:
        db.close(); raise

@service_operation("cli.compare_database_schema_v1_v8.run")
def run() -> int:
    cwd=Path.cwd().resolve(); print(f"working_directory: {cwd}"); print(f"historical_schema_commit: {HISTORICAL_COMMIT}")
    try: url=configured_url(); target=resolve_target(url,cwd)
    except (OSError,SyntaxError,UnicodeError,RuntimeError,ValueError) as exc: _logger.error("cli_operation_failed operation=cli.compare_database_schema_v1_v8.resolve_target error_type=%s", type(exc).__name__); print("STOP: cannot resolve target safely; consult the application log."); return 2
    print("configured_sqlite_url: [REDACTED]"); print(f"target_absolute_path: {target}")
    if not target.is_file(): print("STOP: target missing; no file created."); return 2
    target_db=expected_db=None
    try:
        target_db=sqlite3.connect(target.as_uri()+"?mode=ro",uri=True,timeout=1.0)
        target_db.execute("PRAGMA query_only=ON")
        ro=target_db.execute("PRAGMA query_only").fetchone()[0]; print(f"target_query_only: {ro}")
        if ro != 1: raise RuntimeError("Could not verify query_only=ON.")
        target_version=target_db.execute("SELECT sqlite_version()").fetchone()[0]
        target_db.execute("PRAGMA schema_version").fetchone(); target_db.execute("SELECT name FROM sqlite_master LIMIT 1").fetchone()
        expected_db=build_expected()
        print(f"target_sqlite_version: {target_version}"); print(f"expected_sqlite_version: {sqlite3.sqlite_version}")
        changes=compare(schema_objects(expected_db),schema_objects(target_db))
        print("\n=== SCHEMA COMPARISON (schema only; no row values read) ===")
        if changes:
            print(f"status: DIFFERENCES OR DDL REVIEW ({len(changes)})")
            for line in changes: print(line)
            return 1
        print("status: MATCH"); print("Compared tables, columns, nullability, PKs, FKs, indexes, triggers, and views.")
        return 0
    except (OSError,sqlite3.Error,RuntimeError,ImportError,ValueError) as exc:
        _logger.error("cli_operation_failed operation=cli.compare_database_schema_v1_v8.compare error_type=%s", type(exc).__name__)
        print("STOP: comparison failed safely; consult the application log."); return 2
    finally:
        if target_db is not None: target_db.close()
        if expected_db is not None: expected_db.close()

if __name__ == "__main__":
    configure_logging("cli")
    install_exception_hooks("cli")
    raise SystemExit(run())

