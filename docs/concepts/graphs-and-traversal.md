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

### Adjacency List

A collection of lists or hash maps where each node points to its neighbors. Highly efficient for sparse graphs
(where most nodes have few connections).

```mermaid
graph TD
  A --> B
  A --> C
  B --> D
  B --> E
  C --> F
  C --> G
  D --> H
  G --> I
```

```python
adjacencyList: dict[str, list[str]] = {
  "A": ["B", "C"],
  "B": ["D", "E"],
  "C": ["F", "G"],
  "D": ["H"],
  "G": ["I"]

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
    [0, 0, 0, 1, 1, 0, 0, 0, 0],  # B
    [0, 0, 0, 0, 0, 1, 1, 0, 0],  # C
    [0, 0, 0, 0, 0, 0, 0, 1, 0],  # D
    [0, 0, 0, 0, 0, 0, 0, 0, 0],  # E
    [0, 0, 0, 0, 0, 0, 0, 0, 0],  # F
    [0, 0, 0, 0, 0, 0, 0, 0, 1],  # G
    [0, 0, 0, 0, 0, 0, 0, 0, 0],  # H
    [0, 0, 0, 0, 0, 0, 0, 0, 0],  # I
]
```

| | A | B | C | D | E | F | G | H | I |
| --- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| **A** | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| **B** | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| **C** | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 |
| **D** | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| **E** | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **F** | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **G** | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| **H** | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **I** | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

### Implicit Grid

An **implicit 2D/N-D array** stores cells without explicit pointers or edges, because each neighbor's position can be
calculated. True arrays use one contiguous block of memory, which is memory-efficient and cache-friendly. A Python
list of lists is convenient, but is not one contiguous block.

Nested lists are indexed `grid[row][col]`, which is `grid[y][x]` in coordinate terms. Indices start at 0.

| | Col 0 | Col 1 | Col 2 |
| --- | :-: | :-: | :-: |
| **Row 0** | A | B | C |
| **Row 1** | D | E | F |
| **Row 2** | G | H | I |

Neighbors are found with directional deltas and a boundary check. Add the four diagonals for 8-way movement.

```python
grid: list[list[str]] = [
    ["A", "B", "C"],
    ["D", "E", "F"],
    ["G", "H", "I"],
]

DELTAS: tuple[tuple[int, int], ...] = ((-1, 0), (1, 0), (0, -1), (0, 1))

def neighbors(row: int, col: int) -> list[str]:
    return [
        grid[row + dr][col + dc]
        for dr, dc in DELTAS
        if 0 <= row + dr < len(grid) and 0 <= col + dc < len(grid[0])
    ]

print(neighbors(1, 1)) # ['B', 'H', 'D', 'F']
```

### Hierarchical Grids

Quadtrees (2D) and octrees (3D) adapt their resolution, condensing uniform regions while preserving spatial indexing.
They are usually build as trees of nodes rather than a single flat array.

### Representation Comparison

| Representation | Best For | Memory Profile | Edge Lookup | Notes |
| --------------- | --------------- | --------------- | --------------- | --------------- |
| Implicit Grid | Spatial layouts, maps, game boards, dense uniform grids | $O(R \times C)$ cells ($O(N)$ for $N$ cells in N dimensions); cache-friendly in true arrays | $O(1)$ by coordinates; neighbors via directional deltas + bounds checks | No explicit edge storage; awkward for arbitrary non-grid links or huge sparse spaces |
| Adjacency List | Sparse graphs, trees, dynamic edge updates, neighbor iteration | $O(V + E)$ | $O(deg(u))$ (or $O(1)$ average with nested sets/dicts) | Best default for general graphs; easy to iterate outgoing neighbors |
| Adjacency Matrix | Dense graphs, small fixed vertex sets, matrix/graph algorithms | $O(V^2)$ | $O(1)$ | Simple symmetric check for undirected graphs; heavy memory as $V$ grows |

---

## Graph Traversal Algorithms

The examples below start at `A` and use the [adjacency list](#adjacency-list) graph, visiting neighbors in list order.

### Breadth-First Search (BFS)

BFS explores the graph level by level, visiting each node at distance *k* from the start before any node at distance
*k* + 1. It uses a queue, and marks nodes as visited when they are enqueued so that none is added twice. In an
unweighted graph, it finds the path with the fewest edges.

The numbers show the visit order.

```mermaid
graph TD
  A["A (1)"] --> B["B (2)"]
  A --> C["C (3)"]
  B --> D["D (4)"]
  B --> E["E (5)"]
  C --> F["F (6)"]
  C --> G["G (7)"]
  D --> H["H (8)"]
  G --> I["I (9)"]
```

| Step | Dequeued | Enqueued | Queue after step | Visited after step |
| :-: | :-: | --- | --- | --- |
| 0 | | A | A | A |
| 1 | A | B, C | B, C | A, B, C |
| 2 | B | D, E | C, D, E | A, B, C, D, E |
| 3 | C | F, G | D, E, F, G | A, B, C, D, E, F, G |
| 4 | D | H | E, F, G, H | A, B, C, D, E, F, G, H |
| 5 | E | | F, G, H | A, B, C, D, E, F, G, H |
| 6 | F | | G, H | A, B, C, D, E, F, G, H |
| 7 | G | I | H, I | A, B, C, D, E, F, G, H, I |
| 8 | H | | I | A, B, C, D, E, F, G, H, I |
| 9 | I | | | A, B, C, D, E, F, G, H, I |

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

**Use it for:** shortest paths in unweighted graphs and nearest-neighbor searches.

Reusable implementation: [bfs.py](../../graphs/bfs.py)

### Depth-First Search (DFS)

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

### Dijkstra's Algorithm

Dijkstra finds the shortest distance from one start vertex to every reachable vertex in a weighted graph. It keeps
the best distance found so far to each vertex, and always settles the closest unsettled one next. It then *relaxes*
that vertex's edges, updating any neighbor that is now cheaper to reach. Edge weights must not be negative, because a
settled distance is never revisited.

```mermaid
graph LR
  A -->|4| B
  A -->|1| C
  C -->|2| B
  B -->|1| D
  C -->|5| D
```

| Step | Popped | Distances after step | Heap after step |
| :-: | :-: | --- | --- |
| 0 | | A=0 | (0, A) |
| 1 | (0, A) | A=0, B=4, C=1 | (1, C), (4, B) |
| 2 | (1, C) | A=0, B=3, C=1, D=6 | (3, B), (4, B), (6, D) |
| 3 | (3, B) | A=0, B=3, C=1, D=4 | (4, B), (4, D), (6, D) |
| 4 | (4, B), stale | *unchanged* | (4, D), (6, D) |
| 5 | (4, D) | *unchanged* | (6, D) |
| 6 | (6, D), *stale* | *unchanged* | *empty* |

**Use it for:** cheapest routes, such as road distances or network link costs.

Reusable Implementation: [dijkstra.py](../../graphs/dijkstra.py)

### Algorithms Comparison

| Algorithm | Data Structure | Traversal Order | Memory Characteristics | Typical Use Cases |
| --- | --- | --- | --- | --- |
| BFS | Queue (`collections.deque`) | Level-order (breadth-first) | $O(V)$ for `visited` + queue; widest frontier uses the most memory | Shortest path in unweighted graphs, nearest neighbor search |
| DFS | Call stack or explicit stack | Branch-first (depth-first) | $O(V)$ for `visited` + recursion/stack depth; deep paths can risk recursion limits | Cycle detection, topological sort, connected components, backtracking |
| Dijkstra | Priority queue (`heapq`) | Closest vertex first | $O(V + E)$ for distances and heap | Shortest paths with non-negative weights, routing |

## See Also

- [Concepts Index](./README.md)
- [Docs Home](/README.md)
