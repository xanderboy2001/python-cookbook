"""Breadth-first search (BFS) graph traversal algorithms on 2D grids.

Provides level-order traversal utilities over `Grid` structures using
orthogonal cardinal directions, instrumented with `demo_log` for
step-by-step execution inspection.
"""

from collections import deque
from collections.abc import Hashable, Sequence

from rich.console import Console

from _shared import demo_log
from graphs import _examples
from graphs.representation import (
    CARDINAL_DELTAS,
    AdjacencyList,
    AdjacencyMatrix,
    Coord,
    Grid,
    print_adjacency_list,
    print_grid,
    print_traversal_tree,
)


def grid_traversal_bfs(grid: Grid, start: Coord) -> None:
    """Traverse a 2D grid in breadth-first order from a starting coordinate.

    Visits every reachable cell layer by layer using the four cardinal
    directions (`CARDINAL_DELTAS`), logging traversal phases at `info`,
    per-iteration queue/cell state at `debug`, and per-neighbor boundary
    or visited checks at `trace`.

    Args:
        grid: Two-dimensional grid structure to traverse.
        start: Zero-indexed `(row, col)` coordinate where traversal begins.
    """
    num_rows = len(grid)
    num_cols = len(grid[0]) if num_rows else 0
    demo_log.info(
        f"Starting BFS traversal on {num_rows}x{num_cols} grid from {start}",
        pause=True,
    )

    # Store indices of matrix cells
    queue: deque[Coord] = deque()

    # Declare a dictionary mapping each coordinate to a bool.
    # Represents whether coordinate has been visited.
    visited: dict[Coord, bool] = {
        (row, column): False
        for row in range(num_rows)
        for column in range(num_cols)
    }

    # Mark starting coord as visited and push it to queue
    queue.append(start)
    visited[start] = True
    demo_log.trace(f"Enqueued start cell {start} and marked as visited.")

    step = 0
    while queue:
        step += 1
        current_cell_coord = (
            queue.popleft()
        )  # Returns oldest cell (whatever was added BEFORE anything else)
        current_cell_x = current_cell_coord[0]
        current_cell_y = current_cell_coord[1]
        cell_value = grid[current_cell_x][current_cell_y]

        demo_log.debug(
            f"Step {step}: popped {cell_value} at {current_cell_coord} "
            f"(remaining queue: {list(queue)}",
            pause=True,
        )

        for direction in CARDINAL_DELTAS:
            direction_x = direction[0]
            direction_y = direction[1]

            neighbor: Coord = (
                current_cell_x + direction_x,
                current_cell_y + direction_y,
            )
            neighbor_x = neighbor[0]
            neighbor_y = neighbor[1]

            if (
                neighbor_x < 0
                or neighbor_x >= num_rows
                or neighbor_y < 0
                or neighbor_y >= num_cols
            ):
                demo_log.trace(
                    f"Skipping neighbor {neighbor} (delta {direction}): "
                    "out of bounds"
                )
                continue

            if visited[neighbor]:
                demo_log.trace(
                    f"Skipping neighbor {neighbor} (delta {direction}): "
                    "already visited"
                )
                continue

            queue.append(neighbor)
            visited[neighbor] = True
            demo_log.trace(
                f"Enqueued neighbor {grid[neighbor_x][neighbor_y]} at "
                f"{neighbor} (delta {direction})"
            )

    visited_count = sum(visited.values())
    demo_log.info(
        f"Completed BFS traversal: visited {visited_count}/"
        f"{num_rows * num_cols} cells in {step} stpes"
    )


def adjacency_list_traversal_bfs[V: Hashable](
    adj: AdjacencyList[V], start: V
) -> list[V]:
    """Traces an adjacency list graph in breadth-first order from `start`.

    Visits vertices layer by layer following outgoing neighbor lists in `adj`,
    using `visited` as a set and FIFO `deque` so arbitrary hashable vertices
    do not require a pre-allocated dense matrix or coordinate grid.

    Args:
        adj: Adjacency list mapping each vertex to its outgoing neighbors.
        start: Starting vertex for the breadth-first traversal.

    Returns:
        Vertices in the order they were popped and visited.
    """
    demo_log.info(
        "Starting BFS traversal on adjacency-list across "
        f"{len(adj)} vertices from {start!r}.",
        pause=True,
    )

    # Track visited vertices with set (unordered, unique list)
    # so each node enters the queue at most once.
    visited: set[V] = {start}

    # FIFO queue holds vertices in order of discovery.
    queue: deque[V] = deque([start])

    # Record final pop/visit order
    order: list[V] = []

    demo_log.trace(f"Enqueued start vertex {start!r} and marked as visited.")

    step = 0
    while queue:
        step += 1
        # Pop oldest vertex.
        current = queue.popleft()
        order.append(current)
        # Adj maps vertex to list of neighbors, so look for `current`'s
        # neighbors and return empty list if there are none.
        neighbors = adj.get(current, [])

        demo_log.debug(
            f"Step {step}: popped {current!r} "
            f"(visit=#{len(order)}, neighbors={len(neighbors)}, "
            f"queue={list(queue)}.",
            pause=True,
        )

        for neighbor in neighbors:
            # Skip neighbors we've already visited
            if neighbor in visited:
                demo_log.trace(
                    f"Skipping neighbor {neighbor!r} of {current!r}: "
                    "already visited"
                )
                continue

            # Mark visited so another frontier node can't re-queue it.
            visited.add(neighbor)
            queue.append(neighbor)
            demo_log.trace(f"Enqueued neighbor {neighbor!r} of {current!r}")

    demo_log.info(
        f"Completed adjacency-list BFS traversal: visited {len(order)} "
        f"node(s) in {step} steps."
    )
    return order


def adjacency_matrix_traversal_bfs[V: Hashable](
    vertices: Sequence[V], matrix: AdjacencyMatrix, start: V
) -> None:
    """Traverse an adjacency matrix graph in breadth-first order from `start`.

    Maps each vertex in `vertices` to its positional index `0..N-1` and treats
    and non-zero entry `matrix[row][col] != 0` as a directed edge from
    `vertices[row]` to `vertices[col]`.

    Args:
        vertices: Ordered sequence of vertex labels corresponding to matrix
            rows and columns.
        matrix: Square `N x N` matrix of edge indicators or weights.
        start: Starting vertex label; must be present in `vertices`.

    Raises:
        ValueError: If `start` is not found in `vertices`.
    """
    num_vertices = len(vertices)
    demo_log.info(
        f"Starting adjacency-matrix BFS on {num_vertices}x{num_vertices} "
        f"matrix from {start}",
        pause=True,
    )

    # Map each vertex label to its row/column index in `matrix`.
    index_of: dict[V, int] = {
        vertex: idx for idx, vertex in enumerate(vertices)
    }
    if start not in index_of:
        msg = f"Start vertex {start!r} not found in vertices"
        raise ValueError(msg)

    start_idx = index_of[start]
    # Use a fixed-size boolean list indexed by vertex position (`0..N-1`).
    visited: list[bool] = [False] * num_vertices
    visited[start_idx] = True
    # Store vertex indices in the queue to avoid repeated dict lookups.
    queue: deque[int] = deque([start_idx])
    demo_log.trace(
        f"Enqueued start vertex {start} (index {start_idx}) "
        "and marked as visited"
    )

    step = 0
    while queue:
        step += 1
        current_idx = queue.popleft()
        current_vertex = vertices[current_idx]
        row = matrix[current_idx]
        remaining_labels = [vertices[idx] for idx in queue]

        demo_log.debug(
            f"Step {step}: popped {current_vertex} (index {current_idx}) "
            f"(remaining queue: {remaining_labels})",
            pause=True,
        )

        # Scan every column in the current vertex's row to check outgoing edges
        for neighbor_idx, weight in enumerate(row):
            neighbor_vertex = vertices[neighbor_idx]

            # A zero entry indicates no edge from `current_vertex` to
            # `neighbor_vertex`.
            if weight == 0:
                demo_log.trace(
                    f"Skipping column {neighbor_idx} ({neighbor_vertex}): "
                    "no edge (weight 0)"
                )
                continue

            if visited[neighbor_idx]:
                demo_log.trace(
                    f"Skipping edge {current_vertex} -> {neighbor_vertex} "
                    f"(weight {weight}): already visited"
                )
                continue

            visited[neighbor_idx] = True
            queue.append(neighbor_idx)
            demo_log.trace(
                f"Enqueued {neighbor_vertex} (index {neighbor_idx}) via edge "
                f"from {current_vertex} (weight {weight})"
            )

    visited_count = sum(visited)
    demo_log.info(
        f"Completed adjacency-matrix BFS: visited {visited_count}/"
        f"{num_vertices} vertex/vertices in {step} step(s)"
    )


def _main() -> None:
    grid: Grid = _examples.SMALL_GRID
    adj_list: AdjacencyList[Coord] = _examples.SMALL_ADJ
    vertices, adj_matrix = _examples.SMALL_MATRIX
    start: Coord = (0, 0)

    console = Console()
    print_grid(grid, console)

    grid_traversal_bfs(grid=grid, start=start)
    print_adjacency_list(adj_list, console)
    adj_list_order = adjacency_list_traversal_bfs(adj=adj_list, start=start)
    print_traversal_tree(
        adj_list, start, adj_list_order, title="BFS", console=console
    )
    adjacency_matrix_traversal_bfs(
        vertices=vertices, matrix=adj_matrix, start=start
    )


if __name__ == "__main__":
    _main()
