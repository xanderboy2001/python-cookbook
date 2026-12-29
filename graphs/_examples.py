"""Sample grids, adjacency lists, and adjacency matrices for graph demos."""

from graphs.representation import (
    AdjacencyList,
    AdjacencyMatrix,
    Coord,
    Grid,
    WeightedGraph,
    build_grid_from_string,
    grid_to_adjacency_list,
    grid_to_adjacency_matrix,
)

type MatrixBundle = tuple[list[Coord], AdjacencyMatrix]

WALLS: set[str] = {"#"}

# --- Raw grid strings ---

SMALL_RAW: str = r"""
ABC
DEF
HIJ
"""

MEDIUM_RAW: str = r"""
ABCD
EFGH
IJKL
MNOP
"""

LARGE_RAW: str = r"""
ABCDE
FGHIJ
KLMNO
PQRST
UVWXY
"""

# 3 rows x 5 cols: tests horizontal vs. vertical bounds
WIDE_RAW: str = r"""
ABCDE
FGHIJ
KLMNO
"""

# 5 rows x 3 cols: tests deeper vertical paths and narrower row width
TALL_RAW: str = r"""
ABC
DEF
HIJ
KLM
NOP
"""

# 4 rows x 6 cols: '.' open cells and '#' walls for blocked neighbors
MAZE_RAW: str = r"""
..#...
.##.#.
....#.
##.#..
"""

# 3 rows x 6 cols: 'S' start, 'G' goal, '.' floor, '#' wall
LABYRINTH_RAW: str = r"""
S.#..G
..#.#.
.#....
"""

# 1 row x 5 cols: single-row boundary case
SINGLE_ROW_RAW: str = r"""
ABCDE
"""

# 5 rows x 1 col: single-column boundary case
SINGLE_COL_RAW: str = r"""
A
B
C
D
E
"""

# --- Parsed 2D grids ---

SMALL_GRID: Grid = build_grid_from_string(SMALL_RAW)
MEDIUM_GRID: Grid = build_grid_from_string(MEDIUM_RAW)
LARGE_GRID: Grid = build_grid_from_string(LARGE_RAW)
WIDE_GRID: Grid = build_grid_from_string(WIDE_RAW)
TALL_GRID: Grid = build_grid_from_string(TALL_RAW)
MAZE_GRID: Grid = build_grid_from_string(MAZE_RAW)
LABYRINTH_GRID: Grid = build_grid_from_string(LABYRINTH_RAW)
SINGLE_ROW_GRID: Grid = build_grid_from_string(SINGLE_ROW_RAW)
SINGLE_COL_GRID: Grid = build_grid_from_string(SINGLE_COL_RAW)

# --- Adjacency lists (keyed by (row, col) coordinates) ---

SMALL_ADJ: AdjacencyList[Coord] = grid_to_adjacency_list(SMALL_GRID)
MEDIUM_ADJ: AdjacencyList[Coord] = grid_to_adjacency_list(MEDIUM_GRID)
LARGE_ADJ: AdjacencyList[Coord] = grid_to_adjacency_list(LARGE_GRID)
WIDE_ADJ: AdjacencyList[Coord] = grid_to_adjacency_list(WIDE_GRID)
TALL_ADJ: AdjacencyList[Coord] = grid_to_adjacency_list(TALL_GRID)
MAZE_ADJ: AdjacencyList[Coord] = grid_to_adjacency_list(
    MAZE_GRID, blocked=WALLS
)
LABYRINTH_ADJ: AdjacencyList[Coord] = grid_to_adjacency_list(
    LABYRINTH_GRID, blocked=WALLS
)
SINGLE_ROW_ADJ: AdjacencyList[Coord] = grid_to_adjacency_list(SINGLE_ROW_GRID)
SINGLE_COL_ADJ: AdjacencyList[Coord] = grid_to_adjacency_list(SINGLE_COL_GRID)

# --- Adjacency Matrices ((vertices, matrix) tuples) ---

SMALL_MATRIX: MatrixBundle = grid_to_adjacency_matrix(SMALL_GRID)
MEDIUM_MATRIX: MatrixBundle = grid_to_adjacency_matrix(MEDIUM_GRID)
LARGE_MATRIX: MatrixBundle = grid_to_adjacency_matrix(LARGE_GRID)
WIDE_MATRIX: MatrixBundle = grid_to_adjacency_matrix(WIDE_GRID)
TALL_MATRIX: MatrixBundle = grid_to_adjacency_matrix(TALL_GRID)
MAZE_MATRIX: MatrixBundle = grid_to_adjacency_matrix(MAZE_GRID, blocked=WALLS)
LABYRINTH_MATRIX: MatrixBundle = grid_to_adjacency_matrix(
    LABYRINTH_GRID, blocked=WALLS
)
SINGLE_ROW_MATRIX: MatrixBundle = grid_to_adjacency_matrix(SINGLE_ROW_GRID)
SINGLE_COL_MATRIX: MatrixBundle = grid_to_adjacency_matrix(SINGLE_COL_GRID)

# --- Weighted graphs (vertex -> (neighbor, weight) pairs) ---
# The direct edge A -> B costs more than the detour through C.
SMALL_WEIGHTED: WeightedGraph[str] = {
    "A": [("B", 4), ("C", 1)],
    "B": [("D", 1)],
    "C": [("B", 2), ("D", 5)],
    "D": [],
}
# Has a distance tie (B and C) and a vertex unreachable from A (F).
MEDIUM_WEIGHTED: WeightedGraph[str] = {
    "A": [("B", 2), ("C", 2)],
    "B": [("D", 3)],
    "C": [("D", 1), ("E", 7)],
    "D": [("E", 2)],
    "E": [],
    "F": [("A", 1)],
}


def adjacency_list_by_label(
    grid: Grid, *, blocked: set[str] | None = None
) -> AdjacencyList[str]:
    """Map unique cell characters to neighboring cardinal cell characters.

    Builds a coordinate-keyed adjacency list using `grid_to_adjacency_list`
    and re-keys each entry by its cell string so graphs can be inspected or
    traversed by character label rather than `(row, col)` coordinates.

    Args:
        grid: Two-dimensional grid of single-character cell strings.
        blocked: Optional set of cell characters treated as impassable walls
            and excluded from vertices and neighbor lists.

    Returns:
        Dictionary mapping each non-blocked cell character to the list of
        neighboring cell characters reachable via cardinal movement.

    Warning:
        Use only when every passable cell in `grid` has a unique character;
        duplicate characters in `grid` will overwrite earlier dictionary
        entries.
    """
    walls: set[str] = blocked or set()
    coord_adj = grid_to_adjacency_list(grid, blocked=walls)
    return {
        grid[r][c]: [grid[nr][nc] for nr, nc in neighbors]
        for (r, c), neighbors in coord_adj.items()
    }
