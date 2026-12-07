"""
Workspace Planner, Flet Desktop/Web GUI Template

This script builds a modern dark and light-themed dashboard using the Flet Python library.
It features a persistent sidebar navigation and a two-column main workspace
containing an interactive task manager, Daily Planner and a multi-line notebook.
"""

from typing import TypedDict

import flet as ft

ACCENT = "#10B981"  # The accent is the same in both themes.


class Task(TypedDict):
    label: str
    checked: bool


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

    # States that need to be saved when Flat GUI rebuilding
    tasks: list[Task] = [
        {"label": "Review weekly analytics report", "checked": True},
        {"label": "Draft project proposal", "checked": False},
        {"label": "Sync with design team", "checked": False},
    ]
    notes_text = ""  # The text of the notes to be saved when Flat GUI rebuilding
    refs = {}  # Links to live controls to read their values
    new_task_input: ft.TextField | None = None  # now visible from add_task
    task_list: ft.Column | None = None  # now visible from add_task

    # EVENT HANDLERS & CALLBACKS.

    def add_task(_):
        """
        Event handler triggered to create a new task.
        Reads text input, appends a Checkbox widget to the task list, clears the input,
        and refreshes the UI page state.
        """
        if new_task_input is None or task_list is None:
            return
        if new_task_input.value:
            task_list.controls.append(
                ft.Checkbox(
                    label=new_task_input.value,
                    value=False,
                    fill_color=ACCENT,
                )
            )
            new_task_input.value = ""  # Clear text field after submission
            page.update()  # Refresh the UI to show the new item

    def toggle_theme(_):
        # Switches the theme and rebuilds the interface
        nonlocal notes_text
        # Save the current values so that we don't lose anything
        if "notes" in refs:
            notes_text = refs["notes"].value or ""
        if "tasks" in refs:
            new_tasks = [
                Task(label=str(c.label or ""), checked=bool(c.value))
                for c in refs["tasks"].controls
            ]
            tasks[:] = new_tasks

        page.theme_mode = (
            ft.ThemeMode.LIGHT
            if page.theme_mode == ft.ThemeMode.DARK
            else ft.ThemeMode.DARK
        )
        build()

    # Builds the interface
    def build():
        nonlocal new_task_input, task_list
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

        # Dynamic vertical container storing the list of task Checkboxes
        task_column = ft.Column(
            scroll=ft.ScrollMode.AUTO,
            controls=[],
        )
        task_column.controls.extend(
            ft.Checkbox(label=t["label"], value=t["checked"], fill_color=ACCENT)
            for t in tasks
        )
        task_list = task_column

        notes_field = ft.TextField(
            multiline=True,
            min_lines=8,
            max_lines=8,
            hint_text="Jot down some thoughts...",
            border=ft.InputBorder.NONE,
            text_size=14,
            color=c["text"],
            value=notes_text,  # Restoring the text of the notes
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

        # NOTEBOOK WIDGETS.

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
                        ]
                    ),
                    ft.Divider(height=20, color="transparent"),
                    notes_field,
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

        refs["tasks"] = task_list
        refs["notes"] = notes_field

        page.controls.clear()
        page.add(ft.Row(expand=True, spacing=0, controls=[sidebar, main_content]))
        page.update()

    build()  # The first run


# APPLICATION ENTRY POINT.

if __name__ == "__main__":
    ft.run(main)
