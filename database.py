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


def init_db() -> None:
    """Create the tables the first time the app runs. Safe to call every time."""
    with _connect() as conn:
        # "IF NOT EXISTS" skips the table if it was already created on a previous run.
        # Without AUTOINCREMENT, SQLite reuses IDs once rows are deleted, so IDs stay small.
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY,
                label TEXT NOT NULL,
                checked INTEGER NOT NULL DEFAULT 0
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY,
                content TEXT NOT NULL DEFAULT ''
            )
            """
        )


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
