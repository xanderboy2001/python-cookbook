"""Convert a character grid into adjacency list and matrix representations.

How it works:
    Parses a newline-delimited string into a 2D character grid, then builds
    an adjacency list (mapping each passable cell to its neighboring cells)
    and an adjacency matrix (an N x N 0/1 table indexed by cell order),
    printing each structure with Rich.

Invariant / assumptions:
    - Non-empty rows in the input grid are rectangular (same column count).
    - Coordinates are (row, col) tuples with (0, 0) at the top-left.
    - Orthogonal neighbors use 4-way cardinal movement (up, down, left, right).

Failure modes / edge cases:
    - Empty input or all-blocked cells produce empty structures cleanly.
    - Duplicate cell labels (such as repeated "." or "#") would collide if
      used directly as dict keys, so (row, col) coordinates are used as keys.

Adapting:
    - Add diagonal offsets to CARDINAL_DELTAS if 8-way movement is needed.
    - Store edge weights (int or float) instead of 1 in the matrix for
      weighted grids.
"""

from collections.abc import Hashable, Sequence

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.tree import Tree

GRAPH = """
123
456
789
""".strip()


# Type alias for a single row of character cells
type Row = list[str]

# Type alias for a 2D grid made up of rows.
type Grid = list[Row]

# Type alias for a (row, column) coordinate pair.
type Coord = tuple[int, int]

# Generic adjacency list mapping each vertex V to its list of neighbors.
type AdjacencyList[V: Hashable] = dict[V, list[V]]

# Generic weighted graph mapping each vertex V to (neighbor, weight) pairs.
type WeightedGraph[V: Hashable] = dict[V, list[tuple[V, int | float]]]

# Generic adjacency matrix represented as a 2D list of integer entries.
type AdjacencyMatrix = list[list[int]]

# 4-directional (row_delta, col_delta) offsets: up, down, left, right.
CARDINAL_DELTAS: tuple[Coord, ...] = ((-1, 0), (1, 0), (0, -1), (0, 1))


def build_grid_from_string(raw: str) -> Grid:
    """Build a 2D array of single characters from a raw string.

    Args:
        raw: Newline-delimited text representing rows of grid cells.

    Returns:
        A list of rows, where each row is a list of single characters.
    """
    # Accumulate parsed rows
    grid: Grid = []

    # Trim outer whitespace, split into lines, and iterate over lines.
    for raw_line in raw.strip().splitlines():
        # Strip leading/trailing whitespace
        line = raw_line.strip()

        # Skip blank or whitespace-only lines
        if not line:
            continue

        # Convert each character in line to its own list element.
        row: Row = list(line)

        # Append the completed row to the 2D grid.
        grid.append(row)

    # Return the complete 2D grid.
    return grid


def build_grid_from_string_concise(raw: str) -> Grid:
    """Build a 2D array of single characters from a raw string, concise.

    Args:
        raw: Newline-delimited text representing rows of grid cells.

    Returns:
        A list of rows, where each row is a list of single characters.
    """
    return [
        list(line.strip()) for line in raw.strip().splitlines() if line.strip()
    ]


def get_grid_item(grid: Grid, coord: Coord) -> str:
    """Look up an item in a grid based on its coordinates.

    Args:
        grid: Grid containing the item.
        coord: Coordinates of the item.

    Returns:
        Item at given coordinates.
    """
    return str(grid[coord[0]][coord[1]])


def grid_to_adjacency_list(
    grid: Grid,
    *,
    blocked: set[str] | None = None,
) -> AdjacencyList[Coord]:
    """Convert a 2D grid into an adjacency list keyed by `(row, col)`.

    Args:
        grid: 2D grid of cell strings.
        blocked: Optional set of cells values treated as impassible walls.

    Returns:
        Dictionary mapping each possible `(row, col)` to its neighbor coords.
    """
    # Normalize None to an empty set so membership checks always work.
    walls = blocked or set()

    # Number of rows is the outer list length.
    num_rows = len(grid)

    # Number of columns comes from row 0 when the grid is non-empty.
    num_cols = len(grid[0]) if num_rows > 0 else 0

    # Initialize the adjacency dictionary that will hold all nodes and edges.
    adj: AdjacencyList[Coord] = {}

    # Walk every row index r
    for r in range(num_rows):
        # Walk every column index c.
        for c in range(num_cols):
            # Skip blocked/wall cells
            if grid[r][c] in walls:
                continue

            # Collect valid neighboring coordinates for cell (r, c).
            neighbors: list[Coord] = []

            # Check each cardinal direction offset (dr, dc).
            for dr, dc in CARDINAL_DELTAS:
                # Compute candidate neighbor row and column indices
                nr, nc = r + dr, c + dc

                # Ensure the candidate coordinate stays inside grid boundaries.
                in_bounds: bool = 0 <= nr < num_rows and 0 <= nc < num_cols
                if not in_bounds:
                    continue

                # Skip neighbors that are blocked walls
                if grid[nr][nc] in walls:
                    continue

                # Record this valid adjacent coordinate.
                neighbors.append((nr, nc))

            # Store the neighbord list under this cell's (row, col) key.
            adj[(r, c)] = neighbors

    # Return the completed adjacency list
    return adj


def grid_to_adjacency_matrix(
    grid: Grid, *, blocked: set[str] | None = None
) -> tuple[list[Coord], AdjacencyMatrix]:
    """Convert a 2D grid into an adjacency matrix and ordered vertex list.

    Args:
        grid: 2D grid of cell strings.
        blocked: Optional set of cell values excluded from graph vertices.

    Returns:
        A `(vertices, matrix)` pair where `vertices[i]` is the coordinate
        corresponding to row `i` and column `i` in `matrix`.
    """
    # Reuse adjacency list so neighbor rules and wall filtering stay in sync.
    adj = grid_to_adjacency_list(grid, blocked=blocked)

    # Fix a deterministic vertex ordering matching insertion order in `adj`.
    vertices = list(adj.keys())

    # Map each coordinate vertex to its integer row/column index in the matrix.
    index_of: dict[Coord, int] = {
        coord: idx for idx, coord in enumerate(vertices)
    }

    # Total number of vertices determines the N x N matrix dimensions.
    size = len(vertices)

    # Allocate an N x N matrix initialized to 0 (meaning "no edge").
    # Avoid `[0] * size` shared across rows so mutating one never mutates
    # others.
    matrix: AdjacencyMatrix = [[0] * size for _ in range(size)]

    # Populate 1s for every directed edge (src -> dst) found in `adj`.
    for src, neighbors in adj.items():
        # Look up the row index for the source vertex.
        row_idx = index_of[src]

        # For each neighbor, mark the corresponding column as connected.
        for dst in neighbors:
            # Look up the column index for the destination vertex.
            col_idx = index_of[dst]

            # Set matrix entry to 1 to indicate an edge from src to dst.
            matrix[row_idx][col_idx] = 1

    # Return both the vertex index mapping order and the square matrix.
    return vertices, matrix


def print_grid(grid: Grid, console: Console | None = None) -> None:
    """Print a 2D character grid without borders or headers.

    Args:
        grid: A 2D list of single-character strings.
        console: Optional Rich Console instance; creates one if omitted.
    """
    # Use the provided console or instantiate a default one.
    out: Console = console if console is not None else Console()

    # Determine column count from first row if any rows exist.
    num_cols: int = len(grid[0]) if grid else 0

    # Create a borderless grid table with horizontal cell padding.
    table = Table.grid(padding=(0, 1))

    # Add one centered column per grid column.
    for _ in range(num_cols):
        table.add_column(justify="center")

    # Unpack each row (*row) so each character lands in its own column.
    for row in grid:
        table.add_row(*row)

    # Wrap in a titled panel so the output stands out clearly in demos.
    out.print(Panel(table, title="Grid", expand=False))


def print_adjacency_list[V: Hashable](
    adj: AdjacencyList[V], console: Console | None = None
) -> None:
    """Print an adjacency list as a Rich table mapping vertices to neighbors.

    Args:
        adj: Adjacency list mapping each vertex to its adjacent vertices.
        console: Optional Rich Console instance; creates one if omitted.
    """
    # Use the provided console or instantiate a default one.
    out: Console = console if console is not None else Console()

    # Build a formatted table with clean borders and clear column headers.
    table = Table(title="Adjacency List", show_lines=True)

    # First column shows the source vertex.
    table.add_column("Vertex", style="bold cyan")

    # Second column lists all outgoing neighbor vertices.
    table.add_column("Neighbors", style="green")

    # Add one row per vertex in the adjacency list.
    for vertex, neighbors in adj.items():
        # Format neighbors as a comma-separated string, or "(none)" if empty.
        neighbor_str: str = (
            ", ".join(str(n) for n in neighbors) if neighbors else "(none)"
        )
        table.add_row(str(vertex), neighbor_str)

    # Render the table to the console.
    out.print(table)


def weighted_graph_to_adjacency_list[V: Hashable](
    graph: WeightedGraph[V],
) -> AdjacencyList[V]:
    """Convert a weighted graph into an adjacency list.

    Args:
        graph: Weighted graph.

    Returns:
        Dictionary mapping each possible `(row, col)` to its neighbor coords.
    """
    adj: AdjacencyList[V] = {
        node: [neighbor for neighbor, _ in edges]
        for node, edges in graph.items()
    }
    for edges in graph.values():
        for neighbor, _ in edges:
            adj.setdefault(neighbor, [])
    return adj


def print_weighted_graph[V: Hashable](
    graph: WeightedGraph[V],
    console: Console | None = None,
    *,
    title: str = "Weighted Graph",
) -> None:
    """Print a weighted graph as a Rich table mapping vertices to edges.

    Args:
        graph: Adjacency mapping from each vertex to `(neighbor, weight)`
            pairs.
        console: Optional Rich Console instance; creates one if omitted.
        title: Title displayed above the rendered Rich table.

    Returns:
        None. The table is written to the console.
    """
    # Use the provided console or instantiate a default one.
    out: Console = console if console is not None else Console()

    # Build a formatted table with clean borders and clear column headers.
    table = Table(title=title, show_lines=True)

    # First column shows the source vertex.
    table.add_column("Vertex", style="bold cyan")

    # Seconds column lists outgoing edges formatted as neighbor (weight).
    table.add_column("Edges (weight)", style="magenta")

    # Add one row per vertex in the weighted graph.
    for vertex, edges in graph.items():
        # Format edges as a comma-separated string, or "(none)" if empty.
        edge_str: str = (
            ", ".join(f"{neighbor} ({weight})" for neighbor, weight in edges)
            if edges
            else "(none)"
        )
        table.add_row(str(vertex), edge_str)

    # Render the table to the console.
    out.print(table)


def print_adjacency_matrix[V: Hashable](
    vertices: Sequence[V],
    matrix: AdjacencyMatrix,
    console: Console | None = None,
) -> None:
    """Print a labeled adjacency matrix using a Rich table.

    Args:
        vertices: Ordered sequence of vertex labels for rows and columns.
        matrix: Square 2D matrix of integer edge indicators/weights.
        console: Optional Rich Console instance; creates one if omitted.
    """
    # Use the provided console or instantiate a default one.
    out: Console = console if console is not None else Console()

    # Create a table with lines between rows for readability.
    table = Table(title="Adjacency Matrix", show_lines=True)

    # Row header column identifying each source vertex.
    table.add_column("From \\ To", style="bold cyan")

    # Add a ceentered column header for every destination vertex.
    for vertex in vertices:
        table.add_column(str(vertex), justify="center")

    # Pair each source vertex label with its corresponding matrix row.
    for src, row in zip(vertices, matrix, strict=True):
        # Convert each integer cell to str for Rich table rendering.
        cells: list[str] = [str(value) for value in row]
        table.add_row(str(src), *cells)

    # Render the matrix table to the console.
    out.print(table)


def print_traversal_tree[V: Hashable](
    adj: AdjacencyList[V],
    start: V,
    order: Sequence[V],
    *,
    title: str = "Traversal Tree",
    console: Console | None = None,
) -> None:
    """Print a depth-first tree of a graph, annotated with traversal ranks.

    The tree is rooted at `start` and expanded depth-first, following the
    neighbor order in `adj`. A neighbor that has already been expanded is
    shown as a dimmed "(seen)" leaf, which prevents cycles from recursing
    forever. The tree's shape comes from `adj`, while `order` only controls
    the `#N` rank shown beside each vertex.

    Args:
        adj: Adjacency list mapping each vertex to its adjacent vertices.
        start: Vertex used as the root of the tree. If it is not a key in
            `adj`, only the root is printed.
        order: Vertices in the sequence they were visited, ranked from 1.
            Vertices missing from `order` are shown without a rank. If a
            vertex appears more than once, its last position is used.
        title: Text prefixed to the root label.
        console: Optional Rich Console instance; creates one if omitted.

    Returns:
        None. The tree is written to the console.

    Raises:
        RecursionError: If the depth-first path through `adj` exceeds
            Python's recursion limit.
    """
    out = console if console is not None else Console()
    rank = {vertex: idx for idx, vertex in enumerate(order, start=1)}
    seen: set[V] = set()

    def _label(vertex: V, note: str = "") -> str:
        badge = f" #{rank[vertex]}" if vertex in rank else ""
        return f"{vertex!r}{badge}{note}"

    root = Tree(f"{title}: {_label(start)}")

    def _attach(branch: Tree, vertex: V) -> None:
        seen.add(vertex)
        for neighbor in adj.get(vertex, []):
            if neighbor in seen:
                branch.add(f"[dim]{neighbor!r} (seen)[/]")
                continue
            child = branch.add(_label(neighbor))
            _attach(child, neighbor)

    if start in adj:
        _attach(root, start)
    out.print(root)


def main() -> None:
    """Run an end-to-end demo parsing a grid and printing representations."""
    # Create one Console instance to share across all partners.
    console = Console()

    # Step 1: Parse the raw string constant into a 2D Grid.
    grid: Grid = build_grid_from_string(GRAPH)
    print_grid(grid, console)

    # Step 2: Convert the grid into an adjacency list and print it.
    adj: AdjacencyList[Coord] = grid_to_adjacency_list(grid)
    print_adjacency_list(adj, console)

    # Step 3: Convert the grid into an adjacency matrix and print it.
    vertices, matrix = grid_to_adjacency_matrix(grid)
    print_adjacency_matrix(vertices, matrix, console)


if __name__ == "__main__":
    main()
