"""
Workspace Planner, Flet Desktop/Web GUI Template

This script builds a modern dark and light-themed dashboard using the Flet Python library.
It features a persistent sidebar navigation and a two-column main workspace
containing an interactive task manager, Daily Planner and a multi-line notebook.
Tasks and notes are saved to a local SQLite database (see database.py), so they survive restarts.
"""

from collections.abc import Callable
from typing import Any

import flet as ft

import database as db

ACCENT = "#10B981"  # The accent is the same in both themes.

EventHandler = Callable[[ft.Event[Any]], Any]


def palette(is_dark: bool) -> dict[str, str]:
    # Returns a set of colors for the current theme.
    if is_dark:
        return {
            "page_bg": "#09090B",
            "card_bg": "#121214",
            "border": "white10",
            "divider": "white10",
            "text": "white",
            "text_secondary": "white54",
            "input_border": "white10",
        }
    return {
        "page_bg": "#F4F4F5",
        "card_bg": "#FFFFFF",
        "border": "#E4E4E7",
        "divider": "#E4E4E7",
        "text": "#18181B",
        "text_secondary": "#71717A",
        "input_border": "#E4E4E7",
    }


def hover_lift(e):
    """
    Event handler triggered when hovering over interactive cards.
    Slightly increases card scale to create a subtle 3D lift visual effect.
    """
    e.control.scale = 1.01 if e.data == "true" else 1.00
    e.control.update()


def build_task_row(task: db.TaskRow, c: dict[str, str], on_toggle: EventHandler, on_remove: EventHandler) -> ft.Row:
    # One row in the Daily Planner: a checkbox and a trash button.
    # "data" stores the task's database id on each control, so the handler knows which task it is.
    return ft.Row(
        controls=[
            ft.Checkbox(
                label=task["label"],
                value=task["checked"],  # Ticked or not, as saved in the database
                fill_color=ACCENT,
                expand=True,  # Pushes the trash button to the right edge
                data=task["id"],
                on_change=on_toggle,
            ),
            ft.IconButton(
                icon=ft.Icons.DELETE_OUTLINE,
                icon_color=c["text_secondary"],
                data=task["id"],
                on_click=on_remove,
            ),
        ]
    )


def build_note_row(note: db.NoteRow, c: dict[str, str], on_edit: EventHandler, on_remove: EventHandler) -> ft.Container:
    # One note in the Quick Notes card: an editable text box and a trash button.
    return ft.Container(
        border=ft.Border.only(bottom=ft.BorderSide(1, c["divider"])),  # A line between notes
        content=ft.Row(
            controls=[
                ft.TextField(
                    value=note["content"],  # The text saved in the database
                    multiline=True,
                    min_lines=2,
                    max_lines=5,
                    hint_text="Jot down some thoughts...",
                    border=ft.InputBorder.NONE,
                    text_size=14,
                    color=c["text"],
                    expand=True,
                    data=note["id"],
                    on_change=on_edit,  # Fires on every keystroke, so text is saved as you type
                ),
                ft.IconButton(
                    icon=ft.Icons.DELETE_OUTLINE,
                    icon_color=c["text_secondary"],
                    data=note["id"],
                    on_click=on_remove,
                ),
            ],
            vertical_alignment=ft.CrossAxisAlignment.START,
        ),
    )


def main(page: ft.Page):
    """
    Main application entry point where the Flet UI components and layout are assembled.

    Args:
        page ft.Page: The top-level canvas/window instance provided by Flet.
    """

    # GLOBAL PAGE CONFIGURATION.

    page.title = "Workspace Planner"
    page.padding = 0  # Remove window borders/padding for edge-to-edge layout
    page.theme_mode = ft.ThemeMode.DARK  # Starts in dark theme

    # STARTUP: LOAD SAVED DATA.

    # Flet calls main() once when the window opens. Here we make sure the database
    # tables exist before build() reads from them.
    db.init_db()

    new_task_input: ft.TextField | None = None  # now visible from add_task

    # EVENT HANDLERS & CALLBACKS.
    # Each handler saves its change to the database first, then redraws the page with build().
    # The database is always the single source of truth, so the page can be rebuilt at any time.

    def add_task(_):
        """
        Event handler triggered to create a new task.
        Reads the text input, saves the task to the database, and redraws the list.
        """
        if new_task_input is None:
            return
        text = (new_task_input.value or "").strip()  # Ignore blank input
        if text:
            db.add_task(text)
            build()

    def toggle_task(e):
        # Runs when a checkbox is ticked or unticked. No redraw is needed, only a save.
        db.set_task_checked(e.control.data, bool(e.control.value))

    def remove_task(e):
        # Runs when a task's trash button is clicked.
        db.delete_task(e.control.data)
        build()

    def new_note(_):
        # Runs when the + button in the Quick Notes header is clicked.
        db.add_note()
        build()

    def edit_note(e):
        # Runs on every keystroke in a note. Saves the text without redrawing,
        # so the cursor stays where the user is typing.
        db.update_note(e.control.data, e.control.value or "")

    def remove_note(e):
        # Runs when a note's trash button is clicked.
        db.delete_note(e.control.data)
        build()

    def toggle_theme(_):
        # Switches the theme and rebuilds the interface.
        # Nothing needs copying first, because all data is already saved in the database.
        page.theme_mode = (
            ft.ThemeMode.LIGHT
            if page.theme_mode == ft.ThemeMode.DARK
            else ft.ThemeMode.DARK
        )
        build()

    # Builds the interface
    def build():
        nonlocal new_task_input
        c = palette(page.theme_mode == ft.ThemeMode.DARK)  # Returns a set of colors for the current theme.

        # DAILY PLANNER WIDGETS.

        # Input field for typing new tasks
        task_input = ft.TextField(
            hint_text="What needs to be done?",
            expand=True,  # Fills available horizontal width in its row
            border_color=c["input_border"],  # "white10",
            focused_border_color=ACCENT,  # "#10B981",  # Accent color on active focus
            content_padding=15,
            border_radius=8,
            text_size=14,
        )
        new_task_input = task_input

        # Dynamic vertical container storing one row per saved task (loaded from the database)
        task_rows: list[ft.Control] = []
        for task in db.load_tasks():
            task_rows.append(build_task_row(task, c, on_toggle=toggle_task, on_remove=remove_task))

        task_column = ft.Column(
            scroll=ft.ScrollMode.AUTO,
            controls=task_rows,
        )

        # NOTEBOOK WIDGETS.

        # One row per saved note (loaded from the database)
        note_rows: list[ft.Control] = []
        for note in db.load_notes():
            note_rows.append(build_note_row(note, c, on_edit=edit_note, on_remove=remove_note))
        if not note_rows:
            note_rows.append(ft.Text("No notes yet. Tap + to add one.", color=c["text_secondary"]))

        notes_column = ft.Column(
            scroll=ft.ScrollMode.AUTO,
            expand=True,  # Fills the notebook card, so long lists scroll inside it
            controls=note_rows,
        )

        # Sidebar container wrapping the navigation elements
        sidebar = ft.Container(
            width=250,
            bgcolor=c["page_bg"],
            border=ft.Border.only(right=ft.BorderSide(1, c["border"])),
            padding=25,
            content=ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            ft.CircleAvatar(
                                radius=18,
                                foreground_image_src="https://picsum.photos/200",
                            ),
                            ft.Text(
                                "My Workspace",
                                size=15,
                                weight=ft.FontWeight.W_600,
                                color=c["text"],
                            ),
                        ]
                    ),
                    ft.Divider(height=40, color=c["divider"]),
                    ft.TextButton(
                        content="Daily Planner",
                        icon=ft.Icons.CALENDAR_TODAY,
                        icon_color=c["text_secondary"],
                        style=ft.ButtonStyle(color=c["text"]),
                    ),
                    ft.TextButton(
                        content="Notebook",
                        icon=ft.Icons.EDIT_NOTE,
                        icon_color=c["text_secondary"],
                        style=ft.ButtonStyle(color=c["text_secondary"]),
                    ),
                    ft.TextButton(
                        content="Focus Timer",
                        icon=ft.Icons.TIMER,
                        icon_color=c["text_secondary"],
                        style=ft.ButtonStyle(color=c["text_secondary"]),
                    ),

                    ft.Container(expand=True),
                    # The switches the theme button
                    ft.Row(
                        controls=[
                            ft.Text(
                                "Theme: ",
                                size=14,
                                color=c["text_secondary"],
                            ),
                            ft.Icon(
                                ft.Icons.LIGHT_MODE,
                                size=18,
                                color=c["text_secondary"],
                            ),
                            ft.Switch(
                                value=page.theme_mode == ft.ThemeMode.DARK,
                                on_change=toggle_theme,
                                active_color=ACCENT,
                            ),
                            ft.Icon(
                                ft.Icons.DARK_MODE,
                                size=18,
                                color=c["text_secondary"],
                            ),
                        ],
                        spacing=10,
                    ),

                    # The settings button
                    ft.TextButton(
                        content="Settings",
                        icon=ft.Icons.SETTINGS,
                        icon_color=c["text_secondary"],
                        style=ft.ButtonStyle(color=c["text_secondary"]),
                    ),
                ]
            ),
        )

        # Main Planner Card component wrapper
        planner_card = ft.Container(
            expand=1,  # Shared equal horizontal space with notebook card
            bgcolor=c["card_bg"],
            border_radius=12,
            border=ft.Border.all(1, c["border"]),
            padding=30,
            animate_scale=ft.Animation(300, ft.AnimationCurve.EASE_OUT),  # Smooth scaling transition
            on_hover=hover_lift,  # Apply hover micro-interaction
            content=ft.Column(
                controls=[
                    # Card Header
                    ft.Row(
                        controls=[
                            ft.Icon(ft.Icons.TASK_ALT, color=ACCENT, size=24),
                            ft.Text(
                                "Today's Agenda",
                                size=18,
                                weight=ft.FontWeight.BOLD,
                                color=c["text"],
                            ),
                        ]
                    ),
                    ft.Divider(height=20, color="transparent"),
                    # Input controls row TextField + Submit Button
                    ft.Row(
                        controls=[
                            task_input,
                            ft.IconButton(
                                icon=ft.Icons.ADD_BOX,
                                icon_color=ACCENT,
                                icon_size=35,
                                on_click=add_task,
                            ),
                        ]
                    ),
                    ft.Divider(height=20, color="transparent"),
                    # Render the active task list
                    task_column,
                ]
            ),
        )

        # Main Quick Notes Card component wrapper
        notebook_card = ft.Container(
            expand=1,  # Shared equal horizontal space with planner card
            bgcolor=c["card_bg"],
            border_radius=12,
            border=ft.Border.all(1, c["border"]),
            padding=30,
            animate_scale=ft.Animation(300, ft.AnimationCurve.EASE_OUT),  # Smooth scaling transition
            on_hover=hover_lift,
            content=ft.Column(
                expand=True,
                controls=[
                    ft.Row(
                        controls=[
                            # Card Header
                            ft.Icon(
                                ft.Icons.BOOKMARK,
                                color=c["text_secondary"],
                                size=24,
                            ),
                            ft.Text(
                                "Quick Notes",
                                size=18,
                                weight=ft.FontWeight.BOLD,
                                color=c["text"],
                            ),
                            ft.Container(expand=True),  # Pushes the + button to the right edge
                            ft.IconButton(
                                icon=ft.Icons.ADD,
                                icon_color=ACCENT,
                                tooltip="New note",
                                on_click=new_note,
                            ),
                        ]
                    ),
                    ft.Divider(height=20, color="transparent"),
                    notes_column,
                ]
            ),
        )

        # MAIN WORKSPACE AREA & ROOT LAYOUT.

        # Right-side main content wrapper holding headers and workspace cards
        main_content = ft.Container(
            expand=True,  # Expands to consume remaining canvas width
            padding=40,
            content=ft.Column(
                controls=[
                    # Page Greeting Header
                    ft.Text(
                        "Good Morning.",
                        size=28,
                        weight=ft.FontWeight.BOLD,
                        color=c["text"],
                    ),
                    ft.Text(
                        "Let's make today productive.",
                        size=16,
                        color=c["text_secondary"],
                    ),
                    ft.Divider(height=30, color="transparent"),
                    # Side-by-side card section Planner + Notebook
                    ft.Row(expand=True, spacing=30, controls=[planner_card, notebook_card], ),
                ]
            ),
        )

        page.controls.clear()
        page.add(ft.Row(expand=True, spacing=0, controls=[sidebar, main_content]))
        page.update()

    build()  # The first run


# APPLICATION ENTRY POINT.

if __name__ == "__main__":
    ft.run(main)
