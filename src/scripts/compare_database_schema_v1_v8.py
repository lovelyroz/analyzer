"""Compare configured SQLite schema to migrations 1-8 built in memory.

Run from the application's CWD. Target uses mode=ro and query_only. Migration
definitions and the runner's bootstrap checks operate only on :memory:.
"""
from __future__ import annotations
import ast
from pathlib import Path
import sys
import sqlite3
from typing import Any

# Direct script execution sets sys.path[0] to src/scripts, not the repo root.
# Add the repository root so imports such as src.migrations.runner resolve.
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from sqlalchemy import create_engine, event
from sqlalchemy.engine import Connection, Engine, make_url

CONFIG = ROOT / "src" / "core" / "database.py"
VERSIONS = tuple(range(1, 9))

def configured_url() -> str:
    tree = ast.parse(CONFIG.read_text(encoding="utf-8-sig"))
    nodes = [n.value for n in ast.walk(tree) if
        (isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "DATABASE_URL" for t in n.targets)) or
        (isinstance(n, ast.AnnAssign) and isinstance(n.target, ast.Name) and n.target.id == "DATABASE_URL")]
    if len(nodes) != 1: raise RuntimeError("Expected one static DATABASE_URL assignment.")
    try: value = ast.literal_eval(nodes[0])
    except (TypeError, ValueError) as exc: raise RuntimeError("DATABASE_URL must be literal.") from exc
    if not isinstance(value, str): raise RuntimeError("DATABASE_URL is not a string.")
    return value

def resolve_target(text: str, cwd: Path) -> Path:
    try: url = make_url(text)
    except Exception as exc: raise RuntimeError(f"Malformed DATABASE_URL: {exc}") from exc
    if url.get_backend_name() != "sqlite" or not url.database or url.database == ":memory:":
        raise RuntimeError("DATABASE_URL must name a SQLite file.")
    path = Path(url.database).expanduser()
    return (path if path.is_absolute() else cwd / path).resolve(strict=False)

def q(name: str) -> str: return '"' + name.replace('"', '""') + '"'

def schema_objects(db: Any) -> dict[tuple[str, str], dict[str, Any]]:
    found = {}
    rows = db.execute("SELECT type,name,tbl_name,sql FROM sqlite_master WHERE type IN ('table','index','trigger','view') AND substr(name,1,7)!='sqlite_' ORDER BY type,name").fetchall()
    for kind, name, table, ddl in rows:
        item: dict[str, Any] = {"table": table, "ddl": ddl}
        if kind == "table":
            item["columns"] = [tuple(r) for r in db.execute(f"PRAGMA table_xinfo({q(name)})")]
            item["foreign_keys"] = sorted(tuple(r) for r in db.execute(f"PRAGMA foreign_key_list({q(name)})"))
            indexes = []
            for ix in db.execute(f"PRAGMA index_list({q(name)})"):
                _seq, idx_name, unique, origin, partial = ix
                xinfo = [tuple(r) for r in db.execute(f"PRAGMA index_xinfo({q(idx_name)})")]
                row = db.execute("SELECT sql FROM sqlite_master WHERE type='index' AND name=?", (idx_name,)).fetchone()
                indexes.append({"name": None if idx_name.startswith("sqlite_autoindex_") else idx_name,
                    "unique": int(unique), "origin": origin, "partial": int(partial), "columns": xinfo, "ddl": row[0] if row else None})
            item["indexes"] = sorted(indexes, key=repr)
        found[(kind, name)] = item
    return found

def compare(expected: dict[tuple[str, str], dict[str, Any]], actual: dict[tuple[str, str], dict[str, Any]]) -> list[str]:
    lines, ek, ak = [], set(expected), set(actual)
    lines.extend(f"MISSING {k} {n}" for k, n in sorted(ek-ak))
    lines.extend(f"EXTRA {k} {n}" for k, n in sorted(ak-ek))
    for key in sorted(ek & ak):
        kind, name = key; left, right = expected[key], actual[key]
        fields = ("columns", "foreign_keys", "indexes") if kind == "table" else ()
        for field in fields:
            if left[field] != right[field]:
                lines.append(f"CHANGED {kind} {name}: {field}\n expected: {left[field]!r}\n actual: {right[field]!r}")
        if left["ddl"] != right["ddl"]:
            lines.append(f"DDL REVIEW {kind} {name}: raw definitions differ; manual semantic review required\n expected: {left['ddl']!r}\n actual: {right['ddl']!r}")
    return lines

def build_expected() -> tuple[Engine, Connection, Any, list[str]]:
    # Bootstrap and migration functions only touch this in-memory engine.
    # MigrationRunner and upgrade() are deliberately never instantiated/called.
    from src.migrations.runner import _migration_list, _ensure_migration_table, _baseline_exists
    engine = create_engine("sqlite:///:memory:")
    @event.listens_for(engine, "connect")
    def enable_fks(dbapi: Any, _record: Any) -> None: dbapi.execute("PRAGMA foreign_keys=ON")
    holder = None
    try:
        _ensure_migration_table(engine)
        if _baseline_exists(engine):
            raise RuntimeError("Fresh in-memory bootstrap unexpectedly has preexisting tables.")
        migrations = tuple(_migration_list())
        if tuple(m.version for m in migrations[:8]) != VERSIONS:
            raise RuntimeError("Current definitions do not start with exact versions 1-8.")
        applied = []
        for m in migrations[:8]:
            m.apply(engine)
            with engine.begin() as c:
                c.exec_driver_sql("INSERT INTO schema_migrations(version,name,applied_at) VALUES (?,?,?)", (m.version,m.name,"1970-01-01 00:00:00"))
            applied.append(f"{m.version}:{m.name}")
        holder = engine.connect()
        return engine, holder, holder.connection.driver_connection, applied
    except Exception:
        if holder is not None: holder.close()
        engine.dispose(); raise

def run() -> int:
    cwd = Path.cwd().resolve(); print(f"working_directory: {cwd}")
    try: url = configured_url(); target = resolve_target(url, cwd)
    except (OSError, SyntaxError, UnicodeError, RuntimeError) as exc:
        print(f"STOP: cannot resolve target: {exc}"); return 2
    print(f"configured_sqlite_url: {url}"); print(f"target_absolute_path: {target}")
    if not target.is_file(): print("STOP: target missing; no file created."); return 2
    target_db = engine = holder = None
    try:
        target_db = sqlite3.connect(target.as_uri()+"?mode=ro", uri=True, timeout=1.0)
        target_db.execute("PRAGMA query_only=ON")
        ro = target_db.execute("PRAGMA query_only").fetchone()[0]; print(f"target_query_only: {ro}")
        if ro != 1: raise RuntimeError("Could not verify query_only=ON.")
        version = target_db.execute("SELECT sqlite_version()").fetchone()[0]
        target_db.execute("PRAGMA schema_version").fetchone(); target_db.execute("SELECT name FROM sqlite_master LIMIT 1").fetchone()
        print(f"target_sqlite_version: {version}")
        engine, holder, expected_db, applied = build_expected()
        print(f"expected_sqlite_version: {sqlite3.sqlite_version}"); print(f"in_memory_migrations_applied: {applied}")
        changes = compare(schema_objects(expected_db), schema_objects(target_db))
        print("\n=== SCHEMA COMPARISON (schema only; no row values read) ===")
        if changes:
            print(f"status: DIFFERENCES OR DDL REVIEW ({len(changes)})")
            for line in changes: print(line)
            return 1
        print("status: MATCH"); print("Compared tables, columns, nullability, PKs, FKs, indexes, triggers, and views.")
        return 0
    except (OSError, sqlite3.Error, RuntimeError, ImportError, ValueError) as exc:
        print(f"STOP: comparison failed safely: {exc}"); return 2
    finally:
        if target_db is not None: target_db.close()
        if holder is not None: holder.close()
        if engine is not None: engine.dispose()

if __name__ == "__main__": raise SystemExit(run())
