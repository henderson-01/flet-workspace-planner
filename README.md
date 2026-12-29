# 🎨 Flet Workspace Planner

A modern, dark and light-themed desktop & web dashboard template built using [Flet](https://flet.dev) (Python + Flutter) and managed with [uv](https://docs.astral.sh/uv/).

![Workspace Planner Preview](image/Screenshot.png)

This repository serves as an **educational starter kit** for developers exploring Python GUI development with Flet. It demonstrates clean UI layout practices, component structure, state management, and micro-interactions without relying on heavy external state frameworks.

---

## ✨ Features

* **🌗 Light & Dark Themes:** Custom zinc and emerald accent palettes, toggled from a switch in the sidebar.
* **📌 Persistent Navigation Sidebar:** Clean side menu featuring a profile display, structured action links, and an auto-flex layout.
* **✅ Interactive Daily Planner:** Add, tick, and delete tasks in a reactive checklist with real-time UI refreshes.
* **📝 Quick Notes Card:** Create multiple borderless multiline notes, edit them as you type, and delete them with the trash icon.
* **💾 Saved Locally:** Tasks and notes are stored in a local SQLite database (`tasks.db`), so they survive after you close the app.

---

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/henderson-01/flet-workspace-planner.git
cd flet-workspace-planner
```

### 2. Install & Sync Dependencies
With `uv`, you don't need to manually create or manage virtual environments. Running `uv sync` automatically creates one and installs the exact dependency versions pinned in `uv.lock`:

```bash
uv sync
```

### 3. Run the Application
```bash
uv run template.py
```

> **Note:** The first run creates a `tasks.db` file next to `template.py`. It holds your tasks and notes, and it is listed in `.gitignore` so your personal data is never committed. To start fresh, close the app and delete `tasks.db`.

For the full setup guide, architecture overview, and dependency management, see the [Developer Guide](DEVELOPER.md).

---

## 📚 Documentation

| Document | What's covered |
|----------|----------------|
| 📖 [**EDUCATIONAL.md**](EDUCATIONAL.md) | Core Flet concepts explained with code examples — UI tree, state, SQLite, animations, and theming. |
| 🛠️ [**DEVELOPER.md**](DEVELOPER.md) | Tech stack, environment setup, project structure, and architecture. |
| 🤝 [**CONTRIBUTING.md**](CONTRIBUTING.md) | How to contribute, code style, and the contribution workflow. |
| 🛡️ [**SECURITY.md**](SECURITY.md) | How to report a security vulnerability. |

---

## 📜 License

This project is open-source and available under the [MIT License](LICENSE). Feel free to use, modify, and distribute it for personal or educational projects!