"""Breadth-first search (BFS) graph traversal algorithms on 2D grids.

Provides level-order traversal utilities over `Grid` structures using
orthogonal cardinal directions, instrumented with `demo_log` for
step-by-step execution inspection.
"""

from collections import deque

from rich.console import Console

from _shared import demo_log
from graphs import _grids
from graphs.representation import CARDINAL_DELTAS, Coord, Grid, print_grid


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


def _main() -> None:
    grid = _grids.SMALL_GRID
    console = Console()
    print_grid(grid, console)
    grid_traversal_bfs(grid=grid, start=(0, 0))


if __name__ == "__main__":
    _main()
