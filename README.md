# Python Algorithms & Data Structures Cookbook

[Home](/README.md) · [Full Index](INDEX.md) · [Concepts](/docs/concepts/README.md) · [Workflow](docs/workflow.md) ·
[Conventions](docs/conventions.md) · [Cheatsheet](docs/cheatsheet.md)

A personal, self-contained reference cookbook of Python implementations for core algorithms, data structures, and graph
  representations.
Built for quick lookup, terminal visualization, and direct adaptation into new projects.

---

## Browse by Topic

| Section | Description | Key Pages |
| --- | --- | --- |
| **Graphs** | Graph representations, coordinate grids, and traversal patterns. | [`graphs/`](graphs/) · [`representations.py`](graphs/representations.py) |
| **Full Catalog** | Auto-generated index of every module, function, and source line | [`INDEX.md`](INDEX.md) |
| **Guides & Notes** | Scaffolding workflow, style rules, and data structure trade-offs | [Workflow](docs/workflow.md) · [Conventions](docs/conventions.md) · [Cheatsheet](docs/cheatsheet.md) |

---

## Design Philosophy

- **Self-contained modules:** Every `.py` file runs standalone with zero cross-module imports so you can copy a single
  file or function straight into another project.
- **Heavy inline commentary:** Algorithms include step-by-step line comments alongside module-level notes on invariants,
  edge cases, and adaptation trade-offs.
- **Rich terminal demos:** Each module provides a runnable `if __name__ == "__main__":` demo formatted with `rich`
  tables and grids.

---

## Quickstart

This repository uses [`mise`](https://mise.jdx.dev/) for tool management and task automation, and
[`uv`](https://docs.astral.sh/uv/) for Python dependencies:

### Install tools and git hooks

```bash
mise install
```

```bash
mise run setup
```

### Scaffold a new cookbook entry (e.g., `graphs/bfs_grid.py`)

```bash
mise run new graphs bfs_grid
```

### Run a module's Rich terminal demo

```bash
uv run graphs/representations.py
```

### Regenerate `INDEX.md` and run all linters, type checks, and doctests

```bash
mise run index
mise run check
```
