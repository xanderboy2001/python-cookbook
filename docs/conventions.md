# Coding Conventions

[Home](README.md) · [Full Index](INDEX.md) · [Workflow](docs/workflow.md) · [Conventions](docs/conventions.md) · [Cheatsheet](docs/cheatsheet.md)

Style, typing, documentation, and presentation standards used across the cookbook modules.

---

## Self-Contained Modules

- Keep each algorithm or data structure module self-contained so it can be read, run, or copied on its own.
- Group related modules into flat topic directories (such as `graphs/`) rather than deep nested package trees.
- Keep `scripts/generate_index.py` focused on parsing AST metadata and maintaining `INDEX.md`.

---

## Typing & Style

- Target modern Python typing idioms, including type aliases (`type Row = list[str]`) and
  [PEP 695](https://peps.python.org/pep-0695/) type parameters (`def ...[V: Hashable](...)`).
- Be explicit with `None` checks (`if value is None`) rather than relying on truthiness alone when `None` and empty
  values mean different things.
- Keep line lengths within project limits (79 characters for Python in `ruff`; 120 characters for Markdown prose in `markdownlint-cli2`).

---

## Comments, Docstrings & Rich Output

- **Heavy inline commentary:** Explain why steps exist and what invariants or index transformations happen along the way.
- **Google-style docstrings:** Document module behavior, invariants/edge cases, and function `Args:`, `Returns:`, and
  `Raises:` sections.
- **Rich printers and demos:** Pair data structures and algorithms with `rich` tables, grids, or panels so terminal
  output is readable at a glance.

---

## Navigation

- **Previous:** [Workflow & Tooling](workflow.md)
- **Next:** [Data Structure & Graph Cheatsheet ->](cheatsheet.md)
