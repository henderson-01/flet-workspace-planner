# 🛠️ Developer Guide

Technical reference for building, running, and maintaining the **Workspace Planner** template. For the "why" behind the code, see the [Educational Guide](EDUCATIONAL.md).

## Tech Stack & Prerequisites

* **Package & Project Manager:** [uv](https://docs.astral.sh/uv/)
* **Language:** Python 3.12+ (declared in `pyproject.toml`)
* **GUI Engine:** [Flet](https://flet.dev) (powered by Flutter)

> **Note:** If you don't have `uv` installed, you can install it via:
> ```bash
> # macOS / Linux
> curl -LsSf https://astral.sh/uv/install.sh | sh
>
> # Windows (PowerShell)
> powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
> ```

---

## Setting Up the Environment

With `uv`, you don't need to manually create or manage virtual environments. Running `uv sync` automatically creates a virtual environment and installs the exact dependency versions pinned in `uv.lock`:

```bash
uv sync
```

---

## Running the Application

Execute the application directly within the `uv` environment:

```bash
# Run via the standard Python runner
uv run template.py
```

Or run using the Flet CLI (enables **Hot Reload** during development):

```bash
uv run flet run template.py
```

The first run creates a `tasks.db` file next to `template.py`. It holds your tasks and notes, and it is listed in `.gitignore` so your personal data is never committed.

---

## Adding or Updating Dependencies

If you want to add new packages to this template while developing:

```bash
# Add a new package (updates pyproject.toml and uv.lock)
uv add package-name

# Add a dev-only dependency
uv add --dev pytest
```

---

## Project Structure

```text
flet-workspace-planner/
├── template.py       # Flet UI: layout, controls, event handlers
├── database.py       # SQLite storage layer
├── pyproject.toml    # project metadata and dependencies
├── uv.lock           # pinned dependency versions
├── image/
│   └── Screenshot.png
└── tasks.db          # local data (created on first run, gitignored)
```

---

## Architecture

The app is split into two layers with a single responsibility each:

* **UI layer (`template.py`)** — builds the interface and wires up event handlers. Every handler saves its change to the database first, then rebuilds the page.
* **Storage layer (`database.py`)** — pure SQL functions. Each function opens the database, runs one statement, and closes it again.

The database is always the **single source of truth**, so the page can be rebuilt at any time. Data flows one way through the system:

```text
User action (click, type)
    │
    ▼
Event handler (template.py)
    │
    ▼
database.py  (INSERT / UPDATE / DELETE)
    │
    ▼
tasks.db  (SQLite)
    │
    ▼
build() reloads and redraws the page
```

---

## Database Schema

Two tables are created on first run by `init_db()`:

**`tasks`**

| Column | Type | Notes |
|--------|------|-------|
| `id` | INTEGER | Primary key, `AUTOINCREMENT` |
| `label` | TEXT | `NOT NULL` |
| `checked` | INTEGER | `0`/`1`, defaults to `0` |

**`notes`**

| Column | Type | Notes |
|--------|------|-------|
| `id` | INTEGER | Primary key, `AUTOINCREMENT` |
| `content` | TEXT | Defaults to `''` |

> **Note:** `AUTOINCREMENT` stops SQLite from reusing the ID of a deleted row, so a window that still holds an old ID can never edit or delete a newer record by mistake.

---

**📚 Documentation** · [Home](README.md) · [Educational](EDUCATIONAL.md) · [Developer](DEVELOPER.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)