"""
Local storage for the Workspace Planner.

Saves tasks and notes to a SQLite database file called tasks.db, which sits next to
this script. SQLite is part of Python's standard library, so no extra packages are needed.
"""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import TypedDict

# The database file lives next to this script, whichever folder you launch the app from.
DB_PATH = Path(__file__).resolve().parent / "tasks.db"


class TaskRow(TypedDict):
    id: int
    label: str
    checked: bool


class NoteRow(TypedDict):
    id: int
    content: str


@contextmanager
def _connect() -> Iterator[sqlite3.Connection]:
    # Opens the database, lets the caller use it, then saves the changes and closes the file.
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Lets us read columns by name, like row["label"]
    try:
        yield conn
        conn.commit()  # Save the changes only if nothing went wrong
    finally:
        conn.close()


TABLE_SCHEMAS: dict[str, str] = {
    # AUTOINCREMENT stops SQLite from reusing the ID of a deleted row. A window that still
    # holds an old ID can then never edit or delete a newer record by mistake.
    "tasks": """
        CREATE TABLE tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            label TEXT NOT NULL,
            checked INTEGER NOT NULL DEFAULT 0
        )
        """,
    "notes": """
        CREATE TABLE notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL DEFAULT ''
        )
        """,
}


def init_db() -> None:
    """Create the tables the first time the app runs, and upgrade older tables. Safe to call every time."""
    with _connect() as conn:
        # BEGIN IMMEDIATE locks the file, so two app windows can't upgrade the tables at the same time.
        conn.execute("BEGIN IMMEDIATE")
        for name, schema in TABLE_SCHEMAS.items():
            _ensure_table(conn, name, schema)


def _ensure_table(conn: sqlite3.Connection, name: str, schema: str) -> None:
    """Create a table, or rebuild it if it was created before AUTOINCREMENT was added."""
    current_sql = _table_sql(conn, name)
    if current_sql is None:
        conn.execute(schema)
    elif "AUTOINCREMENT" not in current_sql.upper():
        _rebuild_table(conn, name, schema)


def _table_sql(conn: sqlite3.Connection, name: str) -> str | None:
    """Return the CREATE TABLE statement SQLite stored for a table, or None if it doesn't exist."""
    row = conn.execute(
        "SELECT sql FROM sqlite_master WHERE type = 'table' AND name = ?", (name,)
    ).fetchone()
    return row["sql"] if row is not None else None


def _rebuild_table(conn: sqlite3.Connection, name: str, schema: str) -> None:
    # SQLite can't add AUTOINCREMENT to an existing table, so copy the rows into a new one.
    # The rows keep their IDs, so the rest of the app still sees the same records.
    # The table names come from TABLE_SCHEMAS above, never from user input, so the f-strings are safe.
    conn.execute(f"ALTER TABLE {name} RENAME TO {name}_old")
    conn.execute(schema)
    conn.execute(f"INSERT INTO {name} SELECT * FROM {name}_old")
    conn.execute(f"DROP TABLE {name}_old")


def load_tasks() -> list[TaskRow]:
    """Return every saved task, oldest first."""
    with _connect() as conn:
        rows = conn.execute("SELECT id, label, checked FROM tasks ORDER BY id").fetchall()
    # SQLite has no true/false type, so "checked" is stored as 0 or 1 and converted back here.
    return [TaskRow(id=row["id"], label=row["label"], checked=bool(row["checked"])) for row in rows]


def add_task(label: str) -> None:
    """Save a new task. The ? is a placeholder that keeps user text safe from SQL injection."""
    with _connect() as conn:
        conn.execute("INSERT INTO tasks (label) VALUES (?)", (label,))


def set_task_checked(task_id: int, checked: bool) -> None:
    """Save whether a task is ticked (True) or not (False)."""
    with _connect() as conn:
        conn.execute("UPDATE tasks SET checked = ? WHERE id = ?", (int(checked), task_id))


def delete_task(task_id: int) -> None:
    """Remove a task from the database."""
    with _connect() as conn:
        conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))


def load_notes() -> list[NoteRow]:
    """Return every saved note, oldest first."""
    with _connect() as conn:
        rows = conn.execute("SELECT id, content FROM notes ORDER BY id").fetchall()
    return [NoteRow(id=row["id"], content=row["content"]) for row in rows]


def add_note() -> None:
    """Create a new, empty note. The text is filled in later as the user types."""
    with _connect() as conn:
        conn.execute("INSERT INTO notes DEFAULT VALUES")


def update_note(note_id: int, content: str) -> None:
    """Save the latest text of a note."""
    with _connect() as conn:
        conn.execute("UPDATE notes SET content = ? WHERE id = ?", (content, note_id))


def delete_note(note_id: int) -> None:
    """Remove a note from the database."""
    with _connect() as conn:
        conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
