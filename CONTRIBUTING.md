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

### Ruff

Before opening a pull request, run Ruff from the project root to check for lint issues:

```bash
uvx ruff check .
```

`uvx` runs Ruff without adding it to the project, so you don't need to change `pyproject.toml`. To apply automatic fixes, run `uvx ruff check --fix .`.

### CodeRabbit

This project uses **[CodeRabbit](https://www.coderabbit.ai/)** to review pull requests automatically. Its settings are in [`.coderabbit.yaml`](.coderabbit.yaml) at the project root. The file:

* Runs **Ruff** as part of the review, so lint and PEP 8 issues show up on your PR.
* Uses the **assertive** review profile, which flags minor smells and style issues in addition to bugs.
* Adds Python-specific review rules that match the SonarQube and PyCharm checks above: cognitive complexity over 15, deep nesting, long functions, broad `except` blocks, unused code, mutable default arguments, and missing docstrings on public functions.

CodeRabbit comments are suggestions. Fix the ones that apply, and explain in your PR if you disagree with one.

---

## Getting Started with an Issue

1. **Browse the [open issues](https://github.com/henderson-01/flet-workspace-planner/issues).** Work through them in order, from the **oldest to the newest**. The issues build the application up step by step, so following them in order is the best way to learn and to keep the project coherent.
2. **Check that you can do it.** Read the issue and make sure you understand what's being asked and have the skills to complete it. If you're not sure, ask a question on the issue first. New to Flet or to contributing? The [Educational Guide](EDUCATIONAL.md) is a good place to start.
3. **Claim it.** Before you start any work, **assign the issue to yourself** and **leave a comment** saying you're going to work on it, for example: *"I'd like to work on this one."*
4. **Want to jump ahead?** If you believe you can implement a later issue before the earlier ones are done, comment on the issue explaining why. We'll agree on it together and confirm from there.
5. **Start your branch** by following the [Steps to Contribute](#steps-to-contribute) above.

### Claim Expiry

If an assigned issue has **no activity for 2 weeks**, it can be reassigned. Leave a comment on the issue before you go quiet if you need more time.

Please don't work on an issue that someone else has already claimed. This avoids duplicate effort and wasted work.

---

**📚 Documentation** · [Home](README.md) · [Educational](EDUCATIONAL.md) · [Developer](DEVELOPER.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)