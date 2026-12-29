# 🤝 Contributing

Contributions, issues, and feature requests are always welcome! This project is intended to grow as a community-driven learning resource.

## How You Can Help

* 🐛 **Report Bugs:** Notice a visual glitch or an issue on a specific OS? Open an issue!
* 💡 **Add Features:** Want to implement tab switching, new Flet controls, or a focus timer?
* 📖 **Improve Docs:** Clearer explanations, better docstrings, or fixing typos are a huge help.
* 🎨 **UI/UX Polish:** Enhancements to animations, themes, or responsive layouts.

---

## Steps to Contribute

1. **Fork** the project.
2. **Create your feature branch:**
   ```bash
   git checkout -b feature/AmazingFeature
   ```
3. **Sync your environment** with `uv sync`.
4. **Run and test the GUI:**
   ```bash
   uv run template.py
   ```
5. **Commit your changes:**
   ```bash
   git commit -m 'Add some AmazingFeature'
   ```
6. **Push to the branch:**
   ```bash
   git push origin feature/AmazingFeature
   ```
7. **Open a Pull Request.**

---

## Code Style & Conventions

To keep the template easy to read and learn from, please follow the patterns already established in the codebase:

* **Module docstrings** — every file starts with a docstring explaining its purpose.
* **Type hints & docstrings** — public functions document their parameters and return types.
* **Parameterized SQL** — always use `?` placeholders; never interpolate user input into a query.
* **Connection lifecycle** — open, use, and close the database through the `_connect()` context manager in `database.py`.
* **UI grouping** — widget construction lives in `build_*` functions, one per card or section.
* **Save-then-redraw** — event handlers write to the database first, then call `build()` to refresh the UI.
* **Colors via the palette** — read colors from the `palette()` dictionary instead of hardcoding hex values.

### Linting & Analysis

The codebase is analyzed with **[SonarQube](https://www.sonarqube.org/)** for linting and complexity, and the maintainer does most day-to-day coding in **[PyCharm](https://www.jetbrains.com/pycharm/)**, whose inspections run as you type. To keep contributions consistent, please make sure your code:

* Passes **PyCharm's inspections** — the same checks the maintainer's editor runs.
* Keeps functions **small and focused**, since SonarQube flags high **cyclomatic complexity**.

Don't use PyCharm? No problem — just run the linting and formatting checks your own editor offers, and match the conventions above.

---

## Getting Started with an Issue

Look through the existing issues, especially those labeled [`good first issue`](https://github.com/henderson-01/flet-workspace-planner/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22). If you're new to Flet or to contributing, the [Educational Guide](EDUCATIONAL.md) is the best place to start.

---

**📚 Documentation** · [Home](README.md) · [Educational](EDUCATIONAL.md) · [Developer](DEVELOPER.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)