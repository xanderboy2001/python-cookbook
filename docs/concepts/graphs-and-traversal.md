---
title: Graphs, Representations, and Traversal
summary: Core concepts distinguishing graphs, grids, memory representations, and traversal.
section: concepts
tags:
  - graphs
  - traversal
  - data-structures
---

# Graphs, Representations, and Traversal

## Core Concepts

### Graphs

A collection of **nodes** *(vertices)* that are connected to other **nodes** along **edges**.

- **Node (Vertex):** Point within a graph.
- **Edge:** Connection or relationship between **nodes**.

### Grids

A specialized form of a **graph** where elements are arranged in a geometric pattern (typically a *2D rectangle* or *3D
rectangular prism*).
Grids are fundamentally *spatial*. Every **cell** has a fixed position relative to every other **cell**. Positions are
defined with coordinates.

- **Cell:** Discrete units making up a **grid**.

## Representations

How these concepts are implemented in memory and algorithms differs significantly:

```mermaid
flowchart LR
  subgraph Concept
    G[Graph]
  end

  subgraph Topology
    GT[General Topology]
    GR[Grid Topology]
  end

  subgraph Representation
    AL[Adjacency List]
    AM[Adjacency Matrix]
    IA[Implicit 2D/ND Array]
    HG[Hierarchical Grids]
  end

  G --> GT
  G --> GR
  GT --> AL
  GT --> AM
  GR --> IA
  GR --> HG
```

### Implicit Grid

- **Implicit 2D/ND Array (Matrix):** A contiguous block of memory where position $(x, y)$ can be calculated
  mathematically without storing explicit pointers or edges. This makes grids exceptionally memory-efficient and
  cache-friendly for spatial computations.
- **Hierarchical Grids (e.g., Quadtrees / Octrees):** Used when resolution needs to be adaptive, condensing uniform
  regions while preserving grid-like indexing.

<!-- Coordinate-based 2D/N-D array, directional deltas (4-way / 8-way), boundary checks, and when to use it. -->

| | Col 1 | Col 2 | Col 3 |
| --- | :-: | :-: | :-: |
| **Row 1** | A | B | C |
| **Row 2** | D | E | F |
| **Row 3** | G | H | I |

| | Col 1 | Col 2 |
| --- | :-: | :-: |
| **Row 1** | A | B |
| **Row 2** | C | D |
| **Row 3** | E | F |
| **Row 4** | G | H |

| | Col 1 | Col 2 | Col 3 |
| --- | :--: | :--: | :--: |
| **Row 1** | A | B | C |
| **Row 2** | D | E | F |

```python
three_by_three: list[list[str]] = [
  ["A", "B", "C"],
  ["D", "E", "F"],
  ["G", "H", "I"],
]

four_by_three: list[list[str]] = [
  ["A", "B"],
  ["C", "D"],
  ["E", "F"],
  ["G", "H"],
]

two_by_three: list[list[str]] = [
  ["A", "B", "C"],
  ["D", "E", "F"],
]
```

### Adjacency List

A collection of lists or hash maps where each node points to its neighbors. Highly efficient for sparse graphs
(where most nodes have few connections).

```mermaid
graph TD
  A --- B
  A --- C
  B --- D
  B --- E
  C --- F
  C --- G
  D --- H
  G --- I

```

```python
adjacencyList: dict[str, list[str]] = {
  "A": ["B", "C"],
  "B": ["A", "D", "E"],
  "C": ["A", "F", "G"],
  "D": ["B", "H"],
  "E": ["B"],
  "F": ["C"],
  "G": ["C", "I"],
  "H": ["D"],
  "I": ["G"],
}
```

### Adjacency Matrix

A 2D array of size $V \times V$ indicating whether pairs of nodes are connected.

<!-- $V \times V$ table/array, edge-lookup vs. space tradeoff for dense graphs. -->

```python
nodes: list[str] = ["A", "B", "C", "D", "E", "F", "G", "H", "I"]
node_to_index: dict[str, int] = {node: i for i, node in enumerate(nodes)}

adjacency_matrix: list[list[int]] = [
    #  A  B  C  D  E  F  G  H  I
    [0, 1, 1, 0, 0, 0, 0, 0, 0],  # A
    [1, 0, 0, 1, 1, 0, 0, 0, 0],  # B
    [1, 0, 0, 0, 0, 1, 1, 0, 0],  # C
    [0, 1, 0, 0, 0, 0, 0, 1, 0],  # D
    [0, 1, 0, 0, 0, 0, 0, 0, 0],  # E
    [0, 0, 1, 0, 0, 0, 0, 0, 0],  # F
    [0, 0, 1, 0, 0, 0, 0, 0, 1],  # G
    [0, 0, 0, 1, 0, 0, 0, 0, 0],  # H
    [0, 0, 0, 0, 0, 0, 1, 0, 0],  # I
]
```

| | A | B | C | D | E | F | G | H | I |
| --- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| **A** | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| **B** | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| **C** | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 |
| **D** | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| **E** | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **F** | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| **G** | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| **H** | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| **I** | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |

### Representation Comparison

| Representation | Best For | Memory Profile | Edge Lookup | Notes |
| --------------- | --------------- | --------------- | --------------- | --------------- |
| Implicit Grid | Spatial layouts, maps, game boards, dense uniform grids | $O(R * C)$ (or $O(N)$ for $N-D$) contiguous cells; very cache-friendly | $O(1)$ by coordinates; neighbors via directional deltas + bounds checks | No explicit edge storage; awkward for arbitrary non-grid links or huge sparse spaces |
| Adjacency List | Sparse graphs, trees, dynamic edge updates, neighbor iteration | $O(V + E)$ | $O(deg(u))$ (or $O(1)$ average with nested sets/dicts) | Best default for general graphs; easy to iterate outgoing neighbors |
| Adjacency Matrix | Dense graphs, small fixed vertex sets, matrix/graph algorithms | $O(V^2)$ | $O(1)$ | Simple symmetric check for undirected graphs; heavy memory as $V$ grows |

---

## Graph Traversal Algorithms

### Breadth-First Search (BFS)

<!-- Queue-based level-order exploration, shortest-path property in unweigted graphs, and visited set handling. -->

```mermaid
flowchart TD
  L0["Level 0: A"] --> L1["Level 1: B, C"]
  L1 --> L2["Level 2: D, E, F, G"]
  L2 --> L3["Level 3: H, I"]
```

```python
from collections import deque

def bfs(graph: dict[str, list[str]], start: str) -> list[str]:
  visited: set[str] = {start}
  queue: deque[str] = deque([start])
  order: list[str] = []

  while queue:
    node = queue.popleft()
    order.append(node)
    for neighbor in graph.get(node, []):
      if neighbor not in visited:
        visited.add(neighbor)
        queue.append(neighbor)

  return order
```

Reusable Implementation: [bfs.py](../../graphs/bfs.py)

### Depth-first Search (DFS)

```mermaid
flowchart TD
  A["A (1)"] --> B["B (2)"]
  B --> D["D (3)"]
  D --> H["H (4)"]
  B --> E["E (5)"]
  A --> C["C (6)"]
  C --> F["F (7)"]
  C --> G["G (8)"]
  G --> I["I (9)"]
```

```python
def dfs(graph: dict[str, list[str]], start: str) -> list[str]:
  visited: set[str] = set()
  order: list[str] = []

  def walk(node: str) -> None:
    visited.add(node)
    order.append(node)
    for neighbor in graph.get(node, []):
      if neighbor not in visited:
        walk(neighbor)

  walk(start)
  return order
```

Reusable Implementation: [dfs.py](../../graphs/dfs.py)

### BFS vs. DFS Comparison

| Algorithm | Data Structure | Traversal Order | Memory Characteristics | Typical Use Cases |
| --- | --- | --- | --- | --- |
| BFS | Queue (`collections.deque`) | Level-order (breadth-first) | $O(V)$ for `visited` + queue; widest frontier uses the most memory | Shortest path in unweigted graphs, nearest neighbor search |
| DFS | Call stack or explicit stack | Brand-first (depth-first) | $O(V)$ for `visited` + recursion/stack depth; deep paths can risk recursion limits | Cycle detection, topological sort, connected components, backtracking |

## See Also

- [Concepts Index](./README.md)
- [Docs Home](/README.md)
