# Workflow & Tooling

[Home](../README.md) · [Full Index](../INDEX.md) · [Workflow](workflow.md) · [Conventions](conventions.md) · [Cheatsheet](cheatsheet.md)

How tasks, scaffolding, linting, type checking, index generation, and doctests fit together in this repository.

---

## Core Tools

- **`mise`**: Manages task definitions and runs repository checks via `mise.toml`.
- **`uv`**: Manages the Python environment, dependencies, and script execution (`uv run ...`).
- **`ruff`**: Formats code and enforces lint rules (`ruff format`, `ruff check`).
- **`ty`**: Performs static type checking across Python modules.
- **`markdownlint-cli2`**: Validates Markdown style and formatting rules.

---

## Everyday Commands

- **Format and auto-fix Python:** `mise run fmt` (or `ruff format . && ruff check --fix .`)
- **Regenerate the index:** `mise run index` (`uv run scripts/generate_index.py`)
- **Verify index freshness:** `mise run index:check` (`uv run scripts/generate_index.py --check`)
- **Run all CI checks:** `mise run check`
- **Auto-fix Markdown issues:** `mise run fix:md`

---

## Adding a New Module

1. Create a new file inside a flat topic directory (such as `graphs/bfs_grid.py`) or scaffold from `_template/`.
2. Write self-contained code with strict type annotations. Google-style docstrings, and line-by-line comments.
3. Add a `rich` demo inside `if __name__ == "__main__":` (or `main()`).
4. Run `mise run fmt` so formatting and lint rules pass cleanly.
5. Run `mise run index` so `INDEX.md` includes the new modules, its functions, and their exact line numbers.
6. Run `mise run check` before committing to verify formatting, linting, types, Markdown, doctests, and `INDEX.md`.

---

## Navigation

- **Previous:** [Home](../README.md)
- **Next:** [Coding Conventions ->](conventions.md)
