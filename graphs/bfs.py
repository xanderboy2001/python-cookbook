"""Breadth-first search (BFS) graph traversal for grids and graphs.

Meta:
    Topic: graphs
    Pattern: traversal
    Complexity: Time O(V + E), Space O(V)
    Stability: core-copyable

Summary:
    Implements level-order BFS over 2D coordinate grids, adjacency lists, and
    adjacency matrices. Core functions remain self-contained with optional
    event hooks; demo wrappers emit verbose `info`, `debug`, and `trace` logs.

Complexity:
    Time: O(R x C) for grids; O(V + E) for adjacency lists; O(V^2) for matrices
    Space: O(R x C) or O(V) for visited tracking, queue, and visit order

When to use:
    - Shortest paths in unweighted graphs or uniform-cost grids.
    - Prefer DFS when exploring deep paths or enumerating components lazily.

Invariants:
    - Vertices are marked visited when enqueued so each enters the queue once.
    - Grid coordinates use zero-indexed `(row, col)` order with `(0, 0)`
      top-left.

Edge cases:
    - Empty grids, out-of-bounds or missing start vertices, disconnected
      components, and isolated nodes with no outgoing edges.

Adapting:
    - Extend `_CARDINAL_DELTAS` with diagonal offsets for 8-way grid movement.
    - Pass a `blocked` filter or wall check before enqueueing grid neighbors.

Usage:
    mise run play:trace graphs/bfs.py
"""

from collections import deque
from collections.abc import Hashable, Sequence

from rich.console import Console

from _shared import demo_log
from graphs import _examples
from graphs.representation import (
    print_adjacency_list,
    print_adjacency_matrix,
    print_grid,
    print_traversal_tree,
)

# --- Copy-pasteable core types & algorithms ---

type Coord = tuple[int, int]
type Grid = list[list[str]]
type AdjacencyList[V: Hashable] = dict[V, list[V]]
type AdjacencyMatrix = list[list[int]]

_CARDINAL_DELTAS: tuple[Coord, ...] = ((-1, 0), (1, 0), (0, -1), (0, 1))


def grid_traversal_bfs(grid: Grid, start: Coord) -> list[Coord]:
    """Traverse a 2D grid in breadth-first order from `start`.

    Meta:
        Kind: core
        Target: grid

    Complexity:
        Time: O(R x C)
        Space: O(R x C)

    Args:
        grid: Two-dimensional grid of cells.
        start: Zero-indexed `(row, col)` starting coordinate.

    Returns:
        Visited coordinates in BFS pop order.

    Raises:
        ValueError: If `grid` is empty or `start` is out of bounds.
    """
    num_rows = len(grid)
    num_cols = len(grid[0]) if num_rows else 0
    sr, sc = start
    if not (0 <= sr < num_rows and 0 <= sc < num_cols):
        msg = f"Start coordinate {start!r} is out of bounds."
        raise ValueError(msg)

    visited: set[Coord] = {start}
    queue: deque[Coord] = deque([start])
    order: list[Coord] = []

    while queue:
        row, col = queue.popleft()
        order.append((row, col))
        for dr, dc in _CARDINAL_DELTAS:
            nr, nc = row + dr, col + dc
            if not (0 <= nr < num_rows and 0 <= nc < num_cols):
                continue
            neighbor = (nr, nc)
            if neighbor in visited:
                continue
            visited.add(neighbor)
            queue.append(neighbor)

    return order


def adjacency_list_traversal_bfs[V: Hashable](
    adj: AdjacencyList[V], start: V
) -> list[V]:
    """Traverse an adjacency list in breadth-first order from `start`.

    Meta:
        Kind: core
        Target: adjacency-list

    Complexity:
        Time: O(V + E)
        Space: O(V)

    Args:
        adj: Adjacency list mapping each vertex to outgoing neighbors.
        start: Starting vertex.

    Returns:
        Vertices in BFS pop order.
    """
    visited: set[V] = {start}
    queue: deque[V] = deque([start])
    order: list[V] = []

    while queue:
        current = queue.popleft()
        order.append(current)
        for neighbor in adj.get(current, []):
            if neighbor in visited:
                continue
            visited.add(neighbor)
            queue.append(neighbor)

    return order


def adjacency_matrix_traversal_bfs[V: Hashable](
    vertices: Sequence[V], matrix: AdjacencyMatrix, start: V
) -> list[V]:
    """Traverse an adjacency matrix graph in BFS order from `start`.

    Meta:
        Kind: core
        Target: adjacency-matrix

    Complexity:
        Time: O(V^2)
        Space: O(V)

    Args:
        vertices: Ordered vertex labels matching matrix rows/columns.
        matrix: Square `N x N` matrix where non-zero entries denote edges.
        start: Starting vertex label.

    Returns:
        Vertices in BFS pop order.

    Raises:
        ValueError: If `start` is not in `vertices`.
    """
    num_vertices = len(vertices)
    index_of: dict[V, int] = {
        vertex: idx for idx, vertex in enumerate(vertices)
    }
    if start not in index_of:
        msg = f"Start vertex {start!r} not found in vertices."
        raise ValueError(msg)

    start_idx = index_of[start]
    visited: list[bool] = [False] * num_vertices
    visited[start_idx] = True
    queue: deque[int] = deque([start_idx])
    order: list[V] = []

    while queue:
        current_idx = queue.popleft()
        order.append(vertices[current_idx])
        for neighbor_idx, weight in enumerate(matrix[current_idx]):
            if weight == 0 or visited[neighbor_idx]:
                continue
            visited[neighbor_idx] = True
            queue.append(neighbor_idx)

    return order


# --- Demo / instrumentation layer ---


def _grid_traversal_bfs_demo(grid: Grid, start: Coord) -> list[Coord]:
    """Run grid BFS with verbose logging."""
    num_rows = len(grid)
    num_cols = len(grid[0]) if num_rows else 0
    sr, sc = start
    if not (0 <= sr < num_rows and 0 <= sc < num_cols):
        msg = f"Start coordinate {start!r} is out of bounds."
        raise ValueError(msg)

    demo_log.info(
        f"Starting BFS traversal on {num_rows}x{num_cols} grid from {start}.",
        pause=True,
    )

    visited: set[Coord] = {start}
    queue: deque[Coord] = deque([start])
    order: list[Coord] = []
    demo_log.trace(
        f"Initialized visited={sorted(visited)} and queue={list(queue)}."
    )

    step = 0
    while queue:
        step += 1
        row, col = queue.popleft()
        current: Coord = (row, col)
        order.append(current)
        demo_log.debug(
            f"Step {step}: popped {grid[row][col]!r} at {current} "
            f"(queue={list(queue)}, visited={len(visited)}).",
            pause=True,
        )

        for dr, dc in _CARDINAL_DELTAS:
            nr, nc = row + dr, col + dc
            neighbor: Coord = (nr, nc)
            demo_log.trace(
                f"Step {step}: inspecting delta {(dr, dc)} -> {neighbor} "
                f"from {current}."
            )
            if not (0 <= nr < num_rows and 0 <= nc < num_cols):
                demo_log.trace(
                    f"Step {step}: skipping {neighbor}: out of bounds."
                )
                continue
            if neighbor in visited:
                demo_log.trace(
                    f"Step {step}: skipping {grid[nr][nc]!r} at {neighbor}: "
                    "already visited."
                )
                continue
            visited.add(neighbor)
            queue.append(neighbor)
            demo_log.debug(
                f"Step {step}: enqueued {grid[nr][nc]!r} at {neighbor} "
                f"(queue={list(queue)})."
            )

    demo_log.info(
        f"Completed grid BFS: visited {len(order)}/{num_rows * num_cols} "
        f"cells in {step} step(s)."
    )
    return order


def _adjacency_list_traversal_bfs_demo[V: Hashable](
    adj: AdjacencyList[V], start: V
) -> list[V]:
    demo_log.info(
        f"Starting adjacency-list BFS across {len(adj)} vertex/vertices "
        f"from {start!r}.",
        pause=True,
    )

    visited: set[V] = {start}
    queue: deque[V] = deque([start])
    order: list[V] = []
    demo_log.trace(
        f"Initialized visited={visited!r} and queue={list(queue)!r}."
    )

    step = 0
    while queue:
        step += 1
        current = queue.popleft()
        order.append(current)
        neighbors = adj.get(current, [])
        demo_log.debug(
            f"Step {step}: popped {current!r} (neighbors={len(neighbors)}, "
            f"queue={list(queue)!r}, visited={len(visited)}).",
            pause=True,
        )

        for neighbor in neighbors:
            demo_log.trace(
                f"Step {step}: inspecting edge {current!r} -> {neighbor!r}."
            )
            if neighbor in visited:
                demo_log.trace(
                    f"Step {step}: skipping {neighbor!r}: already visited."
                )
                continue
            visited.add(neighbor)
            queue.append(neighbor)
            demo_log.debug(
                f"Step {step}: enqueued {neighbor!r} (queue={list(queue)!r})."
            )

    demo_log.info(
        f"Completed adjacency-list BFS: visited {len(order)} "
        f"vertex/vertices in {step} step(s)."
    )
    return order


def _adjacency_matrix_traversal_bfs_demo[V: Hashable](
    vertices: Sequence[V], matrix: AdjacencyMatrix, start: V
) -> list[V]:
    num_vertices = len(vertices)
    index_of: dict[V, int] = {
        vertex: idx for idx, vertex in enumerate(vertices)
    }
    if start not in index_of:
        msg = f"Start vertex {start!r} not found in vertices."
        raise ValueError(msg)

    demo_log.info(
        f"Starting adjacency-matrix BFS on {num_vertices}x{num_vertices} "
        f"matrix from {start!r}.",
        pause=True,
    )

    start_idx = index_of[start]
    visited: list[bool] = [False] * num_vertices
    visited[start_idx] = True
    queue: deque[int] = deque([start_idx])
    order: list[V] = []
    demo_log.trace(
        f"Initialized start_idx={start_idx} ({start!r}) and "
        f"queue={[vertices[i] for i in queue]!r}."
    )

    step = 0
    while queue:
        step += 1
        current_idx = queue.popleft()
        current_vertex = vertices[current_idx]
        order.append(current_vertex)
        row = matrix[current_idx]
        demo_log.debug(
            f"Step {step}: popped {current_vertex!r} (idx={current_idx}, "
            f"queue={[vertices[i] for i in queue]!r}, "
            f"visited={sum(visited)}).",
            pause=True,
        )

        for neighbor_idx, weight in enumerate(row):
            neighbor_vertex = vertices[neighbor_idx]
            demo_log.trace(
                f"Step {step}: inspecting matrix[{current_idx}]"
                f"[{neighbor_idx}] ({current_vertex!r} -> "
                f"{neighbor_vertex!r}, weight={weight})."
            )
            if weight == 0:
                demo_log.trace(
                    f"Step {step}: skipping col {neighbor_idx} "
                    f"({neighbor_vertex!r}): no edge."
                )
                continue
            if visited[neighbor_idx]:
                demo_log.trace(
                    f"Step {step}: skipping {neighbor_vertex!r}: "
                    "already visited."
                )
                continue
            visited[neighbor_idx] = True
            queue.append(neighbor_idx)
            demo_log.debug(
                f"Step {step}: enqueued {neighbor_vertex!r} "
                f"(idx={neighbor_idx}, weight={weight}, "
                f"queue={[vertices[i] for i in queue]!r})."
            )
    demo_log.info(
        f"Completed adjacency-matrix BFS: visited {len(order)}/"
        f"{num_vertices} vertex/vertices in {step} step(s)."
    )
    return order


def _main() -> None:
    """Run the BFS demo and print graph representations with Rich."""
    grid: Grid = _examples.SMALL_GRID
    adj_list: AdjacencyList[Coord] = _examples.SMALL_ADJ
    vertices, adj_matrix = _examples.SMALL_MATRIX
    start: Coord = (0, 0)
    console = Console()

    print_grid(grid, console)
    grid_order = _grid_traversal_bfs_demo(grid=grid, start=start)
    assert grid_order == grid_traversal_bfs(grid, start)
    console.print({"grid_bfs_order": grid_order})

    print_adjacency_list(adj_list, console)
    adj_list_order = _adjacency_list_traversal_bfs_demo(adj_list, start)
    assert adj_list_order == adjacency_list_traversal_bfs(adj_list, start)
    print_traversal_tree(
        adj_list, start, adj_list_order, title="BFS", console=console
    )

    print_adjacency_matrix(vertices, adj_matrix, console)
    matrix_order = _adjacency_matrix_traversal_bfs_demo(
        vertices, adj_matrix, start
    )
    assert matrix_order == adjacency_matrix_traversal_bfs(
        vertices, adj_matrix, start
    )
    console.print({"matrix_bfs_order": matrix_order})


if __name__ == "__main__":
    _main()
