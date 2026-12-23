# Coding Conventions

[Home](/README.md) · [Full Index](INDEX.md) · [Concepts](/docs/concepts/README.md) · [Workflow](docs/workflow.md) ·
[Conventions](docs/conventions.md) · [Cheatsheet](docs/cheatsheet.md)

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

## Estimating Complexity

1. **Name input variables first:** Use `R` and `C` for rows and columns (`R * C` cells), or `V` and `E` for
  vertices and edges in graphs.
2. **Count loop and call scaling:** Add sequential steps (`O(A + B)`), multiply nested or per-item work
  (`O(R * C)` for grids or `O(V * E)` for adjacency-list traversal), and include `log` factors when using a
  heap (`O((V + E) log V)`).
3. **Watch for hidden inner costs:** A linear scan (`list.pop(0)` or `x in list`) or row scan (`O(V)` per
  pop on an adjacency matrix) changes scaling even when the outer loop looks simple.
4. **Drop constants and lower terms:** Simplify `2V + $E` to `O(V + E)` and `V^2 + V` to `O(V^2)` in `Complexity:`
  blocks.
5. **Track auxiliary space:** Count structures that grow with input size (`visited`, queues, stacks, distance maps,
  heaps, and recursion depth) rather than the fixed scratch variables.

---

## Mermaid Diagrams

- **Default to prose first:** Prefer clear `How it works:` docstrings and `rich` demos; add a Mermaid diagram only
  when multi-step state transitions, branching logic, or invariants are hard to picture from text alone.
- **Good candidates:** Priority-queue relaxation loops (such as Dijkstra), graph state transitions, cycle or
  backtracking branches, and union-find or topological-sort updates.
- **Skip redundant diagrams:** Do not add diagrams for simple linear helpers, basic I/O, or trivial wrappers where a
  chart would just repeat the code line-by-line.
- **Keep diagrams compact:** Aim for roughly 5 to 12 nodes showing conceptual flow rather than low-level loop
  boilerplate, and run `mise run lint:md` after editing Markdown files.

---

## When to use Templates

- [**Module docstrings:**](../_template/module_docstring.txt) Use on every new algorithm or data-structure `.py` module
  in a flat topic folder so `scripts/generate_index.py` gets a clean first-line summary and readers get consistent
  complexity and edge cases.
- [**`README.md` entries:**](/_template/readme_entry.txt) Add a row to **Browse by Topic** only when creating a new topic
  directory or adding a major foundational file you want highlighted at the top level.
- [**`docs/conventions.md` entries:**](../_template/conventions_entry.txt) Add a bullet only when adopting a rule or
  convention that applies across the whole repository rather than a single algorithm.
- [**`docs/cheatsheet.md` entries:**](../_template/cheatsheet_entry.txt) Add a comparison row or rule block when choosing
  between algorithms or tracking coordinate/indexing rules across multiple modules.
- [**Per-topic guides (`docs/<topic>.md`):**](../_template/topic_guide.txt) Skip by default; add one only when a topic
  folder has several modules and needs side-by-side comparison prose beyond [`cheatsheet.md`](./cheatsheet.md)

---

## Navigation

- **Previous:** [Workflow & Tooling](workflow.md)
- **Next:** [Data Structure & Graph Cheatsheet ->](cheatsheet.md)
