# 📖 Educational Guide

> **New to Flet?** Start here. This guide explains the core concepts used in the **Workspace Planner** template, with code examples pulled straight from `template.py` and `database.py`.

The Workspace Planner is a task manager and notebook in one window. Behind the scenes it demonstrates the building blocks every Flet app needs: **layout**, **state**, **persistence**, and **interaction**.

## Table of Contents
1. [UI Tree & Layout Structure](#1-ui-tree--layout-structure)
2. [State & Dynamic Controls](#2-state--dynamic-controls)
3. [Saving Data with SQLite](#3-saving-data-with-sqlite)
4. [Micro-Animations & Hover Events](#4-micro-animations--hover-events)
5. [Theming](#5-theming)
6. [Ideas for Extending](#-ideas-for-extending)

---

## 1. UI Tree & Layout Structure

Flet builds UIs using nested controls. The three workhorses you'll see throughout the codebase:

* `ft.Row`: Lays out controls **horizontally**.
* `ft.Column`: Lays out controls **vertically**.
* `ft.Container`: Wraps an element to supply padding, background color, borders, and interaction handlers.

The entire app is a single tree of these controls:

```text
ft.Row (root, expand=True)
├── ft.Container            → the sidebar (fixed 250px width)
│   └── ft.Column           → avatar, nav links, theme switch
└── ft.Container            → the main content (expand=True)
    └── ft.Column
        ├── ft.Text         → greeting header
        └── ft.Row          → the two cards side by side
            ├── ft.Container → the Planner card
            └── ft.Container → the Notes card
```

Each card is itself a `Container` wrapping a `Column`, which in turn holds a `Row` of input controls. Reading the tree top-down tells you exactly how the screen is structured.

---

## 2. State & Dynamic Controls

This app keeps **no state in memory** — the database is the single source of truth. Every change is saved first, then the page is rebuilt from the database.

When you add a task, the handler writes to the database and then calls `build()` to redraw everything:

```python
def add_task(_):
    # Read the input, save it, then rebuild the page from the database
    text = (new_task_input.value or "").strip()
    if text:
        db.add_task(text)
        build()  # Rebuilds with an empty draft, so the saved text doesn't reappear
```

Flet gives you two ways to refresh the UI, and the template uses both:

* **Rebuild everything** — `build()` clears the page and re-renders from scratch. Used after add/delete so the lists stay in sync with the database.
* **Update one control** — `e.control.update()` re-renders just that control. Used for cheap, frequent updates like hover effects.

```python
def hover_lift(e):
    e.control.scale = 1.01 if e.data == "true" else 1.00
    e.control.update()  # Only this control is refreshed
```

> **Rule of thumb:** reach for `control.update()` for a single control you just changed, and `build()` when the whole view should reflect the database again.

---

## 3. Saving Data with SQLite

`database.py` holds all the storage code. Each function opens the database, runs one SQL statement, and closes it again:

```python
def add_task(label: str) -> None:
    """Save a new task. The ? is a placeholder that keeps user text safe from SQL injection."""
    with _connect() as conn:
        conn.execute("INSERT INTO tasks (label) VALUES (?)", (label,))
```

A few patterns worth studying:

* **Parameterized queries** — the `?` placeholder means user text is never interpolated into SQL, so it can't break out of the query.
* **A connection context manager** — `_connect()` opens the connection, commits on success, and always closes the file, even if an error occurs.
* **Typed rows** — `TaskRow` and `NoteRow` are `TypedDict`s, so `task["label"]` is documented and autocompletable.

The UI calls these functions from its event handlers (`add_task`, `toggle_task`, `edit_note`, …), then redraws the page from the database. On startup, `main()` calls `init_db()` to create the tables, and `build()` loads the saved tasks and notes.

---

## 4. Micro-Animations & Hover Events

Hover effects are achieved by listening to the `on_hover` event on a `Container` and tweaking its `scale` property:

```python
def hover_lift(e):
    # e.data evaluates to "true" on mouse enter and "false" on mouse leave
    e.control.scale = 1.01 if e.data == "true" else 1.00
    e.control.update()
```

The subtle scale change is paired with an animation on the container itself, so the lift glides instead of snapping:

```python
ft.Container(
    animate_scale=ft.Animation(300, ft.AnimationCurve.EASE_OUT),
    on_hover=hover_lift,
    ...
)
```

Two small touches make the interaction feel physical:

* The `1.01` scale is barely noticeable — enough to feel responsive without being distracting.
* The `EASE_OUT` curve decelerates smoothly, matching how real objects settle.

---

## 5. Theming

The entire color scheme lives in one function, `palette(is_dark)`, which returns a dictionary of colors for the current theme:

```python
def palette(is_dark: bool) -> dict[str, str]:
    if is_dark:
        return {"page_bg": "#09090B", "card_bg": "#121214", "text": "white", ...}
    return {"page_bg": "#F4F4F5", "card_bg": "#FFFFFF", "text": "#18181B", ...}
```

Every widget reads its colors from this dictionary (`c["page_bg"]`, `c["text"]`, …) instead of hardcoding hex values. That means switching themes is a one-line change:

```python
def toggle_theme(_):
    page.theme_mode = next_theme(page.theme_mode)
    redraw()  # Rebuild the page with the new palette
```

Because all data is already saved in the database, nothing needs to be copied when you flip the theme — the UI simply re-reads the same data with the new colors.

> **Tip:** define your palette once, reference it everywhere, and re-theming your app becomes trivial.

---

## 💡 Ideas for Extending

Want to practice extending this app yourself? Here are some simple exercises:

1. ~~**Persist Tasks:**~~ ✅ Done! Tasks and notes are now saved to SQLite (see `database.py`).
2. **Interactive Sidebar:** Turn the sidebar buttons into functional tab switchers using Flet views.
3. **Focus Timer:** Build out the "Focus Timer" menu button to render an active Pomodoro countdown clock.

👉 **Ready to tackle one?** Browse the [open issues](https://github.com/henderson-01/flet-workspace-planner/issues), start from the oldest, and follow the steps in [CONTRIBUTING.md](CONTRIBUTING.md#getting-started-with-an-issue) to claim one.

---

**📚 Documentation** · [Home](README.md) · [Educational](EDUCATIONAL.md) · [Developer](DEVELOPER.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)