## Project Context: Personal Python Algorithms Cookbook

### Purpose & Philosophy

This repository is a personal reference cookbook of self-contained, readable Python implementations for algorithms and
data structures—not an importable third-party library or monolithic package.

The goal is **understanding, quick lookup, and adaptation**: when starting a new project, I want to open a single file,
quickly grasp the mechanics and trade-offs, run it standalone, and adapt the pattern into that project's own data
structures and conventions.

### Structural Rules

- **Self-contained files:** Each `.py` file should be readable and runnable on its own without requiring cross-module
  imports from deep directory trees.
- **Topic-based organization:** Files are grouped into flat topic directories (e.g., `search/`, `structures/`,
  `graphs/`, `dp/`) with clear, descriptive filenames that distinguish variants (e.g., `bfs_graph.py` vs. `bfs_grid.py`).
- **Built-in runnable demo:** Include a small `if __name__ == "__main__":` block with a clear sample input and output so
  the file can be executed directly as a sanity check.

### Code & Documentation Style

- **Idiomatic, modern Python:** Write clean, well-typed, readable Python that favors clarity over clever one-liners.
- **Actionable comments & docstrings:**
  - Open each module with a brief summary of **how the algorithm works**, its **core invariant or assumptions**
    (e.g., unweighted edges, admissible heuristics), **time/space complexity**, and **key failure modes or edge cases**.
  - Include concise notes on **how to adapt** the pattern (e.g., swapping data structures for priority queues,
    customizing neighbor generation, or handling weighted edges).
- **Avoid over-engineering:** Do not wrap simple reference algorithms in unnecessary abstract base classes, factory
  patterns, or heavy framework boilerplate unless a variant specifically calls for it.

### How to Assist Me in This Repo

- When I ask for an algorithm or data structure, provide a clean, self-contained reference file following the
  conventions above.
- Highlight the differences when data shapes change (such as adjacency lists vs. 2D grids) rather than hiding everything
  behind heavy abstractions.
- Point out common pitfalls, edge cases, and subtle bugs (e.g., missing visited checks, cycle handling, heuristic
  admissibility) so the mechanics stay clear when I revisit the file later.
