"""Local audit of approved operations, not a rollback mechanism."""
from contextlib import closing
from datetime import datetime, timezone
import json
from pathlib import Path
import sqlite3
from uuid import uuid4


def begin_operation(db, mode, root, destination, names, target=None):
    db = Path(db)
    db.parent.mkdir(parents=True, exist_ok=True)
    token = uuid4().hex
    with closing(sqlite3.connect(db)) as conn, conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS operations (
            id TEXT PRIMARY KEY, timestamp TEXT NOT NULL, mode TEXT NOT NULL,
            root TEXT NOT NULL, destination TEXT NOT NULL, requested TEXT NOT NULL,
            state TEXT NOT NULL, result TEXT NOT NULL)""")
        conn.execute("INSERT INTO operations VALUES (?,?,?,?,?,?,?,?)",
                     (token, datetime.now(timezone.utc).isoformat(), mode, root,
                      destination, json.dumps({"files": names, "target": target}, ensure_ascii=False),
                      "iniciada", ""))
    return token


def finish_operation(db, token, state, result):
    with closing(sqlite3.connect(db)) as conn, conn:
        conn.execute("UPDATE operations SET state=?, result=? WHERE id=?",
                     (state, json.dumps(result, ensure_ascii=False), token))


def operation_history(db):
    db = Path(db).absolute()
    if not db.is_file():
        return []
    with closing(sqlite3.connect(db.as_uri() + "?mode=ro", uri=True)) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(row) for row in conn.execute(
            "SELECT id,timestamp,mode,root,destination,state FROM operations ORDER BY timestamp DESC LIMIT 100")]


def operation_detail(db, token):
    with closing(sqlite3.connect(Path(db).absolute().as_uri() + "?mode=ro", uri=True)) as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute("SELECT * FROM operations WHERE id=?", (token,)).fetchone()
        if row is None:
            raise ValueError("Operação não encontrada.")
        result = dict(row)
        for key in ("requested", "result"):
            result[key] = json.loads(result[key]) if result[key] else None
        return result
