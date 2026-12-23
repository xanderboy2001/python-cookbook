# Data Structure & Graph Cheatsheet

[Home](/README.md) · [Full Index](INDEX.md) · [Concepts](/docs/concepts/README.md) · [Workflow](docs/workflow.md) ·
[Conventions](docs/conventions.md) · [Cheatsheet](docs/cheatsheet.md)
Quick reference for choosing grid, adjacency list, and adjacency matrix representations.

---

## Choosing a Representation

| Representation | Best For | Key Trade-off |
| --- | --- | --- |
| **2D Grid (`list[list[str]]`)** | Spatial layouts, maps, ASCII/character grids, coordinate movement | Easy coordinate indexing `(r, c)`, but not a general graph without neighbor rules |
| **Adjacency List (`dict[V, list[V]]`)** | Sparse graphs, grids with walls/obstacles, BFS/DFS traversal | Fast neighbor iteration; uses memory proportional to vertices plus edges |
| **Adjacency Matrix (`list[list[int]]`)** | Dense graphs, small vertex counts, fast `O(1)` edge existence lookup | `O(V^2)` memory even when the graph has few edges |

---

## Grid Coordinate Rules

- Coordinates are `(row, col)` pairs with `(0, 0)` in the top-left corner.
- Row index `r` spans `0 <= r < num_rows`; column index `c` spans `0 <= c < num_cols`.
- 4-way cardinal neighbors use `(-1, 0)` (up), `(1, 0)` (down), `(0, -1)` (left), and `(0, 1)` (right).
- Keying adjacency lists by `(row, col)` avoids key collisions when multiple cells share the same character.

---

## Navigation

- **Previous:** [Coding Conventions](conventions.md)
- **Catalog:** [Full Function & Module Index →](../INDEX.md)
