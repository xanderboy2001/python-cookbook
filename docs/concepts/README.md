---
title: Concepts
summary: Index of language-light guides to the ideas behind the cookbook modules.
section: concepts
---

# Concepts

[Home](/README.md) · [Full Index](INDEX.md) · [Concepts](/docs/concepts/README.md) · [Workflow](docs/workflow.md) ·
[Conventions](docs/conventions.md) · [Cheatsheet](docs/cheatsheet.md)

Background reading for the cookbook. These guides explain what a data structure or algorithm is, how it can be
represented, and when to choose it. The runnable implementations live in the topic directories.

---

## Guides

| Guide | Covers | Related Code |
| --- | --- | --- |
| [Graphs, Representations, and Traversal](/docs/concepts/graphs-and-traversal.md) | Graphs, grids, adjaceny list and matrices, BFS, DFS | [`graphs`](../../graphs/) |

---

## Where Content Belongs

| Content | Location |
| --- | --- |
| Explanations, diagrams, and side-by-side comparisons of ideas | `docs/concepts/` |
| Quick lookup tables and indexing rules | [`docs/cheatsheet.md`](/docs/cheatsheet.md) |
| Self-contained, runnable implementations | Topic directories, such as `graphs/` |
| Repository-wide style and documentation rules | [`docs/conventions.md`](/docs/conventions.md) |

---

## Adding a Guide

1. Create a kebab-case Markdown file in this folder, such as `graphs-and-traversal.md`.
2. Add front matter with `title`, `summary`, `section: concepts`, and `tags`.
3. Explain the idea first, using short snippets and linking to the full implementation instead of duplicating it.
4. Add a Mermaid diagram only when the idea is hard to picture from prose alone.
5. End with a **See Also** section that links back to this index.
6. Add a row to the **Guides** table above.
7. Run `mise run lint:md` before committing.

---

## Navigation

- **Home:** [Docs Home](../../README.md)
- **Reference:** [Data Structure & Graph Cheatsheet](/docs/cheatsheet.md)
